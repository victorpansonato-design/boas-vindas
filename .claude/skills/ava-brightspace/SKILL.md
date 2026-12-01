---
name: ava-brightspace
description: Regras técnicas para criar tópicos HTML do card Boas-vindas que funcionam no AVA do UniAnchieta (Brightspace D2L) e no clone local, com foco em celular. Use ao criar ou editar qualquer arquivo em conteudo/, ao mexer no clone em clone/, ao definir tamanhos de imagem para o AVA ou ao preparar o pacote de publicação.
---

# AVA Brightspace — tópicos HTML do Boas-vindas

Base: `research/ava-estudo.md` (estudo da plataforma, tokens medidos, capturas).

## Como o AVA mostra um tópico

- Cada tópico é um **arquivo HTML** enviado ao curso. O Brightspace o abre dentro de um `iframe` no visualizador (`enhancedSequenceViewer`), com cabeçalho de 64 px e barra lateral de ~440 px no desktop. No celular o conteúdo ocupa a largura toda (~360–430 px).
- O Brightspace injeta no `<head>` o CSS base (Lato, `#494c4e`, `padding: 0.4rem 0.75rem`) e scripts próprios. Nosso CSS precisa conviver com isso: use classes com prefixo `bv-` e não estilize `body` além do necessário.
- A altura do `iframe` se ajusta ao conteúdo. Não use `100vh` nem `position: fixed`.
- Abrir o tópico marca como concluído. Não há "enviar" no conteúdo.
- Os arquivos ficam em `/content/enforced/<ou>-<código>/`. Caminhos **relativos** funcionam (`../_compartilhado/bv.css`).

## Estrutura de pastas

```
conteudo/
  curso.json                 ← manifesto: unidades, tópicos, liberação, capas (lido pelo clone e pelo empacotador)
  _compartilhado/bv.css      ← biblioteca visual dos tópicos
  _compartilhado/bv.js       ← comportamentos (abas, sanfona, carrossel, agenda .ics, copiar, seletor)
  _compartilhado/img/        ← imagens finais otimizadas (webp/avif + png fallback)
  u1-bem-vindo/01-....html
  u2-sabados-ao-vivo/...
  ...
```

## Esqueleto obrigatório de um tópico

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Título do tópico</title>
<link rel="stylesheet" href="../_compartilhado/bv.css">
<link rel="stylesheet" href="../_compartilhado/bv-r7.css">
<link rel="stylesheet" href="../_compartilhado/bv-cel.css">
</head>
<body class="bv">
<main class="bv-topico">
  ...
</main>
<script src="../_compartilhado/bv.js" defer></script>
<script src="../_compartilhado/bv-r7.js" defer></script>
<script src="../_compartilhado/bv-cel.js" defer></script>
</body>
</html>
```

## Regras

0. **Tópico de vídeo é só o vídeo** (como no AVA oficial): nada acima nem abaixo do player, nem transcrição. Conteúdo complementar vai num tópico HTML separado (`so_video()` no gerador).
0. **Nada que dependa de guardar estado**: o AVA não salva o que o aluno marca ou escreve no tópico. Proibido checklist, planejador, campos de texto, botões de escolha que "lembram". Use quadros (`quadros()`; `linha_tempo()` virou um apelido), listas, abas e seletor de leitura.
0b. **Cartão informativo não pode parecer botão**: informativo = superfície tingida, sem borda, sem reação ao mouse. Clicável (`a`/`button`) = branco, com borda e seta ou ícone de link.
0d. **Celular é outra versão, não o computador encolhido** (95% dos acessos): mesma informação, forma própria. Use a camada `bv-cel.css`/`bv-cel.js` (carrossel `bv-cel-deslize`, gestos, ordem pensada para o polegar, botão de avançar largo). Confira todo tópico em 390 px com `MODOS=m node clone/scripts/conferir-topicos.mjs` e sem rolagem lateral com `node clone/scripts/medir-overflow.mjs`.
0c. **Ocupe a largura**: o tópico vai até 1200 px, como uma videoaula do AVA. No computador, prefira lado a lado (`bv-dupla`, `bv-grade--3/4`, `bv-passos--linha`) a empilhar.
0. **Expansões sempre animadas** (sanfona, abas, seletor): altura animada pelo `bv.js`, nunca troca instantânea.
0. **Marcas citadas no texto ganham a logo em miniatura** (ex.: Google Meet, aplicado automaticamente pelo gerador).

1. **Celular primeiro.** Desenhe para 360 px e amplie. Nenhum tópico passa de 1,5 tela de celular antes da primeira interação (ver `voz-unianchieta/references/formatos.md`).
2. **Texto é texto.** Nunca colocar informação dentro de imagem (o padrão antigo de infográfico PNG fica ilegível no celular). Imagem é ilustração; a informação está no HTML.
3. **Componentes da biblioteca** (`bv.css`/`bv.js`). Não crie estilo solto no arquivo do tópico; se faltar componente, adicione à biblioteca e documente em `references/componentes.md`.
4. **Vídeo ainda não gravado** = `bv-video` com `data-status="em-breve"`: tela preta 16:9 com botão de play que não funciona e etiqueta "Vídeo em produção". Quando o vídeo existir, troque pelo embed do **Panda Video** (padrão do AVA) mantendo a moldura. Ver `references/componentes.md`.
5. **Acessibilidade WCAG 2.1 AA:** contraste 4,5:1, foco visível, alvos de toque ≥ 44 px, `alt` em toda imagem, transcrição em todo vídeo, nada só por cor, navegação por teclado nos componentes interativos.
6. **Peso:** imagem de tópico ≤ 150 KB (webp), capa ≤ 250 KB. Sem fontes externas além da Lato (já carregada pelo AVA; no clone vem do Google Fonts). `loading="lazy"` em toda imagem fora da primeira tela.
7. **Links externos** abrem em nova aba (`target="_blank" rel="noopener"`), porque o tópico está num `iframe`.
8. **Sem dado inventado.** Use `bv-pendente` (ver skill `voz-unianchieta`).
9. **Navegação para o próximo tópico** usa `<a class="bv-proximo" data-proximo="u1t2">`. No clone, `bv.js` avisa o visualizador por `postMessage`. No AVA real, o empacotador troca `data-proximo` pelo endereço do tópico depois da publicação; enquanto não troca, o link mostra "Use a seta › no topo para continuar".

## Tamanhos de imagem para o AVA

| Peça | Arquivo | Exibição | Zona segura |
|---|---|---|---|
| Capa de unidade (card "Minha Jornada") | 2400 × 727 px | 100 px de altura, `object-fit: cover`, `object-position: left top` | Todo elemento importante nos **58% da esquerda** e nos **80% de cima**; no celular a capa mostra ~275 × 85 px |
| Banner do curso | 2400 × 600 px | `d2l-image-banner-overlay`, título "Boas-vindas" escrito pelo AVA por cima, à esquerda | Esquerda escura/limpa para o título branco; ação visual à direita |
| Banner de topo do tópico | 1600 × 500 px (16:5) | largura total do tópico, recorta para 16:7 no celular | Centro |
| Ilustração de cartão | 800 × 800 px | quadrado ou círculo | Centro |
| Capa de vídeo (poster) | 1920 × 1080 px | 16:9 | Centro; sem texto |

## Clone

O clone (`clone/`) reproduz a página inicial do curso e o visualizador usando os componentes reais `@brightspace-ui/core` e os tokens medidos. Ele lê `conteudo/curso.json` e abre os mesmos arquivos HTML num `iframe`, como o AVA. Mudou o tópico, mudou o clone. Ver `clone/README.md`.
