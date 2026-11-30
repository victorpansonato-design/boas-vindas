"""Gera icones.svg (sprite) a partir do Phosphor Icons duotone (MIT, @phosphor-icons/core 2.1.1).
A camada de fundo do duotone usa var(--ic-2) e var(--ic-2o) para receber o amarelo da marca.
Uso: python gerar-icones.py <pasta package/assets do @phosphor-icons/core>"""
import os, re, sys
D = sys.argv[1]
AQUI = os.path.dirname(os.path.abspath(__file__))
NOMES = """calendar-dots calendar-check clock check check-circle caret-down caret-right arrow-right arrow-square-out copy
download-simple question house lock-simple map-pin microphone video-camera file-text film-strip exam trophy book-open-text
identification-card users-three warning-circle info list-checks chats-circle chat-circle-dots user-circle target printer tag
user-check key laptop calculator receipt paper-plane-tilt plus sun moon house-line device-mobile buildings graduation-cap
headset robot student chalkboard-teacher certificate hand-heart heart sparkle hourglass-medium barcode qr-code seal-check
gift music-notes play-circle briefcase coffee armchair handshake compass flag rocket-launch path arrows-clockwise
envelope-simple users timer megaphone plant globe-simple wallet bank currency-circle-dollar clipboard-text magnifying-glass
puzzle-piece lightbulb chart-line-up shield-check desktop storefront medal x""".split()
out = ['<svg xmlns="http://www.w3.org/2000/svg" style="display:none">',
       '<!-- Phosphor Icons (duotone), MIT License, https://phosphoricons.com. Gerado por gerar-icones.py -->']
faltando = []
for n in NOMES:
    p = os.path.join(D, 'duotone', n + '-duotone.svg')
    if not os.path.exists(p):
        faltando.append(n); continue
    s = open(p, encoding='utf-8').read()
    inner = re.sub(r'^.*?<svg[^>]*>', '', s, flags=re.S).replace('</svg>', '').strip()
    inner = inner.replace('opacity="0.2"', 'style="fill:var(--ic-2,currentColor);opacity:var(--ic-2o,.2)"')
    out.append(f'<symbol id="{n}" viewBox="0 0 256 256" fill="currentColor">{inner}</symbol>')
out.append('</svg>')
open(os.path.join(AQUI, 'icones.svg'), 'w', encoding='utf-8').write('\n'.join(out))
print('símbolos:', len(NOMES) - len(faltando), 'faltando:', faltando)
