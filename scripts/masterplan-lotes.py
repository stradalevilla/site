"""
Gera, a partir do masterplan novo (nov/2026), a base da implantação e as
imagens de cada lote:

  0. a base da implantação public/images/implantacao/masterplan-implantacao-nov26.jpg
     a imagem nova deformada para o quadro exato do canvas, em 2x (3644x2030);
     só é refeita quando o script roda para todos os lotes;
  1. o recorte do close   public/images/lotes-close/lote-NN-nov26.jpg
     a janela de cada lote está em lib/lote-close-config.ts, em coordenadas do
     canvas da implantação (1822x1015); o recorte cobre exatamente a janela,
     a 4,3 pixels por unidade do canvas, como os recortes antigos;
  2. a marcação           public/images/masterplan lotes/marcacoes/masterplan-lote-NN-nov26.jpg
     o masterplan inteiro (2200x1228) com o lote pintado de navy, no mesmo
     degradê do close (ESTILO_PADRAO de components/lote-close.tsx).

A imagem nova foi alinhada ao canvas da implantação em duas etapas: pontos em
comum (SIFT + RANSAC) na imagem inteira e, depois, um ajuste fino medido nos
52 closes (correlação das bordas entre o close antigo e o novo, que deixou o
desvio médio em 0,3 unidade do canvas). A matriz H abaixo já tem as duas: leva
a imagem nova, reduzida a 2400 px de largura, para o canvas. Por isso os
contornos do Supabase valem sem conversão.

Os contornos vêm do Supabase na hora (tabela implantacao_marcacoes). Se um
lote for ajustado no editor da implantação, rode de novo para refazer as
marcações; os recortes do close só mudam se a janela mudar.

Uso (na raiz do projeto):
  python scripts/masterplan-lotes.py                 todos os lotes
  python scripts/masterplan-lotes.py 7 12            só estes
  python scripts/masterplan-lotes.py --nova CAMINHO  outra cópia da imagem nova
  python scripts/masterplan-lotes.py 28 49 --contornos ARQUIVO
      contornos de um JSON (lista de {numero, pontos}) em vez do banco, para
      gerar as marcações de contornos que ainda não foram gravados
"""
import json, os, re, subprocess, sys
import numpy as np
import cv2
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOVA = r'Z:\04_Villa_Stradale\#Gaveta\Renders_finais_4k\Masterplan_C01_NanoBananaPro_4K_v02_20261106.png'
SUFIXO = '-nov26'

CANVAS = (1822, 1015)
# imagem nova a 2400 px de largura -> canvas da implantação (já com o ajuste fino)
H_2400_PARA_CANVAS = np.array([
    [0.8479857537228703, -0.005990208526684843, -170.30528718531846],
    [-0.0002798210210521258, 0.8451056841143743, -284.6627386430732],
    [-1.4688852001454863e-07, -5.492735121546205e-06, 1.0],
])
BASE_ESCALA = 2  # pixels por unidade do canvas na base da implantação

PIXELS_POR_UNIDADE_CLOSE = 4.3
MARCACAO = (2200, 1228)
# ESTILO_PADRAO do close: degradê de cima para baixo e opacidade
FILL_TOPO = (0x02, 0x37, 0x64)
FILL_BASE = (0x06, 0x52, 0x8A)
FILL_OPACIDADE = 0.97


def contornos_do_banco(arquivo=None):
    """Contornos do Supabase; com `arquivo`, os de um JSON (uma lista de {numero, pontos})
    preparado antes de ir para o banco."""
    if arquivo:
        lista = json.load(open(arquivo, encoding='utf-8'))
    else:
        saida = subprocess.run(
            ['node', 'scripts/supabase.mjs', 'sql', 'select contornos from public.implantacao_marcacoes where id = 1'],
            cwd=RAIZ, capture_output=True, text=True, encoding='utf-8', check=True,
        ).stdout
        lista = json.loads(saida[saida.index('['):])[0]['contornos']
    return {int(c['numero']): [tuple(map(float, p.split(','))) for p in c['pontos'].split()] for c in lista}


def janelas_do_close():
    texto = open(os.path.join(RAIZ, 'lib', 'lote-close-config.ts'), encoding='utf-8').read()
    padrao = r'(\d+):\s*\{\s*x:\s*([\d.]+),\s*y:\s*([\d.]+),\s*w:\s*([\d.]+),\s*h:\s*([\d.]+)'
    return {int(n): tuple(map(float, v)) for n, *v in re.findall(padrao, texto)}


