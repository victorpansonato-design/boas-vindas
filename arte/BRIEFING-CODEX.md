# Briefing de imagens para o Codex — card Boas-vindas do UniAnchieta

> **Codex, leia antes de gerar:** `.claude/skills/arte-cinematografica/SKILL.md` e todos os arquivos em `.claude/skills/arte-cinematografica/references/`. Este briefing é a ordem de produção; a skill é a direção de arte.

## O que você vai entregar

**21 plates**: fotografias ou renders 3D **sem nenhum texto, número, letra, placa legível ou logo**. Elas não são as peças finais: o compositor do projeto aplica a moldura da marca e recorta no tamanho exato do AVA.

- Salve cada plate em `arte/plates/` com o nome exato indicado (`.png`).
- **Resolução:** a maior que a ferramenta permitir (ideal 4K, ≥ 3840 px de largura), em paisagem, exceto onde estiver escrito "quadrado".
- Onde pedir **2 variações**, salve como `...-a.png` e `...-b.png`. Não escolha: o Victor e o Claude escolhem depois.
- Ao terminar, rode `python arte/compor/compor.py`: as peças com plate deixam de aparecer como "provisória". Liste o que foi gerado.
- Não altere nada em `conteudo/`, `clone/`, `.claude/` ou `research/`.

## Clima geral

**Animador.** O UniAnchieta tem um campus luminoso: prédios de tijolo terracota com arcos altos, palmeiras, escadarias largas, gramado e serra ao fundo, sob céu azul. Toda imagem segue o conceito **"Céu azul, luz dourada"**: céu ou sombras azuis e uma luz dourada de sol que traz alegria. Gente real, diversa, rindo, conversando e começando algo bom.

## ⚠️ Regra do campus real

**Nunca invente a arquitetura do campus.** As plates marcadas com **BASE** devem ser feitas **editando a foto real indicada** em `arte/referencias/campus/` (envie a foto como imagem de referência e use o modo de edição). Mantenha prédios, arcos, janelas, escadas, corrimãos, palmeiras, gramado e horizonte idênticos. Você pode: acrescentar pessoas, mudar a hora do dia e a luz, aprofundar o azul do céu, aplicar a grade de cor da série e remover cones, carros estacionados e placas legíveis. As plates sem BASE não podem mostrar nenhum prédio que pareça ser do UniAnchieta.

## Como montar cada prompt

Prompt final = **PROMPT** da plate + **BLOCO CAMPUS** (só se a plate tiver BASE) + **BLOCO SÉRIE** + **LISTA NEGATIVA**.

### BLOCO CAMPUS

```
Edit the attached reference photograph of the real UniAnchieta campus. Keep the architecture exactly as it is: the terracotta brick buildings, arches, windows, stairs, railings, palm trees, lawn, hills and skyline must stay identical in shape, position and proportion. Do not add, remove or redesign any building element. You may: add people as described, change the time of day and the light, deepen the blue of the sky, apply the series color grade, and remove clutter such as traffic cones, parked cars and readable signs.
```

### BLOCO SÉRIE

```
Series look (keep identical across every image): bright, optimistic Brazilian daylight. A deep, clear blue sky and cobalt-blue accents (#133a9e, #2f6fd6) paired with warm golden sunlight (#f3bb13) as the emotional highlight; indoors, warm golden window or lamp light with soft cool-blue shadows. Joyful, energetic mood with genuine expressions and natural movement. Cinematic color grade, true-to-life skin tones, crisp detail, subtle 35mm film grain, gentle halation on highlights. Photorealistic editorial campaign quality, shot like a premium brand film, ultra high resolution. No text, no letters, no numbers, no logos, no watermarks, no readable signs, no brand marks on clothing or objects.
```

### LISTA NEGATIVA

```
Avoid: any text, letters, numbers, captions, logos, watermarks, brand names, readable signs, readable UI on screens (screens show only soft abstract color shapes), invented or redesigned campus buildings, plastic skin, airbrushed faces, extra or fused fingers, distorted hands, uncanny eyes, perfect symmetry, stiff stock-photo poses, fake toothpaste smiles, purple or pink neon, gloomy or night mood, HDR look, oversaturated colors, uniforms, graduation caps and gowns, celebrities, copyrighted characters, 3D objects on white or transparent backgrounds.
```

