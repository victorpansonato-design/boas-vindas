# Card Boas-vindas — UniAnchieta

Projeto do CX do UniAnchieta: um curso "Boas-vindas" no AVA (Brightspace D2L) para calouros que se matriculam e só começam as aulas em 01/02/2027 (calouros do 1º período; transferência e retorno em 02/02/2027). Objetivo: tranquilizar, orientar e criar pertencimento nesse intervalo, reduzindo a desistência antes da primeira aula. Público: Brasil inteiro, maioria no celular.

## Antes de qualquer tarefa, carregue a skill certa
- Texto para o aluno → `voz-unianchieta`
- Tópico HTML, clone, tamanhos de imagem, publicação → `ava-brightspace`
- Prompt de imagem, avaliação de arte, compositor → `arte-cinematografica`

## Estrutura
- `conteudo/` — **fonte única**: `curso.json` (modalidades, unidades, tópicos, liberação) + tópicos HTML prontos para subir no AVA + `_compartilhado/` (bv.css, bv.js, icones.svg Phosphor, img/, img/marcas/).
- `ferramentas/gerar_topicos.py` — **gera todos os tópicos HTML**. Edite aqui, não nos HTML.
- `clone/` — réplica funcional do AVA (Vite + @brightspace-ui/core) que lê `conteudo/`. `cd clone && npm run dev` → http://127.0.0.1:5180/ (home do AVA com os 3 cursos: #/ → #/c/presencial | #/c/hibrido | #/c/ead).
- `arte/` — `BRIEFING-CODEX.md` (prompts), `plates/` (fotos do Codex, sem texto), `compor/` (compositor que gera as peças finais em `conteudo/_compartilhado/img/`).
- `research/` — estudo do AVA (`ava-estudo.md`), esboços, capturas. `research/ava/raw` e `research/pinterest/raw` têm dados pessoais/obras de terceiros: não versionar.
- `docs/pendencias.md` — perguntas por responsável. `python ferramentas/pendencias.py` lista as marcações `bv-pendente`.

## Regras do projeto
- Nunca inventar dado institucional: marcar com `bv-pendente` e registrar em `docs/pendencias.md`.
- Vídeo não gravado = moldura preta com play que não funciona (`bv-video`, `data-status="em-breve"`). Vídeo real entra como embed do Panda Video.
- Imagens: o Codex gera plates; o Claude escolhe, roda `python arte/compor/compor.py` e revisa no clone.
- Três cursos, um por modalidade: Presencial, Híbrido (nunca "semipresencial") e EAD. Conteúdo específico usa `data-so`.
- Sempre "o UniAnchieta" (masculino). Atendimento: só Assistente Virtual (App Grupo Anchieta / Aluno Online). Sem WhatsApp/e-mail de suporte.
- Visual: linguagem do Aluno Online (ver `ava-brightspace/references/componentes.md`). Skills de design instaladas: `frontend-design` e `design-taste-frontend`.
- Ordem das unidades (5, desde 01/12/2026): 1 Bem-vindo(a) · 2 Ajuda e financeiro · 3 Sábados ao vivo · 4 Quem já passou por aqui · 5 Seus benefícios.
- O card vale para todos os semestres: nada de data fixa de semestre (início das aulas, prazos). Aponte para o Calendário Acadêmico. Exceção: a agenda dos Sábados ao vivo, que é atualizada a cada turma.
- Repositório público no GitHub: nada de dados pessoais, credenciais ou dumps do AVA.
