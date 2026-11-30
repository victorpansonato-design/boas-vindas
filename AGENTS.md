# Instruções para agentes (Codex)

Você está no projeto do card **Boas-vindas** do UniAnchieta. Sua tarefa aqui é **gerar imagens**.

1. Leia `.claude/skills/arte-cinematografica/SKILL.md` e todos os arquivos de `.claude/skills/arte-cinematografica/references/`.
2. Siga a ordem de produção em `arte/BRIEFING-CODEX.md`: 21 plates, prompt = PROMPT + BLOCO CAMPUS (só nas plates com BASE) + BLOCO SÉRIE + LISTA NEGATIVA.
   Plates com BASE: edite a foto real indicada em `arte/referencias/campus/` (modo de edição com imagem de referência). Nunca invente a arquitetura do campus.
3. Salve em `arte/plates/` com os nomes exatos (variações `-a`/`-b` quando pedido).
4. Imagens **sem nenhum texto, número, letra ou logo**. A moldura da marca é aplicada depois pelo compositor; não a desenhe.
5. Ao terminar, rode `python arte/compor/compor.py` e liste o que foi gerado.
6. Não edite `conteudo/`, `clone/`, `.claude/` nem `research/`.