def main():
    args = sys.argv[1:]
    nova_caminho = NOVA
    if '--nova' in args:
        i = args.index('--nova')
        nova_caminho = args[i + 1]
        del args[i:i + 2]
    arquivo_contornos = None
    if '--contornos' in args:
        i = args.index('--contornos')
        arquivo_contornos = args[i + 1]
        del args[i:i + 2]
    escolhidos = {int(a) for a in args}

    nova = np.array(Image.open(nova_caminho).convert('RGB'))
    alt, larg = nova.shape[:2]
    S = np.diag([2400 / larg, 2400 / larg, 1.0])  # nova -> nova a 2400 px
    nova_para_canvas = H_2400_PARA_CANVAS @ S
    canvas_para_nova = np.linalg.inv(nova_para_canvas)

    contornos = contornos_do_banco(arquivo_contornos)
    janelas = janelas_do_close()
    lotes = sorted(n for n in contornos if not escolhidos or n in escolhidos)

    # --- 0. base da implantação (só quando roda para todos os lotes)
    if not escolhidos:
        K = np.diag([BASE_ESCALA, BASE_ESCALA, 1.0])
        base_impl = cv2.warpPerspective(nova, K @ nova_para_canvas, (CANVAS[0] * BASE_ESCALA, CANVAS[1] * BASE_ESCALA), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        Image.fromarray(base_impl).save(os.path.join(RAIZ, 'public', 'images', 'implantacao', f'masterplan-implantacao{SUFIXO}.jpg'), quality=86, optimize=True, progressive=True)

    # --- 1. recortes do close: a janela do canvas, tirada direto da imagem nova
    pasta_close = os.path.join(RAIZ, 'public', 'images', 'lotes-close')
    for n in lotes:
        if n not in janelas:
            print(f'lote {n:02d}: sem janela do close, pulei')
            continue
        x, y, w, h = janelas[n]
        W, Hh = round(w * PIXELS_POR_UNIDADE_CLOSE), round(h * PIXELS_POR_UNIDADE_CLOSE)
        janela = np.array([[W / w, 0, -x * W / w], [0, Hh / h, -y * Hh / h], [0, 0, 1.0]])
        recorte = cv2.warpPerspective(nova, janela @ nova_para_canvas, (W, Hh), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
        Image.fromarray(recorte).save(os.path.join(pasta_close, f'lote-{n:02d}{SUFIXO}.jpg'), quality=86, optimize=True, progressive=True)

    # --- 2. marcações: a imagem nova inteira na largura, centrada no canvas na altura
    cantos = cv2.perspectiveTransform(np.float32([[0, 0], [CANVAS[0], 0], [CANVAS[0], CANVAS[1]], [0, CANVAS[1]]]).reshape(-1, 1, 2), canvas_para_nova).reshape(-1, 2)
    alt_quadro = larg * MARCACAO[1] / MARCACAO[0]
    y0 = float(np.clip(cantos[:, 1].mean() - alt_quadro / 2, 0, alt - alt_quadro))
    quadro = (0, round(y0), larg, round(y0 + alt_quadro))
    base = Image.fromarray(nova).crop(quadro).resize(MARCACAO, Image.LANCZOS)
    base_arr = np.asarray(base).astype(np.float32)
    escala = MARCACAO[0] / larg
    SS = 4  # a máscara é desenhada 4x maior e reduzida, para a borda sair lisa
    pasta_marc = os.path.join(RAIZ, 'public', 'images', 'masterplan lotes', 'marcacoes')
    for n in lotes:
        pts = cv2.perspectiveTransform(np.float32(contornos[n]).reshape(-1, 1, 2), canvas_para_nova).reshape(-1, 2)
        pts = (pts - [quadro[0], quadro[1]]) * escala
        grande = np.zeros((MARCACAO[1] * SS, MARCACAO[0] * SS), np.uint8)
        cv2.fillPoly(grande, [np.round(pts * SS).astype(np.int32)], 255, lineType=cv2.LINE_AA)
        mascara = cv2.resize(grande, MARCACAO, interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        topo, fundo = pts[:, 1].min(), pts[:, 1].max()
        t = np.clip((np.arange(MARCACAO[1], dtype=np.float32) - topo) / max(fundo - topo, 1), 0, 1)[:, None, None]
        cor = np.array(FILL_TOPO, np.float32) * (1 - t) + np.array(FILL_BASE, np.float32) * t
        a = (mascara * FILL_OPACIDADE)[:, :, None]
        final = base_arr * (1 - a) + cor * a
        Image.fromarray(np.clip(final + 0.5, 0, 255).astype(np.uint8)).save(
            os.path.join(pasta_marc, f'masterplan-lote-{n:02d}{SUFIXO}.jpg'), quality=86, optimize=True, progressive=True)

    print(f'{len(lotes)} lotes: recortes do close e marcações gravados (sufixo {SUFIXO})')
    print(f'quadro da marcação na imagem nova: {quadro}')


if __name__ == '__main__':
    main()
