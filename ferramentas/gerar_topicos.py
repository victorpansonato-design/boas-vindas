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
</head>
<body class="bv">
<main class="bv-topico">
{corpo}
</main>
<script src="../_compartilhado/bv.js" defer></script>
</body>
</html>
'''


def contexto(unidade, tempo):
    return f'<p class="bv-contexto"><span>{unidade}</span><span class="bv-tempo">{I("clock", "bv-i--sm bv-i--plano")}{tempo}</span></p>'


def abertura(unidade, tempo, titulo, apoio):
    return f'''  <header class="bv-abertura">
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


def linha_tempo(itens, rotulo='Linha do tempo'):
    """itens: (estado, icone, quando, titulo, texto).
    estado indica o momento: 'atual', 'aberta', 'futura', 'meta', 'feito' ou 'passo' (sequência neutra).
    Qualquer outro valor (cores antigas) vira 'passo'."""
    li = []
    for estado, ic, quando, tit, txt in itens:
        estado = estado if estado in ('atual', 'aberta', 'futura', 'meta', 'feito') else 'passo'
        li.append(f'''      <li data-estado="{estado}">
        <span class="bv-linha__quando bv-linha__quando--lado" aria-hidden="true">{quando}</span>
        <span class="bv-linha__no">{I(ic)}</span>
        <div class="bv-linha__cartao"><span class="bv-linha__quando">{quando}</span><h3>{tit}</h3>{f"<p>{txt}</p>" if txt else ""}</div>
      </li>''')
    return f'''    <ol class="bv-linha" aria-label="{rotulo}">
''' + '\n'.join(li) + '\n    </ol>'


def salvar(rel, html):
    html = com_logo_meet(html)
    p = os.path.join(RAIZ, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html)


# Bloco reutilizado: assistente virtual (canal único de atendimento)
def bloco_assistente(titulo_tag='h2'):
    return f'''  <section class="bv-cartao" aria-labelledby="assistente-titulo">
    <div class="bv-pessoa">
      <img src="../_compartilhado/img/assistente-ana.webp" alt="Ilustração da Assistente Virtual do UniAnchieta, com fone de ouvido">
      <div><{titulo_tag} id="assistente-titulo">Assistente Virtual</{titulo_tag}><span>No App Grupo Anchieta e no Aluno Online</span></div>
    </div>
    <div class="bv-com-print">
      <div class="bv-com-print__texto">
        <p>Toque no ícone da assistente, no <strong>canto inferior direito</strong> da tela. Ela resolve a maioria das dúvidas e, quando precisa, chama a equipe de atendimento.</p>
        <p class="bv-pequeno">Equipe de atendimento: segunda a sexta, das 8h às 21h30, e sábado, das 8h às 13h (horário de Brasília).</p>
        <div class="bv-botoes">{link_ext(ALUNO_ONLINE, 'Abrir o Aluno Online')}</div>
      </div>
      {print_app()}
    </div>
  </section>'''


BLOCO_PRESENCIAL = f'''  <section class="bv-cartao bv-cartao--superficie" data-so="presencial hibrido" aria-labelledby="presencial-titulo">
    <div class="bv-cartao__topo"><span class="bv-icone">{I("buildings")}</span><h2 id="presencial-titulo" style="font-size:1.05rem">Prefere falar pessoalmente?</h2></div>
    <p>O atendimento presencial fica no <strong>prédio administrativo, ao lado do HUB</strong>, no campus do UniAnchieta.</p>
  </section>'''


APP_IOS = 'https://apps.apple.com/br/app/grupo-anchieta/id1589456985'
APP_ANDROID = 'https://play.google.com/store/apps/details?id=com.unianchietaensinosuperior&hl=pt_BR'

APP_PASSOS = f'''    <ol class="bv-passos bv-passos--misto">
      <li>{APP_IC}<div><strong>Baixe o App Grupo Anchieta</strong><span>Escolha a loja do seu celular:</span>
        <div class="bv-lojas">
          <a class="bv-loja" href="{APP_IOS}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/apple.png" alt=""><span><small>Baixar na</small>App Store</span></a>
          <a class="bv-loja" href="{APP_ANDROID}" target="_blank" rel="noopener"><img src="../_compartilhado/img/marcas/android.png" alt=""><span><small>Baixar no</small>Google Play</span></a>
        </div></div></li>
      <li><div><strong>Entre com seu RA e sua senha</strong><span>RA é o seu número de matrícula. A senha é a mesma que você usa como aluno.</span></div></li>
      <li><div><strong>Toque em Horários</strong><span>Fica na barra de baixo da tela.</span></div></li>
    </ol>'''

DISCIPLINA_DIGITAL = linha_tempo([
    ('azul', 'book-open-text', 'Passo 1', 'Conteúdo digital', 'O material da unidade, para ler no celular ou no computador.'),
    ('coral', 'play-circle', 'Passo 2', 'Com a palavra, o professor!', 'Vídeo curto do professor apresentando a unidade.'),
    ('verde', 'list-checks', 'Passo 3', 'Agora é com você!', 'Questões que valem nota. Cada uma tem prazo.'),
    ('ciano', 'video-camera', 'Ao vivo', 'Ponto a Ponto', 'Aula pelo Google Meet com o professor. Fica gravada.'),
    ('amarelo', 'exam', 'Final', 'Revisão e prova', '"Ficou claro?!" para revisar e a prova no fim da disciplina.'),
], 'Trilha de uma disciplina digital')


def aba(grupo, abas):
    botoes = ''.join(f'<button role="tab" id="aba-{i}" aria-controls="p-{i}">{t}</button>' for i, t, _ in abas)
    paineis = '\n'.join(f'    <div class="bv-abas__painel" role="tabpanel" id="p-{i}" aria-labelledby="aba-{i}"{" hidden" if n else ""}>\n{c}\n    </div>' for n, (i, t, c) in enumerate(abas))
    return f'''  <section class="bv-abas" data-bv-abas="{grupo}" aria-label="Detalhes">
    <div class="bv-abas__lista" role="tablist">{botoes}</div>
{paineis}
  </section>'''


