# Catálogo de componentes (bv.css v2 + bv.js)

**Os tópicos são gerados por `ferramentas/gerar_topicos.py`.** Edite o gerador e rode `python ferramentas/gerar_topicos.py`; não edite os HTML à mão (seriam sobrescritos).

## Sistema visual (alinhado ao Aluno Online, linguagem de pós-venda)
- Fonte Inter; títulos 700/650 com tracking negativo leve; texto 16/1.6.
- Cores: tinta `#0c111d`, texto `#2c3341`, apoio `#575e6a`, azul da marca `#133a9e`, azul suave `#e6efff`, amarelo `#f3bb13` (só para "sua ação" e estados), superfície `#f6f8fb`, borda `#e1e5eb`. Tokens extraídos de aluno-online-cx.vercel.app (`research/aluno-online-ds.json`).
- Cartão **informativo**: superfície `#f6f8fb`, sem borda, sem reação ao mouse. Cartão **clicável** (`a.bv-cartao`, `button.bv-cartao`): branco, borda 1px, seta; só ele reage ao mouse. Nunca use o visual clicável em algo que não clica.
- Largura: `.bv-topico` vai até 1200 px (preenche o painel do AVA como uma videoaula). Vídeo sozinho ocupa a largura toda.
- Ícones: **Phosphor duotone** (MIT) em `icones.svg`, segunda camada em amarelo da marca (`--ic-2`). Logos reais de empresas em `img/marcas/` (os mesmos da página Meus benefícios).
- Evitar as marcas de "cara de IA": etiqueta em CAIXA ALTA com espaçamento, "A · B · C", seta "→" no texto, grade de cartões idênticos, degradê decorativo, animação de entrada ao rolar.

## Componentes

| Componente | Marcação | Uso |
|---|---|---|
| Abertura | `header.bv-abertura` > `p.bv-contexto` (unidade + `.bv-tempo`) + `h1` + `p.bv-apoio` | todo tópico sem imagem |
| Herói | `header.bv-heroi` > `img[data-bv-arte]` + `.bv-heroi__texto` | tópico de entrada de unidade; sem arte vira azul liso |
| Cartão | `.bv-cartao` (`--superficie`, `--escuro`), `.bv-cartao__topo`, `.bv-icone` | blocos de informação |
| Lista | `ul.bv-lista > li` (ícone ou `.bv-etapa`, `.bv-lista__texto`, final) | itens paralelos ou sequência; preferir à grade de cartões |
| Painel de ação | `section.bv-acao` + `.bv-acao__rotulo` | "Faça agora": o único bloco amarelo do tópico (só instruções e botões de link, nunca campos ou marcações) |
| Quadros | `div.bv-quadros.bv-quadros--N > ol.bv-quadros__lista > li.bv-quadro` (gerados por `quadros()`; `linha_tempo()` é apelido) | sequências e dicas. Celular: carrossel com setas, barra e contador (o JS cria). Computador: grade. `bv-quadro--destaque` (azul, fecha a sequência) e `bv-quadro--atencao` (amarelo claro) |
| Assistente Virtual | `section.bv-assistente` (gerada por `bloco_assistente()`) | só o print do app (inteiro, com o ícone da assistente) e o horário de atendimento (`dl.bv-horario`) |
| Duas colunas | `.bv-dupla` (`--larga-esq`) | lado a lado a partir de 900 px |
| Casos | `.bv-casos > .bv-caso` | casos específicos com link discreto |
| Vídeo sozinho | `section.bv-video.bv-video--so` (gerada por `so_video()`) | tópico de vídeo: nada além do player |
| Logo em miniatura | `img.bv-marca-mini` | aplicada pelo gerador em "Google Meet" |
| Abas | `[data-bv-abas]` + `role=tab/tabpanel` | conteúdo alternativo; pílula ativa azul |
| Seletor | `[data-bv-seletor]` + `[data-alvo]` | escolha → resposta |
| Passos | `ol.bv-passos` | instruções em ordem |
| Caminho de menu | `span.bv-caminho` (gerado por `caminho()`) | "Tela inicial › Mais › Prática Extensionista" |
| Aviso | `.bv-aviso` (`--atencao`, `--ok`) | informação crítica, com ícone |
| Vídeo | `.bv-video__tela[data-status="em-breve"]` | tela preta, play inativo; trocar por iframe Panda Video |
| Agenda ao vivo | `[data-bv-agenda]` + JSON | Sábados ao vivo |
| Valor copiável | `.bv-copiavel` + `[data-bv-copiar]` | e-mails institucionais |
| Pessoa | `.bv-pessoa` | quem fala no vídeo, Assistente Virtual |
| Marca | `img.bv-marca` / `.bv-marca--quadrada` | logo real de serviço |
| Por modalidade | `[data-so="presencial hibrido"]` | some quando `<html data-modalidade>` não bate |
| Próximo | `a.bv-proximo[data-proximo]` | rodapé |
| Pendência | `span.bv-pendente[data-pendente]` | dado a confirmar |

## Modalidade
Os 3 cursos (Presencial, Híbrido, EAD) usam os mesmos arquivos. A modalidade chega por: mensagem do clone `{bv:'config', modalidade}`, URL `?modalidade=ead`, ou `<html data-modalidade="ead">` gravado pelo empacotador de cada curso.

