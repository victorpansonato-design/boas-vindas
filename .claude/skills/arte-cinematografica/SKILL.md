---
name: arte-cinematografica
description: Direção de arte do card Boas-vindas do UniAnchieta. Use SEMPRE antes de escrever um prompt de imagem (para o Codex ou qualquer gerador), avaliar uma imagem gerada, criar capa, banner, pôster ou ilustração 3D, ou mexer no compositor arte/compor/. Define o conceito "Céu azul, luz dourada", a regra do campus real, a bíblia da série (luz, lente, grão, paleta, elenco), a anatomia de prompt nível campanha e o fluxo plate → compositor → AVA.
---

# Arte cinematográfica — Boas-vindas UniAnchieta

Objetivo: imagens que pareçam saídas de uma campanha de cinema, **animadoras**, não de banco de imagem e não de "IA genérica". Quem abre o card precisa pensar "uau, eu não esperava isso daqui".

Leia conforme a tarefa:
- `references/dna-do-feed.md` — o repertório visual do Victor (Pinterest).
- `references/biblia-da-serie.md` — parâmetros fixos que TODA imagem segue.
- `references/anatomia-do-prompt.md` — estrutura do prompt, vocabulário e lista negativa.
- `references/essencia-ava.md` — o que herdamos das artes atuais do AVA.
- Briefing de produção: `arte/BRIEFING-CODEX.md`. Fotos reais do campus: `arte/referencias/campus/`.

## Conceito: "Céu azul, luz dourada"

O campus do UniAnchieta é luminoso: prédios de tijolo terracota com arcos altos, palmeiras, escadarias largas, gramado e a serra ao fundo, sob céu azul. A série segue isso: **céu azul intenso (o azul da marca) + luz dourada de sol (o amarelo da marca)**. Em ambiente interno: luz dourada de janela ou luminária e sombras azuladas. O clima é **otimista e cheio de energia**: risadas reais, movimento, gente começando algo bom.

## Regra do campus real (inegociável)

O gerador **nunca inventa a arquitetura do campus**. Toda imagem que mostra o campus parte de uma foto real de `arte/referencias/campus/` em modo de edição: mantém prédios, arcos, janelas, escadas, árvores e horizonte; pode acrescentar pessoas, ajustar hora do dia e cor e tirar poluição visual (cones, carros, placas). Imagens fora do campus (casa, ônibus, estúdio, objetos 3D) são livres, mas não podem sugerir um prédio do UniAnchieta.

## Duas linguagens, um mundo

| Pessoas e lugares (banner, unidades 1–3, cursos) | Unidades utilitárias (4, 5, 6, conquista) |
|---|---|
| Fotografia editorial cinematográfica, luz dourada | Objeto 3D tátil (vidro, inflável, cromo) |
| Elenco brasileiro real e diverso, alegre, em ação | Metáfora visual literal: um objeto, uma ideia |
| Lente 24–50 mm, profundidade rasa | Estúdio com fundo azul da marca e luz dourada |

## Regras inegociáveis

1. **Sem texto, sem logo, sem marca** dentro da imagem. Texto é HTML; número e moldura vêm do compositor.
2. **Sem rostos gerados no lugar de pessoas reais** (coordenadora, veteranos do podcast): use ambiente, objeto, detalhe.
3. **Elenco brasileiro plural:** tons de pele, idades de 18 a 55+, corpos reais, roupas comuns sem logo.
4. **Composição para o recorte:** respeite o "Uso" de cada plate no briefing.
5. **Sem clichês de IA:** pele de plástico, dedos extras, simetria perfeita, sorriso de comercial, brilho roxo.
6. **Uma ideia por imagem**, explicável em uma frase.

## Fluxo

```
1. Prompt (arte/BRIEFING-CODEX.md) → 2. Codex gera a PLATE em arte/plates/ (sem texto)
3. Avaliação (checklist) → 4. python arte/compor/compor.py → conteudo/_compartilhado/img/*.webp → clone e AVA
```

## Checklist de aprovação
- [ ] Céu azul ou sombras azuis + luz dourada presentes; clima animador.
- [ ] Nenhum texto, número, logo, placa legível.
- [ ] Se mostra o campus, é a arquitetura da foto de referência, sem invenção.
- [ ] Mãos, olhos e dentes corretos; pele com textura.
- [ ] Sobrevive ao recorte (rode o compositor).
- [ ] Combina com as outras plates lado a lado.