---

## A. Campus (com BASE)

### p01-banner-chegada — banner do curso (2 variações)
**BASE:** `arte/referencias/campus/campus-escadaria.jpg`
**Uso:** banner da página do curso (2400×600). O AVA escreve "Boas-vindas" em branco no lado esquerdo, que o compositor escurece. Pessoas no centro e à direita.

PROMPT:
```
The first day of something great. Add a group of five Brazilian new university students climbing the wide staircase toward the arched brick building, mid-movement and full of energy: a young woman with curly hair and a denim jacket laughing as she looks back at a friend, a Black man in his twenties with glasses and a backpack taking the steps two at a time, a woman in her fifties with a canvas tote bag smiling with pride, a young man in a hoodie raising a hand to greet someone at the top, and a woman in her thirties carrying a notebook. Late-afternoon golden sun lights the brick arches and rims the students; the sky above is a deep, clean blue. Low camera at the bottom of the stairs, 24mm, strong leading lines of the steps, people spread over the center and right of the frame.
```
Variação `-b`: o mesmo grupo descendo a escadaria em direção à câmera, conversando animados, como quem acabou de conhecer o campus.

### p02-u1-chegada — capa da Unidade 1 "Bem-vindo(a) ao UniAnchieta" (2 variações)
**BASE:** `arte/referencias/campus/campus-predio-arcos.jpg`
**Uso:** capa (a foto aparece à direita de uma curva amarela). Pessoa no centro da imagem, altura média.

PROMPT:
```
The moment you know you made the right choice. Add, in the foreground on the lawn path in front of the arched brick building, a Brazilian woman in her early twenties with dark skin and braided hair, light jacket and a backpack on one shoulder, walking toward the camera with a wide, genuine smile, one hand lifting her sunglasses as she takes in the campus. Golden morning sun from the side lights her face and the brick arches; palm trees sway; the sky is deep blue. 35mm lens at f/2, chest height, shallow depth of field so the building is softly recognizable behind her.
```
Variação `-b`: duas amigas (uma de 19, outra de 45 anos) caminhando lado a lado e rindo.

### p08-aviso-porta — imagem do aviso "Fique Atento!"
**BASE:** `arte/referencias/campus/campus-predio-arcos.jpg`
**Uso:** imagem do aviso de boas-vindas (recorte 3:2). Sem pessoas em destaque.

PROMPT:
```
A warm welcome from the campus itself. Show the arched brick building at golden hour, low sun shining through the arches and casting long golden light patterns on the lawn and path, palm trees backlit, sky a deep gradient blue. Two or three tiny distant students walking along the path for scale. Calm, inviting, cinematic wide shot from a slightly lower angle.
```

### p14-curso-presencial — imagem do curso "Boas-vindas · Presencial" na home do AVA
**BASE:** `arte/referencias/campus/campus-sala-de-aula.jpg`
**Uso:** tile 2400×960 (2,5:1). Uma pílula amarela "Presencial" entra no canto inferior esquerdo; deixe essa área calma.

PROMPT:
```
A lively first class. Fill the classroom with about fifteen Brazilian students of different ages sitting at the desks, turned toward each other in small conversations, several laughing, one raising a hand eagerly; a professor in casual smart clothes stands near the front, gesturing with enthusiasm (seen from the side, not the focus). Warm golden sunlight streams in from the windows on the right, filling the room with energy; soft cool-blue shadows. 28mm lens from the back corner, eye level, people concentrated in the upper and right two thirds.
```

### p15-curso-hibrido — imagem do curso "Boas-vindas · Híbrido"
**BASE:** `arte/referencias/campus/campus-terraco.jpg`
**Uso:** tile 2400×960. Pílula "Híbrido" no canto inferior esquerdo.

PROMPT:
```
The day of the in-person meeting. Add three Brazilian students at the wooden table on the terrace under the pergola: a man in his thirties with a laptop open showing soft abstract colors, a woman in her forties pointing at a notebook and laughing, and a young woman holding a coffee cup leaning in to listen. Golden late-afternoon sun through the wooden pergola draws striped light and shadow across the scene; deep blue sky above. 35mm lens, eye level, the group in the upper and right two thirds.
```

