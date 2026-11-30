"""Experimento: capas de unidade com e sem a faixa amarela.
Gera em arte/compostas/teste-faixa/ (não mexe nas capas instaladas).
  A = sem faixa: cena única, a ilustração se funde ao painel do número.
  B = faixa vira "caminho de luz": um traço afinando que nasce embaixo à esquerda e
      leva o olho até a ilustração (conecta em vez de dividir).
Uso: python arte/compor/experimento_faixa.py
"""
import os, sys, statistics
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compor as C

SAIDA = os.path.join(C.RAIZ, 'arte', 'compostas', 'teste-faixa')
os.makedirs(SAIDA, exist_ok=True)
UNIDADES = [(1, 'p02-u1-chegada-b', (0.5, 0.42), False), (2, 'p03-u2-sabado-a', (0.55, 0.45), True),
            (3, 'p04-u3-podcast-b', (0.5, 0.45), False), (4, 'p05-u4-financeiro', (0.5, 0.5), False),
            (5, 'p06-u5-ajuda', (0.55, 0.42), False), (6, 'p07-u6-beneficios', (0.5, 0.45), False)]
W, H, SS = 2400, 727, 2


def fundo_da_plate(foto):
    col = [foto.getpixel((x, y)) for x in range(0, 8) for y in range(0, foto.height, 7)]
    return tuple(int(statistics.median(c[i] for c in col)) for i in range(3))


def base_sem_faixa(plate, foco):
    """Cena única: a ilustração à direita se dissolve no fundo da própria plate."""
    foto_w = W - 900
    foto = C.recortar(plate, foto_w, H, foco)
    cor = fundo_da_plate(foto)
    base = Image.new('RGB', (W, H), cor)
    # costura suave (a ilustração some no fundo à esquerda)
    mask = Image.new('L', (foto_w, H), 255)
    for x in range(340):
        ImageDraw.Draw(mask).line([(x, 0), (x, H)], fill=int(255 * (x / 340) ** 1.6))
    base.paste(foto, (W - foto_w, 0), mask)
    # leve escurecimento à esquerda para o número
    sombra = Image.new('L', (W, 1))
    for x in range(W):
        sombra.putpixel((x, 0), int(120 * max(0.0, 1 - x / 1100) ** 1.5))
    base = Image.composite(Image.new('RGB', (W, H), C.NOITE), base, sombra.resize((W, H)))
    return base


def marca(base, numero, ao_vivo, pontos_amarelos=True):
    img = base.resize((W * SS, H * SS), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    C.grade_pontos(d, 70 * SS, 62 * SS, 5, 30 * SS, 7 * SS, (255, 255, 255))
    C.chevrons(d, 150 * SS, 300 * SS, 70 * SS, C.AMARELO, 13 * SS)
    if pontos_amarelos:
        d.ellipse([126 * SS, 576 * SS, 154 * SS, 604 * SS], fill=C.AMARELO)
    d.text((560 * SS, 330 * SS), str(numero), font=C.fonte('Lato-Black.ttf', 470 * SS), fill=C.BRANCO, anchor='lm')
    d.text((566 * SS, 92 * SS), 'UNIDADE', font=C.fonte('Lato-Black.ttf', 44 * SS), fill=C.AMARELO, anchor='lm')
    if ao_vivo:
        C.pilula_ao_vivo(d, 560 * SS, 560 * SS, SS)
    return img


def caminho_de_luz(img):
    """Traço afinando, de baixo à esquerda até a ilustração, que some com brilho."""
    w, h = img.size
    pts = C.bezier((-60 * SS, 800 * SS), (420 * SS, 770 * SS), (800 * SS, 730 * SS), (1180 * SS, 590 * SS), 300)
    camada = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    for i in range(len(pts) - 1):
        t = i / (len(pts) - 1)
        larg = (38 - 32 * t) * SS
        alfa = int(255 * (1 - max(0.0, (t - 0.55) / 0.45)) )
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        r = larg / 2
        d.ellipse([x0 - r, y0 - r, x0 + r, y0 + r], fill=C.AMARELO + (alfa,))
    brilho = camada.filter(ImageFilter.GaussianBlur(14 * SS))
    out = img.convert('RGBA')
    out.alpha_composite(brilho)
    out.alpha_composite(camada)
    return out.convert('RGB')


def main():
    atuais = {}
    for n, plate_nome, foco, vivo in UNIDADES:
        plate = Image.open(os.path.join(C.PLATES, plate_nome + '.png')).convert('RGB')
        a = marca(base_sem_faixa(plate, foco), n, vivo).resize((W, H), Image.LANCZOS)
        b = caminho_de_luz(marca(base_sem_faixa(plate, foco), n, vivo, pontos_amarelos=False)).resize((W, H), Image.LANCZOS)
        a.save(os.path.join(SAIDA, f'capa-u{n}-A-sem-faixa.webp'), 'WEBP', quality=84)
        b.save(os.path.join(SAIDA, f'capa-u{n}-B-caminho-de-luz.webp'), 'WEBP', quality=84)
        atuais[n] = Image.open(os.path.join(C.SAIDA, f'capa-u{n}.webp')).convert('RGB')
    folha(atuais)


def folha(atuais):
    """Folha de comparação: as 6 capas no tamanho real do card (337x100) e uma ampliada."""
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(C.FONTES, 'Lato-Black.ttf'), 22)
    fp = ImageFont.truetype(os.path.join(C.FONTES, 'Lato-Bold.ttf'), 15)
    cw, ch, gap = 337, 100, 16
    opcoes = [('Atual (faixa ondulada)', lambda n: atuais[n]),
              ('A · Sem faixa (cena única)', lambda n: Image.open(os.path.join(SAIDA, f'capa-u{n}-A-sem-faixa.webp'))),
              ('B · Caminho de luz', lambda n: Image.open(os.path.join(SAIDA, f'capa-u{n}-B-caminho-de-luz.webp')))]
    bloco_h = 40 + 3 * (ch + gap) + 260
    out = Image.new('RGB', (3 * (cw * 2 + gap * 3) + 40, bloco_h + 20), (246, 247, 248))
    d = ImageDraw.Draw(out)
    for k, (titulo, get) in enumerate(opcoes):
        x0 = 20 + k * (cw * 2 + gap * 3)
        d.text((x0, 12), titulo, font=f, fill=(12, 17, 29))
        for i, n in enumerate(range(1, 7)):
            im = get(n).convert('RGB')
            capa = im.resize((cw, round(im.height * cw / im.width)))
            capa = capa.crop((0, 0, cw, ch))
            out.paste(capa, (x0 + (i % 2) * (cw + gap), 48 + (i // 2) * (ch + gap)))
        amp = get(4).convert('RGB').resize((cw * 2 + gap, round(727 * (cw * 2 + gap) / 2400)))
        out.paste(amp, (x0, 48 + 3 * (ch + gap) + 10))
        d.text((x0, 48 + 3 * (ch + gap) + 20 + amp.height), 'Unidade 4 ampliada', font=fp, fill=(87, 94, 106))
    out.save(os.path.join(SAIDA, 'comparacao.png'))
    print('ok:', os.path.join(SAIDA, 'comparacao.png'))


if __name__ == '__main__':
    main()