INICIO_AULAS = f'''  <div class="bv-aviso bv-aviso--atencao">
    {I("calendar-check")}
    <p>Começando pelo 1º período? Suas aulas começam em <strong>01/02/2027</strong>. Se você veio de transferência ou está voltando a estudar num período mais avançado, começa em <strong>02/02/2027</strong>. Provas, feriados e prazos estão no <a href="{CALENDARIO}" target="_blank" rel="noopener">Calendário Acadêmico</a>.</p>
  </div>'''

# =====================================================================================
# UNIDADE 1
# =====================================================================================
def u1():
    # 1. Vídeo da coordenadora: só o vídeo, como no AVA
    salvar('u1-bem-vindo/01-mensagem-coordenadora.html', pagina('Mensagem da coordenadora geral', so_video('Mensagem da coordenadora geral')))
    # Roteiro aprovado do vídeo (vai para o Marketing; a legenda/transcrição fica no player do Panda Video)

    # 2. Seu caminho até a primeira aula
    corpo = '\n\n'.join([
        abertura('Unidade 1', '1 min', 'Seu caminho até a primeira aula', 'Seis paradas curtas. Cada uma abre quando você conclui a anterior.'),
        linha_tempo([
            ('atual', 'hand-heart', 'Você está aqui', 'Bem-vindo(a) ao UniAnchieta', 'A mensagem da coordenadora geral e como funciona a sua modalidade.'),
            ('aberta', 'video-camera', 'Aberta agora', 'Sábados ao vivo', 'Encontros com especialistas pelo Google Meet, a partir de 28/11.'),
            ('futura', 'microphone', 'Depois da Unidade 1', 'Quem já passou por aqui', 'Veteranos contam como foi o começo deles.'),
            ('futura', 'receipt', 'Depois da Unidade 3', 'Seu financeiro sem surpresas', 'Boletos, descontos, reajuste e atendimento.'),
            ('futura', 'headset', 'Depois da Unidade 4', 'Onde pedir ajuda', 'A Assistente Virtual e o caminho certo para cada caso.'),
            ('futura', 'gift', 'Depois da Unidade 5', 'Seus benefícios', 'Documentos, descontos, cursos gratuitos e Prática Extensionista.'),
            ('meta', 'graduation-cap', '01/02 ou 02/02/2027', 'Primeira aula', 'Calouros do 1º período começam em 01/02. Transferência e retorno, em 02/02.'),
        ], 'Seu caminho até a primeira aula'),
        rodape('u1t3', 'Próximo: Sua modalidade em 1 minuto'),
    ])
    salvar('u1-bem-vindo/02-seu-caminho.html', pagina('Seu caminho até a primeira aula', corpo))

    # 3. Vídeo da modalidade (um por modalidade): só o vídeo
    for m, nome in (('presencial', 'o presencial'), ('hibrido', 'o híbrido'), ('ead', 'o EAD')):
        salvar(f'u1-bem-vindo/03-video-modalidade-{m}.html', pagina(f'{nome[2:].capitalize() if m != "ead" else "EAD"} em 1 minuto', so_video(f'Vídeo sobre {nome}')))

    app = acao('Faça agora', 'Instale o App Grupo Anchieta', 'É nele que você vê seus horários, as cobranças e fala com a Assistente Virtual.', APP_PASSOS)

    # 4. Como funciona: Presencial
    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o presencial', 'Aulas no UniAnchieta de segunda a sexta e algumas disciplinas digitais, feitas aqui no AVA (o ambiente on-line das suas disciplinas).'),
        f'''  <section class="bv-secao" aria-labelledby="horarios">
    <header><h2 id="horarios">Horários de aula</h2><p class="bv-pequeno">De segunda a sexta. O turno e os dias dependem da sua grade curricular e da sua turma.</p></header>
    <div class="bv-grade bv-grade--2">
      <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("sun")}</span><div><h3>Diurno</h3><p class="bv-pequeno">das 8h às 11h30</p></div></div></div>
      <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("moon")}</span><div><h3>Noturno</h3><p class="bv-pequeno">das 19h10 às 22h40</p></div></div></div>
    </div>
  </section>''',
        app,
        aba('modalidade-presencial', [
            ('presenca', 'Presença', f'''      <div class="bv-aviso">{I("user-check")}<p>Para ser aprovado, você precisa de pelo menos <strong>75% de presença</strong> nas disciplinas presenciais e remotas (aulas ao vivo pelo Google Meet). As disciplinas digitais não têm controle de frequência.</p></div>'''),
            ('avaliacoes', 'Avaliações', f'''      <div class="bv-grade bv-grade--2">
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("chalkboard-teacher")}</span><h3>Disciplinas presenciais</h3></div><p>Provas e trabalhos em sala, nas datas que o professor informar.</p></div>
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("laptop")}</span><h3>Disciplinas digitais</h3></div><p>Prova on-line, aqui no AVA, no período do Calendário Acadêmico. Você tem <strong>três tentativas</strong> e vale a maior nota.</p><p class="bv-pequeno">O aviso da prova chega pelo e-mail do AVA.</p></div>
      </div>'''),
            ('digital', 'Disciplinas digitais', DISCIPLINA_DIGITAL),
        ]),
        INICIO_AULAS,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/04-modalidade-presencial.html', pagina('Como funciona sua modalidade: presencial', corpo))

    # 4. Como funciona: Híbrido
    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o híbrido', 'Você estuda de casa durante a semana e vai aos encontros presenciais conforme a opção escolhida na sua matrícula.'),
        f'''  <div class="bv-grade bv-grade--2">
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("house-line")}</span><h3>Durante a semana, de casa</h3></div><p>Conteúdos, vídeos e atividades ficam aqui no AVA. Você estuda no horário que der, respeitando os prazos.</p></div>
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("buildings")}</span><h3>Encontros presenciais</h3></div><p>Os dias seguem a opção que você escolheu na matrícula. {pend("Confira seus encontros no App Grupo Anchieta, em Horários.", "Os encontros do híbrido aparecem em Horários no app?")}</p></div>
  </div>''',
        f'''  <div class="bv-aviso bv-aviso--atencao">{I("warning-circle")}<p><strong>Os encontros presenciais fazem parte do curso.</strong> Organize trabalho, família e transporte antes de as aulas começarem.</p></div>''',
        app,
        aba('modalidade-hibrido', [
            ('avaliacoes', 'Avaliações', f'''      <div class="bv-grade bv-grade--2">
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("buildings")}</span><h3>Nos encontros presenciais</h3></div><p>{pend("Provas e trabalhos nos encontros, nas datas do Calendário Acadêmico.", "Como são as avaliações presenciais do híbrido")}</p></div>
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("laptop")}</span><h3>Disciplinas digitais</h3></div><p>Prova on-line, aqui no AVA, no período do Calendário Acadêmico. Você tem <strong>três tentativas</strong> e vale a maior nota.</p><p class="bv-pequeno">O aviso da prova chega pelo e-mail do AVA.</p></div>
      </div>'''),
            ('digital', 'Disciplinas digitais', DISCIPLINA_DIGITAL),
        ]),
        INICIO_AULAS,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/04-modalidade-hibrido.html', pagina('Como funciona sua modalidade: híbrido', corpo))

    # 4. Como funciona: EAD
    app_ead = acao('Faça agora', 'Instale o App Grupo Anchieta', 'É nele que você acompanha as cobranças e fala com a Assistente Virtual.', APP_PASSOS.replace('<strong>Toque em Horários</strong><span>Fica na barra de baixo da tela.</span>', '<strong>Explore a tela inicial</strong><span>Cobranças a Pagar e Contratos ficam logo ali. A assistente fica no canto inferior direito.</span>'))
    corpo = '\n\n'.join([
        abertura('Unidade 1', '3 min', 'Como funciona o EAD', 'Seu curso é totalmente a distância: você estuda aqui no AVA (o ambiente on-line das suas disciplinas), no seu ritmo e com prazos. As provas são presenciais, na sede ou no seu polo.'),
        f'''  <div class="bv-grade bv-grade--2">
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("clock")}</span><h3>No seu horário</h3></div><p>Conteúdos, vídeos e atividades ficam aqui no AVA. Dá para estudar pelo celular, em blocos curtos.</p></div>
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("video-camera")}</span><h3>Aulas ao vivo</h3></div><p>O professor dá aulas pelo Google Meet. Se não puder assistir, a gravação fica disponível.</p></div>
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("chat-circle-dots")}</span><h3>Tutor On-line</h3></div><p>Corrige atividades e tira dúvidas em até 48 horas, sem contar fins de semana e feriados.</p></div>
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("map-pin")}</span><h3>Provas presenciais</h3></div><p>Na sede do UniAnchieta ou no seu polo, nas datas do Calendário Acadêmico.</p></div>
  </div>''',
        app_ead,
        aba('modalidade-ead', [
            ('avaliacoes', 'Avaliações', f'''      <div class="bv-grade bv-grade--2">
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("list-checks")}</span><h3>Ao longo da disciplina</h3></div><p>Atividades on-line que valem nota, como "Agora é com você!" e "Ficou claro?!". Cada uma tem prazo.</p></div>
        <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("exam")}</span><h3>Prova final</h3></div><p>Presencial, na sede do UniAnchieta ou no seu polo, nas datas do Calendário Acadêmico.</p></div>
      </div>'''),
            ('digital', 'Como é uma disciplina', DISCIPLINA_DIGITAL),
        ]),
        INICIO_AULAS,
        rodape('fim', 'Concluir a Unidade 1'),
    ])
    salvar('u1-bem-vindo/04-modalidade-ead.html', pagina('Como funciona sua modalidade: EAD', corpo))