---

## B. Fora do campus (livres, sem prédios do UniAnchieta)

### p03-u2-sabado — capa e herói da Unidade 2 "Sábados ao vivo" (2 variações)
**Uso:** capa e herói (recorte 16:5). Pessoa no centro, respiro dos dois lados.

PROMPT:
```
Saturday morning, learning something exciting live from home. A Brazilian man in his thirties with brown skin and a short beard, wearing over-ear headphones and a plain t-shirt, sits at a sunny kitchen table and laughs out loud at something said in a live video session, one hand raised to ask a question. Simple Brazilian home: tiled wall, a plant on the windowsill, a cup of coffee and an open notebook. The laptop is seen from the side so its screen shows only a soft grid of colorful video tiles. Bright golden morning sun pours through the window; blue sky visible outside. 35mm lens at f/2, eye level, medium shot.
```
Variação `-b`: uma mulher de 50 anos de óculos, no sofá com o celular apoiado, anotando com entusiasmo.

### p04-u3-podcast — capa da Unidade 3 "Quem já passou por aqui" (2 variações)
**Uso:** capa. Não pode parecer que são os veteranos reais: rostos fora de foco ou cobertos pelo microfone; foco no microfone e nas mãos.

PROMPT:
```
Honest, joyful conversations between people who have been there. A cozy podcast studio with warm wood, plants and a window with afternoon sun: in the sharp foreground, a black dynamic microphone on a boom arm; in the soft-focus background, two people mid-conversation at a wooden table, one gesturing with open hands and both laughing, their faces softly out of focus. Headphones, two coffee mugs and an open notebook on the table. Golden window light, soft blue shadows. 50mm lens at f/1.4, shallow depth of field, microphone centered.
```

### p05-u4-financeiro — capa e herói da Unidade 4 "Seu financeiro sem surpresas"
**Uso:** capa e herói. Render 3D, objeto no centro.

PROMPT:
```
Calm, predictable, no surprises. A floating 3D calendar page made of translucent cobalt-blue glass with soft caustics: a clean grid of rounded square cells with no numbers or marks, exactly one cell glowing from inside with warm golden-yellow light and holding a small glossy check-mark shape. A small frosted-white ceramic coin rests on the top edge. Background: smooth studio gradient from brand blue (#133a9e) to bright sky blue, soft contact shadow below, warm golden key light from the upper right. Product photography, 85mm at f/5.6, object centered with generous space.
```

### p06-u5-ajuda — capa e herói da Unidade 5 "Onde pedir ajuda"
**Uso:** capa e herói. Metáfora: conversa que salva.

PROMPT:
```
You always have someone to count on. A glossy inflatable 3D speech bubble in warm golden yellow with white stripes like a pool float, three soft rounded dots on its face, shaped and floating like a lifebuoy with a thick white rope loosely around it. It floats on sparkling clear blue water on a sunny day, sunlight glinting on the ripples, a bright blue sky with a few soft clouds. Low angle just above the waterline, 50mm at f/2.8, object centered, cheerful and reassuring.
```

### p07-u6-beneficios — capa e herói da Unidade 6 "Seus benefícios"
**Uso:** capa e herói. Render 3D, objeto no centro.

PROMPT:
```
Everything that comes with being a student. A floating 3D student ID card in frosted crystal glass with rounded corners, blank except for an abstract circle where a photo would be and a few soft bars instead of text. Around it, small glossy objects orbit in a playful arc: white ceramic over-ear headphones, a small cobalt-glass book, a gift box with a golden ribbon and a liquid-chrome four-pointed star. Background: smooth gradient from brand blue to sky blue, warm golden rim light on the card edges, soft caustics. 85mm product shot at f/5.6, centered.
```

### p09-podcast-detalhe-1 a p12-podcast-detalhe-4 — pôsteres dos 4 cortes do podcast (sem pessoas)
**Uso:** imagem de fundo do player de vídeo (16:9), escurecida. Mesmo estúdio aconchegante do p04.

