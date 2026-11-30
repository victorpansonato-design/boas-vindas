# Estudo do AVA UniAnchieta (Brightspace D2L)

Estudo feito em 26/11/2026, navegando (somente leitura) nas disciplinas **Comunicação e Assertividade** (ou 23235) e **Competências em Comunicação Escrita** (ou 22866), em desktop (1300 px) e mobile (iPhone 15, ~392 px).

Capturas em `research/ava/shots/`. Dumps brutos do DOM (com shadow DOM e CSS) em `research/ava/raw/` — **contêm dados pessoais, não versionar**.

## 1. Plataforma

- Brightspace (D2L), versão de bibliotecas `bsi/2026.10.239`. Fonte **Lato** (`Lato, "Lucida Sans Unicode", "Lucida Grande", sans-serif`).
- A interface é feita com web components abertos da D2L: `@brightspace-ui/core` (npm, v3.345.0) e `@brightspace-ui/labs` (v2.65.3). Os mesmos componentes que usamos no clone.
- Componentes vistos na página do curso: `d2l-labs-navigation*` (barra superior), `d2l-image-banner-overlay` (banner do curso), `d2l-visual-table-of-contents` + `d2l-module-card` + `d2l-card` + `d2l-meter-linear` + `d2l-card-footer-link` (widget "Módulos"), `d2l-expand-collapse-content`, `d2l-tooltip`, `d2l-loading-spinner`.
- Componentes vistos no visualizador de conteúdo (`/d2l/le/enhancedSequenceViewer/{ou}`): `d2l-sequence-viewer`, `d2l-sequence-viewer-header`, `d2l-sequence-viewer-sidebar`, `d2l-lesson-header`, `d2l-meter-circle`, `d2l-activity-link`, `d2l-completion-status`, `d2l-sequence-end`, `d2l-labs-navigation-band`, `d2l-labs-navigation-link-back`.

## 2. Tokens de tema (medidos)

| Token | Valor |
|---|---|
| `--d2l-branding-primary-color` (faixa da barra, cabeçalho da unidade) | `#015290` |
| `--d2l-color-celestine` (links, botão primário, barras de progresso) | `#006fbf` |
| `--d2l-color-celestine-minus-1` (hover) | `#004489` |
| `--d2l-color-ferrite` (texto principal) | `#202122` |
| `--d2l-color-tungsten` (texto secundário, ícones) | `#494c4e` |
| `--d2l-color-gypsum` (trilho da barra, item ativo) | `#e3e9f1` |
| `--d2l-color-mica` (bordas) | `#cdd5dc` |
| `--d2l-color-sylvite` / `regolith` | `#f1f5fb` / `#f9fbff` |
| Fundo da página | `#f6f7f8` |
| Título da página (h1) | Lato 40 px |

Cores de marca das artes (amostradas nas capas e infográficos): azul `#004f9e`, amarelo `#ffcc33`, amarelo-claro `#ffc969`.

## 3. Página inicial do curso (desktop)

1. Barra superior branca: casa, logo "85 anos Grupo Anchieta", nome do curso, ícones (seletor de cursos, e-mail, chat, sino), avatar com iniciais e nome.
2. Barra de links do curso: ícones 56 px com legenda (Atividades, Grupos, Notas, Pessoas, Progresso da Classe), seguida de faixa azul `#015290` de ~12 px.
3. Banner do curso (imagem 1200×300, com o nome do curso sobreposto em branco, Lato ~40 px).
4. Código do curso como h1 (no nosso card substituímos pelo texto "Sua jornada começa aqui", como no esboço).
5. Duas colunas: widget **Módulos** (2 colunas de cards, `gap: 1rem`, `grid-auto-rows: 1fr`) e widget **Avisos/Fique Atento!** à direita.
6. Card de módulo: imagem de capa no topo (proporção ~3,3:1), título em CAIXA ALTA azul celestine, barra de progresso linear com "0∕2 Tópicos concluídos", rodapé com ícone do próximo tópico (documento) ou ✓ quando concluído. Hover: sombra e elevação do `d2l-card`.
7. Link "Exibir tudo" no fim do widget.

**Mobile:** a barra de links some atrás do menu hambúrguer; os cards ficam em 1 coluna (~280 px de altura cada); o widget de avisos vai para baixo dos módulos. Seis unidades viram uma rolagem de ~1.700 px.

## 4. Capas de unidade (padrão atual)