# =====================================================================================
# UNIDADE 2
# =====================================================================================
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


def u2():
    corpo = '\n\n'.join([
        heroi('heroi-u2-sabados.webp', 'Unidade 2', 'Ao vivo', 'Sábados ao vivo', 'Encontros de 1 hora com especialistas do UniAnchieta, pelo Google Meet. Todo sábado, até a primeira aula.'),
        f'''  <section class="bv-secao" aria-labelledby="titulo-programacao">
    <header><h2 id="titulo-programacao">Programação</h2><p class="bv-pequeno">O botão do Meet é liberado 10 minutos antes do início.</p></header>
    <div class="bv-trilho-cartoes" style="--bv-colunas:2">
      <div class="bv-trilho-cartoes__lista" role="list" data-bv-agenda="encontros"></div>
    </div>
  </section>''',
        lista([
            ('clock', '1 hora de conversa', 'Com espaço para perguntas no chat.', '', ''),
            ('video-camera', 'Pelo Google Meet', 'Com o seu e-mail do UniAnchieta. Veja como entrar no próximo tópico.', '', ''),
            ('film-strip', 'Não pode ir?', 'A gravação fica disponível aqui depois do encontro.', '', ''),
        ]),
        f'''  <!-- Dados da agenda. Datas no horário de Brasília (-03:00).
       horarioDefinido:false enquanto o horário não for decidido (o botão de agenda some e a contagem mostra só os dias).
       Quando houver link do Meet, preencha "meet". Depois do encontro, preencha "gravacao". -->
  <script type="application/json" id="encontros">
  {ENCONTROS}
  </script>''',
        rodape('u2t2', 'Próximo: Como entrar no Google Meet'),
    ])
    salvar('u2-sabados-ao-vivo/01-programacao.html', pagina('Programação dos sábados', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 2', '2 min', 'Como entrar no Google Meet', 'Faça o teste antes de sábado. Leva 2 minutos e evita sufoco na hora do encontro.'),
        f'''  <section class="bv-cartao" aria-labelledby="titulo-login">
    <div class="bv-cartao__topo"><img class="bv-marca" src="../_compartilhado/img/marcas/google.svg" alt="Google"><h2 id="titulo-login" style="font-size:1.05rem">Use sua conta do UniAnchieta</h2></div>
    <div class="bv-copiavel"><span class="bv-valor">seuRA@escolas.anchieta.br</span><button type="button" class="bv-copiar" data-bv-copiar="@escolas.anchieta.br">{I("copy")}Copiar final</button></div>
    <p class="bv-pequeno">RA é o seu número de matrícula. Exemplo: <strong>1234567@escolas.anchieta.br</strong>. A senha é a mesma do Portal do Aluno.</p>
  </section>''',
        aba('meet', [
            ('celular', 'Pelo celular', f'''      <ol class="bv-passos">
        <li><div><strong>Instale o app Google Meet</strong><span>Procure por Google Meet na Play Store (Android) ou na App Store (iPhone).</span></div></li>
        <li><div><strong>Adicione a conta do UniAnchieta</strong><span>Na primeira vez, toque na sua foto, no canto de cima, e em "Adicionar conta". Use o e-mail e a senha acima.</span></div></li>
        <li><div><strong>No sábado, toque em "Entrar no Meet"</strong><span>O botão fica na programação e abre 10 minutos antes do início.</span></div></li>
      </ol>'''),
            ('computador', 'Pelo computador', f'''      <ol class="bv-passos">
        <li><div><strong>Abra o navegador</strong><span>Chrome, Edge, Firefox ou Safari. Acesse <a href="https://meet.google.com" target="_blank" rel="noopener">meet.google.com</a>.</span></div></li>
        <li><div><strong>Entre com a conta do UniAnchieta</strong><span>Na primeira vez, clique na sua foto, no canto superior direito, e em "Adicionar conta".</span></div></li>
        <li><div><strong>No sábado, clique em "Entrar no Meet"</strong><span>O botão fica na programação e abre 10 minutos antes do início.</span></div></li>
      </ol>'''),
        ]),
        f'''  <section class="bv-secao" aria-labelledby="titulo-sabado">
    <header><h2 id="titulo-sabado">Do teste ao encontro</h2></header>
''' + linha_tempo([
            ('azul', 'download-simple', 'Antes de sábado', 'Faça o teste', 'Instale o Google Meet ou abra no navegador e entre com seu e-mail @escolas.anchieta.br.'),
            ('amarelo', 'calendar-dots', 'Na véspera', 'Prepare-se', 'Adicione o encontro à sua agenda pela programação e separe um fone de ouvido.'),
            ('verde', 'video-camera', 'No sábado, 10 min antes', 'Entre na sala', 'O botão "Entrar no Meet" é liberado na programação.'),
            ('coral', 'chats-circle', 'Durante o encontro', 'Participe', 'Mande suas perguntas no chat. A câmera é opcional.'),
            ('ciano', 'film-strip', 'Depois', 'Reveja quando quiser', 'A gravação fica disponível na programação.'),
        ], 'Do teste ao encontro') + '\n  </section>',
        f'''  <details class="bv-sanfona">
    <summary>{I("question")}Não consegui entrar. E agora?</summary>
    <div class="bv-sanfona__corpo">
      <p>Confira se o e-mail termina em <strong>@escolas.anchieta.br</strong> (e não @gmail.com).</p>
      <p>Se a senha não funcionar, fale com a <strong>Assistente Virtual</strong> no App Grupo Anchieta ou no Aluno Online, pelo ícone no canto inferior direito.</p>
      <div class="bv-botoes">{link_ext(ALUNO_ONLINE, 'Abrir o Aluno Online', 'bv-botao bv-botao--sec')}</div>
    </div>
  </details>''',
        rodape('fim', 'Concluir a Unidade 2'),
    ])
    salvar('u2-sabados-ao-vivo/02-como-entrar-no-meet.html', pagina('Como entrar no Google Meet', corpo))


