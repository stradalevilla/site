"""
Grava no Supabase o que acompanha o masterplan novo (nov/2026):

  - os contornos ajustados dos lotes 28 e 49 (implantacao_marcacoes, id 1);
  - o desenho da aba "Área construtiva" de 50 lotes (lotes.area_construtiva): os lotes 02 a 28
    lidos da prancha de implantação R07 (camadas do arquivo do arquiteto: divisas, linha do recuo e
    volumes), os demais convertidos das artes antigas; tudo encaixado no contorno de cada lote.
    O lote 21, desenhado no painel, é trocado pelo da prancha (decisão de 01/12/2026), só se o
    banco ainda tiver o desenho daquele dia.

Só deve rodar junto com a publicação da imagem nova: o banco vale na hora para o
site no ar, e estes dados foram feitos para a imagem nova.

Antes de gravar, guarda uma cópia do que está no banco nesta pasta
(copia-AAAAMMDD-HHMMSS.json). Não passa por cima do que foi mudado no painel
depois de 30/11/2026: se o contorno do 28 ou do 49 já não é o de antes, para e
avisa; se um lote já tem área construtiva desenhada, deixa como está e avisa.

Uso (na raiz do projeto):
  python scripts/masterplan-nov26-banco/gravar.py            só confere e mostra o que mudaria
  python scripts/masterplan-nov26-banco/gravar.py --gravar   grava (com cópia antes)
"""
import datetime, json, os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
DADOS = json.load(open(os.path.join(AQUI, 'dados.json'), encoding='utf-8'))


def sql(consulta):
    with tempfile.NamedTemporaryFile('w', suffix='.sql', delete=False, encoding='utf-8') as f:
        f.write(consulta)
        caminho = f.name
    try:
        r = subprocess.run(['node', 'scripts/supabase.mjs', 'sql', '-f', caminho], cwd=RAIZ,
                           capture_output=True, text=True, encoding='utf-8')
    finally:
        os.unlink(caminho)
    if r.returncode != 0 or not r.stdout.lstrip().startswith('HTTP 2'):
        sys.exit('erro no banco:\n' + r.stdout[-2000:] + r.stderr[-2000:])
    texto = r.stdout
    return json.loads(texto[texto.index('['):]) if '[' in texto else []


def literal(obj):
    return "'" + json.dumps(obj, ensure_ascii=False).replace("'", "''") + "'::jsonb"


def main():
    gravar = '--gravar' in sys.argv
    contornos = sql('select contornos from public.implantacao_marcacoes where id = 1')[0]['contornos']
    lotes = {l['numero']: l['area_construtiva'] for l in sql('select numero, area_construtiva from public.lotes order by numero')}

    # --- contornos
    novos = [dict(c) for c in contornos]
    mudou_contorno = False
    for n, par in DADOS['contornos'].items():
        c = next((c for c in novos if int(c['numero']) == int(n)), None)
        if c is None:
            sys.exit(f'lote {n} não está nos contornos do banco; nada foi gravado')
        if c['pontos'] == par['depois']:
            print(f'contorno do lote {n}: já está ajustado')
        elif c['pontos'] == par['antes']:
            print(f'contorno do lote {n}: vai ser ajustado')
            c['pontos'] = par['depois']; mudou_contorno = True
        else:
            sys.exit(f'contorno do lote {n} foi mudado no painel depois de 30/11 — refazer o ajuste; nada foi gravado')

    # --- área construtiva
    # "substituir": lotes que já têm desenho no banco e devem ser trocados pelo da prancha R07 (o 21, por decisão do
    # Gustavo em 01/12/2026). Só troca se o banco ainda tiver exatamente o desenho de antes; se mudou, para e avisa.
    substituir = {int(n): antes for n, antes in DADOS.get('substituir', {}).items()}
    gravar_ac, trocar_ac, pulados = {}, {}, []
    for n, desenho in DADOS['area_construtiva'].items():
        atual = lotes.get(int(n))
        if atual == desenho:
            continue
        if int(n) in substituir:
            if atual != substituir[int(n)]:
                sys.exit(f'o desenho do lote {n} foi mudado no painel depois de 01/12 — conferir antes de trocar; nada foi gravado')
            trocar_ac[int(n)] = desenho; continue
        if atual:
            pulados.append(int(n)); continue
        gravar_ac[int(n)] = desenho
    print(f'área construtiva: {len(gravar_ac)} lotes para gravar'
          + (f'; trocados pelo da prancha: {sorted(trocar_ac)}' if trocar_ac else '')
          + (f'; já desenhados no painel, ficam como estão: {pulados}' if pulados else ''))

    if not gravar:
        print('\nsó conferi. Para gravar: python scripts/masterplan-nov26-banco/gravar.py --gravar')
        return
    if not mudou_contorno and not gravar_ac and not trocar_ac:
        print('nada a gravar'); return

    carimbo = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    copia = os.path.join(AQUI, f'copia-{carimbo}.json')
    json.dump({'contornos': contornos, 'area_construtiva': {str(k): v for k, v in lotes.items()}},
              open(copia, 'w', encoding='utf-8'), ensure_ascii=False)
    print('cópia do banco:', copia)

    comandos = ['begin;']
    if mudou_contorno:
        comandos.append(f'update public.implantacao_marcacoes set contornos = {literal(novos)}, atualizado_em = now() where id = 1;')
    for n, desenho in gravar_ac.items():
        comandos.append(f'update public.lotes set area_construtiva = {literal(desenho)}, atualizado_em = now() where numero = {n} and area_construtiva is null;')
    for n, desenho in trocar_ac.items():
        comandos.append(f'update public.lotes set area_construtiva = {literal(desenho)}, atualizado_em = now() where numero = {n} and area_construtiva = {literal(substituir[n])};')
    comandos.append('commit;')
    sql('\n'.join(comandos))

    # confere
    contornos2 = sql('select contornos from public.implantacao_marcacoes where id = 1')[0]['contornos']
    lotes2 = {l['numero']: l['area_construtiva'] for l in sql('select numero, area_construtiva from public.lotes order by numero')}
    ok_c = all(next(c for c in contornos2 if int(c['numero']) == int(n))['pontos'] == p['depois'] for n, p in DADOS['contornos'].items())
    ok_a = all(lotes2.get(n) == d for n, d in {**gravar_ac, **trocar_ac}.items())
    print('gravado e conferido' if ok_c and ok_a else 'ATENÇÃO: a conferência não bateu — ver a cópia ' + copia)


if __name__ == '__main__':
    main()