- **p09:** `Close-up of a black dynamic microphone on a boom arm in a cozy podcast studio, golden afternoon window light making a warm bokeh behind it, plants and warm wood. 85mm at f/1.8, microphone on the right third. No people.`
- **p10:** `Three-quarter top view of a wooden podcast table: two coffee mugs, an open notebook with unreadable scribbles, a phone face down, headphones, and two pairs of hands mid-gesture at the edges, one resting open on the table in a gesture of reassurance. Golden window light. 35mm at f/2.8. No faces.`
- **p11:** `Over-ear headphones hanging on a microphone boom arm, a small warm on-air lamp glowing, sunlit plants by the window behind, a feeling of happy anticipation. 50mm at f/1.6, headphones centered. No people.`
- **p12:** `Wide shot of an empty cozy podcast studio: two armchairs facing each other across a wooden table with two microphones, golden sunlight streaming through a window, plants, warm wood and soft blue shadows — a space waiting for a good conversation. 24mm at f/2.8. No people.`

### p13-conquista — medalha "Calouro(a) pronto(a)" (quadrado)
PROMPT:
```
A celebratory 3D achievement medal floating: a thick round medal of deep cobalt-blue glass with a polished liquid-chrome rim, a raised glossy four-pointed star in warm golden yellow at the center, and a short folded ribbon in brand blue and golden stripes on top. Background: smooth gradient from brand blue to sky blue, warm golden rim light, soft caustics and a few tiny golden confetti pieces in soft focus. Product render, 85mm at f/5.6, centered.
```

### p16-curso-ead — imagem do curso "Boas-vindas · EAD"
**Uso:** tile 2400×960. Pílula "EAD" no canto inferior esquerdo; pessoa nos dois terços de cima e da direita.

PROMPT:
```
Studying from anywhere, happily. A Brazilian woman in her thirties sits by the window of a city bus on a sunny morning, earbuds in, reading on her phone and smiling at what she just learned; golden sunlight flickers across her face through the window, a blurred bright city and blue sky outside. 50mm at f/1.8, slightly over-the-shoulder, the phone screen shows only soft abstract shapes.
```

### p17 a p21 — capas dos 5 cursos gratuitos de inteligência artificial
**Uso:** faixa no topo de cada cartão de curso (recorte 12:5, 1200×500). Retrato editorial com luz dourada de janela, uma pessoa, fundo desfocado; a IA aparece só como uma tela com formas abstratas suaves. Pessoa no centro, respiro nas laterais.

- **p17-ia-vendedores:** `A confident Brazilian saleswoman in her thirties smiles warmly during a video call with a client on her laptop, one hand gesturing as she explains, in a bright modern office with golden window light and soft blue shadows; the laptop screen shows only soft abstract shapes. 50mm at f/2, eye level, medium shot.`
- **p18-ia-professores:** `A Brazilian teacher in his forties laughs with his students while showing something on a tablet, standing by a window in a sunlit classroom (not a university building), golden light on his face, blurred students in the foreground. 35mm at f/2, medium shot, energetic and warm.`
- **p19-ia-contadores:** `A Brazilian accountant in her late twenties, curly hair, works at a tidy wooden desk with a laptop showing soft abstract charts, a calculator and neat paper sheets, leaning back with a satisfied smile as a task finishes; golden window light, soft blue shadows. 50mm at f/2, medium shot.`
- **p20-ia-assistentes:** `A Brazilian administrative assistant in his twenties organizes his day on a laptop and a paper planner at a sunny reception desk, headset around his neck, smiling as he checks something off; golden morning light, plants, soft blue shadows; screen shows only soft abstract shapes. 35mm at f/2, medium shot.`
- **p21-ia-administradores:** `A Brazilian business manager in her forties leads a short, upbeat meeting at a table with two colleagues, pointing at soft abstract charts on a laptop while everyone smiles, in a bright office with golden window light and soft blue shadows. 35mm at f/2.8, eye level, she is the focus.`

---

## Checklist de entrega (por plate)
- [ ] Nenhum texto, número, letra, logo ou placa legível (confira telas, roupas, cadernos e o fundo).
- [ ] Clima animador: céu azul ou sombras azuis + luz dourada.
- [ ] Plates com BASE: arquitetura idêntica à foto real.
- [ ] Mãos e rostos corretos; pele com textura.
- [ ] Composição respeita o "Uso".
- [ ] Arquivo salvo com o nome exato em `arte/plates/`.