# =====================================================================================
# UNIDADE 3 (dados dos veteranos são fictícios até a gravação do podcast)
# =====================================================================================
def u3():
    # Cortes do podcast: só o vídeo, como no AVA (nomes dos veteranos entram no próprio vídeo)
    cortes = [(1, '01-trabalhar-e-estudar.html', 'Trabalhar e estudar'), (2, '02-nova-rotina.html', 'O começo de uma nova rotina'),
              (3, '03-primeira-da-familia.html', 'A primeira pessoa da família'), (4, '04-encontrando-minha-turma.html', 'Encontrando minha turma')]
    for n, arq, titulo in cortes:
        salvar('u3-quem-ja-passou/' + arq, pagina(titulo, so_video(f'Corte do podcast: {titulo}', f'poster-u3-corte{n}.webp')))

    corpo = '\n\n'.join([
        abertura('Unidade 3', '2 min', 'O que os veteranos ensinam', 'O que funcionou para quem já passou por esse começo, do primeiro dia ao fim do semestre.'),
        f'''  <div class="bv-aviso">{I("heart")}<p>Quase todo mundo sente alguma dúvida no começo. Isso não quer dizer que você não vai conseguir. Quer dizer que você está começando.</p></div>''',
        linha_tempo([
            ('azul', 'house-line', 'Antes da primeira aula', 'Combine em casa', 'Conte a quem mora com você os dias e horários em que vai estudar e escolha um cantinho fixo. Pode ser a mesa da cozinha.'),
            ('coral', 'clock', 'Toda semana', 'Horários fixos', 'Estudar um pouco todo dia rende mais do que tentar compensar no fim de semana.'),
            ('ciano', 'device-mobile', 'Nos intervalos', 'O celular a seu favor', 'Ônibus, almoço, fila: o AVA funciona bem na tela pequena.'),
            ('verde', 'chats-circle', 'Na primeira semana', 'Pergunte cedo', 'É normal se sentir perdido(a) com tantas novidades. Nenhuma dúvida é boba.'),
            ('rosa', 'users-three', 'No primeiro mês', 'Encontre sua turma', 'Diga oi no chat das aulas ao vivo, comente nos fóruns e veja quem está com você em "Pessoas".'),
            ('amarelo', 'trophy', 'A cada disciplina concluída', 'Comemore', 'Conte para quem torce por você. Cada etapa é uma conquista da família inteira.'),
        ], 'O que os veteranos ensinam'),
        rodape('fim', 'Concluir a Unidade 3'),
    ])
    salvar('u3-quem-ja-passou/05-o-que-os-veteranos-ensinam.html', pagina('O que os veteranos ensinam', corpo))


# =====================================================================================
# UNIDADE 4
# =====================================================================================
ATENDIMENTO_HORARIO = 'Equipe de atendimento: segunda a sexta, das 8h às 21h30, e sábado, das 8h às 13h (horário de Brasília).'