## Altura do iframe
`bv.js` mede o fim de `main.bv-topico` (nunca `documentElement.scrollHeight`) e envia `{"subject":"lti.frameResize","height":N}`, o mesmo protocolo do Brightspace. Isso evita espaço branco rolável no fim do tópico.

## Rodada 7: um formato por tópico (`bv-r7.css` + `bv-r7.js`)
Regra: nenhuma estrutura se repete entre tópicos, e tudo lado a lado fica com o mesmo topo e a mesma altura.
- U1 modalidade: cena alternável (`[data-bv-cena]`, céu de dia/noite), anel que enche (`[data-bv-anel]`), vidas (`.bv-vidas`), fases de jogo (`[data-bv-fases]`).
- U2 ajuda: substituído na rodada 8 (o chat simulado parecia o atendimento oficial). O `[data-bv-chat]` continua no `bv-r7.js`, mas nenhum tópico usa.
- U2 app: celular com pontos tocáveis (`[data-bv-app]`).
- U2 financeiro: stories (`[data-bv-stories]`). U2 pagar: recibo (`.bv-recibo`) + cartões que viram (`[data-bv-virar]`).
- U3 programação: letreiro em loop (`.bv-letreiro`) + agenda em formato de ingresso. U3 Meet: sala de espera simulada (`[data-bv-sala]`), segmento (`[data-bv-segmento]`), régua de arrastar (`[data-bv-regua]`).
- U4 veteranos: baralho de cartas (`[data-bv-baralho]`).
- U5 benefícios: carteira de cartões (`[data-bv-carteira]`). U5 cursos: mito ou verdade (`[data-bv-quiz]`) + vitrine de pôsteres (`[data-bv-vitrine]`). U5 Prática: marca-texto (`.bv-frases`), trilha que acende (`[data-bv-trilha]`), simulador de horas (`[data-bv-horas]`).
- Heróis vivos: `heroi7(..., vivo)` põe uma camada animada sobre a ilustração (`digitando`, `calendario`, `cartao`, `tela`).
Nada disso salva estado: ao recarregar, tudo volta ao começo.

## Rodada 8: o celular é uma versão própria (`bv-cel.css` + `bv-cel.js`)
95% dos alunos abrem pelo celular. Mesmas informações do computador, outra forma. Tudo abaixo de 720 px:
- **Topo**: herói de ponta a ponta com cantos de baixo arredondados; sem herói, faixa clara com **adesivo** animado (`abertura(..., selo='ícone')`).
- **Avançar**: `.bv-proximo` vira botão largo azul na zona do polegar.
- **Aparecer ao rolar**: blocos fora da tela entram com fade (IntersectionObserver; funciona dentro do iframe do AVA, que rola por fora).
- **Carrossel de deslizar**: classe `bv-cel-deslize` em qualquer grupo lado a lado → no celular vira trilho com encaixe, pontinhos e "espiadinha" do próximo. Usado em: U1 (anel + provas), U5 quiz e U5 "Onde acompanhar".
- **Gestos**: deslizar na cena (U1), no painel das fases (U1) e nos stories (U2); arrastar a carta do baralho (U4, a carta segue o dedo).
- **Vibração curta** (Android) nos toques de componentes interativos.
- **Ordem pensada para o celular** (via `display: contents` + `order`): stories (bolinhas → story → aviso), app (título → celular → atalhos → lojas), baralho e carteira (texto curto antes, detalhe depois).
- **U2 app**: o detalhe do ponto tocado sobe como folha (bottom sheet) dentro do celular desenhado (`.bv-app__folha`), em cima ou embaixo conforme a posição do ponto.

Componentes novos (valem em qualquer tela):
- **Demonstração da Ana** (`.bv-ana`): celular com a tela real do app; loop de 10 s mostra o dedo tocando na Ana, o painel dela abrindo e uma sugestão sendo escolhida. Nada é clicável e há o selo "Demonstração", para ninguém confundir com o atendimento oficial. Os passos ao lado acendem no mesmo ritmo; no celular viram legenda.
- **Horário em barras** (`.bv-expediente`, `[data-bv-expediente]`): semana com uma barra por dia (6h–24h), "hoje" e a linha vermelha da hora atual de Brasília.
- **Rotas "se → então"** (`.bv-rotas`/`.bv-rota`): cada dúvida com o seu destino; no computador, 4 colunas alinhadas por subgrid.
- **Secretaria** (`.bv-pin--secretaria`): alfinete sobre um mapinha desenhado (Presencial e Híbrido).
- **Impressora** (`.bv-impressora`): o recibo do "Como pagar" sai da impressora quando aparece.
- **Planta que brota** (`PLANTA`, `.bv-planta`): SVG próprio; o caule se desenha, as folhas abrem e ela balança. No celular fica no canto direito, com o texto em volta.
- **Placar** (`.bv-placar`): conta os acertos do mito ou verdade, com confete ao gabaritar. Some ao recarregar.
- **Torre de horas**: no computador o simulador da Prática empilha as horas na vertical e ocupa a coluna toda.

