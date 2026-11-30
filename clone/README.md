# Clone do AVA — card Boas-vindas

Protótipo funcional do curso **Boas-vindas** como ele vai aparecer no AVA da UniAnchieta (Brightspace D2L), no computador e no celular. Serve para revisar o conteúdo antes de subir no AVA e para apresentar o projeto à diretoria e às equipes.

## Como rodar

```bash
cd clone
npm install
npm run dev          # http://127.0.0.1:5180/
```

- `npm run build` gera `dist/` com o clone e uma cópia de `../conteudo` (pode ser publicado em qualquer hospedagem estática).
- `npm run preview` serve o `dist/` em http://127.0.0.1:5190/.
- `npm run capturas` (com o `dev` rodando) gera as capturas de validação em `capturas/` usando o Chrome instalado (headless): desktop 1300 px e celular 390 px.

## Como funciona

- **Uma fonte só.** O clone lê `../conteudo/curso.json` (unidades, tópicos, liberação, capas, avisos) e abre os **mesmos arquivos HTML** de `../conteudo/` dentro de um `iframe`, como o AVA faz. Editou um tópico, o clone recarrega sozinho.
- **Componentes reais do Brightspace.** A interface usa `@brightspace-ui/core` (card, barra de progresso, círculo de progresso, ícones, botões, spinner, tooltip, toast) e `@brightspace-ui/labs` (barra de navegação, botão voltar, botões de ícone com a borda de destaque). Animações e comportamento são os do próprio AVA.
- **Medidas do AVA real.** Tamanhos, cores, espaçamentos e transições foram medidos no AVA em 26/11/2026 (`research/ava-estudo.md`, `research/ava/raw/`): fonte raiz de 20 px, cabeçalho do visualizador de 60 px + faixa de 4 px, barra lateral em 1/3 da largura (máx. 570 px), sobreposição a 80% abaixo de 929 px, transição de 0,4 s, spinner de 75 px etc.
- **Progresso.** Abrir um tópico marca como concluído (igual ao AVA). O progresso fica no `localStorage` do navegador.
- **Modalidade.** Tópicos com `modalidade` no manifesto aparecem só para a modalidade escolhida (vários arquivos podem ter o mesmo `id`, como `u1t2`).
- **Conquista.** Ao concluir todas as unidades aparece o aviso "Conquista desbloqueada".

### Rotas

| Rota | Tela |
|---|---|
| `#/` | Página inicial do curso (barra, banner, "Minha Jornada", "Fique Atento!") |
| `#/u/u1/t/u1t1` | Visualizador no tópico |
| `#/u/u1/fim` | Tela "Fim da unidade" |

### Protocolo com os tópicos (`bv.js`)

| Mensagem | Direção | Efeito |
|---|---|---|
| `JSON.stringify({subject:'lti.frameResize', height})` | tópico → clone | ajusta a altura do `iframe` (mesmo formato do AVA) |
| `{bv:'proximo', id:'u1t2'}` | tópico → clone | vai para o tópico (ou para o próximo da sequência, se `id` vazio) |
| `{bv:'pronto'}` | tópico → clone | o clone reenvia a configuração |
| `{bv:'config', pendencias, modalidade}` | clone → tópico | enviado a cada carregamento e quando o painel muda |

No clone o tópico é do mesmo domínio, então a altura também é medida direto (ResizeObserver).

### Painel de apresentação

Pílula "Apresentação" no canto inferior esquerdo (não faz parte do AVA). Permite escolher a modalidade, liberar todas as unidades, destacar ou esconder pendências (`bv-pendente`), mostrar a moldura de celular 390×844 no desktop e zerar o progresso. Para esconder: `?apresentacao=0`.

### Imagens que ainda não existem

Enquanto o Codex não gera as artes, cada imagem do manifesto que falhar mostra um espaço reservado com o nome do arquivo e o tamanho alvo (capa 2400×727, banner 2400×600, aviso livre). Tópico HTML que não existe mostra "Conteúdo em produção".

## O que é aproximação (e por quê)

| Ponto | No clone | No AVA real |
|---|---|---|
| Unidade bloqueada | Card esmaecido com cadeado e rótulo "Liberada ao concluir a Unidade X" | Depende da configuração de liberação: o AVA normalmente **oculta** o módulo até a condição ser cumprida, ou mostra sem o rótulo. O cadeado é para apresentar a jornada. |
| Descrição curta no card | Linha cinza abaixo do título | O widget de módulos tem suporte a descrição, mas o formato exato não foi visto ativo neste AVA. |
| "Estreia em 28/11" no card | Linha com ícone de calendário | Não existe no widget nativo; no AVA isso iria na descrição do módulo ou no aviso. |
| Subtítulo abaixo de "Sua jornada começa aqui" | Parágrafo | No AVA o h1 é o código do curso; o texto viria de um widget HTML. |
| Clique no card | Abre o visualizador no próximo tópico | Abre a página do módulo na ferramenta Conteúdo. |
| Barra lateral no celular | Sobreposição de 80% com fundo escurecido | Igual ao CSS do AVA (`--sidebar-absolute-width: 80%`, mín. 280 px). |
| Ícone de tópico de vídeo | `tier1:file-video` | O AVA mostra o ícone conforme o tipo do tópico (vídeo do Panda é um arquivo HTML, que aparece com o globo). |
| "Fim da unidade" incompleta | "Quase lá!" + "Você concluiu X de Y" | Texto do AVA para esse caso não foi capturado. |
| Conquista | Toast de sucesso | No AVA, a ferramenta Conquistas mostra um diálogo próprio. |
| Menus (cursos, alertas, avatar) | Só visuais | Abrem listas no AVA. |
| Imprimir / Baixar | Imprime o iframe / baixa o HTML | Igual. |
| Tempos de carregamento | Spinner de 0,55 s na tela, 0,42 s por tópico, 0,65 s no widget | Variam com a rede; valores escolhidos a partir da navegação real. |
| Logo "D2L Brightspace" do rodapé | Texto estilizado | Imagem SVG do AVA. |

## Home do AVA e os três cursos (rodada 2)

- **Rotas:** `#/` é a home do AVA (barra de links da organização, banner, "Minhas Disciplinas" e "Fique Atento!"). O widget mostra só os três cursos Boas-vindas de `curso.json → modalidades`. Clicar abre `#/c/presencial`, `#/c/hibrido` ou `#/c/ead`; o visualizador fica em `#/c/<modalidade>/u/<unidade>/t/<tópico>`.
- **Modalidade:** vem da rota, não mais do painel de apresentação. O clone filtra os tópicos com campo `modalidade` e envia `{bv:'config', modalidade}` ao iframe; o `bv.js` esconde os blocos `data-so` que não são da modalidade.
- **Progresso:** salvo separado por modalidade no `localStorage`.
- **Imagem do curso (tile da home):** **2400×960 px (2,5:1)**, medida no widget "Minhas Disciplinas" do AVA. Gerada por `arte/compor` (`curso-presencial|hibrido|ead.webp`).
- **Fim do tópico sem espaço branco:** a altura do iframe é a do conteúdo (`lti.frameResize` enviado pelo `bv.js`, que mede o fim de `main.bv-topico`).
- **Aproximações:** o menu de configurações dos tiles e as abas do widget são só visuais.