def u4():
    corpo = '\n\n'.join([
        heroi('heroi-u4-financeiro.webp', 'Unidade 4', '1 min', 'Seu financeiro sem surpresas', 'Onde ver seus boletos, o que muda no reajuste e com quem falar.'),
        f'''  <section class="bv-seletor" data-bv-seletor aria-labelledby="titulo-assunto">
    <h2 id="titulo-assunto">O que você quer saber?</h2>
    <div class="bv-grade bv-grade--2">
      <button type="button" class="bv-cartao" data-alvo="r-boletos"><div class="bv-cartao__topo"><span class="bv-icone">{I("receipt")}</span><div><h3>Boletos</h3><p class="bv-pequeno">Valores, vencimento e pagamento</p></div></div></button>
      <button type="button" class="bv-cartao" data-alvo="r-descontos"><div class="bv-cartao__topo"><span class="bv-icone">{I("tag")}</span><div><h3>Bolsas e descontos</h3><p class="bv-pequeno">Onde ver as condições</p></div></div></button>
      <button type="button" class="bv-cartao" data-alvo="r-reajuste"><div class="bv-cartao__topo"><span class="bv-icone">{I("calendar-check")}</span><div><h3>Reajuste</h3><p class="bv-pequeno">Quando o valor muda</p></div></div></button>
      <button type="button" class="bv-cartao" data-alvo="r-atendimento"><div class="bv-cartao__topo"><span class="bv-icone">{I("headset")}</span><div><h3>Atendimento</h3><p class="bv-pequeno">Com quem falar</p></div></div></button>
    </div>
    <div class="bv-seletor__resposta bv-cartao bv-cartao--superficie" id="r-boletos" hidden>
      <h3>Boletos</h3>
      <p>No App Grupo Anchieta, ficam em {caminho("Cobranças a Pagar")}, na tela inicial. No Aluno Online, em {caminho("Cobranças e Boletos")}. Lá você vê valores e vencimentos, paga e pode mudar o dia de vencimento padrão.</p>
      <div class="bv-botoes">{link_ext(ALUNO_ONLINE, 'Abrir o Aluno Online')}</div>
    </div>
    <div class="bv-seletor__resposta bv-cartao bv-cartao--superficie" id="r-descontos" hidden>
      <h3>Bolsas e descontos</h3>
      <p>As condições da sua bolsa ou do seu desconto estão no seu contrato. No app, toque em {caminho("Contratos")}, na tela inicial.</p>
      <div class="bv-botoes">{link_ext(CONTRATOS, 'Ver meu contrato')}</div>
    </div>
    <div class="bv-seletor__resposta bv-cartao bv-cartao--superficie" id="r-reajuste" hidden>
      <h3>Reajuste</h3>
      <p>O valor é reajustado <strong>uma vez por ano, sempre em janeiro</strong>, em todas as modalidades. O índice e as condições estão no seu contrato.</p>
      <div class="bv-botoes">{link_ext(CONTRATOS, 'Ver meu contrato')}</div>
    </div>
    <div class="bv-seletor__resposta bv-cartao bv-cartao--superficie" id="r-atendimento" hidden>
      <h3>Atendimento</h3>
      <div class="bv-com-print">
        <div class="bv-com-print__texto">
          <p>Fale com a <strong>Assistente Virtual</strong> no App Grupo Anchieta ou no Aluno Online, pelo ícone no canto inferior direito. Se precisar, ela chama a equipe de atendimento.</p>
          <p class="bv-pequeno">{ATENDIMENTO_HORARIO}</p>
        </div>
        {print_app()}
      </div>
    </div>
  </section>''',
        f'''  <div class="bv-aviso">{I("identification-card")}<p>Tenha seu <strong>RA</strong> (número de matrícula) e seu <strong>CPF</strong> por perto ao pedir atendimento.</p></div>''',
        rodape('u4t2', 'Próximo: Como pagar seu boleto'),
    ])
    salvar('u4-financeiro/01-financeiro-em-1-minuto.html', pagina('Seu financeiro em 1 minuto', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 4', '1 min', 'Como pagar seu boleto', 'O caminho é o mesmo no App Grupo Anchieta e no Aluno Online.'),
        f'''  <ol class="bv-passos bv-passos--misto">
    <li>{APP_IC}<div><strong>Abra o App Grupo Anchieta</strong><span>Ou o Aluno Online, no computador. Entre com seu RA e sua senha.</span></div></li>
    <li>{COB_IC}<div><strong>Toque em Cobranças a Pagar</strong><span>Fica na tela inicial do app. No Aluno Online, o nome é Cobranças e Boletos.</span></div></li>
    <li><div><strong>Escolha a parcela e pague</strong><span>Com Pix ou com o código de barras do boleto, no app do seu banco.</span></div></li>
  </ol>''',
        f'''  <div class="bv-grade bv-grade--2">
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("qr-code")}</span><div><h3>Pix</h3><p class="bv-pequeno">Reconhecido no mesmo dia</p></div></div></div>
    <div class="bv-cartao"><div class="bv-cartao__topo"><span class="bv-icone">{I("barcode")}</span><div><h3>Boleto</h3><p class="bv-pequeno">Reconhecido em até 2 dias úteis</p></div></div></div>
  </div>''',
        f'''  <div class="bv-aviso">{I("calendar-dots")}<p><strong>Prefere outro dia de vencimento?</strong> Em Cobranças a Pagar (no app) ou Cobranças e Boletos (no Aluno Online) você pode mudar o vencimento padrão.</p></div>''',
        acao('Faça agora', 'Confira seu próximo boleto', 'Leva menos de um minuto e você já sabe o valor e a data.', f'    <div class="bv-botoes">{link_ext(ALUNO_ONLINE, "Abrir o Aluno Online")}</div>'),
        rodape('u4t3', 'Próximo: Precisa conversar sobre um pagamento?'),
    ])
    salvar('u4-financeiro/02-como-pagar.html', pagina('Como pagar seu boleto', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 4', '1 min', 'Precisa conversar sobre um pagamento?', 'Imprevisto acontece. Quanto antes você falar com a gente, mais fácil encontrar uma saída.'),
        bloco_assistente(),
        BLOCO_PRESENCIAL,
        f'''  <div class="bv-aviso">{I("identification-card")}<p>Tenha seu <strong>RA</strong> (número de matrícula) e seu <strong>CPF</strong> por perto ao pedir atendimento.</p></div>''',
        f'''  <p class="bv-pequeno">Já falou com o atendimento e não resolveu? A <a href="{OUVIDORIA}" target="_blank" rel="noopener">Ouvidoria</a> acompanha o seu caso.</p>''',
        rodape('fim', 'Concluir a Unidade 4'),
    ])
    salvar('u4-financeiro/03-negociacao.html', pagina('Precisa conversar sobre um pagamento?', corpo))


