"""Gera os tópicos HTML do card Boas-vindas (conteudo/u*/) a partir deste arquivo.

Por que um gerador: todos os tópicos usam a mesma marcação de componentes (bv.css/bv.js).
Editar aqui e rodar `python ferramentas/gerar_topicos.py` mantém tudo consistente.
Os HTML gerados continuam sendo o que sobe para o AVA.
"""
import os
import re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'conteudo'))
ALUNO_ONLINE = 'https://app.anchieta.br/aluno-online/inicio'
CONTRATOS = 'https://app.anchieta.br/aluno-online/contratos'
SOLICITACOES = 'https://app.anchieta.br/aluno-online/solicitacao-servicos'
BENEFICIOS = 'https://aluno-online-cx.vercel.app/beneficios'
CALENDARIO = 'https://anchieta.br/calendarios-academico-unianchieta/'
OUVIDORIA = 'https://anchieta.br/ouvidoria/'


def I(nome, extra=''):
    return f'<svg class="bv-i{(" " + extra) if extra else ""}" aria-hidden="true"><use href="../_compartilhado/icones.svg#{nome}"></use></svg>'


def pend(texto, motivo):
    return f'<span class="bv-pendente" data-pendente="{motivo}">{texto}</span>'


def link_ext(href, texto, classe='bv-botao', icone='arrow-square-out'):
    return f'<a class="{classe}" href="{href}" target="_blank" rel="noopener">{I(icone)}{texto}</a>'


def pagina(titulo, corpo):
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<link rel="stylesheet" href="../_compartilhado/bv.css">
<link rel="stylesheet" href="../_compartilhado/bv-r7.css">
<link rel="stylesheet" href="../_compartilhado/bv-cel.css">
</head>
<body class="bv">
<main class="bv-topico">
{corpo}
</main>
<script src="../_compartilhado/bv.js" defer></script>
<script src="../_compartilhado/bv-r7.js" defer></script>
<script src="../_compartilhado/bv-cel.js" defer></script>
</body>
</html>
'''


def contexto(unidade, tempo=''):
    """Só a unidade. O tempo estimado saiu (01/12/2026); "Ao vivo" continua como selo."""
    vivo = f'<span class="bv-ao-vivo">{tempo}</span>' if tempo and 'min' not in tempo else ''
    return f'<p class="bv-contexto"><span>{unidade}</span>{vivo}</p>'


def abertura(unidade, tempo, titulo, apoio, selo=None):
    """selo: ícone que, no celular, vira um adesivo animado ao lado do título."""
    adesivo = f'\n    <span class="bv-adesivo" aria-hidden="true">{I(selo)}</span>' if selo else ''
    return f'''  <header class="bv-abertura{' bv-abertura--selo' if selo else ''}">{adesivo}
    {contexto(unidade, tempo)}
    <h1>{titulo}</h1>
    <p class="bv-apoio">{apoio}</p>
  </header>'''


def heroi(img, unidade, tempo, titulo, apoio):
    return f'''  <header class="bv-heroi">
    <img data-bv-arte src="../_compartilhado/img/{img}" alt="" loading="eager">
    <div class="bv-heroi__texto">
      {contexto(unidade, tempo)}
      <h1>{titulo}</h1>
      <p>{apoio}</p>
    </div>
  </header>'''


def video(rotulo, pessoa_nome, pessoa_desc, info, transcricao, poster=None):
    img = f'\n      <img data-bv-arte src="../_compartilhado/img/{poster}" alt="" loading="lazy">' if poster else ''
    pessoa = f'<span><strong>{pessoa_nome}</strong>, {pessoa_desc}</span>' if pessoa_nome else f'<span><strong>{pessoa_desc}</strong></span>'
    return f'''  <section class="bv-video" aria-label="{rotulo}">
    <div class="bv-video__tela" data-status="em-breve">
      <!-- Vídeo em produção. Quando estiver pronto, troque o conteúdo desta div pelo iframe do Panda Video:
           <iframe src="https://player-vz-0c907dfa-372.tv.pandavideo.com.br/embed/?v=ID" title="{rotulo}" allow="autoplay; fullscreen; picture-in-picture; clipboard-write" loading="lazy"></iframe> -->{img}
      <span class="bv-video__selo">Vídeo em produção</span>
      <span class="bv-video__play" role="img" aria-label="Vídeo ainda não disponível"></span>
      <div class="bv-video__barra" aria-hidden="true"><span class="bv-mini-play"></span><span>0:00</span><span class="bv-trilho"></span><span class="bv-cc">CC</span></div>
    </div>
    <div class="bv-video__info">{pessoa}<span>{info}</span></div>
    <details class="bv-sanfona">
      <summary>{I("file-text")}Ler transcrição</summary>
      <div class="bv-sanfona__corpo">{transcricao}</div>
    </details>
  </section>'''


TRANSCRICAO_DEPOIS = '<p>A transcrição completa fica disponível junto com o vídeo.</p>'


def rodape(proximo, texto):
    return f'''  <footer class="bv-rodape">
    <a class="bv-proximo" data-proximo="{proximo}">{texto}{I("arrow-right")}</a>
    <p class="bv-proximo__dica" hidden>Use a seta › no topo da tela para continuar.</p>
  </footer>'''


def acao(rotulo, titulo, apoio, miolo, extra_attr=''):
    return f'''  <section class="bv-acao"{extra_attr} aria-labelledby="acao-titulo">
    <span class="bv-acao__rotulo">{I("hand-heart")}{rotulo}</span>
    <h2 id="acao-titulo">{titulo}</h2>
    {f'<p class="bv-pequeno">{apoio}</p>' if apoio else ''}
{miolo}
  </section>'''


def checklist(chave, itens):
    linhas = ''.join(
        f'      <label><input type="checkbox" value="{v}"><span class="bv-caixa" aria-hidden="true"></span><span>{t}{f"<small>{s}</small>" if s else ""}</span></label>\n'
        for v, t, s in itens)
    return f'''    <div class="bv-checklist" data-bv-checklist="{chave}">
      <div class="bv-checklist__progresso"><span data-campo="progresso">0 de {len(itens)}</span><span class="bv-checklist__barra"><span></span></span></div>
{linhas}    </div>'''


def lista(itens):
    """itens: (icone_ou_numero, titulo, descricao, final_html, classe_li)"""
    out = []
    for ic, tit, desc, fim, cls in itens:
        inicio = f'<span class="bv-etapa">{ic}</span>' if isinstance(ic, int) else f'<span class="bv-icone">{I(ic)}</span>'
        out.append(f'      <li{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{inicio}<span class="bv-lista__texto"><strong>{tit}</strong>{f"<span>{desc}</span>" if desc else ""}</span>{fim or "<span></span>"}</li>')
    return '    <ul class="bv-lista">\n' + '\n'.join(out) + '\n    </ul>'


def caminho(*partes):
    sep = I('caret-right', 'bv-i--plano')
    return '<span class="bv-caminho">' + sep.join(f'<span>{p}</span>' for p in partes) + '</span>'


APP_IC = '<img class="bv-passo-ic" src="../_compartilhado/img/app-grupo-anchieta.png" alt="">'
COB_IC = '<img class="bv-passo-ic" src="../_compartilhado/img/app-icone-cobrancas.png" alt="">'


def print_app():
    return '''<figure class="bv-print">
      <img src="../_compartilhado/img/app-tela-inicial-assistente.webp" alt="Tela inicial do App Grupo Anchieta com a Assistente Virtual destacada no canto inferior direito" loading="lazy">
      <figcaption>Tela inicial do App Grupo Anchieta. A assistente fica no canto inferior direito.</figcaption>
    </figure>'''


MEET_LOGO = '<img class="bv-marca-mini" src="../_compartilhado/img/marcas/google-meet.svg" alt="">'


def com_logo_meet(html):
    """Põe a miniatura do Google Meet antes de cada "Google Meet" em texto visível
    (não mexe em <title>, <script>, atributos nem em trechos que já têm a logo)."""
    # Regra: a logo aparece só na primeira menção dentro de cada item/passo (<li>), para não repetir.
    partes = re.split(r'(<script.*?</script>|<title>.*?</title>|<[^>]+>)', html, flags=re.S)
    ja_no_item = False
    for k, t in enumerate(partes):
        if t.startswith('<'):
            if re.match(r'</?li[\s>]', t):
                ja_no_item = False
            continue
        if 'Google Meet' not in t:
            continue
        if ja_no_item:
            continue
        partes[k] = t.replace('Google Meet', '<span class="bv-com-marca">' + MEET_LOGO + 'Google Meet</span>', 1)
        ja_no_item = True
    return ''.join(partes)


def so_video(rotulo, poster=None):
    """Tópico de vídeo como no AVA: só o player, nada antes nem depois."""
    img = f'\n      <img data-bv-arte src="../_compartilhado/img/{poster}" alt="" loading="lazy">' if poster else ''
    return f'''  <section class="bv-video bv-video--so" aria-label="{rotulo}">
    <div class="bv-video__tela" data-status="em-breve">
      <!-- Vídeo em produção. Quando estiver pronto, troque o conteúdo desta div pelo iframe do Panda Video:
           <iframe src="https://player-vz-0c907dfa-372.tv.pandavideo.com.br/embed/?v=ID" title="{rotulo}" allow="autoplay; fullscreen; picture-in-picture; clipboard-write" loading="lazy"></iframe> -->{img}
      <span class="bv-video__play" role="img" aria-label="Vídeo ainda não disponível"></span>
      <div class="bv-video__barra" aria-hidden="true"><span class="bv-mini-play"></span><span>0:00</span><span class="bv-trilho"></span><span class="bv-cc">CC</span></div>
    </div>
  </section>'''


def quadros(itens, rotulo='Quadros', colunas=None):
    """Quadros (substituem a linha do tempo): carrossel no celular, grade no computador.
    itens: (estado, icone, quando, titulo, texto). estado: 'passo' (normal), 'meta' (destaque azul,
    fecha a sequência) ou 'atencao' (fundo amarelo claro). 'quando' é opcional (rótulo curto)."""
    li = []
    for n, (estado, ic, quando, tit, txt) in enumerate(itens, 1):
        mod = {'meta': ' bv-quadro--destaque', 'atencao': ' bv-quadro--atencao'}.get(estado, '')
        q = f'<span class="bv-quadro__quando">{quando}</span>' if quando else ''
        li.append(f'''      <li class="bv-quadro{mod}">
        <div class="bv-quadro__topo"><span class="bv-quadro__n">{n:02d}</span>{q}</div>
        <span class="bv-icone">{I(ic)}</span>
        <h3>{tit}</h3>{f"<p>{txt}</p>" if txt else ""}
      </li>''')
    col = colunas or len(itens)
    return f'''    <div class="bv-quadros bv-quadros--{col}" role="group" aria-label="{rotulo}">
    <ol class="bv-quadros__lista">
