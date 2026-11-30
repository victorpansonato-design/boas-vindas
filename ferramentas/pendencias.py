"""Lista todo trecho marcado com bv-pendente nos tópicos e gera docs/pendencias-geradas.md.
Uso: python ferramentas/pendencias.py        (gera o relatório)
     python ferramentas/pendencias.py --checar   (sai com erro se houver pendências: use antes de publicar)"""
import glob, html, json, os, re, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
curso = json.load(open(os.path.join(RAIZ, 'conteudo', 'curso.json'), encoding='utf-8'))
titulos = {t['arquivo']: (u['numero'], u['titulo'], t['titulo']) for u in curso['unidades'] for t in u['topicos']}
padrao = re.compile(r'class="[^"]*bv-pendente[^"]*"[^>]*data-pendente="([^"]+)"|data-pendente="([^"]+)"[^>]*class="[^"]*bv-pendente', re.S)
padrao_json = re.compile(r'"(temaPendente|especialistaPendente)":\s*"([^"]+)"')
linhas, total = [], 0
for arq in sorted(glob.glob(os.path.join(RAIZ, 'conteudo', 'u*', '*.html'))):
    rel = os.path.relpath(arq, os.path.join(RAIZ, 'conteudo')).replace(os.sep, '/')
    s = open(arq, encoding='utf-8').read()
    itens = [html.unescape(a or b) for a, b in padrao.findall(s)] + [html.unescape(v) for _, v in padrao_json.findall(s)]
    vistos = []
    for i in itens:
        if i not in vistos: vistos.append(i)
    if not vistos: continue
    n, ut, tt = titulos.get(rel, ('?', '?', rel))
    linhas.append(f"\n### Unidade {n} · {tt}\n`conteudo/{rel}`\n")
    linhas += [f"- [ ] {i}" for i in vistos]
    total += len(vistos)
cab = f"# Pendências nos tópicos (gerado)\n\nGerado por `python ferramentas/pendencias.py`. Não edite à mão: responda em `docs/pendencias.md` ou direto no tópico, removendo a marcação `bv-pendente`.\n\n**Total: {total} itens.**\n"
open(os.path.join(RAIZ, 'docs', 'pendencias-geradas.md'), 'w', encoding='utf-8').write(cab + '\n'.join(linhas) + '\n')
print(f'{total} pendências')
if '--checar' in sys.argv and total: sys.exit(1)
