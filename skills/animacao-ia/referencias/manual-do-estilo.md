# Manual do estilo

O visual destes shorts em números e regras: bonecos 2D (ou 3D) chapados dentro de um mundo 3D pintado, com contorno preto, céu saturado, fundo desfocado e câmera que nunca para. Os números vêm de medições de shorts profissionais do gênero, feitas quadro a quadro, e servem de alvo. Não são leis: uma cena noturna ou um close dramático podem sair deles de propósito.

**Como usar:**
- Tudo é medido no quadro final (depois do contorno, desfoque e cor), em 1080x1920. Medidas em pixels são a 1080 de largura; em outra resolução, multiplique pela largura / 1080.
- Escrever a cena: siga as regras de cada seção.
- Conferir: `python ferramentas/medidor_estilo.py` mede os itens da seção 10. A comparação lado a lado usa os quadros de `referencias/quadros/`.
- Os valores que já estão no código estão em `codigo/motor/` (luz, sombra, contorno, lente, cor, bonecos, texturas). Mude o código só quando a medição mostrar que precisa.

Seções: 1 formato e roteiro · 2 contorno · 3 cor e tom · 4 luz e sombra · 5 profundidade e enquadramento · 6 texturas · 7 bonecos · 8 movimento · 9 efeitos · 10 o que o medidor confere.

---

## 1. Formato e roteiro

**Formato**
- Vertical 1080x1920, 30 fps. Entrega final em 1440x2560 (render com `--scale 1.3333`).
- Duração de 15 a 75 s (a maioria fica perto de 1 minuto; uma história de 5 frases cabe em 13 s).
- A voz começa no primeiro ou segundo quadro. Sem abertura, sem logo, sem pedido de inscrição no fim: o vídeo acaba na última palavra.

**Voz**
- Um narrador só, num tom firme e rápido: 3,5 a 4,1 palavras por segundo (em português, mire 3,7).
- Quase sem pausas: somando todas as pausas maiores que 0,25 s, menos de 1 segundo por vídeo.
- Volume final: -14 LUFS integrado, com pouca variação (LRA ~2,5). Trilha e efeitos 5 a 10 dB abaixo da voz.

**Legenda**
- Por padrão, sem legenda. Se o usuário pedir: uma palavra por vez (às vezes 2 ou 3), branca, em negrito, com contorno preto fino, no meio-baixo da tela, trocando seca a cada palavra.

**A fórmula da história** (vale para quase todos os bons exemplos do gênero)
1. **Gancho:** um paradoxo dito como fato, na primeira frase, sem preparação (10 a 16 palavras). Alguém fez algo que parece burro ou impossível, ou "se você fizer X, acontece Y", ou "X é proibido, mas...".
2. **Cenário** em 1 ou 2 frases, no presente, com detalhes concretos (ano, lugar, hora do dia, uma pessoa comum com nome, números).
3. **Escalada** em 3 a 6 batidas: os outros riem, duvidam ou zombam (falas curtas), a aposta sobe. Uma ou duas piadas de exagero.
4. **Mistério:** uma pergunta ou um "Peraí...?".
5. **Virada com "Sabe por quê?"**, que explica o mecanismo real, quase sempre com uma comparação do dia a dia ("Já empurrou alguém num balanço?").
6. **Final irônico** em 1 ou 2 frases curtas que fecham a virada. O vídeo termina nessa palavra.

Dois modos: narrativa em terceira pessoa ("ele") no presente, ou "Imagine que você...". Frases curtas (por volta de 13 palavras), linguagem falada, sem jargão sem explicação na mesma frase. Cada frase é ilustrada ao pé da letra, e os objetos de cena carregam a piada.

---

## 2. Contorno

