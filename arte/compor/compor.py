"""
Compositor de arte do card Boas-vindas.

O Codex gera só as fotografias ("plates", sem texto e sem logo) em arte/plates/.
Este script aplica a moldura da marca UniAnchieta com medidas exatas do AVA e
exporta as peças finais (webp) para conteudo/_compartilhado/img/.

Uso:
    python arte/compor/compor.py            # gera todas as peças de pecas.json
    python arte/compor/compor.py capa-u2    # gera só uma peça

Se a plate ainda não existir, gera a peça com um fundo provisório de marca
(útil para o clone funcionar antes da arte). Peças provisórias recebem o sufixo
"provisoria": true no relatório final.
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, '..', '..'))
PLATES = os.path.join(RAIZ, 'arte', 'plates')
SAIDA = os.path.join(RAIZ, 'conteudo', '_compartilhado', 'img')
FONTES = os.path.join(AQUI, 'fontes')

MARINHO = (11, 39, 82)
NOITE = (7, 22, 48)
AZUL = (0, 79, 158)
AMARELO = (255, 204, 51)
AMARELO_ESCURO = (224, 160, 0)
BRANCO = (255, 255, 255)
VERMELHO = (214, 45, 45)

SS = 2  # supersampling para bordas suaves


def fonte(nome, tamanho):
    return ImageFont.truetype(os.path.join(FONTES, nome), tamanho)


def carregar_plate(nome, tamanho_minimo):
    """Abre a plate (png/jpg/webp). Sem plate: fundo provisório de marca."""
    for ext in ('.png', '.jpg', '.jpeg', '.webp'):
        p = os.path.join(PLATES, nome + ext)
        if os.path.exists(p):
            return Image.open(p).convert('RGB'), False
    w, h = tamanho_minimo
    img = Image.new('RGB', (w, h), MARINHO)
    px = img.load()
    for y in range(h):
        for x in range(0, w, 1):
            t = x / w
            u = y / h
            r = int(MARINHO[0] * (1 - t) + AZUL[0] * t)
            g = int(MARINHO[1] * (1 - t) + AZUL[1] * t)
            b = int(MARINHO[2] * (1 - t) + AZUL[2] * t)
            # brilho âmbar no canto superior direito (a "luz de começo")
            d = math.hypot((t - 0.85) * 1.4, (u - 0.15))
            k = max(0.0, 1 - d * 1.6) ** 2 * 0.55
            px[x, y] = (int(r + (255 - r) * k), int(g + (204 - g) * k), int(b + (51 - b) * k * 0.6))
    return img, True


def recortar(img, w, h, foco=(0.5, 0.5)):
    """Recorta no formato w:h mantendo o ponto focal (0..1) e redimensiona."""
    iw, ih = img.size
    alvo = w / h
    if iw / ih > alvo:
        nw, nh = int(ih * alvo), ih
    else:
        nw, nh = iw, int(iw / alvo)
    cx, cy = foco[0] * iw, foco[1] * ih
    x0 = int(min(max(cx - nw / 2, 0), iw - nw))
    y0 = int(min(max(cy - nh / 2, 0), ih - nh))
    out = img.crop((x0, y0, x0 + nw, y0 + nh)).resize((w, h), Image.LANCZOS)
    if nw < w:  # ampliou: devolve nitidez
        out = out.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    return out


def bezier(p0, p1, p2, p3, n=200):
    pts = []
    for i in range(n + 1):
        t = i / n
        a = (1 - t) ** 3
        b = 3 * (1 - t) ** 2 * t
        c = 3 * (1 - t) * t ** 2
        d = t ** 3
        pts.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return pts


def faixa(draw, pts, largura, cor):
    """Traço espesso e liso: polígono entre as duas bordas deslocadas pela normal."""
    esq, dir_ = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dy) or 1
        nx, ny = -dy / n * largura / 2, dx / n * largura / 2
        esq.append((x + nx, y + ny))
        dir_.append((x - nx, y - ny))
    draw.polygon(esq + dir_[::-1], fill=cor)


def chevrons(draw, x, y, tamanho, cor, espessura, qtd=4):
    for i in range(qtd):
        ox = x + i * tamanho * 0.62
        draw.line([(ox, y - tamanho / 2), (ox + tamanho * 0.42, y), (ox, y + tamanho / 2)], fill=cor, width=espessura, joint='curve')


def grade_pontos(draw, x, y, linhas, passo, raio, cor):
    for r in range(linhas):
        for c in range(linhas - r):
            cx, cy = x + c * passo, y + r * passo
            draw.ellipse([cx - raio, cy - raio, cx + raio, cy + raio], fill=cor)


def pilula_ao_vivo(draw, x, y, escala):
    f = fonte('Lato-Black.ttf', int(46 * escala))
    texto = 'AO VIVO'
    tw = draw.textlength(texto, font=f)
    h = 78 * escala
    w = tw + 110 * escala
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h / 2, fill=VERMELHO)
    r = 13 * escala
    draw.ellipse([x + 34 * escala - r, y + h / 2 - r, x + 34 * escala + r, y + h / 2 + r], fill=BRANCO)
    draw.text((x + 62 * escala, y + h / 2), texto, font=f, fill=BRANCO, anchor='lm')


# --------------------------------------------------------------------------------------
# Capa de unidade (card "Minha Jornada"): 2400 x 727
# Exibida com 100 px de altura, object-fit: cover, object-position: left top.
# --------------------------------------------------------------------------------------
def capa(peca):
    """Capa sem divisória: a ilustração se funde ao painel do número e um
    "caminho de luz" amarelo (traço que afina) leva o olho até ela."""
    import statistics
    W, H = 2400, 727
    plate, provisoria = carregar_plate(peca['plate'], (1536, 1024))
    foto_w = W - 900
    foto = recortar(plate, foto_w, H, tuple(peca.get('foco', (0.5, 0.5))))
    amostra = [foto.getpixel((x, y)) for x in range(0, 8) for y in range(0, H, 7)]
    fundo = tuple(int(statistics.median(c[k] for c in amostra)) for k in range(3))
    base = Image.new('RGB', (W, H), fundo)
    mask = Image.new('L', (foto_w, H), 255)
    dm = ImageDraw.Draw(mask)
    for x in range(340):
        dm.line([(x, 0), (x, H)], fill=int(255 * (x / 340) ** 1.6))
    base.paste(foto, (W - foto_w, 0), mask)
    sombra = Image.new('L', (W, 1))
    for x in range(W):
        sombra.putpixel((x, 0), int(120 * max(0.0, 1 - x / 1100) ** 1.5))
    base = Image.composite(Image.new('RGB', (W, H), NOITE), base, sombra.resize((W, H)))

    img = base.resize((W * SS, H * SS), Image.LANCZOS).convert('RGBA')
    # caminho de luz: nasce embaixo à esquerda, afina e some antes da ilustração
    pts = bezier((-60 * SS, 790 * SS), (380 * SS, 720 * SS), (800 * SS, 670 * SS), (1180 * SS, 540 * SS), 300)
    trilha = Image.new('RGBA', img.size, (0, 0, 0, 0))
    dt = ImageDraw.Draw(trilha)
    for n, (x, y) in enumerate(pts):
        t = n / (len(pts) - 1)
        r = (44 - 36 * t) * SS / 2
        alfa = int(255 * (1 - max(0.0, (t - 0.6) / 0.4)))
        dt.ellipse([x - r, y - r, x + r, y + r], fill=AMARELO + (alfa,))
    img.alpha_composite(trilha.filter(ImageFilter.GaussianBlur(14 * SS)))
    img.alpha_composite(trilha)

    d = ImageDraw.Draw(img)
    grade_pontos(d, 70 * SS, 62 * SS, 5, 30 * SS, 7 * SS, (255, 255, 255))
    chevrons(d, 150 * SS, 300 * SS, 70 * SS, AMARELO, 13 * SS)
    d.text((560 * SS, 330 * SS), str(peca['numero']), font=fonte('Lato-Black.ttf', 470 * SS), fill=BRANCO, anchor='lm')
    d.text((566 * SS, 92 * SS), 'UNIDADE', font=fonte('Lato-Black.ttf', 44 * SS), fill=AMARELO, anchor='lm')
    if peca.get('ao_vivo'):
        pilula_ao_vivo(d, 560 * SS, 560 * SS, SS)
    return img.convert('RGB').resize((W, H), Image.LANCZOS), provisoria


# --------------------------------------------------------------------------------------
# Banner do curso: 2400 x 600. O AVA escreve "Boas-vindas" em branco à esquerda.
# --------------------------------------------------------------------------------------
def banner(peca):
    W, H = 2400, 600
    plate, provisoria = carregar_plate(peca['plate'], (1536, 1024))
    img = recortar(plate, W, H, tuple(peca.get('foco', (0.6, 0.5)))).convert('RGBA')
    # escurece a esquerda para o título do AVA
    grad = Image.new('L', (W, 1))
    for x in range(W):
        t = x / W
        grad.putpixel((x, 0), int(235 * max(0.0, 1 - t / 0.55) ** 1.4))
    grad = grad.resize((W, H))
    sombra = Image.new('RGBA', (W, H), NOITE + (255,))
    img = Image.composite(sombra, img, grad)
    d = ImageDraw.Draw(img)
    grade_pontos(d, 60, 56, 5, 26, 6, (255, 255, 255, 170))
    chevrons(d, 64, H - 70, 46, AMARELO, 9)
    return img.convert('RGB'), provisoria


def recorte_simples(peca):
    w, h = peca['tamanho']
    plate, provisoria = carregar_plate(peca['plate'], (1536, 1024))
    return recortar(plate, w, h, tuple(peca.get('foco', (0.5, 0.5)))), provisoria


# --------------------------------------------------------------------------------------
# Imagem do curso no widget "Minhas Disciplinas" da home do AVA: 2400 x 960 (2,5:1).
# O AVA escreve o nome do curso embaixo; a imagem leva só a modalidade em pílula.
# --------------------------------------------------------------------------------------
def estender(plate, cfg):
    """Amplia o fundo de uma ilustração chapada para cima e para a esquerda,
    continuando a diagonal do céu, para o rosto caber na faixa central do banner.
    cfg: topo, esquerda (px da plate), incl_topo (dx/dy da diagonal no topo),
    incl_esq (dy/dx da diagonal na borda esquerda), limite_x (a partir daqui, só repete)."""
    import numpy as np
    a = np.asarray(plate.convert('RGB'))
    ih, iw, _ = a.shape
    T, L = int(cfg.get('topo', 0)), int(cfg.get('esquerda', 0))
    st, se, lim = cfg.get('incl_topo', 0), cfg.get('incl_esq', 0), int(cfg.get('limite_x', iw))
    out = np.zeros((ih + T, iw + L, 3), np.uint8)
    out[T:, L:] = a
    linha0 = a[0]
    xs = np.arange(iw)
    for k in range(1, T + 1):  # linha k acima do topo
        fonte_x = np.where(xs < lim, np.clip(xs - int(round(k * st)), 0, iw - 1), xs)
        out[T - k, L:] = linha0[fonte_x]
    col0 = a[:, 0]
    ys = np.arange(ih)
    for j in range(1, L + 1):  # coluna j à esquerda da borda
        fonte_y = np.clip(ys - int(round(j * se)), 0, ih - 1)
        out[T:, L - j] = col0[fonte_y]
    out[:T, :L] = linha0[0]
    img = Image.fromarray(out)
    # suaviza a emenda (as cores são chapadas; um leve desfoque só na faixa nova)
    if T or L:
        mascara = Image.new('L', img.size, 0)
        dm = ImageDraw.Draw(mascara)
        if T: dm.rectangle([0, 0, img.width, T + 2], fill=255)
        if L: dm.rectangle([0, 0, L + 2, img.height], fill=255)
        img = Image.composite(img.filter(ImageFilter.GaussianBlur(1.2)), img, mascara)
    return img


def curso(peca):
    """Capa do curso (card da página inicial). O AVA usa A MESMA imagem como banner
    da página do curso, cortada no centro numa faixa bem larga (até ~5,9:1):
    o assunto fica no meio da altura (foco) e a pílula vai no alto à esquerda,
    longe do nome do curso, que o AVA escreve embaixo à esquerda do banner."""
    W, H = 2400, 960
    plate, provisoria = carregar_plate(peca['plate'], (1536, 1024))
    if peca.get('estender'):
        plate = estender(plate, peca['estender'])
    img = recortar(plate, W, H, tuple(peca.get('foco', (0.5, 0.5)))).convert('RGBA')
    # escurece de leve a base (ajuda o nome do curso no banner)
    grad = Image.new('L', (1, H))
    for y in range(H):
        grad.putpixel((0, y), int(150 * max(0.0, (y / H - 0.55) / 0.45) ** 1.6))
    sombra = Image.new('RGBA', (W, H), NOITE + (255,))
    img = Image.composite(sombra, img, grad.resize((W, H)))
    w, h = W * SS, H * SS
    camada = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    f = fonte('Lato-Black.ttf', 92 * SS)
    texto = peca['rotulo']
    tw = d.textlength(texto, font=f)
    x, y, ph = 190 * SS, 80 * SS, 150 * SS  # x=190: o card corta ~140 px de cada lado (2,21:1)
    d.rounded_rectangle([x, y, x + tw + 120 * SS, y + ph], radius=ph / 2, fill=AMARELO + (255,))
    d.text((x + 60 * SS, y + ph / 2), texto, font=f, fill=NOITE, anchor='lm')
    chevrons(d, x + tw + 170 * SS, y + ph / 2, 60 * SS, AMARELO + (255,), 12 * SS)
    camada = camada.resize((W, H), Image.LANCZOS)
    img.alpha_composite(camada)
    return img.convert('RGB'), provisoria


def apagar_pilula(img, caixa):
    """Apaga a pílula que veio pronta numa foto (céu liso): cada linha vira uma
    interpolação entre o pixel à esquerda e o pixel à direita da caixa."""
    x0, y0, x1, y1 = caixa
    px = img.load()
    for y in range(y0, y1):
        a, b = px[x0 - 6, y], px[x1 + 6, y]
        for x in range(x0, x1):
            t = (x - x0) / max(1, x1 - x0)
            px[x, y] = tuple(int(a[k] + (b[k] - a[k]) * t) for k in range(3))
    return img


def banner_curso(peca):
    """Banner da página do curso: a mesma foto da capa, sem pílula, com uma frase curta
    que resume o curso. O AVA corta o banner no meio da altura (faixa larga no computador,
    quase inteiro no celular): a frase fica numa linha só, logo acima do nome do curso."""
    W, H = 2400, 960
    if peca.get('fonte'):
        base = Image.open(os.path.join(RAIZ, peca['fonte'])).convert('RGB')
        if peca.get('apagar'):
            fx, fy = base.width, base.height
            x0, y0, x1, y1 = peca['apagar']
            base = apagar_pilula(base, (int(x0 * fx), int(y0 * fy), int(x1 * fx), int(y1 * fy)))
        img = recortar(base, W, H, tuple(peca.get('foco', (0.5, 0.5))))
        provisoria = False
    else:
        plate, provisoria = carregar_plate(peca['plate'], (1536, 1024))
        if peca.get('estender'):
            plate = estender(plate, peca['estender'])
        img = recortar(plate, W, H, tuple(peca.get('foco', (0.5, 0.5))))
    img = img.convert('RGBA')
    # véu escuro suave à esquerda, só onde a frase fica (legibilidade sobre a foto)
    veu = Image.new('L', (W, H), 0)
    dv = ImageDraw.Draw(veu)
    dv.ellipse([-500, 140, 2100, 600], fill=int(peca.get('veu', 150)))
    veu = veu.filter(ImageFilter.GaussianBlur(160))
    img = Image.composite(Image.new('RGBA', (W, H), NOITE + (255,)), img, veu)
    w, h = W * SS, H * SS
    camada = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    f = fonte('Lato-Bold.ttf', 64 * SS)
    # x: o celular corta ~340 px de cada lado da imagem (telas de 360 px): a frase começa depois disso.
    # y: logo acima do nome do curso, dentro da faixa que o computador mostra.
    tx, y = 420 * SS, 356 * SS
    sombra = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).text((tx, y + 3 * SS), peca['frase'], font=f, fill=(0, 0, 0, 150), anchor='lm')
    sombra = sombra.filter(ImageFilter.GaussianBlur(6 * SS))
    camada = Image.alpha_composite(sombra, camada)
    d = ImageDraw.Draw(camada)
    d.text((tx, y), peca['frase'], font=f, fill=(255, 255, 255, 255), anchor='lm')
    fim = tx + d.textlength(peca['frase'], font=f)
    chevrons(d, fim + 36 * SS, y, 34 * SS, AMARELO + (255,), 8 * SS)
    camada = camada.resize((W, H), Image.LANCZOS)
    img.alpha_composite(camada)
    return img.convert('RGB'), provisoria


MODELOS = {'capa': capa, 'banner': banner, 'recorte': recorte_simples, 'curso': curso, 'banner_curso': banner_curso}


def main():
    cfg = json.load(open(os.path.join(AQUI, 'pecas.json'), encoding='utf-8'))
    so = set(sys.argv[1:])
    os.makedirs(SAIDA, exist_ok=True)
    relatorio = []
    for peca in cfg['pecas']:
        if so and peca['saida'] not in so:
            continue
        img, provisoria = MODELOS[peca['modelo']](peca)
        destino = os.path.join(SAIDA, peca['saida'] + '.webp')
        img.save(destino, 'WEBP', quality=peca.get('qualidade', 82), method=6)
        kb = os.path.getsize(destino) // 1024
        relatorio.append((peca['saida'], img.size, kb, provisoria))
    for nome, tam, kb, prov in relatorio:
        print(f"{nome:28s} {tam[0]}x{tam[1]:<5d} {kb:4d} KB {'(provisória: falta a plate)' if prov else ''}")


if __name__ == '__main__':
    main()