# =====================================================================================
# UNIDADE 5
# =====================================================================================
def u5():
    corpo = '\n\n'.join([
        heroi('heroi-u5-ajuda.webp', 'Unidade 5', '1 min', 'Você tem com quem contar', 'Quase tudo se resolve num lugar só. Para alguns casos, existe um caminho específico.'),
        bloco_assistente(),
        BLOCO_PRESENCIAL,
        f'''  <section class="bv-secao" aria-labelledby="titulo-casos">
    <header><h2 id="titulo-casos">Casos específicos</h2></header>
''' + lista([
            ('book-open-text', 'Dúvida sobre conteúdo ou atividade', 'Fale com o professor. Nas disciplinas digitais, mande mensagem ao Tutor On-line pelo AVA: ele responde em até 48 horas, sem contar fins de semana e feriados.', '', ''),
            ('file-text', 'Documentos e declarações', 'Peça e acompanhe em Solicitação de serviços, no Aluno Online.', f'<a class="bv-link-acao" href="{SOLICITACOES}" target="_blank" rel="noopener">Abrir{I("arrow-square-out")}</a>', ''),
            ('megaphone', 'Já tentei e não resolveram', 'A Ouvidoria acompanha casos que já passaram pelo atendimento. No app, fica no alto da tela inicial. Tenha o número do protocolo.', f'<a class="bv-link-acao" href="{OUVIDORIA}" target="_blank" rel="noopener">Abrir{I("arrow-square-out")}</a>', ''),
            ('laptop', 'Dúvida sobre como usar o AVA', 'Veja as perguntas frequentes em "Dúvidas sobre o AVA", no menu da página inicial.', '<a class="bv-link-acao" href="https://ava.anchieta.br/d2l/lms/faq/view_faq.d2l?ou=6673" target="_blank" rel="noopener">Abrir' + I("arrow-square-out") + '</a>', ''),
        ]) + '\n  </section>',
        rodape('u5t2', 'Próximo: Tenha o app no celular'),
    ])
    salvar('u5-ajuda/01-canal-certo.html', pagina('Encontre o canal certo', corpo))

    corpo = '\n\n'.join([
        abertura('Unidade 5', '2 min', 'Tenha o App Grupo Anchieta no celular', 'Horários, boletos, atendimento e Prática Extensionista: o dia a dia da faculdade cabe no app.').replace('<header class="bv-abertura">', '<header class="bv-abertura">\n    <img class="bv-app-ic" src="../_compartilhado/img/app-grupo-anchieta.png" alt="Ícone do App Grupo Anchieta">'),
        f'''  <section class="bv-secao" aria-labelledby="titulo-app">
    <header><h2 id="titulo-app">O que você encontra nele</h2></header>
''' + lista([
            ('clock', 'Horários', 'Suas aulas da semana. Fica na barra de baixo da tela.', '', ''),
            ('receipt', 'Cobranças a Pagar', 'Valores, vencimentos e pagamento. Fica na tela inicial, ao lado de Contratos.', '', ''),
            ('headset', 'Assistente Virtual', 'Atendimento para todas as dúvidas. Fica no canto inferior direito.', '', ''),
            ('hand-heart', 'Prática Extensionista', f'Seus projetos e horas. Fica em {caminho("Mais", "Prática Extensionista")}.', '', ''),
            ('megaphone', 'Ouvidoria', 'Para quando o atendimento não resolveu. Fica no alto da tela inicial.', '', ''),
        ]) + '\n  </section>',
        acao('Faça agora', 'Deixe o app pronto', 'Leva 2 minutos.', APP_PASSOS.replace('<li><div><strong>Toque em Horários</strong><span>Fica na barra de baixo da tela.</span></div></li>\n', '')),
        f'''  <p class="bv-pequeno">Prefere o computador? Tudo isso também está no <a href="{ALUNO_ONLINE}" target="_blank" rel="noopener">Aluno Online</a>.</p>''',
        rodape('fim', 'Concluir a Unidade 5'),
    ])
    salvar('u5-ajuda/02-app-grupo-anchieta.html', pagina('Tenha o app no celular', corpo))


# =====================================================================================
# UNIDADE 6
# =====================================================================================
def cartao_marca(logo, alt, titulo, sub, texto, classe_logo='bv-marca bv-marca--quadrada'):
    return f'''        <div class="bv-cartao" role="listitem">
          <div class="bv-cartao__topo"><img class="{classe_logo}" src="../_compartilhado/img/marcas/{logo}" alt="{alt}"><div><h3>{titulo}</h3><p class="bv-pequeno">{sub}</p></div></div>
          <p>{texto}</p>
        </div>'''


CURSOS_IA = [
    ('vendedores', 'Vendedores', 'Prospecção, propostas e relacionamento com o cliente usando IA.'),
    ('professores', 'Professores', 'Planejamento de aulas, materiais didáticos e avaliação com IA.'),
    ('contadores', 'Contadores', 'Automação de rotinas contábeis e fiscais e apoio à auditoria.'),
    ('assistentes', 'Assistentes', 'Agendas, e-mails, documentos e apresentações com ajuda da IA.'),
    ('administradores', 'Administradores', 'Rotinas, relatórios e decisões de gestão apoiadas por IA.'),
]


