"""
Aplica no Supabase (lotes.medidas) as correções de medidas aprovadas pelo Gustavo na conferência
com a prancha de implantação R07. Guarda uma cópia antes, confere o texto antigo de cada lado e
para se algo não bater.

Cada correção: (lote, [letras], [textos antigos ou None], texto novo)
  - uma letra: troca (ou acrescenta, se o antigo for None) o número daquele lado;
  - várias letras seguidas: junta os lados num número só (aresta..ate);
  - texto novo null: tira o número daquele lado.
As letras são as do esquema da conferência (site-dados.json).
Uso: python scripts/conferencia-r07/corrigir_medidas.py NOME correcoes.json site-dados.json
"""
import datetime, json, subprocess, sys

def sql(q):
    r = subprocess.run(['node', 'scripts/supabase.mjs', 'sql', q], capture_output=True, text=True, encoding='utf-8')
    if not r.stdout.startswith('HTTP 2'):
        sys.exit('erro no banco: ' + r.stdout[-800:] + r.stderr[-800:])
    t = r.stdout
    return json.loads(t[t.index('['):]) if '[' in t else []

def main():
    nome, arq_corr, arq_site = sys.argv[1:4]
    correcoes = json.load(open(arq_corr, encoding='utf-8'))
    SD = json.load(open(arq_site, encoding='utf-8'))
    lotes = sorted({c[0] for c in correcoes})
    atual = {l['numero']: l['medidas'] for l in sql(f"select numero, medidas from public.lotes where numero in ({','.join(map(str, lotes))})")}
    carimbo = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
    json.dump({str(k): v for k, v in atual.items()}, open(f'scripts/conferencia-r07/copia-medidas-{nome}-{carimbo}.json', 'w', encoding='utf-8'), ensure_ascii=False)
    novos = {n: [dict(m) for m in atual[n]] for n in lotes}
    for n, letras, velhos, novo in correcoes:
        lados = [next(x for x in SD[str(n)]['lados'] if x['letra'] == l) for l in letras]
        for lado, velho in zip(lados, velhos):
            a0, a1 = lado['arestas'][0], lado['arestas'][-1]
            m = next((m for m in novos[n] if m['aresta'] == a0), None)
            if velho is None:
                assert m is None, (n, lado['letra'], m)
            else:
                assert m is not None and m['texto'] == velho and m.get('ate', a0) == a1, (n, lado['letra'], m)
                novos[n].remove(m)
        if novo is None:  # tira o número desse lado
            continue
        inicio = lados[0]['arestas'][0]; fim = lados[-1]['arestas'][-1]
        item = {'aresta': inicio, 'texto': novo}
        if fim != inicio:
            item['ate'] = fim
        novos[n].append(item)
    for n in lotes:
        novos[n].sort(key=lambda m: m['aresta'])
        lit = json.dumps(novos[n], ensure_ascii=False).replace("'", "''")
        sql(f"update public.lotes set medidas = '{lit}'::jsonb, atualizado_em = now() where numero = {n}")
    depois = {l['numero']: l['medidas'] for l in sql(f"select numero, medidas from public.lotes where numero in ({','.join(map(str, lotes))})")}
    for n in lotes:
        print(n, [m['texto'] for m in depois[n]], 'ok' if depois[n] == novos[n] else 'DIFERENTE')

if __name__ == '__main__':
    main()