**No mundo 3D** (`motor/ink.ts`)
- Cerca de três quartos das bordas do cenário têm linha preta: silhuetas contra o céu, saltos de profundidade (um objeto na frente de outro), dobras convexas (quinas de caixa, tampos, topos de muro, molduras de janela) e contatos (objeto no chão).
- **Não têm linha:** encontros côncavos de parede com chão, rodapés e a linha do horizonte do mar.
- Largura de **~3 px**, quase constante na tela: perto 3,1 px, médio 2,8 px, longe ~2,2 px, ficando um pouco mais clara ao longe. Não engrossa com a perspectiva.
- Cor quase preta neutra, **#0b0a0c**. Nítida (só com antisserrilhado). Só fica macia onde o desfoque de lente borra o fundo inteiro.
- As dobras ficam um pouco mais finas que as silhuetas (~0,7x).
- O contorno é uma passada própria, **antes** do desfoque: se estiver na mesma passada, o desfoque apaga a linha.
- Os bonecos, o céu, as nuvens, a fumaça e os cartões de efeito ficam fora do contorno do mundo (camada `NOINK`). Nada de retângulo em volta de boneco nem contorno duplo.
- Linhas como frestas de tábua, rejunte e emenda de telha são **pintadas na textura**, não feitas pelo contorno (seção 6).
- No quadro inteiro, a tinta ocupa **2 a 2,6 % dos pixels**. Muito mais que isso é linha grossa demais.

**Nos bonecos** (desenhados, não vindos do 3D)
- Linha própria, mais grossa (~4,6 px), cor **ameixa #241726** (nunca preto puro), com espessura variando ~3:1: mais grossa embaixo e do lado da sombra.

---

## 3. Cor e tom