- Arquivo **2400 × 727 px** PNG (exibido a ~337 × 100 px no desktop e ~275 × 85 px no mobile).
- Linguagem: metade esquerda branca ou azul com número grande da unidade em azul, chevrons `>>>>` amarelos, grade de pontos azul no canto superior esquerdo, ponto amarelo; metade direita com foto em recorte orgânico com borda amarela grossa.
- Hospedadas em S3: `https://anchieta-ead.s3-sa-east-1.amazonaws.com/2025_312_capas_d2l/un1.png`.

## 5. Visualizador de conteúdo

- Cabeçalho 64 px: "‹ Voltar", separador pontilhado, botão de barra lateral (hambúrguer / X), título do tópico centralizado, botões circulares "Atividade anterior" e "Próxima atividade".
- Barra lateral ~440 px: bloco azul `#015290` com "Curso • Unidade X de N", título da unidade em CAIXA ALTA branco e `d2l-meter-circle` (ex.: 1/2). Lista de tópicos com ícone (globo para arquivo HTML), item ativo com fundo cinza-azulado, ✓ nos concluídos, divisórias finas. No fim, "Fim da unidade" em azul.
- Tópico de arquivo HTML: botões "Imprimir" e "Baixar" no canto superior direito; conteúdo dentro de `iframe`.
- Tela "Fim da unidade": círculo de progresso grande (2/2), "Parabéns!", "Você concluiu todas as atividades nesta unidade. Bom trabalho!" e botão primário "Concluído!".
- Abrir um tópico já o marca como concluído.
- **Mobile:** cabeçalho mantém Voltar, hambúrguer e setas; o título some; a barra lateral abre por cima, em tela cheia.

## 6. Como o conteúdo é feito hoje

| Tipo | Como é feito |
|---|---|
| "Para início de conversa", "Para se dar bem", "Passo a passo do Meet", "Informações importantes" | Arquivo HTML com **uma imagem de infográfico** (PNG largo) dentro de `<p><img></p>` |
| Manual do aluno | PDF em `iframe` de 800 px |
| "Com a palavra, o professor" | Vídeo **Panda Video** em `iframe` (`player-vz-0c907dfa-372.tv.pandavideo.com.br/embed/?v=...`), proporção 4:3 ou 16:9 |
| Conteúdo digital / e-book | Link para HTML hospedado no S3 |
| Aulas ao vivo ("Ponto a Ponto") | Módulo próprio com: link do Google Meet ("Ponto a Ponto: 08/09, às 18h00 (horário de Brasília)"), link da gravação no Google Drive e PDF do material |
| Atividades | Links rápidos para questionário, discussão e tarefa |

O HTML do tópico recebe do Brightspace o CSS base (`Lato`, `#494c4e`, 0,95 rem) e os scripts do **Creator+** (`d2l-cplus-layout`, `d2l-element`), que ficam disponíveis no ambiente.

**Problema principal no mobile:** os infográficos largos ficam ilegíveis (ver `research/ava/shots/viewer-mobile.png`). Texto de 12 px reduzido a ~4 px. Nosso card resolve isso com HTML nativo e responsivo.

## 7. Informações reais coletadas

- Login do Google Meet: `RA@escolas.anchieta.br`, senha igual à do Portal do Aluno (infográfico oficial do Meet).
- Suporte EaD: WhatsApp (11) 94847-7000, e-mail suporte.ead@anchieta.br (aviso de tutora, 25/11/2026).
- Tempo de resposta da tutoria: até 48 h, exceto fins de semana e feriados.
- Ouvidoria: https://anchieta.br/ouvidoria/
- Calendário acadêmico: https://anchieta.br/calendarios-academico-unianchieta/
- Oficinas "The English Lab": cada oficina vale 5 horas de atividades complementares.
- Provas das disciplinas digitais: on-line no AVA, três tentativas, vale a maior nota, sem substitutiva ou recuperação (EAD).
- Tutor On-line: mediador com mestrado ou doutorado, corrige atividades e tira dúvidas; o docente grava as videoaulas e conduz as aulas ao vivo.
- Canal no YouTube: TV UniAnchieta (@tvunianchieta).
- Barra de links da página inicial do AVA: Atividade Complementar, Bagagem, Calendário Acadêmico, Dúvidas sobre o AVA, Normas Laboratórios, Minha Biblioteca, Ouvidoria, Prática Extensionista.