''' + '\n'.join(li) + '\n    </ol>\n    </div>'


def linha_tempo(itens, rotulo='Linha do tempo'):
    """Compatibilidade: as antigas linhas do tempo agora viram quadros."""
    return quadros(itens, rotulo)


def salvar(rel, html):
    html = com_logo_meet(html)
    p = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html)


# Bloco reutilizado: assistente virtual (canal único de atendimento).
# Só a tela do app e o horário de atendimento (pedido do CX): sem botão, sem texto longo.
def bloco_assistente(titulo_tag='h2'):
    return f'''  <section class="bv-assistente" aria-labelledby="assistente-titulo">
    <div class="bv-assistente__texto">
      <div class="bv-pessoa">
        <img src="../_compartilhado/img/assistente-ana.webp" alt="">
        <div><{titulo_tag} id="assistente-titulo">Assistente Virtual</{titulo_tag}><span>No App Grupo Anchieta e no Aluno Online</span></div>
      </div>
      <p class="bv-assistente__onde">Toque no ícone dela, no <strong>canto inferior direito</strong> da tela. Se precisar, ela chama a equipe de atendimento.</p>
      <dl class="bv-horario" aria-label="Horário da equipe de atendimento">
        <div><dt>Segunda a sexta</dt><dd>8h às 21h30</dd></div>
        <div><dt>Sábado</dt><dd>8h às 13h</dd></div>
      </dl>
      <p class="bv-horario__nota">Horário de Brasília.</p>
    </div>
    <figure class="bv-print">
      <img src="../_compartilhado/img/app-tela-inicial-assistente.webp" alt="Tela inicial do App Grupo Anchieta com o ícone da Assistente Virtual destacado no canto inferior direito" loading="lazy">
    </figure>
  </section>'''


BLOCO_PRESENCIAL = f'''  <section class="bv-cartao" data-so="presencial hibrido" aria-labelledby="presencial-titulo">
    <div class="bv-cartao__topo"><span class="bv-icone">{I("buildings")}</span><div><h2 id="presencial-titulo" style="font-size:1.05rem">Prefere falar pessoalmente?</h2><p class="bv-pequeno">O atendimento presencial fica no <strong>prédio administrativo, ao lado dos food trucks</strong>, no campus do UniAnchieta.</p></div></div>
  </section>'''


APP_IOS = 'https://apps.apple.com/br/app/grupo-anchieta/id1589456985'
APP_ANDROID = 'https://play.google.com/store/apps/details?id=com.unianchietaensinosuperior&hl=pt_BR'

APP_PASSOS = f'''    <ol class="bv-passos bv-passos--misto">
      <li>{APP_IC}<div><strong>Baixe o App Grupo Anchieta</strong><span>Escolha a loja do seu celular:</span>
        <div class="bv-lojas">
          <a class="bv-loja" href="{APP_IOS}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/apple.png" alt=""><span><small>Baixar na</small>App Store</span></a>
          <a class="bv-loja" href="{APP_ANDROID}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/android.png" alt=""><span><small>Baixar no</small>Google Play</span></a>
        </div></div></li>
      <li><div><strong>Entre com seu RA e sua senha</strong><span>A mesma senha do AVA.</span></div></li>
    </ol>'''

DISCIPLINA_DIGITAL = linha_tempo([
    ('passo', 'book-open-text', 'Passo 1', 'Conteúdo digital', 'O material da unidade, para ler no celular ou no computador.'),
    ('passo', 'play-circle', 'Passo 2', 'Com a palavra, o professor!', 'Vídeo curto do professor apresentando a unidade.'),
    ('passo', 'list-checks', 'Passo 3', 'Agora é com você!', 'Questões que valem nota. Cada uma tem prazo.'),
    ('passo', 'video-camera', 'Ao vivo', 'Ponto a Ponto', 'Aula pelo Google Meet com o professor. Fica gravada.'),
    ('meta', 'exam', 'No fim', 'Revisão e prova', '"Ficou claro?!" para revisar e a prova no fim da disciplina.'),
], 'Como é uma disciplina digital')


def aba(grupo, abas):
    botoes = ''.join(f'<button role="tab" id="aba-{i}" aria-controls="p-{i}">{t}</button>' for i, t, _ in abas)
    paineis = '\n'.join(f'    <div class="bv-abas__painel" role="tabpanel" id="p-{i}" aria-labelledby="aba-{i}"{" hidden" if n else ""}>\n{c}\n    </div>' for n, (i, t, c) in enumerate(abas))
    return f'''  <section class="bv-abas" data-bv-abas="{grupo}" aria-label="Detalhes">
    <div class="bv-abas__lista" role="tablist">{botoes}</div>
{paineis}
  </section>'''


# Sem datas fixas de semestre: o card vale para todos os semestres (ninguém atualiza datas no meio do ano).
CALENDARIO_AVISO = f'''  <div class="bv-aviso">
    {I("calendar-check")}
    <p>Início das aulas, provas e feriados: as datas do seu semestre ficam no <a href="{CALENDARIO}" target="_blank" rel="noopener">Calendário Acadêmico</a>.</p>
  </div>'''


def cartao(icone, titulo, texto, extra=''):
    return f'<div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I(icone)}</span><h3>{titulo}</h3></div><p>{texto}</p>{extra}</div>'


PROVA_DIGITAL = cartao('laptop', 'Disciplinas digitais', 'Prova on-line, aqui no AVA, no período do Calendário Acadêmico. Você tem <strong>três tentativas</strong> e vale a maior nota.', '<p class="bv-pequeno">O aviso da prova chega pelo e-mail do AVA.</p>')


ATENDIMENTO_HORARIO = 'Equipe de atendimento: segunda a sexta, das 8h às 21h30, e sábado, das 8h às 13h (horário de Brasília).'
RA_CPF = f'''  <div class="bv-aviso">{I("identification-card")}<p>Tenha seu <strong>RA</strong> (número de matrícula) e seu <strong>CPF</strong> por perto ao pedir atendimento.</p></div>'''




ENCONTROS = '''{
    "duracaoMin": 60,
    "encontros": [
      { "inicio": "2026-11-28T10:00:00-03:00", "horarioDefinido": false, "tema": "Inteligência artificial a seu favor: estude e trabalhe melhor com IA", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2026-12-05T10:00:00-03:00", "horarioDefinido": false, "tema": "Investimentos para quem está começando", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2026-12-12T10:00:00-03:00", "horarioDefinido": false, "tema": "Golpe ou verdade? Proteja-se de golpes digitais e deepfakes", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2026-12-19T10:00:00-03:00", "horarioDefinido": false, "tema": "Ansiedade, sono e rotina: comece o ano mais leve", "especialista": "", "meet": "", "gravacao": "" },
      { "pausa": "26/12 e 02/01: pausa de fim de ano. Boas festas!" },
      { "inicio": "2027-01-09T10:00:00-03:00", "horarioDefinido": false, "tema": "Crie seu primeiro site conversando com a IA", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2027-01-16T10:00:00-03:00", "horarioDefinido": false, "tema": "Falar bem em público sem travar", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2027-01-23T10:00:00-03:00", "horarioDefinido": false, "tema": "LinkedIn e primeiro emprego, mesmo sem experiência", "especialista": "", "meet": "", "gravacao": "" },
      { "inicio": "2027-01-30T10:00:00-03:00", "horarioDefinido": false, "tema": "Renda extra do zero: seu primeiro cliente com ferramentas gratuitas", "especialista": "", "meet": "", "gravacao": "" }
    ]
  }'''


CURSOS_IA = [
    ('vendedores', 'Vendedores', 'Prospecção, propostas e relacionamento com o cliente usando IA.'),
    ('professores', 'Professores', 'Planejamento de aulas, materiais didáticos e avaliação com IA.'),
    ('contadores', 'Contadores', 'Automação de rotinas contábeis e fiscais e apoio à auditoria.'),
    ('assistentes', 'Assistentes', 'Agendas, e-mails, documentos e apresentações com ajuda da IA.'),
    ('administradores', 'Administradores', 'Rotinas, relatórios e decisões de gestão apoiadas por IA.'),
]


# =====================================================================================
# RODADA 7: cada tópico tem um formato próprio (nenhuma estrutura se repete entre tópicos)
# =====================================================================================
def heroi7(img, unidade, tempo, titulo, apoio, vivo=''):
    camadas = {
        'digitando': '<div class="bv-vivo bv-vivo--digitando"><i></i><i></i><i></i></div>',
        'calendario': '<div class="bv-vivo bv-vivo--calendario"></div>',
        'cartao': '<div class="bv-vivo bv-vivo--cartao"></div>',
        'tela': '<div class="bv-vivo bv-vivo--tela bv-t1"></div><div class="bv-vivo bv-vivo--tela bv-t2"></div>',
    }.get(vivo, '')
    return f'''  <header class="bv-heroi">
    <div class="bv-heroi__arte" aria-hidden="true"><div class="bv-heroi__quadro"><img data-bv-arte src="../_compartilhado/img/{img}" alt="" loading="eager">{camadas}</div></div>
    <div class="bv-heroi__texto">
      {contexto(unidade, tempo)}
      <h1>{titulo}</h1>
      <p>{apoio}</p>
    </div>
  </header>'''


def anel(valor, maximo, sufixo, titulo, texto, extra=''):
    return f'''    <div class="bv-anel{' bv-anel--extra' if extra else ''}" data-bv-anel="{valor}" data-max="{maximo}">
      <div class="bv-anel__circ"><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bv-anel__fundo" cx="60" cy="60" r="52"/><circle class="bv-anel__arco" cx="60" cy="60" r="52"/></svg><span class="bv-anel__num"><span><span data-num>{valor}</span>{sufixo}</span></span></div>
      <div><h3>{titulo}</h3><p>{texto}</p></div>{extra}
    </div>'''



def fases(titulo, itens):
    nos = '\n'.join(f'''        <button type="button" class="bv-fase" aria-label="Fase {n}: {t}">{I(ic)}<span class="bv-fase__n">{n}</span><template><small>Fase {n} de {len(itens)}</small><h3>{t}</h3><p>{x}</p></template></button>'''
                    for n, (ic, t, x) in enumerate(itens, 1))
    return f'''  <section class="bv-fases" data-bv-fases aria-labelledby="titulo-fases">
    <header class="bv-secao"><h2 id="titulo-fases">{titulo}</h2><p class="bv-pequeno">Toque em cada fase para ver o que acontece.</p></header>
    <div class="bv-fases__trilha">
{nos}
    </div>
    <div class="bv-fases__painel" aria-live="polite"></div>
  </section>'''


FASES_DIGITAL = fases('Como é uma disciplina digital', [
    ('book-open-text', 'Conteúdo digital', 'O material da unidade, para ler no celular ou no computador.'),
    ('play-circle', 'Com a palavra, o professor!', 'Um vídeo curto do professor apresentando a unidade.'),
    ('list-checks', 'Agora é com você!', 'Questões que valem nota. Cada uma tem prazo.'),
    ('video-camera', 'Ponto a Ponto', 'Aula ao vivo pelo Google Meet com o professor. Fica gravada.'),
    ('exam', 'Revisão e prova', '"Ficou claro?!" para revisar e a prova no fim da disciplina.'),
])


# EAD: no lugar de céu e sol, uma rede de pontos (gente estudando de qualquer lugar, ligada pelo AVA).
# "Na prova" os pontos se juntam num alfinete: a prova é presencial, num lugar só.
REDE_NOS = [(52, 58), (148, 34), (250, 66), (350, 38), (102, 140), (204, 128), (318, 136), (160, 214), (276, 212), (380, 196)]
REDE_LIGA = [(0, 1), (1, 2), (2, 3), (0, 4), (1, 5), (2, 5), (2, 6), (3, 6), (4, 5), (5, 6), (4, 7), (5, 7), (5, 8), (6, 8), (6, 9), (7, 8), (8, 9)]
REDE_ALVO = (214, 150)


def rede_ead():
    linhas = ''.join(f'<line x1="{REDE_NOS[a][0]}" y1="{REDE_NOS[a][1]}" x2="{REDE_NOS[b][0]}" y2="{REDE_NOS[b][1]}" style="--k:{k % 5}"/>' for k, (a, b) in enumerate(REDE_LIGA))
    nos = ''.join(f'<g class="bv-rede__no" style="--dx:{REDE_ALVO[0] - x};--dy:{REDE_ALVO[1] - y};--k:{k}"><circle class="bv-rede__halo" cx="{x}" cy="{y}" r="15"/><circle cx="{x}" cy="{y}" r="{6 if k % 3 else 8}"/></g>' for k, (x, y) in enumerate(REDE_NOS))
    ax, ay = REDE_ALVO
    return f'''<svg class="bv-rede" viewBox="0 0 430 250" preserveAspectRatio="xMidYMid meet"><g class="bv-rede__linhas">{linhas}</g>{nos}<g class="bv-rede__pino"><ellipse class="bv-rede__onda" cx="{ax}" cy="{ay + 4}" rx="34" ry="10"/><g class="bv-rede__gota"><path d="M{ax} {ay}c-18-22-30-37-30-55a30 30 0 0 1 60 0c0 18-12 33-30 55z"/><circle cx="{ax}" cy="{ay - 55}" r="11"/></g></g></svg>'''


def cena(rotulo_aria, opcoes, variante=''):
    """opcoes: (chave, icone, botao, rotulo, grande, texto). variante='ead' troca céu/sol pela rede."""
    botoes = ''.join(f'<button type="button" data-cena-alvo="{k}" aria-pressed="false">{I(ic)}{b}</button>' for k, ic, b, *_ in opcoes)
    paineis = '\n'.join(f'''      <div class="bv-cena__info" data-cena-so="{k}"><span class="bv-cena__rotulo">{r}</span><span class="bv-cena__grande">{g}</span><p>{t}</p></div>''' for k, ic, b, r, g, t in opcoes)
    ceu = rede_ead() if variante == 'ead' else '<span class="bv-cena__estrelas"></span><span class="bv-cena__astro"></span>'
    return f'''  <section class="bv-cena{' bv-cena--' + variante if variante else ''}" data-bv-cena aria-label="{rotulo_aria}">
    <div class="bv-cena__ceu" aria-hidden="true">{ceu}</div>
    <div class="bv-cena__seletor" role="group" aria-label="Escolha">{botoes}</div>
{paineis}
  </section>'''


# Cartões que fazem par com o anel: um desenho à esquerda que explica a regra sem palavras.
# TENTATIVAS: 3 barras (1ª, 2ª, 3ª tentativa); a mais alta ganha o selo "vale esta" = vale a maior nota.
TENTATIVAS = ('<div class="bv-tent" aria-hidden="true">'
              + ''.join(f'<div class="bv-tent__col{" bv-tent__col--maior" if k == 1 else ""}" style="--h:{h};--k:{k}">'
                        + ('<b>Vale esta</b>' if k == 1 else '') + f'<i></i><span>{k + 1}ª</span></div>'
                        for k, h in enumerate((56, 92, 72)))
              + '</div>')
# ONDE_PROVA (Presencial): as provas acontecem em dois lugares; os dois quadros se revezam no destaque.
ONDE_PROVA = ('<div class="bv-onde-prova" aria-hidden="true">'
              f'<div class="bv-onde-prova__q" style="--k:0">{I("chalkboard-teacher")}<span>Em sala</span></div>'
              f'<div class="bv-onde-prova__q" style="--k:1">{I("laptop")}<span>No AVA</span></div>'
              '</div>')
# PRAZOS (EAD): atividades da disciplina sendo entregues uma de cada vez, em sequência.
PRAZOS = ('<div class="bv-prazos" aria-hidden="true">'
          + ''.join(f'<div class="bv-prazos__item" style="--k:{k}"><span class="bv-prazos__check"></span><span class="bv-prazos__barra"></span></div>' for k in range(4))
          + '</div>')


# MINHAS_DISC (EAD): miniatura da página inicial do AVA com as disciplinas aparecendo em "Minhas Disciplinas".
MINHAS_DISC = ('<div class="bv-minhas" aria-hidden="true">'
               '<div class="bv-minhas__topo"><i class="bv-minhas__menu"></i><span class="bv-minhas__icones"><i></i><i></i></span><i class="bv-minhas__eu"></i></div>'
               '<img class="bv-minhas__banner" src="../_compartilhado/img/ava-mini-banner.webp" alt="">'
               '<div class="bv-minhas__painel"><span class="bv-minhas__titulo">Minhas Disciplinas</span><div class="bv-minhas__grade">'
               + ''.join(f'<span class="bv-minhas__card" style="--k:{k}"><img src="../_compartilhado/img/ava-mini-card-{k + 1}.webp" alt=""><b></b><b></b></span>' for k in range(4))
               + '</div></div></div>')


def regra(visual, titulo, texto, extra='', branco=False):
    return f'''    <div class="bv-regra{' bv-regra--branco' if branco else ''}">
      {visual}
      <div><h3>{titulo}</h3><p>{texto}</p>{extra}</div>
    </div>'''


def vidas(titulo, texto, extra=''):
    coracao = f'<span>{I("heart")}</span>'
    return f'''    <div class="bv-vidas">
      <div class="bv-vidas__linha" aria-hidden="true">{coracao * 3}</div>
      <h3>{titulo}</h3>
      <p>{texto}</p>{extra}
    </div>'''


CALENDARIO_LINHA = f'''  <p class="bv-pequeno">{I("calendar-check", "bv-i--sm")} Início das aulas, provas e feriados: as datas do seu semestre ficam no <a href="{CALENDARIO}" target="_blank" rel="noopener">Calendário Acadêmico</a>.</p>'''


# ---------------- UNIDADE 1 ----------------
def u1():
    salvar('u1-bem-vindo/01-mensagem-coordenadora.html', pagina('Mensagem da coordenadora geral', so_video('Mensagem da coordenadora geral')))
    for m, nome in (('presencial', 'o presencial'), ('hibrido', 'o híbrido'), ('ead', 'o EAD')):
        salvar(f'u1-bem-vindo/02-video-modalidade-{m}.html', pagina(f'{nome[2:].capitalize() if m != "ead" else "EAD"} em 1 minuto', so_video(f'Vídeo sobre {nome}')))

    prova_digital = regra(TENTATIVAS, 'Prova das disciplinas digitais: 3 tentativas', 'On-line, aqui no AVA, no período do Calendário Acadêmico. Vale a maior nota. O aviso chega pelo e-mail do AVA.')

    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o presencial', 'Aulas no UniAnchieta de segunda a sexta e algumas disciplinas digitais, feitas aqui no AVA (o ambiente on-line das suas disciplinas).', 'chalkboard-teacher'),
        cena('Turnos de aula', [
            ('dia', 'sun', 'Diurno', 'Turno diurno, de segunda a sexta', '8h às 11h30', 'O turno e os dias dependem da sua grade curricular e da sua turma.'),
            ('noite', 'moon', 'Noturno', 'Turno noturno, de segunda a sexta', '19h10 às 22h40', 'O turno e os dias dependem da sua grade curricular e da sua turma.'),
        ]),
        '  <div class="bv-dupla bv-cel-deslize">\n' + anel(75, 100, '%', 'Presença mínima para ser aprovado', 'Vale nas disciplinas presenciais e nas remotas (ao vivo pelo Google Meet). As disciplinas digitais não têm controle de frequência.')
        + '\n' + regra(ONDE_PROVA, 'Provas: em sala e no AVA', 'Nas disciplinas presenciais, provas e trabalhos são em sala, nas datas que o professor informar.', '<p>Nas digitais, a prova é on-line, aqui no AVA: <strong>3 tentativas</strong>, vale a maior nota. O aviso chega pelo e-mail do AVA.</p>') + '\n  </div>',
        FASES_DIGITAL,
        CALENDARIO_LINHA,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/03-modalidade-presencial.html', pagina('Como funciona sua modalidade: presencial', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o híbrido', 'Você estuda de casa durante a semana e vai aos encontros presenciais conforme a opção escolhida na sua matrícula.', 'house-line'),
        cena('Sua semana no híbrido', [
            ('casa', 'house-line', 'Na semana', 'Durante a semana', 'De casa', 'Conteúdos, vídeos e atividades ficam aqui no AVA. Você estuda no horário que der, respeitando os prazos.'),
            ('campus', 'buildings', 'Nos encontros', 'Encontros presenciais', 'No campus', 'Os dias seguem a opção que você escolheu na matrícula. ' + pend('Confira seus encontros no App Grupo Anchieta, em Horários.', 'Os encontros do híbrido aparecem em Horários no app?') + ' Eles fazem parte do curso: organize trabalho, família e transporte antes de as aulas começarem.'),
        ]),
        '  <div class="bv-dupla bv-cel-deslize">\n' + f'''    <div class="bv-anel">
      <div class="bv-anel__circ" style="width:116px;height:116px;display:grid;place-items:center;border-radius:50%;background:var(--bv-azul-suave);color:var(--bv-azul)">{I("buildings").replace('class="bv-i"', 'class="bv-i" style="width:48px;height:48px"')}</div>
      <div><h3>Avaliações nos encontros</h3><p>{pend("Provas e trabalhos nos encontros, nas datas do Calendário Acadêmico.", "Como são as avaliações presenciais do híbrido")}</p></div>
    </div>''' + '\n' + prova_digital + '\n  </div>',
        FASES_DIGITAL,
        CALENDARIO_LINHA,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/03-modalidade-hibrido.html', pagina('Como funciona sua modalidade: híbrido', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o EAD', 'Seu curso é totalmente a distância: você estuda aqui no AVA (o ambiente on-line das suas disciplinas), no seu ritmo e com prazos.', 'laptop'),
        cena('Estudo e prova no EAD', [
            ('dia', 'clock', 'No dia a dia', 'Estudo', 'No seu ritmo', 'Conteúdos, vídeos e atividades ficam aqui no AVA. Dá para estudar pelo celular, em blocos curtos. As aulas ao vivo pelo Google Meet ficam gravadas.'),
            ('prova', 'map-pin', 'Na prova', 'Prova final', 'Presencial', 'Na sede do UniAnchieta ou no seu polo, nas datas do Calendário Acadêmico.'),
        ], 'ead'),
        '  <div class="bv-dupla bv-cel-deslize">\n' + regra(MINHAS_DISC, 'Suas disciplinas ficam aqui no AVA', 'Na página inicial, em <strong>Minhas Disciplinas</strong>. Em cada uma você encontra o conteúdo, as atividades e as aulas ao vivo.', branco=True)
        + '\n' + regra(PRAZOS, 'Atividades que valem nota', '"Agora é com você!" e "Ficou claro?!" ao longo da disciplina. Cada uma tem prazo: não deixe acumular.') + '\n  </div>',
        FASES_DIGITAL.replace('Como é uma disciplina digital', 'Como é uma disciplina'),
        CALENDARIO_LINHA,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/03-modalidade-ead.html', pagina('Como funciona sua modalidade: EAD', corpo))


# ---------------- UNIDADE 2 ----------------
def resposta(chave, *partes):
    return f'      <template data-resposta="{chave}">' + ''.join(f'<div class="bv-parte">{p}</div>' for p in partes) + '</template>'


def u2():
    ext = 'target="_blank" rel="noopener"'
    # 1. Onde pedir ajuda: demonstração em loop de como chamar a Ana.
    # Não é um chat: o celular desenhado não tem nada clicável, para ninguém achar que é o atendimento oficial.
    sugestoes = ['Carteirinha do estudante', 'Esqueci minha senha', 'Como peço uma declaração de matrícula?', 'Onde vejo meus boletos?']
    demo = f'''  <section class="bv-ana" aria-labelledby="ana-titulo">
    <div class="bv-ana__demo" aria-hidden="true">
      <span class="bv-ana__selo">{I("play-circle", "bv-i--sm")}Demonstração</span>
      <div class="bv-ana__cel"><div class="bv-ana__tela">
        <img src="../_compartilhado/img/app-tela-inicial-assistente.webp" alt="">
        <div class="bv-ana__painel">
          <div class="bv-ana__barra"><i class="bv-ana__menu"></i><img src="../_compartilhado/img/assistente-ana.webp" alt=""><span><b>Ana</b><small>Assistente do Grupo Anchieta</small></span><i class="bv-ana__fechar"></i></div>
          <p class="bv-ana__ola"><span>Olá!</span>Como posso ajudar?</p>
          <p class="bv-ana__sou">Sou a <b>Ana</b>, assistente do Grupo Anchieta.</p>
          <div class="bv-ana__sug">{''.join(f'<span style="--k:{k}">{t}</span>' for k, t in enumerate(sugestoes))}</div>
          <div class="bv-ana__conversa"><span class="bv-ana__voce">Onde vejo meus boletos?</span><span class="bv-ana__digita"><i></i><i></i><i></i></span></div>
          <div class="bv-ana__campo"><span>Pergunte à Ana</span><i></i></div>
          <small class="bv-ana__ia">A Ana é uma IA e pode cometer erros.</small>
        </div>
        <span class="bv-ana__dedo"></span>
      </div></div>
    </div>
    <div class="bv-ana__lado">
      <h2 id="ana-titulo">Chame a Ana, a Assistente Virtual</h2>
      <p class="bv-apoio">Ela fica no App Grupo Anchieta e no Aluno Online e resolve a maioria das dúvidas. Se precisar, chama a equipe de atendimento.</p>
      <ol class="bv-ana__passos">
        <li><b>1</b><span><strong>Abra o app ou o Aluno Online</strong>Entre com seu RA (número de matrícula) e sua senha.</span></li>
        <li><b>2</b><span><strong>Toque na Ana</strong>O ícone dela fica no canto inferior direito da tela.</span></li>
        <li><b>3</b><span><strong>Escolha um assunto ou escreva</strong>Toque numa sugestão ou conte sua dúvida com suas palavras.</span></li>
      </ol>
    </div>
  </section>'''
    dias = [(1, 'Seg', 8, 21.5), (2, 'Ter', 8, 21.5), (3, 'Qua', 8, 21.5), (4, 'Qui', 8, 21.5), (5, 'Sex', 8, 21.5), (6, 'Sáb', 8, 13), (0, 'Dom', 0, 0)]
    colunas = ''.join(
        f'<li data-dia="{d}"' + ('' if f else ' class="bv-fechado"') + '><span class="bv-expediente__trilho">'
        + (f'<i style="--ini:{i};--fim:{f}"></i>' if f else '') + f'</span><b>{n}</b></li>' for d, n, i, f in dias)
    semana = f'''  <section class="bv-expediente" aria-labelledby="expediente-titulo">
    <div class="bv-expediente__topo"><h2 id="expediente-titulo">Horário da equipe de atendimento</h2></div>
    <div class="bv-expediente__corpo">
      <ol class="bv-expediente__dias" data-bv-expediente aria-hidden="true">{colunas}</ol>
      <dl class="bv-expediente__resumo">
        <div><dt>Segunda a sexta</dt><dd>8h às 21h30</dd></div>
        <div><dt>Sábado</dt><dd>8h às 13h</dd></div>
        <div><dt>Domingo</dt><dd>Sem atendimento</dd></div>
      </dl>
    </div>
    <p class="bv-pequeno">Horário de Brasília.</p>
  </section>'''
    # Diagrama com ícones (não é desenho do prédio real: não há foto pública para conferir a aparência)
    food_truck = '<svg viewBox="0 0 64 44" aria-hidden="true"><path d="M4 10h32v24H4z" fill="#133a9e"/><path d="M36 16h12l10 10v8H36z" fill="#1f4fc4"/><path d="M40 19h7l6 7H40z" fill="#cfe0ff"/><path d="M8 14h24v8H8z" fill="#f3bb13"/><path d="M4 8h32l-3-5H7z" fill="#e5484d"/><circle cx="14" cy="36" r="5" fill="#0c111d"/><circle cx="14" cy="36" r="2" fill="#fff"/><circle cx="48" cy="36" r="5" fill="#0c111d"/><circle cx="48" cy="36" r="2" fill="#fff"/></svg>'
    secretaria = f'''  <section class="bv-pin bv-pin--secretaria" data-so="presencial hibrido" aria-labelledby="secretaria-titulo"><div class="bv-sec-cena" aria-hidden="true"><span class="bv-sec-cena__predio"><span class="bv-pin__icone">{I("buildings")}</span>{I("buildings")}<small>Prédio administrativo</small></span><span class="bv-sec-cena__ao-lado"></span><span class="bv-sec-cena__truck">{food_truck}<small>Food trucks</small></span></div><div><span class="bv-pin__rotulo">Atendimento presencial</span><h2 id="secretaria-titulo">Prefere falar pessoalmente? Vá à Secretaria</h2><p>Ela fica no <strong>prédio administrativo, ao lado dos food trucks</strong>, no campus do UniAnchieta. Leve seu <strong>RA</strong> e seu <strong>CPF</strong>.</p></div></section>'''
    rotas = [
        ('chalkboard-teacher', 'Dúvida de conteúdo ou de atividade', 'Fale com o professor. Nas disciplinas digitais, mande mensagem ao <strong>Tutor On-line</strong> pelo AVA: ele responde em até 48 horas.', ''),
        ('file-text', 'Documento ou declaração', 'Peça e acompanhe em <strong>Solicitação de serviços</strong>, no Aluno Online.', f'<a class="bv-rota__link" href="{SOLICITACOES}" target="_blank" rel="noopener">Pedir um documento{I("arrow-square-out")}</a>'),
        ('laptop', 'Dúvida sobre o AVA', 'As perguntas frequentes ficam em <strong>Dúvidas sobre o AVA</strong>, no menu da página inicial.', f'<a class="bv-rota__link" href="https://ava.anchieta.br/d2l/lms/faq/view_faq.d2l?ou=6673" target="_blank" rel="noopener">Ver perguntas frequentes{I("arrow-square-out")}</a>'),
        ('megaphone', 'Falei com o atendimento e não resolveu', 'A <strong>Ouvidoria</strong> acompanha o seu caso. Tenha o número do protocolo em mãos.', f'<a class="bv-rota__link" href="{OUVIDORIA}" target="_blank" rel="noopener">Abrir a Ouvidoria{I("arrow-square-out")}</a>'),
    ]
    itens_rotas = '\n'.join(f'''      <li class="bv-rota"><span class="bv-rota__se"><span class="bv-rota__ic">{I(ic)}</span><span><small>Se for</small>{q}</span></span><span class="bv-rota__entao"><span>{r}</span>{lk}</span></li>''' for ic, q, r, lk in rotas)
    rotas_html = f'''  <section class="bv-secao" aria-labelledby="rotas-titulo">
    <h2 id="rotas-titulo">Cada dúvida tem um caminho</h2>
    <ol class="bv-rotas">
{itens_rotas}
    </ol>
  </section>'''
    corpo = '\n\n'.join([
        heroi7('heroi-u5-ajuda.webp', 'Unidade 2', '1 min', 'Você tem com quem contar', 'Quase tudo se resolve com a Ana, a Assistente Virtual do UniAnchieta.', 'digitando'),
        demo,
        '  <div class="bv-ajuda-base">\n' + semana + '\n' + secretaria + '\n  </div>',
        rotas_html,
        rodape('u2t2', 'Próximo: Tenha o app no celular'),
    ])
    salvar('u2-ajuda-e-financeiro/01-onde-pedir-ajuda.html', pagina('Onde pedir ajuda', corpo))

    # 2. App: celular com pontos tocáveis
    pontos = [
        ('Ana, a Assistente Virtual', 94.5, 81.5, 'Toque nela para tirar dúvidas. Se precisar, ela chama a equipe de atendimento.', ''),
        ('Cobranças a Pagar', 22.1, 52.6, 'Valores, vencimentos e pagamento com Pix ou boleto.', ''),
        ('Contratos', 45.0, 52.6, 'As condições da sua bolsa ou do seu desconto.', ''),
        ('Notas e Faltas', 67.8, 52.6, 'Suas notas e faltas em cada disciplina.', ''),
        ('Mais', 90.9, 52.6, 'Aqui fica a Prática Extensionista: seus projetos e horas.', ''),
        ('Horários', 46.5, 89.2, 'Suas aulas da semana, com prédio e sala.', 'presencial hibrido'),
        ('Ouvidoria', 93.5, 6.2, 'Para quando o atendimento não resolveu. Tenha o número do protocolo.', ''),
    ]
    # foco da lupa (centro do ícone + rótulo no print 540x1173), na mesma ordem dos pontos
    focos = [(.881, .863), (.155, .598), (.385, .598), (.615, .598), (.845, .598), (.39, .949), (.87, .097)]
    so = lambda s: f' data-so="{s}"' if s else ''
    botoes_pontos = '\n'.join(f'''        <button type="button" class="bv-ponto-app" style="left:{x}%;top:{y}%" data-lupa="{focos[n - 1][0]},{focos[n - 1][1]}" aria-label="{t}"{so(s)}>{n}<template><h3>{t}</h3><p>{d}</p></template></button>''' for n, (t, x, y, d, s) in enumerate(pontos, 1))
    chips = ''.join(f'<button type="button"{so(s)}><b>{n}</b>{t}</button>' for n, (t, x, y, d, s) in enumerate(pontos, 1))
    corpo = '\n\n'.join([
        abertura('Unidade 2', '2 min', 'Tenha o App Grupo Anchieta no celular', 'Horários, boletos, atendimento e Prática Extensionista: o dia a dia da faculdade cabe no app.').replace('<header class="bv-abertura">', '<header class="bv-abertura">\n    <img class="bv-app-ic" src="../_compartilhado/img/app-grupo-anchieta.png" alt="Ícone do App Grupo Anchieta">'),
        f'''  <section class="bv-app" data-bv-app aria-label="Tela inicial do app, com pontos tocáveis">
    <div class="bv-app__celular">
      <img src="../_compartilhado/img/app-tela-inicial-assistente.webp" alt="Tela inicial do App Grupo Anchieta">
{botoes_pontos}
      <div class="bv-app__folha" aria-live="polite"></div>
    </div>
    <div class="bv-app__lado">
      <div class="bv-secao"><h2>Toque nos pontos amarelos</h2><p class="bv-pequeno">É a tela inicial do app. Cada ponto mostra o que tem ali.</p></div>
      <div class="bv-app__lista">{chips}</div>
      <div class="bv-app__detalhe" aria-live="polite"></div>
      <div class="bv-secao"><h3>Ainda não tem o app?</h3><p class="bv-pequeno">Baixe e entre com seu RA e sua senha. A senha é uma só para tudo: AVA, app, Aluno Online e e-mails do UniAnchieta.</p>
        <div class="bv-lojas">
          <a class="bv-loja" href="{APP_IOS}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/apple.png" alt=""><span><small>Baixar na</small>App Store</span></a>
          <a class="bv-loja" href="{APP_ANDROID}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/android.png" alt=""><span><small>Baixar no</small>Google Play</span></a>
        </div>
      </div>
    </div>
  </section>''',
        f'''  <p class="bv-pequeno">Prefere o computador? Tudo isso também está no <a href="{ALUNO_ONLINE}" target="_blank" rel="noopener">Aluno Online</a>.</p>''',
        rodape('u2t3', 'Próximo: Seu financeiro em 1 minuto'),
    ])
    salvar('u2-ajuda-e-financeiro/02-app-grupo-anchieta.html', pagina('Tenha o app no celular', corpo))

    # 3. Financeiro em stories
    # Arte de cada story. Valores, nomes, datas e códigos são falsos e aparecem borrados:
    # a tela é redesenhada (não é print), então nenhum dado real vai para o AVA nem para o GitHub.
    borrado = lambda t: f'<span class="bv-borrado">{t}</span>'
    meses = ''.join(f'<i class="{"bv-cob__mes--vence" if k == 11 else ""}"></i>' for k in range(12))
    arte_cobrancas = f'''<div class="bv-cob">
          <div class="bv-cob__topo"><i class="bv-cob__voltar"></i><b>Financeiro</b><span class="bv-cob__eu"></span></div>
          <p class="bv-cob__titulo">Cobranças em aberto</p>
          <div class="bv-cob__card">
            <div class="bv-cob__linha"><i class="bv-cob__check"></i><b>Mensalidade</b></div>
            <span class="bv-cob__dado">Vence em {borrado("00/00/0000")}</span>
            <span class="bv-cob__dado">Código {borrado("0000000")}</span>
            <div class="bv-cob__rodape"><b class="bv-cob__valor">R$ {borrado("000,00")}</b><span class="bv-cob__pagar">{I("wallet")}Pagar</span></div>
          </div>
          <p class="bv-cob__titulo">Meses do ano</p>
          <div class="bv-cob__meses">{meses}</div>
        </div>'''
    linhas = lambda n, cls='': ''.join(f'<i class="{cls}" style="--w:{w}%"></i>' for w in [92, 100, 84, 96, 70][:n])
    arte_contrato = f'''<div class="bv-contrato">
          <div class="bv-contrato__topo"><b>Grupo<br>Anchieta</b><span>{linhas(2)}</span></div>
          <div class="bv-contrato__campos">{linhas(4)}</div>
          <div class="bv-contrato__quadro"><span>Curso {borrado("Bacharelado")}</span><span>Modalidade {borrado("Presencial")}</span></div>
          <p class="bv-contrato__bolsa"><mark>Bolsa de estudos: {borrado("00")}%</mark></p>
          <div class="bv-contrato__campos">{linhas(3)}</div>
          <svg class="bv-contrato__assina" viewBox="0 0 120 30"><path d="M4 22c10-14 16-16 18-8s-6 10 0 4 12-18 16-10-4 14 4 8 10-12 16-6 6 8 14 2 14-8 22-4" fill="none" stroke="#133a9e" stroke-width="2.2" stroke-linecap="round"/></svg>
        </div>'''
    arte_reajuste = '''<div class="bv-folhinha">
          <div class="bv-folhinha__pagina bv-folhinha__pagina--atras"><small>janeiro</small><b>JAN</b></div>
          <div class="bv-folhinha__pagina bv-folhinha__pagina--vira"><small>dezembro</small><b>DEZ</b></div>
          <span class="bv-folhinha__selo">1x por ano</span>
        </div>'''
    arte_ana = '''<div class="bv-story-ana">
          <span class="bv-story-ana__onda"></span>
          <img src="../_compartilhado/img/assistente-ana.webp" alt="">
          <span class="bv-story-ana__balao">Como posso ajudar?</span>
        </div>'''
    artes = {'a': arte_cobrancas, 'b': arte_contrato, 'c': arte_reajuste, 'd': arte_ana}
    stories = [
        ('a', 'receipt', 'Boletos', 'Onde ficam seus boletos', f'No app e no Aluno Online, em {caminho("Cobranças a Pagar")}. Lá você vê valores e vencimentos, paga e pode mudar o dia de vencimento padrão.', link_ext(ALUNO_ONLINE, 'Abrir o Aluno Online')),
        ('b', 'tag', 'Bolsas', 'Sua bolsa ou seu desconto', f'As condições estão no seu contrato. No app, toque em {caminho("Contratos")}, na tela inicial.', link_ext(CONTRATOS, 'Ver meu contrato')),
        ('c', 'calendar-check', 'Reajuste', 'Reajuste: só em janeiro', 'O valor é reajustado <strong>uma vez por ano, sempre em janeiro</strong>, em todas as modalidades. O índice está no seu contrato.', link_ext(CONTRATOS, 'Ver meu contrato')),
        ('d', 'headset', 'Dúvidas', 'Ficou alguma dúvida?', 'Fale com a Ana, a Assistente Virtual. Ela fica no canto inferior direito do app e do Aluno Online.', ''),
    ]
    bolhas = ''.join(f'<button type="button"><span><i>{I(ic)}</i></span>{rot}</button>' for _, ic, rot, *_ in stories)
    slides = '\n'.join(f'''        <section class="bv-story bv-story--{c}" aria-label="{rot}"><div class="bv-story__arte" aria-hidden="true">{artes[c]}</div><small>{n} de {len(stories)} · {rot}</small><h3>{t}</h3><p>{x}</p>{b}</section>''' for n, (c, ic, rot, t, x, b) in enumerate(stories, 1))
    corpo = '\n\n'.join([
        heroi7('heroi-u4-financeiro.webp', 'Unidade 2', '1 min', 'Seu financeiro sem surpresas', 'Boletos, bolsa, reajuste e atendimento em 4 stories.', 'calendario'),
        f'''  <section class="bv-dupla bv-fin" style="align-items:center">
    <div class="bv-secao" style="align-content:center">
      <h2>Seu financeiro em 4 stories</h2>
      <p class="bv-apoio">Toque nas bolinhas para escolher um assunto, ou nas laterais da tela para avançar e voltar. Segure para pausar.</p>
      <div class="bv-stories__bolhas" style="justify-content:flex-start" data-bolhas-externas>{bolhas}</div>
    </div>
    <div class="bv-stories" data-bv-stories>
      <div class="bv-stories__tela" tabindex="0" aria-label="Stories do financeiro. Use as setas do teclado para avançar e voltar.">
        <div class="bv-stories__barras" aria-hidden="true"></div>
        <span class="bv-stories__toque" aria-hidden="true"><i></i>Toque para avançar</span>
{slides}
      </div>
    </div>
  </section>''',
        rodape('u2t4', 'Próximo: Como pagar seu boleto'),
    ])
    salvar('u2-ajuda-e-financeiro/03-financeiro-em-1-minuto.html', pagina('Seu financeiro em 1 minuto', corpo))

    # 4. Como pagar: recibo + cartões que viram
    def virar(cls, ic, nome, tempo, txt):
        return f'''      <button type="button" class="bv-virar {cls}" data-bv-virar aria-pressed="false" aria-label="{nome}: toque para ver em quanto tempo o pagamento é reconhecido">
        <span class="bv-virar__miolo">
          <span class="bv-virar__face bv-virar__frente">{I(ic)}<b>{nome}</b><small>{I("arrows-clockwise", "bv-i--sm")}Toque para virar</small></span>
          <span class="bv-virar__face bv-virar__verso"><span>Reconhecido</span><b>{tempo}</b><span>{txt}</span></span>
        </span>
      </button>'''
    corpo = '\n\n'.join([
        abertura('Unidade 2', '2 min', 'Como pagar seu boleto', 'Três toques no App Grupo Anchieta. No Aluno Online, o caminho é o mesmo.', 'qr-code'),
        f'''  <div class="bv-pagar">
    <div class="bv-impressora"><span class="bv-impressora__boca" aria-hidden="true"></span>
    <section class="bv-recibo" aria-label="Passo a passo do pagamento">
      <div class="bv-recibo__topo"><b>PASSO A PASSO</b>{APP_IC.replace('class="bv-passo-ic"', 'class=""')}</div>
      <ol>
        <li><div><strong>Abra o App Grupo Anchieta</strong><span>Ou o Aluno Online, no computador. Entre com seu RA e sua senha.</span></div></li>
        <li><div><strong>Toque em Cobranças a Pagar</strong><span>Fica na tela inicial do app. No Aluno Online, o nome é o mesmo.</span></div></li>
        <li><div><strong>Escolha a parcela e pague</strong><span>Com Pix ou com o código de barras do boleto, no app do seu banco.</span></div></li>
      </ol>
    </section>
    </div>
    <div class="bv-viradas">
{virar('', 'qr-code', 'Pix', 'no mesmo dia', 'O pagamento aparece rapidinho.')}
{virar('bv-virar--b', 'barcode', 'Boleto', 'em até 2 dias úteis', 'Sem contar sábado, domingo e feriado.')}
      <div class="bv-viradas__extra">{I("calendar-dots")}<span><strong>Quer outro dia de vencimento?</strong> Mude o padrão em Cobranças a Pagar, no app ou no Aluno Online.</span></div>
    </div>
  </div>''',
        f'''  <section class="bv-conversa" aria-labelledby="titulo-conversa">
    <div style="display:grid;gap:8px">
      <h2 id="titulo-conversa">Precisa conversar sobre um pagamento?</h2>
      <p>Imprevisto acontece. Quanto antes você falar com a gente, mais fácil encontrar uma saída. Fale com a <strong>Ana</strong>, no canto inferior direito do app.</p>
      <p class="bv-pequeno">Já falou com o atendimento e não resolveu? A <a href="{OUVIDORIA}" target="_blank" rel="noopener">Ouvidoria</a> acompanha o seu caso.</p>
    </div>
    <div>{link_ext(ALUNO_ONLINE, 'Conferir meu próximo boleto')}</div>
  </section>''',
        rodape('fim', 'Concluir a Unidade 2'),
    ])
    salvar('u2-ajuda-e-financeiro/04-como-pagar.html', pagina('Como pagar seu boleto', corpo))


# ---------------- UNIDADE 3 ----------------
def u3():
    itens = ['Todo sábado', '1 hora de conversa', 'Pelo Google Meet', 'Perguntas no chat', 'Gravação disponível depois', 'Com especialistas do UniAnchieta']
    letreiro = ''.join(f'<span>{t}</span>' for t in itens) * 2
    corpo = '\n\n'.join([
        heroi7('heroi-u2-sabados.webp', 'Unidade 3', 'Ao vivo', 'Sábados ao vivo', 'Encontros de 1 hora com especialistas do UniAnchieta, pelo Google Meet. Todo sábado, até a primeira aula.', 'tela'),
        f'''  <div class="bv-letreiro" aria-label="{', '.join(itens)}"><div class="bv-letreiro__trilho" aria-hidden="true">{letreiro}</div></div>''',
        f'''  <section class="bv-secao" aria-labelledby="titulo-programacao">
    <header><h2 id="titulo-programacao">Programação</h2><p class="bv-pequeno">O botão do Meet é liberado 10 minutos antes do início. Não pôde ir? A gravação aparece no ingresso.</p></header>
    <div class="bv-trilho-cartoes" style="--bv-colunas:3">
      <div class="bv-trilho-cartoes__lista" role="list" data-bv-agenda="encontros"></div>
    </div>
  </section>''',
        f'''  <!-- Dados da agenda. Datas no horário de Brasília (-03:00).
       horarioDefinido:false enquanto o horário não for decidido (o botão de agenda some).
       Quando houver link do Meet, preencha "meet". Depois do encontro, preencha "gravacao". -->
  <script type="application/json" id="encontros">
  {ENCONTROS}
  </script>''',
        rodape('u3t2', 'Próximo: Como entrar no Google Meet'),
    ])
    salvar('u3-sabados-ao-vivo/01-programacao.html', pagina('Programação dos sábados', corpo))

    copiar_email = f'<div class="bv-copiavel"><span class="bv-valor">seuRA@escolas.anchieta.br</span><button type="button" class="bv-copiar" data-bv-copiar="@escolas.anchieta.br">{I("copy")}Copiar final</button></div>'
    passos_cel = f'''        <li><div><strong>Instale o app Google Meet</strong><span>Na Play Store (Android) ou na App Store (iPhone).</span></div></li>
        <li><div><strong>Adicione a conta do UniAnchieta</strong><span>Toque na sua foto, no canto de cima, e em "Adicionar conta". Use o e-mail abaixo e a mesma senha do AVA.</span></div></li>
        <li><div><strong>No sábado, toque em "Entrar no Meet"</strong><span>O botão fica na programação e abre 10 minutos antes do início.</span></div></li>'''
    passos_pc = f'''        <li><div><strong>Abra o navegador</strong><span>Chrome, Edge, Firefox ou Safari. Acesse <a href="https://meet.google.com" target="_blank" rel="noopener">meet.google.com</a>.</span></div></li>
        <li><div><strong>Entre com a conta do UniAnchieta</strong><span>Clique na sua foto, no canto superior direito, e em "Adicionar conta". Use o e-mail abaixo e a mesma senha do AVA.</span></div></li>
        <li><div><strong>No sábado, clique em "Entrar no Meet"</strong><span>O botão fica na programação e abre 10 minutos antes do início.</span></div></li>'''
    corpo = '\n\n'.join([
        abertura('Unidade 3', '', 'Como entrar no Google Meet', 'Faça o teste antes de sábado e evite sufoco na hora do encontro.', 'video-camera'),
        f'''  <section class="bv-segmento" data-bv-segmento aria-labelledby="titulo-como-entrar">
    <h2 id="titulo-como-entrar">Como entrar</h2>
    <div class="bv-segmento__opcoes" role="group" aria-label="Escolha o aparelho"><span class="bv-segmento__pilula" aria-hidden="true"></span><button type="button">{I("device-mobile")}Pelo celular</button><button type="button">{I("desktop")}Pelo computador</button></div>
    <ol class="bv-passos bv-passos--linha" data-seg="0">
{passos_cel}
    </ol>
    <ol class="bv-passos bv-passos--linha" data-seg="1" hidden>
{passos_pc}
    </ol>
    <div class="bv-conta-meet"><span class="bv-conta-meet__rotulo">{I("envelope-simple")}Sua conta no Meet</span>{copiar_email}</div>
  </section>''',
        # A sala deixou de ter "Participar agora" (parecia que a pessoa tinha entrado de verdade).
        # Agora ela mostra como é estar no encontro: câmera e microfone são opcionais, e dá para testar aqui.
        f'''  <section class="bv-sala" data-bv-sala aria-labelledby="titulo-sala">
    <div class="bv-sala__video" aria-hidden="true">
      <div class="bv-sala__avatar">{I("user-circle").replace('class="bv-i"', 'class="bv-i" style="width:56px;height:56px"')}</div>
      <div class="bv-sala__cam"><span>Sua câmera aparece aqui</span></div>
      <span class="bv-sala__nome">Você</span>
      <span class="bv-sala__onda"><i></i><i></i><i></i></span>
    </div>
    <div class="bv-sala__lado">
      <h2 id="titulo-sala">Na hora do encontro, sem pressão</h2>
      <ul class="bv-sala__lista">
        <li>{I("video-camera")}<span><strong>Câmera e microfone são opcionais.</strong> Dá para só assistir.</span></li>
        <li>{I("chats-circle")}<span><strong>Perguntas vão pelo chat</strong>, e o especialista responde ao vivo.</span></li>
        <li>{I("film-strip")}<span><strong>Perdeu?</strong> A gravação aparece na programação.</span></li>
      </ul>
      <div class="bv-sala__botoes" role="group" aria-label="Teste os botões">
        <button type="button" data-alterna="mic" aria-pressed="false" aria-label="Desligar microfone">{I("microphone")}</button>
        <button type="button" data-alterna="cam" aria-pressed="false" aria-label="Desligar câmera">{I("video-camera")}</button>
        <span class="bv-sala__teste">Teste os botões: é assim que eles funcionam no Meet.</span>
      </div>
    </div>
  </section>''',
        f'''  <details class="bv-sanfona">
    <summary>{I("question")}Não consegui entrar. E agora?</summary>
    <div class="bv-sanfona__corpo">
      <p>Confira se o e-mail termina em <strong>@escolas.anchieta.br</strong> (e não @gmail.com).</p>
      <p>Se a senha não funcionar, fale com a <strong>Ana</strong>, no App Grupo Anchieta ou no Aluno Online, pelo ícone no canto inferior direito.</p>
    </div>
  </details>''',
        rodape('fim', 'Concluir a Unidade 3'),
    ])
    salvar('u3-sabados-ao-vivo/02-como-entrar-no-meet.html', pagina('Como entrar no Google Meet', corpo))


# ---------------- UNIDADE 4 ----------------
def u4():
    cortes = [(1, '01-trabalhar-e-estudar.html', 'Trabalhar e estudar'), (2, '02-nova-rotina.html', 'O começo de uma nova rotina'),
              (3, '03-primeira-da-familia.html', 'A primeira pessoa da família'), (4, '04-encontrando-minha-turma.html', 'Encontrando minha turma')]
    for n, arq, titulo in cortes:
        salvar('u4-quem-ja-passou/' + arq, pagina(titulo, so_video(f'Corte do podcast: {titulo}', f'poster-u3-corte{n}.webp')))
    dicas = [
        ('house-line', 'Antes da primeira aula', 'Combine em casa', 'Conte a quem mora com você os dias e horários em que vai estudar e escolha um cantinho fixo. Pode ser a mesa da cozinha.'),
        ('clock', 'Toda semana', 'Horários fixos', 'Estudar um pouco todo dia rende mais do que tentar compensar no fim de semana.'),
        ('device-mobile', 'Nos intervalos', 'O celular a seu favor', 'Ônibus, almoço, fila: o AVA funciona bem na tela pequena.'),
        ('chats-circle', 'Na primeira semana', 'Pergunte cedo', 'É normal se sentir perdido(a) com tantas novidades. Nenhuma dúvida é boba.'),
        ('users-three', 'No primeiro mês', 'Encontre sua turma', 'Diga oi no chat das aulas ao vivo, comente nos fóruns e veja quem está com você em "Pessoas".'),
        ('trophy', 'A cada disciplina', 'Comemore', 'Conte para quem torce por você. Cada etapa é uma conquista da família inteira.'),
    ]
    cartas = '\n'.join(f'''      <article class="bv-carta"><span class="bv-carta__aspas" aria-hidden="true">“</span><small>{I(ic, "bv-i--sm")}{q}</small><div style="display:grid;gap:10px"><h3>{t}</h3><p>{x}</p></div></article>''' for ic, q, t, x in dicas)
    corpo = '\n\n'.join([
        abertura('Unidade 4', '2 min', 'O que os veteranos ensinam', 'Seis dicas de quem já passou por esse começo. Passe as cartas.', 'lightbulb'),
        f'''  <section class="bv-baralho" data-bv-baralho aria-label="Baralho de dicas">
    <div class="bv-baralho__pilha">
{cartas}
    </div>
    <div class="bv-baralho__lado">
      <h2>Quase todo mundo sente alguma dúvida no começo</h2>
      <p>Isso não quer dizer que você não vai conseguir. Quer dizer que você está começando. Estas dicas vieram de quem já esteve no seu lugar.</p>
      <div class="bv-baralho__botoes">
        <button type="button" class="bv-redondo" data-anterior aria-label="Carta anterior">{I("arrow-right").replace('class="bv-i"', 'class="bv-i" style="transform:rotate(180deg)"')}</button>
        <span data-conta aria-live="polite"></span>
        <button type="button" class="bv-redondo bv-redondo--cheio" data-proxima aria-label="Próxima carta">{I("arrow-right")}</button>
      </div>
    </div>
  </section>''',
        rodape('fim', 'Concluir a Unidade 4'),
    ])
    salvar('u4-quem-ja-passou/05-o-que-os-veteranos-ensinam.html', pagina('O que os veteranos ensinam', corpo))


# Planta que brota (desenhada aqui, sem imagem de banco): o caule se desenha, as folhas abrem
# uma a uma e depois a planta balança devagar, em loop.
def _folha(x, y, giro, esc, n):
    return (f'<g transform="translate({x} {y}) rotate({giro}) scale({esc})"><g class="bv-planta__folha" style="--n:{n}">'
            '<path d="M0 0C18-22 58-30 92-8C62 12 24 16 0 0Z" fill="url(#bvFolha)"/>'
            '<path d="M2 0C30-6 58-9 88-8" stroke="#3d8f1f" stroke-width="1.6" fill="none" opacity=".55"/></g></g>')


PLANTA = ('''  <figure class="bv-planta" aria-hidden="true">
    <svg viewBox="0 0 260 300">
      <defs>
        <linearGradient id="bvFolha" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3f9d23"/><stop offset=".6" stop-color="#6cc93a"/><stop offset="1" stop-color="#9be05a"/></linearGradient>
        <linearGradient id="bvTerra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6b4429"/><stop offset="1" stop-color="#3b2416"/></linearGradient>
      </defs>
      <ellipse cx="130" cy="284" rx="104" ry="9" fill="#0c111d" opacity=".08"/>
      <g class="bv-planta__corpo">
        <path class="bv-planta__caule" d="M131 252C129 214 127 180 129 146C131 112 133 82 131 52" stroke="#5fb534" stroke-width="7" stroke-linecap="round" fill="none"/>
        ''' + ''.join([
            _folha(129, 214, 200, 1.0, 0),
            _folha(130, 176, -22, 1.05, 1),
            _folha(129, 132, 206, .9, 2),
            _folha(131, 100, -38, .82, 3),
            _folha(131, 60, -66, .62, 4),
            _folha(131, 60, -118, .6, 5),
        ]) + '''
      </g>
      <path d="M34 284C58 246 96 232 130 232C164 232 204 246 228 284Z" fill="url(#bvTerra)"/>
      <g fill="#2e1b10"><circle cx="62" cy="270" r="6"/><circle cx="98" cy="252" r="5"/><circle cx="170" cy="258" r="6"/><circle cx="204" cy="274" r="5"/><circle cx="140" cy="246" r="4"/></g>
      <g fill="#7a4d2e"><circle cx="84" cy="266" r="4"/><circle cx="124" cy="262" r="3"/><circle cx="186" cy="266" r="4"/><circle cx="154" cy="276" r="3"/><circle cx="26" cy="284" r="3"/><circle cx="236" cy="283" r="3"/></g>
    </svg>
  </figure>''')


# As 17 ODS da ONU (nomes oficiais em português e cores oficiais).
# A "ideia de projeto" é só inspiração: os projetos de verdade saem no edital de cada semestre.
ODS = [
    ('#E5243B', 'Erradicação da pobreza', 'Oficina de educação financeira para famílias do bairro.'),
    ('#DDA63A', 'Fome zero e agricultura sustentável', 'Horta comunitária numa escola ou associação de moradores.'),
    ('#4C9F38', 'Saúde e bem-estar', 'Campanha de prevenção e cuidados com a saúde na comunidade.'),
    ('#C5192D', 'Educação de qualidade', 'Reforço escolar ou aulas de informática para crianças e adultos.'),
    ('#FF3A21', 'Igualdade de gênero', 'Roda de conversa sobre mulheres no mercado de trabalho.'),
    ('#26BDE2', 'Água potável e saneamento', 'Campanha contra o desperdício de água nas escolas.'),
    ('#FCC30B', 'Energia limpa e acessível', 'Guia de economia de energia para pequenos comércios.'),
    ('#A21942', 'Trabalho decente e crescimento econômico', 'Consultoria gratuita para quem tem um pequeno negócio.'),
    ('#FD6925', 'Indústria, inovação e infraestrutura', 'Um site simples para uma ONG mostrar o que faz.'),
    ('#DD1367', 'Redução das desigualdades', 'Mutirão de currículos para quem busca o primeiro emprego.'),
    ('#FD9D24', 'Cidades e comunidades sustentáveis', 'Mapear com os moradores os problemas do bairro.'),
    ('#BF8B2E', 'Consumo e produção responsáveis', 'Feira de trocas e oficina de reaproveitamento.'),
    ('#3F7E44', 'Ação contra a mudança global do clima', 'Campanha de coleta seletiva e reciclagem.'),
    ('#0A97D9', 'Vida na água', 'Limpeza e conscientização sobre rios e córregos da cidade.'),
    ('#56C02B', 'Vida terrestre', 'Plantio de árvores e cuidado com as áreas verdes.'),
    ('#00689D', 'Paz, justiça e instituições eficazes', 'Plantão de orientação sobre direitos do cidadão.'),
    ('#19486A', 'Parcerias e meios de implementação', 'Um projeto feito junto com uma ONG, uma empresa e a prefeitura.'),
]


def roda_ods():
    import math
    cx = cy = 170
    r_fora, r_dentro, folga = 166, 98, 1.1
    fatias = []
    passo = 360 / len(ODS)
    for k, (cor, nome, ideia) in enumerate(ODS):
        a0 = math.radians(-90 + k * passo + folga / 2)
        a1 = math.radians(-90 + (k + 1) * passo - folga / 2)
        meio = (a0 + a1) / 2
        p = lambda r, a: (round(cx + r * math.cos(a), 2), round(cy + r * math.sin(a), 2))
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = p(r_fora, a0), p(r_fora, a1), p(r_dentro, a1), p(r_dentro, a0)
        caminho = f'M{x0} {y0}A{r_fora} {r_fora} 0 0 1 {x1} {y1}L{x2} {y2}A{r_dentro} {r_dentro} 0 0 0 {x3} {y3}Z'
        tx, ty = p((r_fora + r_dentro) / 2, meio)
        dx, dy = round(math.cos(meio) * 9, 2), round(math.sin(meio) * 9, 2)
        fatias.append(
            f'<g class="bv-ods__fatia" role="button" tabindex="0" aria-pressed="false" aria-label="ODS {k + 1}: {nome}" '
            f'data-n="{k + 1}" data-cor="{cor}" data-nome="{nome}" data-ideia="{ideia}" style="--tx:{dx}px;--ty:{dy}px">'
            f'<path d="{caminho}" fill="{cor}"/><text x="{tx}" y="{ty}">{k + 1}</text></g>')
    return f'''    <section class="bv-ods" data-bv-ods aria-labelledby="titulo-ods">
      <h2 id="titulo-ods">Escolha uma causa</h2>
      <p>A ONU definiu 17 Objetivos de Desenvolvimento Sustentável, as ODS. Toque numa cor para ver uma ideia de projeto, ou sorteie uma.</p>
      <div class="bv-ods__roda">
        <svg viewBox="0 0 340 340">{''.join(fatias)}</svg>
        <div class="bv-ods__centro" aria-hidden="true"><b data-ods-num>17</b><span data-ods-rotulo>ODS</span></div>
      </div>
      <div class="bv-ods__info" aria-live="polite">
        <span class="bv-ods__tag" data-ods-tag>Toque numa cor</span>
        <h3 data-ods-nome>Cada cor é uma causa</h3>
        <p data-ods-ideia>Escolha uma e veja como um projeto da Prática Extensionista poderia ajudar.</p>
      </div>
      <button type="button" class="bv-ods__sortear" data-ods-sortear>{I("arrows-clockwise")}Sortear uma causa</button>
      <small>São só ideias: os projetos de verdade saem no edital de cada semestre.</small>
    </section>'''


# ---------------- UNIDADE 5 ----------------
def wcard(cor, icone_html, titulo, sub, corpo_html, claro=False):
    return f'''      <div class="bv-wcard{' bv-wcard--claro' if claro else ''}" style="--cor:{cor}" aria-expanded="false">
        <button type="button" class="bv-wcard__topo">{icone_html}<span style="flex:1;display:grid"><b>{titulo}</b><small>{sub}</small></span></button>
        <div class="bv-wcard__corpo"><div>{corpo_html}</div></div>
      </div>'''


def u5():
    marca = lambda arq, alt='': f'<img src="../_compartilhado/img/marcas/{arq}" alt="{alt}">'
    ic = lambda nome: f'<span class="bv-wcard__ic">{I(nome)}</span>'
    copiar = lambda v, fim: f'<div class="bv-copiavel"><span class="bv-valor">{v}</span><button type="button" class="bv-copiar" data-bv-copiar="{fim}">{I("copy")}Copiar final</button></div>'
    carteira = '\n'.join([
        wcard('#0b2470', ic('gift'), 'Meus benefícios', 'Tudo num lugar só', f'<p>Atestado de matrícula, carteirinha digital e descontos para estudantes, na página Meus benefícios do Aluno Online.</p>{link_ext(BENEFICIOS, "Abrir Meus benefícios")}'),
        wcard('#1f4fc4', ic('file-text'), 'Atestado de matrícula', 'Sai na hora, em PDF', '<p>Fica no botão "Atestado de matrícula", no alto da página Meus benefícios.</p>'),
        wcard('#f3bb13', ic('identification-card'), 'Carteirinha digital', 'Pronta para mostrar no celular', '<p>Sua identificação de estudante. Fica no botão "Carteirinha digital", na página Meus benefícios.</p>', claro=True),
        wcard('#ffffff', ic('envelope-simple'), 'E-mail e Google Meet', 'RA@escolas.anchieta.br', copiar('RA@escolas.anchieta.br', '@escolas.anchieta.br') + '<p>Mensagens acadêmicas e aulas ao vivo. Senha: a mesma do AVA. Use quando um serviço pedir e-mail acadêmico.</p>', claro=True),
        wcard('#243a5e', marca('microsoft-icone.png', 'Microsoft'), 'Microsoft 365', 'RA@edu.anchieta.br', copiar('RA@edu.anchieta.br', '@edu.anchieta.br') + '<p>Word, Excel, PowerPoint e OneDrive, incluídos. Senha: a mesma do AVA.</p>'),
        wcard('#191919', marca('notion.svg', 'Notion'), 'Notion e Figma', 'Com o e-mail do UniAnchieta', '<p>O Notion organiza anotações, tarefas e trabalhos em grupo. O Figma cria designs e protótipos. Os dois aceitam o seu e-mail do UniAnchieta.</p>'),
        wcard('#1db954', marca('spotify.svg', 'Spotify'), 'Spotify e YouTube', 'Planos com desconto', '<p>Spotify Premium Universitário e YouTube Premium Estudante: música e vídeo sem anúncios, com preço de estudante. Ative direto no site de cada um.</p>', claro=True),
        wcard('#6b4de6', ic('tag'), 'Vi Vantagem', 'Cupons de desconto', '<p>Benefícios de empresas parceiras para alunos do UniAnchieta. O acesso é pela página Meus benefícios.</p>'),
    ])
    corpo = '\n\n'.join([
        heroi7('heroi-u6-beneficios.webp', 'Unidade 5', '2 min', 'Aproveite sua vida universitária', 'Atestado, carteirinha, e-mails, ferramentas e descontos: tudo vem junto com a sua matrícula.', 'cartao'),
        f'''  <div class="bv-carteira-area">
    <div class="bv-carteira" data-bv-carteira>
{carteira}
    </div>
    <div class="bv-carteira-lado">
      <span class="bv-carteira-lado__dica">{I("hand-heart")}Toque num cartão para abrir</span>
      <h2>Sua carteira de estudante</h2>
      <p>Oito benefícios que já são seus. Os e-mails institucionais começam com o seu RA e já estão ativos para alunos matriculados.</p>
      <p>Quando um serviço pedir e-mail acadêmico, use o <strong>RA@escolas.anchieta.br</strong>.</p>
      <div class="bv-botoes">{link_ext(BENEFICIOS, 'Abrir Meus benefícios')}</div>
    </div>
  </div>''',
        rodape('u5t2', 'Próximo: Cursos gratuitos e horas complementares'),
    ])
    salvar('u5-beneficios/01-beneficios.html', pagina('Seus benefícios de estudante', corpo))

    quiz = [
        ('mito', 'Horas complementares são opcionais.', 'São obrigatórias: sem a carga horária completa até o último período, você não cola grau. A carga varia conforme o curso.'),
        ('verdade', 'Palestra, congresso, visita técnica e curso livre podem contar.', 'Eventos e cursos também valem. A lista do que é aceito está no FAQ acadêmico, no site do UniAnchieta.'),
        ('mito', 'Todo curso exige a mesma quantidade de horas complementares.', 'A carga varia conforme o curso. Você entrega as horas todo semestre, pelo Aluno Online, no prazo do Calendário Acadêmico.'),
        ('verdade', 'Perdeu o prazo? Dá para enviar no começo do semestre seguinte.', 'Sim, se ainda faltam semestres. No último período, perder o prazo faz as horas virarem DP (dependência).'),
    ]
    qs = '\n'.join(f'''      <div class="bv-q" data-certo="{c}">
        <p class="bv-q__frase">{f}</p>
        <div class="bv-q__votos"><button type="button" data-voto="mito">Mito</button><button type="button" data-voto="verdade">Verdade</button></div>
        <div class="bv-q__resposta" aria-live="polite"><span class="bv-q__veredito"></span><p>{x}</p><button type="button" data-refazer>Responder de novo</button></div>
      </div>''' for c, f, x in quiz)
    posters = '\n'.join(f'''        <a class="bv-poster" href="https://anchieta.br/aperfeicoamento/inteligencia-artificial-para-{slug}/" target="_blank" rel="noopener">
          <img data-bv-arte src="../_compartilhado/img/curso-ia-{slug}.webp" alt="" loading="lazy">
          <span class="bv-poster__texto"><span class="bv-chip">Gratuito · 60 h</span><h3>IA para {nome}</h3><p>{desc}</p><span class="bv-poster__ver">Ver o curso{I("arrow-square-out")}</span></span>
        </a>''' for slug, nome, desc in CURSOS_IA)
    corpo = '\n\n'.join([
        abertura('Unidade 5', '2 min', 'Aprenda mais e some horas para a formatura', 'Primeiro, um teste rápido sobre horas complementares. Depois, cursos gratuitos que contam horas.', 'graduation-cap'),
        f'''  <section class="bv-secao" aria-labelledby="titulo-quiz">
    <header><h2 id="titulo-quiz">Horas complementares: mito ou verdade?</h2><p class="bv-pequeno">Horas complementares são atividades extras que fazem parte do curso. Responda e veja a explicação.</p></header>
    <div class="bv-quiz bv-cel-deslize" data-bv-quiz>
{qs}
      <div class="bv-placar" aria-live="polite"><span class="bv-placar__num"><b data-acertos>0</b> de {len(quiz)}</span><p data-placar-texto>Responda para ver seu placar.</p></div>
    </div>
  </section>''',
        f'''  <section class="bv-vitrine" data-bv-vitrine aria-labelledby="titulo-cursos">
    <div class="bv-vitrine__topo">
      <div class="bv-secao"><h2 id="titulo-cursos">Cursos gratuitos de inteligência artificial</h2><p class="bv-pequeno">60 horas, 100% on-line, no seu ritmo e com certificado de extensão.</p></div>
      <div class="bv-vitrine__setas"><button type="button" class="bv-redondo" data-ant aria-label="Cursos anteriores">{I("arrow-right").replace('class="bv-i"', 'class="bv-i" style="transform:rotate(180deg)"')}</button><button type="button" class="bv-redondo" data-prox aria-label="Mais cursos">{I("arrow-right")}</button></div>
    </div>
    <div class="bv-vitrine__lista">
{posters}
    </div>
  </section>''',
        f'''  <section class="bv-selo-horas" aria-labelledby="titulo-english">
    <span class="bv-selo-horas__selo" aria-hidden="true"><span>+5h</span></span>
    <div style="display:grid;gap:4px"><h3 id="titulo-english">Oficinas The English Lab</h3><p>Oficinas de inglês ao vivo, com temas do dia a dia. Cada uma vale <strong>5 horas complementares</strong>. As datas saem no "Fique Atento!" da página inicial do AVA.</p></div>
  </section>''',
        rodape('u5t3', 'Próximo: O que é a Prática Extensionista'),
    ])
    salvar('u5-beneficios/02-cursos-e-horas.html', pagina('Cursos gratuitos e horas complementares', corpo))

    salvar('u5-beneficios/03-video-pratica-extensionista.html', pagina('O que é a Prática Extensionista', so_video('O que é a Prática Extensionista')))

    trilha = [
        ('Início do semestre', 'Edital de projetos', 'Sai a lista de projetos disponíveis. Funciona como um cardápio: todo semestre você escolhe.'),
        ('Inscrição', 'Escolha seu projeto', 'Cada projeto tem uma carga, como 40, 60 ou 80 horas. Veja no sistema quantas horas você precisa no total.'),
        ('Durante o projeto', 'Sozinho ou em grupo', 'Grupos de até 8 pessoas. Na entrega, informe o RA de cada participante.'),
        ('No prazo', 'Entregue pelo sistema', 'Até a data do Calendário Acadêmico. Depois do prazo, o sistema fecha e a entrega fica para o semestre seguinte.'),
        ('Até o fim do curso', 'Complete suas horas', 'Com o total cumprido, você pode colar grau. Sem ele, fica em DP (dependência).'),
    ]
    itens_trilha = '\n'.join(f'      <li><small>{q}</small><h3>{t}</h3><p>{x}</p></li>' for q, t, x in trilha)
    corpo = '\n\n'.join([
        abertura('Unidade 5', '3 min', 'Prática Extensionista', 'É levar o que você aprende para o mundo real: o UniAnchieta sai do campus e vai até a comunidade.'),
        '''  <div class="bv-pe-intro">
''' + PLANTA + '''
  <div class="bv-frases">
    <p>É <mark>obrigatória</mark> e faz parte do seu curso.<small>Exigida pelo MEC.</small></p>
    <p>Você usa o que aprende para <mark>ajudar a comunidade</mark>.<small>Pessoas, ONGs ou empresas.</small></p>
    <p>E <mark>escolhe o projeto</mark>, sozinho ou em grupo.<small>Liderança, empatia e trabalho em equipe.</small></p>
  </div>
  </div>''',
        f'''  <div class="bv-dupla">
    <section class="bv-secao" aria-labelledby="titulo-trilha">
      <h2 id="titulo-trilha">Do edital à formatura</h2>
      <ol class="bv-trilha" data-bv-trilha>
{itens_trilha}
      </ol>
    </section>
''' + roda_ods() + '''
  </div>''',
        f'''  <section class="bv-secao" aria-labelledby="titulo-onde">
    <h2 id="titulo-onde">Onde acompanhar e tirar dúvidas</h2>
    <div class="bv-onde bv-cel-deslize">
      <div class="bv-tela-mini"><div class="bv-tela-mini__barra">{APP_IC.replace('class="bv-passo-ic"', 'class=""')}App Grupo Anchieta</div><div class="bv-tela-mini__corpo">
        <div><strong>Acompanhe suas horas</strong>{caminho("Tela inicial", "Mais", "Prática Extensionista")}</div>
        <div><strong>Tire dúvidas com o tutor</strong><span class="bv-pequeno">Toque no ícone de casa e depois em {caminho("Sobre a Prática Extensionista", "Fale com o Tutor")}</span></div>
      </div></div>
      <div class="bv-tela-mini"><div class="bv-tela-mini__barra"><i></i><i></i><i></i>Aluno Online</div><div class="bv-tela-mini__corpo">
        <div><strong>Acompanhe suas horas</strong>{caminho("Menu lateral", "Prática Extensionista")}</div>
        <div><strong>Tire dúvidas com o tutor</strong><span class="bv-pequeno">Na mesma tela: {caminho("Sobre a Prática Extensionista", "Fale com o Tutor")}</span></div>
        <a class="bv-link-acao" href="https://ng.anchieta.br/aluno-online" target="_blank" rel="noopener">Abrir o Aluno Online{I("arrow-square-out")}</a>
      </div></div>
    </div>
  </section>''',
        rodape('fim', 'Concluir a Unidade 5'),
    ])
    salvar('u5-beneficios/04-pratica-extensionista.html', pagina('Prática Extensionista', corpo))


if __name__ == '__main__':
    import shutil
    # Pastas da estrutura antiga (6 unidades) saem para não sobrar tópico órfão
    for velha in ('u2-sabados-ao-vivo', 'u3-quem-ja-passou', 'u4-financeiro', 'u5-ajuda', 'u6-beneficios'):
        alvo = os.path.join(RAIZ, velha)
        if os.path.isdir(alvo) and velha not in ('u3-sabados-ao-vivo', 'u4-quem-ja-passou', 'u5-beneficios'):
            shutil.rmtree(alvo)
    for antigo in ('u1-bem-vindo/02-seu-caminho.html',) + tuple(f'u1-bem-vindo/0{n}-{k}-{m}.html' for n, k in ((3, 'video-modalidade'), (4, 'modalidade')) for m in ('presencial', 'hibrido', 'ead')):
        p = os.path.join(RAIZ, antigo)
        if os.path.exists(p):
            os.remove(p)
    u1(); u2(); u3(); u4(); u5()
    print('tópicos gerados')