def u6():
    corpo = '\n\n'.join([
        heroi('heroi-u6-beneficios.webp', 'Unidade 6', '2 min', 'Aproveite sua vida universitária', 'Comprovante, carteirinha, descontos e cursos: tudo o que vem junto com a sua matrícula.'),
        f'''  <section class="bv-cartao bv-cartao--escuro" aria-labelledby="titulo-meus">
    <div class="bv-cartao__topo"><span class="bv-icone">{I("gift")}</span><h2 id="titulo-meus" style="font-size:1.15rem">Meus benefícios: tudo num lugar só</h2></div>
    <p>Na página Meus benefícios, no Aluno Online, você tira o atestado de matrícula, abre a carteirinha digital e ativa os descontos para estudantes.</p>
    <div class="bv-botoes">{link_ext(BENEFICIOS, 'Abrir Meus benefícios', 'bv-botao bv-botao--sec')}</div>
  </section>''',
        lista([
            ('file-text', 'Atestado de matrícula', 'Sai na hora, em PDF. Fica no botão "Atestado de matrícula", no alto da página.', '', ''),
            ('identification-card', 'Carteirinha digital', 'Sua identificação de estudante, pronta para mostrar no celular. Fica no botão "Carteirinha digital".', '', ''),
        ]),
        f'''  <section class="bv-secao" aria-labelledby="titulo-emails">
    <header><h2 id="titulo-emails">Seus acessos institucionais</h2><p class="bv-pequeno">Os dois começam com o seu RA e já estão incluídos para alunos ativos.</p></header>
    <div class="bv-grade bv-grade--2">
      <div class="bv-cartao">
        <div class="bv-cartao__topo"><img class="bv-marca" src="../_compartilhado/img/marcas/google.svg" alt="Google"><h3>E-mail e Google Meet</h3></div>
        <div class="bv-copiavel"><span class="bv-valor">RA@escolas.anchieta.br</span><button type="button" class="bv-copiar" data-bv-copiar="@escolas.anchieta.br">{I("copy")}Copiar final</button></div>
        <p class="bv-pequeno">Mensagens acadêmicas e aulas ao vivo. Senha: a mesma do Portal do Aluno.</p>
      </div>
      <div class="bv-cartao">
        <div class="bv-cartao__topo"><img class="bv-marca" src="../_compartilhado/img/marcas/microsoft.png" alt="Microsoft"><h3>Microsoft 365</h3></div>
        <div class="bv-copiavel"><span class="bv-valor">RA@edu.anchieta.br</span><button type="button" class="bv-copiar" data-bv-copiar="@edu.anchieta.br">{I("copy")}Copiar final</button></div>
        <p class="bv-pequeno">Word, Excel, PowerPoint e OneDrive. Senha: a mesma do AVA.</p>
      </div>
    </div>
  </section>''',
        rodape('u6t2', 'Próximo: Descontos e ferramentas'),
    ])
    salvar('u6-beneficios/01-documentos.html', pagina('Seus documentos e a carteirinha', corpo))

    estudo = '\n'.join([
        cartao_marca('microsoft-icone.png', 'Microsoft', 'Microsoft 365', 'Incluído', 'Word, Excel, PowerPoint e OneDrive com o seu e-mail @edu.anchieta.br.'),
        cartao_marca('notion.svg', 'Notion', 'Notion', 'Com e-mail institucional', 'Organize anotações, tarefas e trabalhos em grupo. Ative com o seu e-mail do UniAnchieta.'),
        cartao_marca('figma.svg', 'Figma', 'Figma', 'Plano educacional', 'Crie designs e protótipos. O Figma aceita o seu e-mail do UniAnchieta.'),
    ])
    lazer = '\n'.join([
        cartao_marca('spotify.svg', 'Spotify', 'Spotify Premium Universitário', 'Plano com desconto', 'Música sem anúncios e downloads para ouvir off-line.'),
        cartao_marca('youtube.png', 'YouTube', 'YouTube Premium Estudante', 'Plano com desconto', 'Vídeos sem anúncios, reprodução em segundo plano e YouTube Music.'),
    ])
    corpo = '\n\n'.join([
        abertura('Unidade 6', '1 min', 'Descontos e ferramentas para estudante', 'Ser estudante do UniAnchieta abre portas. Ative cada serviço direto no site dele.'),
        f'''  <div class="bv-aviso">{I("info")}<p>Quando um serviço pedir e-mail acadêmico, use o seu <strong>RA@escolas.anchieta.br</strong>.</p></div>''',
        aba('descontos', [
            ('estudo', 'Para estudar', f'      <div class="bv-trilho-cartoes" style="--bv-colunas:3"><div class="bv-trilho-cartoes__lista" role="list">\n{estudo}\n      </div></div>'),
            ('lazer', 'Música e vídeo', f'      <div class="bv-grade bv-grade--2" role="list">\n{lazer}\n      </div>'),
            ('vi', 'Vi Vantagem', f'''      <div class="bv-cartao">
        <div class="bv-cartao__topo"><span class="bv-icone">{I("tag")}</span><div><h3>Vi Vantagem</h3><p class="bv-pequeno">Cupons de desconto</p></div></div>
        <p>Benefícios de empresas parceiras para alunos do UniAnchieta, com cupons de desconto. O acesso é pela página Meus benefícios.</p>
      </div>'''),
        ]),
        f'''  <div class="bv-botoes">{link_ext(BENEFICIOS, 'Ver todos em Meus benefícios', 'bv-botao bv-botao--sec')}</div>''',
        rodape('u6t3', 'Próximo: Cursos gratuitos e horas complementares'),
    ])
    salvar('u6-beneficios/02-descontos.html', pagina('Descontos e ferramentas', corpo))

    cursos = '\n'.join(f'''        <a class="bv-cartao bv-cartao--capa" role="listitem" href="https://anchieta.br/aperfeicoamento/inteligencia-artificial-para-{slug}/" target="_blank" rel="noopener">
          <span class="bv-cartao__capa"><img data-bv-arte src="../_compartilhado/img/curso-ia-{slug}.webp" alt="" loading="lazy"></span>
          <span class="bv-chip bv-chip--ok" style="justify-self:start">Gratuito</span>
          <h3>Inteligência Artificial para {nome}</h3>
          <p>{desc}</p>
          <p class="bv-pequeno">60 horas, 100% on-line, com certificado de extensão</p>
          <span class="bv-link-acao">Ver o curso{I("arrow-square-out")}</span>
        </a>''' for slug, nome, desc in CURSOS_IA)
    corpo = '\n\n'.join([
        abertura('Unidade 6', '2 min', 'Aprenda mais e some horas para a formatura', 'Cursos gratuitos e oficinas que contam como horas complementares (atividades extras que fazem parte do curso).'),
        f'''  <section class="bv-secao" aria-labelledby="titulo-cursos">
    <header><h2 id="titulo-cursos">Cursos gratuitos de inteligência artificial</h2><p class="bv-pequeno">On-line, no seu ritmo, sem horário fixo. Escolha o da sua área.</p></header>
    <div class="bv-trilho-cartoes" style="--bv-colunas:2">
      <div class="bv-trilho-cartoes__lista" role="list">
{cursos}
      </div>
    </div>
  </section>''',
        f'''  <section class="bv-cartao bv-cartao--escuro" aria-labelledby="titulo-english">
    <div class="bv-cartao__topo"><span class="bv-icone">{I("chats-circle")}</span><div><h2 id="titulo-english" style="font-size:1.1rem">Oficinas The English Lab</h2><p class="bv-pequeno" style="color:rgba(255,255,255,.8)">5 horas complementares por oficina</p></div></div>
    <p>Oficinas de inglês ao vivo, com temas do dia a dia. As datas saem no "Fique Atento!" da página inicial do AVA.</p>
  </section>''',
        f'''  <section class="bv-cartao" aria-labelledby="titulo-horas">
    <div class="bv-cartao__topo"><span class="bv-icone">{I("hourglass-medium")}</span><h2 id="titulo-horas" style="font-size:1.05rem">Horas complementares</h2></div>
    <p>Cada curso pede uma carga de horas em atividades extras: cursos, oficinas, palestras e eventos. A carga varia conforme o curso.</p>
    <p class="bv-pequeno">Registre em "Atividade Complementar", no menu da página inicial do AVA, e guarde todos os certificados.</p>
  </section>''',
        rodape('u6t4', 'Próximo: O que é a Prática Extensionista'),
    ])
    salvar('u6-beneficios/03-cursos-e-horas.html', pagina('Cursos gratuitos e horas complementares', corpo))

    # Vídeo explicando o que é a Prática Extensionista: só o vídeo, como no AVA
    salvar('u6-beneficios/04-video-pratica-extensionista.html', pagina('O que é a Prática Extensionista', so_video('O que é a Prática Extensionista')))

    corpo = '\n\n'.join([
        abertura('Unidade 6', '3 min', 'Prática Extensionista', 'É levar o que você aprende para o mundo real: o UniAnchieta sai do campus e vai até a comunidade.'),
        lista([
            ('seal-check', 'Obrigatória', 'Exigida pelo MEC e parte obrigatória do seu curso.', '', ''),
            ('hand-heart', 'Na comunidade', 'Você usa o que aprende para ajudar pessoas, ONGs ou empresas.', '', ''),
            ('rocket-launch', 'Você protagonista', 'Escolhe o projeto e desenvolve liderança, empatia e trabalho em equipe.', '', ''),
        ]),
        f'''  <section class="bv-secao" aria-labelledby="titulo-como">
    <header><h2 id="titulo-como">Do edital à formatura</h2><p class="bv-pequeno">Funciona como um cardápio: todo semestre você escolhe o que fazer.</p></header>
''' + linha_tempo([
            ('azul', 'megaphone', 'Início de cada semestre', 'Edital de projetos', 'Sai a lista de projetos disponíveis. Fique atento.'),
            ('amarelo', 'list-checks', 'Inscrição', 'Escolha o seu', 'Cada projeto tem uma carga, como 40, 60 ou 80 horas. Veja no sistema quantas horas você precisa no total.'),
            ('verde', 'users-three', 'Durante o projeto', 'Sozinho ou em grupo', 'Grupos de até 8 pessoas. Na entrega, informe o RA de cada participante.'),
            ('coral', 'calendar-check', 'Prazo do Calendário Acadêmico', 'Entregue pelo sistema', f'{pend("No 1º semestre de 2027, entregue até a data indicada.", "Prazo de entrega da Prática Extensionista em 2027.1 (em 2026.2 foi 23/11)")} Depois do prazo, o sistema fecha e a entrega só pode ser feita no semestre seguinte.'),
            ('rosa', 'graduation-cap', 'Até o fim do curso', 'Complete suas horas', 'Com o total de horas cumprido, você pode colar grau.'),
        ], 'Do edital à formatura') + '\n  </section>',
        f'''  <div class="bv-aviso bv-aviso--atencao">{I("warning-circle")}<p><strong>Sem completar as horas, você não cola grau</strong> e fica em DP (dependência), precisando cumprir o que falta depois.</p></div>''',
        f'''  <section class="bv-secao" aria-labelledby="titulo-onde">
    <header><h2 id="titulo-onde">Onde acompanhar e tirar dúvidas</h2></header>
''' + aba('pratica', [
            ('app', 'No celular', f'''      <ol class="bv-passos bv-passos--misto">
        <li>{APP_IC}<div><strong>Acompanhe suas horas</strong><span>No App Grupo Anchieta: {caminho("Tela inicial", "Mais", "Prática Extensionista")}</span></div></li>
        <li><div><strong>Tire dúvidas com o tutor</strong><span>Toque no ícone de casa e depois em {caminho("Sobre a Prática Extensionista", "Fale com o Tutor")}</span></div></li>
      </ol>'''),
            ('site', 'No computador', f'''      <ol class="bv-passos">
        <li><div><strong>Acompanhe suas horas</strong><span>No <a href="https://ng.anchieta.br/aluno-online" target="_blank" rel="noopener">Portal Acadêmico</a>: {caminho("Menu lateral", "Prática Extensionista")}</span></div></li>
        <li><div><strong>Tire dúvidas com o tutor</strong><span>Na mesma tela: {caminho("Sobre a Prática Extensionista", "Fale com o Tutor")}</span></div></li>
      </ol>'''),
        ]).replace('  <section class="bv-abas"', '    <div class="bv-abas"').replace('  </section>', '    </div>') + '\n  </section>',
        rodape('fim', 'Concluir a Unidade 6'),
    ])
    salvar('u6-beneficios/05-pratica-extensionista.html', pagina('Prática Extensionista', corpo))


if __name__ == '__main__':
    u1(); u2(); u3(); u4(); u5(); u6()
    print('tópicos gerados')
