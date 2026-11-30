# Catálogo de componentes (bv.css v2 + bv.js)

**Os tópicos são gerados por `ferramentas/gerar_topicos.py`.** Edite o gerador e rode `python ferramentas/gerar_topicos.py`; não edite os HTML à mão (seriam sobrescritos).

## Sistema visual (alinhado ao Aluno Online, linguagem de pós-venda)
- Fonte Inter; títulos 700/650 com tracking negativo leve; texto 16/1.6.
- Cores: tinta `#0c111d`, texto `#2c3341`, apoio `#575e6a`, azul da marca `#133a9e`, azul suave `#e6efff`, amarelo `#f3bb13` (só para "sua ação" e estados), superfície `#f6f8fb`, borda `#e1e5eb`. Tokens extraídos de aluno-online-cx.vercel.app (`research/aluno-online-ds.json`).
- Cartão quase sem peso: fundo branco, borda 1px, raio 12, **sem sombra em repouso**. Só cartões clicáveis reagem ao passar o mouse.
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
| Linha do tempo | `ol.bv-linha > li[data-estado]` (gerada por `linha_tempo()`); estados `atual`, `aberta`, `futura`, `meta`, `feito`, `passo` | formato agenda: uma coluna alinhada à esquerda; desktop com a coluna "quando" à esquerda do trilho. A cor indica estado, nunca decoração. Rótulos de "quando" curtos (até ~22 caracteres) |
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