**Dia**
- Brilho mediano (Y') **~0,57**. Quase-brancos chegando a **0,97** (p99).
- **Nenhuma área preta.** Os escuros são coloridos e levantados: p5 fora do contorno ~0,23; ponto de preto quente, perto de RGB (35,19,20).
- Superfícies iluminadas bem coloridas: croma C* mediana **≥ 32**, p90 **≥ 55**.
- Vinheta leve: os cantos ~14 % mais escuros que o centro.
- Céu no alto **#5e93d9** (a mais saturada perto de #3d95ee), clareando até **#9fb6e6** no horizonte.

**Pôr do sol (luz dourada)**
- Brilho mediano ~0,52; saturação HSV mediana ~0,45 (o erro comum é laranja demais, 0,7).
- **Sombras azul-violeta, nunca marrons.**
- Cores variadas: cerca de 20 % de vermelho e rosa (#f09a93, #d588a5) e 17 % de azul, violeta e magenta (#717be8, #8967b1, #a065a0), não só laranja.
- Céu de pêssego brilhante no horizonte (#ffd08a) até malva e índigo no alto; vinheta mais forte que de dia.

**Cores de tinta para superfícies iluminadas de dia** (`motor/paint.ts`, `build.ts`)

| Família | Alvo na tela |
|---|---|
| Vermelho | #e85648 |
| Laranja e madeira | #e3b684 |
| Amarelo | #d3c677 (nunca amarelo-limão) |
| Verde | #7fbc4e / #5ab04c |
| Azul-celeste | #93c6f9 |
| Azul | #7980b0 |

**Escuros coloridos no lugar do preto** (chapéus, casacos, correntes, ferro): marinho #262c51, berinjela #2e2439, ameixa #3d2530, vinho #4d2725. Nunca preto puro.

**Correção de cor** (`motor/grade.ts`)
- Ordem do acabamento: contorno → desfoque → bloom → tone map NEUTRAL → cor.
- Dia: levanta os pretos com um toque quente, clareia os meios-tons, suaviza o topo, satura meios-tons e altos, esfria um pouco os meios-tons amarelados, vinheta leve.
- Dourado: clareia forte, **tira** saturação das sombras e meios-tons, empurra as sombras para azul-violeta, vinheta mais forte. Aplique com força 0,8.
- Granulação desligada: deixa o arquivo 4x maior e vira borrão no YouTube.
- A correção não conserta tinta escura ou sem cor, sombra marrom ou família de cor ausente. Isso se resolve no material.

---

## 4. Luz e sombra

**Direção do sol** (fixa em cada cena, relativa à câmera; `motor/lights.ts`)
- Dia: sol de lado e um pouco atrás, do lado direito da tela (azimute ~75°, elevação ~48°). Assim as sombras atravessam o quadro e as fachadas têm um lado claro e um escuro. Evite luz de frente.
- Pôr do sol: **contraluz** (sol à frente da câmera, azimute 0 a 40°, elevação 3 a 15°), com sombras longas vindo na direção da câmera e o disco do sol brilhando na borda.

**Sombras na mesma superfície**
- Dia: a sombra fica com 50 % do brilho da parte iluminada, um pouco mais vermelha e **mais** saturada (nunca cinza ou lamacenta). Razão linear de 2,8 a 4,4:1 (mediana 3,5:1).
- Pôr do sol: a sombra vira azul-violeta sobre o chão laranja (ex.: chão #db9044, sombra #5b5173).
- Na prática: um termo de "tom de sombra" no material, onde o sol não bate (`twoTone` em `motor/shade.ts`).
- Borda das sombras nítida: 3 a 12 px de transição. Sombras mais macias só por causa do desfoque.
- Sem oclusão ambiente: o contato com o chão é a linha de contorno mais uma sombra.

**Bonecos sob a luz** (`motor/cardshade.ts`)
- Cabeças sempre claras: brilho ~0,97, nunca abaixo de 0,86, em qualquer luz.
- Pegam a cor da luz da cena como tom (de dia quase branco; no pôr do sol #fddeb6; luar #b1ace7).
- Degradê suave de lado na direção do sol (~14 % na cabeça, 20 a 25 % no tronco), topo um pouco mais claro, meia-lua de sombra lavanda do lado oposto.
- Sem luz de recorte (rim) e sem emissão: o boneco é iluminado pela cena, não colado em cima.
- Sombra no chão: de dia uma mancha suave deslocada para longe do sol (~metade do brilho); no pôr do sol, sombras longas e suaves.

**Brilho e reflexos**
- Bloom só no que emite luz (sol, lâmpadas, fogo, janelas acesas) e nos brancos verdadeiros. Rostos nunca brilham.
- Brilho especular só em metal (canhão, panela de cobre, armadura): uma faixa larga e suave. Madeira, chão e bonecos sem brilho.
- Névoa de distância: azul de dia, pêssego e rosa no pôr do sol, violeta à noite (seção 5).

---

## 5. Profundidade e enquadramento

**Desfoque de lente** (`motor/lensblur.ts` + `dofAt` em cada história)
- Ligado em **cerca de 1/3 dos quadros**, escolhido por batida: closes, planos médios, inserts e planos com objeto em primeiro plano.
- Força do fundo quando ligado (círculo de confusão a 1080 de largura): close 12 a 16 px, plano médio 10 a 12, plano inteiro ~8, plano geral ~5, aberto e aéreo 0.
- Foco nos olhos da fileira da frente.
- Sem mudança de foco dentro do plano. Pulsos de desfoque do quadro inteiro (0,3 a 1 s) só em algumas trocas.

**Primeiro plano**
- Em cerca de 1/3 dos closes e planos médios há um objeto perto da lente (um poste, um elo de corrente, uma bandeira, o ombro ou chapéu de alguém) cobrindo 10 a 25 % de uma borda, bem desfocado.
- Nada a menos de ~2 m da lente: vira uma mancha gigante cortada na borda.

**Ar e céu**
- A névoa tem a mesma cor do horizonte. Os objetos no horizonte ficam ~40 % mais perto da cor do céu que os de perto, e os escuros distantes clareiam ~15 %. Sem isso, a cidade ao fundo fica escura e saturada demais.
- Névoa linear de ~25 a 420 m de dia (20 a 360 m no pôr do sol).
- O céu de dia fica azul fundo e saturado já a ~20° acima do horizonte, com o horizonte claro. A razão de brilho horizonte/alto do céu é ~1,3. Céu chapado e desbotado é o erro mais comum.
- No pôr do sol: horizonte pêssego claro até ~3°, depois malva e índigo. Não deixe o laranja e o roxo se misturarem cedo (fica lamacento).

**Enquadramento**

| Plano | Frequência | Topo da cabeça (altura da tela) | Pés |
|---|---|---|---|
| Close | 3 % | 0,28 | cortados |
| Plano médio | 27 % | 0,35 | cortados em ~0,80 |
| Plano inteiro | 28 % | 0,38 | 0,75 |
| Plano geral | 12 % | 0,50 | 0,64 |
| Muito aberto | 8 % | 0,51 | 0,59 |
| Inserts (objeto, detalhe) | 22 % | – | – |

- Horizonte em ~0,45 da altura. Personagens no meio da altura da tela.
- Câmera na altura dos olhos em ~80 % dos planos (~0,8 da altura do boneco), alta em ~11 %, baixa em ~3 %. Poucos planos muito baixos.
- Campo de visão de 34 a 46°.
- Câmera inclinada (dutch) é rara, só em quedas e dramas.
- Pé cortado sem querer: abaixe o ponto para onde a câmera olha até os pés entrarem.

---

## 6. Texturas

**Regra geral:** cada superfície é pintada com poucos campos de cor chapada, com variação só nas formas grandes. Sem textura fotográfica e sem granulação. As linhas pintadas (frestas, rejunte, juntas) são finas (3 a 5 px a 1080) e mais claras que o contorno: ~0,7 a 0,9 da largura dele e metade do contraste, para nunca competir com as silhuetas.

| Superfície | Como pintar |
|---|---|
| Tábuas e decks | Ao sol bem claros (L* 72 a 80; ex.: #f8bb60 / #dea04b). Pouca variação entre tábuas. Frestas com ~4 % da largura da tábua, escuras (#571e00), uma borda clara de um lado e uma escura do outro. Veio da madeira suave, nunca parecendo outra fresta |
| Madeira de parede, casco, vigas | Cores de tinta vivas (água #a0c5c5, roxo #7a3c70, vermelho #d33414) com linhas finas; madeira na sombra nunca abaixo de L* ~27 |
| Pedra, laje, tijolo | Blocos neutros e claros ao sol (C* ~10, L* ~75), bisel claro no topo e escuro embaixo, rejunte fino e claro, pontinhos e pequenas rachaduras. Sem calçamento em "bolinhas": use paralelepípedos desencontrados |
| Fachadas | Reboco creme, salmão, vermelho, ripas água com acabamento creme; molduras brancas finas; vidro em azul-violeta médio com dois reflexos diagonais; venezianas violeta-azuladas; às vezes cortina rosa |
| Telhados | Terracota clara (#dc8872 / #c87563 / #ec9c87), juntas finas, **sem** contorno em cada telha; ardósia clara; palha com riscos |
| Grama | Verde vivo (#71b038 / #7dbf3f), manchas largas de variação, algumas flores e tufos. Sombra na grama esverdeada-azulada (#305c54) |
| Areia e terra | Chapadas e lisas, só algumas pedrinhas claras. Sombra no chão azul-violeta ou malva |
| Pedras | Dois planos chapados: face iluminada quente e face de sombra fria, quase sem linhas |
| Metal e ferro | Como um material de estúdio: meios-tons azul-acinzentados, uma faixa clara larga em 25 a 30 % da área, escuros parando em L* ~19 (nunca preto) |
| Água | Degradê vertical saturado: mais claro e ciano no horizonte, mais fundo perto da câmera. Marcas de onda esparsas e horizontais que rareiam perto da câmera (~1,5 a 5 % da área longe, menos de 1 % perto), cada crista com um vale escuro logo abaixo. No pôr do sol, azul-violeta saturado |
| Nuvens | Três tons, com a parte de baixo lavanda. Nunca uma cor só |

Placa pintada com o sol de lado fica cinza e ilegível: use material sem luz na face da placa.

---

## 7. Bonecos

**Bonecos 2D** (`motor/toon.ts`, desenhados em canvas 600x1000, sola em y = 975)
- **Proporções:** adulto com 3,5 cabeças de altura (cabeça 1 : tronco 1,1 : pernas 1,4); criança com 2,85 cabeças (cabeça quase do tamanho do adulto, corpo menor). Tronco de feijão: base redonda, mais largo embaixo.
- **Cabeça:** não é um círculo perfeito. Formato de feijão (altura 0,94 da largura), queixo mais fino, leve saliência para o lado em que olha, inclinação de ±4°, pequena variação por personagem.
- **Membros:** pernas e braços são traços finos (~6 % da largura da cabeça), mãos são pontinhos de tinta, pés são traços curtos. Tubos grossos, mãos em bola cor de pele e botas ovais dão a cara de "figurinha barata".
- **Linha:** ameixa #241726, grossa-fina (seção 2); detalhes internos com 0,4 a 0,9 da espessura.
- **Rostos:** olhos a 0,26 da largura da cabeça de distância, na linha do centro; olho padrão "pálpebra caída" (impassível); sem blush e sem brilho no olho; sobrancelhas grossas afinando para fora; bocas pequenas. Os traços deslizam ~0,07 da largura para o lado em que o boneco olha.
- **Biblioteca de expressões:** neutro, sério, sorriso largo, gargalhada, assobio, nervoso (com gota de suor), choque (olhos brancos enormes quase encostados, boca em O), alívio, tonto (espirais), dor, sorriso fechado, lambendo os beiços.
- **Peles:** #ffe2c2, #f5c9a0, #ecd0b6, #c99067, sempre aparecendo claras na tela (brilho ≥ 0,85).

**Bonecos 3D** (`historias/dumont3d/chars.ts`)
- Cabeça cor de pele com cabelo, corpo de feijão na cor da roupa, sem pescoço.
- Braços e pernas em dois pedaços, **com cotovelo e joelho que dobram**; mãozinhas e sapatos redondos.
- Rosto desenhado na frente da cabeça (camada `NOINK`), com as mesmas regras de rosto acima.
- Sombreado em 3 degraus. Se o rosto ficar sujo ou escuro, clareie o degrau mais escuro.
- Respiração, chapéu balançando e ginga na caminhada já vêm prontos.
- O erro a evitar é o "manequim": cabeça branca, braço duro, movimento robótico.

---

## 8. Movimento

**Câmera** (`CAMS` / `KEYS` em cada história)
- **Quase nunca parada:** ~65 % dos quadros têm movimento, e mesmo nas esperas a câmera avança devagar (0,15 a 0,35 % de zoom por quadro; 0,6 %/quadro por ~35 quadros nas palavras de impacto). Espera parada parece vídeo congelado. Nenhuma parada de 4 quadros ou mais.
- **Movimentos deslizam, não saltam:** aceleração e desaceleração simétricas, ~10 quadros para entrar e ~10 para sair, ~23 quadros no total, pico de ~14 a 16 px por quadro (a 720 de largura). Movimento de 3 quadros parece barato.
- **Cortes secos quase nunca** (0 ou 1 por vídeo): as trocas são movimentos contínuos (seguir um objeto de um assunto a outro, chicote com borrão de movimento, atravessar uma janela) ou fusões de 6 a 8 quadros ao mudar de lugar. Os "cortes" são quase sempre flashes brancos de 4 quadros.
- **Chicote** (whip pan): raro, no máximo um por vídeo, sempre com borrão de movimento forte.
- **Rolagem:** ~3 por 10 s, ~4° em ~18 quadros, nas batidas de ênfase.
- **Impacto:** tremida de 6 a 7 quadros que troca de lado **a cada quadro** (~3 px a 720, rolagem ±0,1 a 0,35°) e some rápido. O avanço da câmera para no impacto.
- Sem tremor de câmera na mão.
- Câmera não pode entrar em parede nem passar pelos bonecos da frente. Para aproximar numa espera, mude o campo de visão (zoom de lente) em vez de andar com a câmera.
- Em diálogo no 3D: um plano de cada um, com a câmera atrás e ao lado de quem escuta, nunca entre os dois. Distância mínima de 0,8 m até qualquer cabeça.

**Bonecos**
- Animados em "uns" (cada quadro muda quando o boneco se mexe). Quem está parado fica totalmente parado. Sem tremer a linha, sem squash and stretch exagerado.
- **Reação antes da palavra:** a mudança de expressão ou ação cai 0 a 3 quadros **antes** da palavra, e a troca é instantânea (1 quadro).
- **Caminhada:** passo de 9 a 12 quadros; o corpo sobe e desce 3 a 7 % da altura (mais baixo no contato); inclinação de 1° a 7° para a frente a cada passo; o pé de apoio fica preso ao chão (nada de patinar). Sombra de contato sob os pés.
- **Piscadas:** a cada 0,5 a 2,3 s, em 4 quadros (meio, fechado, fechado, meio), e uma piscada em cada troca de expressão.
- **Antecipação:** pulo com 2 a 3 quadros de agachamento; golpe com ~6 quadros segurando para trás, 1 quadro de golpe na palavra e um flash de 4 a 5 quadros.
- Gesto com impulso: recua um pouco antes e passa um pouco do ponto depois (nada de braço de robô).
- Multidão parada enquanto a câmera se move; figurantes ao fundo só se mexem quando a história pede.

---

## 9. Efeitos

Fogo de disparo, explosões de brilho, faíscas no impacto, respingos, linhas de velocidade, nuvens de poeira, notas musicais, estrelinhas e feixes de luz. Todos desenhados como cartões 2D chapados dentro da cena 3D, recebendo a luz dela.

Um flash branco de 4 quadros depois do gancho e nas trocas de lugar ou de tempo.

---

## 10. O que o medidor confere

`python ferramentas/medidor_estilo.py fotos <quadros>` ou `... video <video.mp4>`, com `--luz dia` (padrão) ou `--luz dourada`. Cada item sai como **OK** (ideal), **~~** (aceitável) ou **!!** (fora).

| Item | Ideal (dia) | Aceitável | Seção |
|---|---|---|---|
| Brilho mediano | 0,50 a 0,66 | 0,40 a 0,75 | 3 |
| Quase-brancos (p99) | ≥ 0,89 | ≥ 0,80 | 3, 7 |
| Pretos fora do contorno (p5) | ≥ 0,15 | ≥ 0,03 | 3 |
| Áreas pretas grandes | ≤ 1,5 % | ≤ 15 % | 3, 6 |
| Contorno (pixels finos e escuros) | 1 a 4 % | 0,5 a 6 % | 2 |
| Cor das superfícies iluminadas (C* mediana) | ≥ 30 | ≥ 15 | 3, 6 |
| Cor viva (C* p90) | ≥ 50 | ≥ 40 | 3, 6 |
| Saturação no pôr do sol (só `--luz dourada`) | ≤ 0,55 | ≤ 0,65 | 3, 4 |
| Quadros com fundo desfocado (só vídeo) | 20 a 45 % | 10 a 60 % | 5 |
| Maior sequência de câmera parada (só vídeo) | ≤ 3 quadros | ≤ 8 | 8 |
| Quadros parados no total (só vídeo) | ≤ 15 % | ≤ 25 % | 8 |

As faixas "aceitáveis" foram calibradas nos quadros dos três exemplos da skill. Os exemplos ainda não chegam ao ideal em pretos e cor (chapéus e janelas quase pretos), e esse é o primeiro lugar a melhorar numa história nova.

Um item fora do alvo nem sempre é erro: o vídeo da Torre de Pisa mede 8 itens no ideal, mas a cor das superfícies iluminadas sai baixa porque o assunto principal é uma torre branca. Leia cada aviso junto com o que está na tela.
