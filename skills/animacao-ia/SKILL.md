---
name: animacao-ia
description: Faz shorts animados verticais (15 a 75 s) que contam uma história real com virada, em 2D (bonecos chapados num mundo 3D pintado) ou 3D (bonecos com volume, cotovelo e joelho), com contorno preto, céu saturado, fundo desfocado, câmera deslizando, narração, sons e música feitos por código, renderizados com three.js no Remotion. Use quando pedirem um short ou desenho animado contando uma história, ou digitarem /animacao-ia.
---

# Animação IA: shorts de história com virada

O resultado é um vídeo vertical que conta um fato real e surpreendente, com bonecos simpáticos num mundo 3D colorido e uma explicação que vira a história no fim. Tudo é feito em código, no computador da pessoa: o mundo, os bonecos, a câmera, os efeitos, a trilha e a mixagem. Nenhum gerador de vídeo por IA é usado.

## Primeiro: 2D ou 3D?

Antes de qualquer outra coisa, pergunte numa frase só, a menos que o pedido já diga:

> Você quer **2D** (bonecos chapados, tipo figurinha, andando num mundo 3D) ou **3D** (bonecos com volume, luz e sombra, e a câmera girando em volta deles)?

- **2D:** parta de `src/videos/pisa/` (curto, 12,6 s) ou de `src/videos/ponte/` (longo, 67 s).
- **3D:** parta de `src/videos/dumont3d/` e leia a seção "Modo 3D" antes de mexer em bonecos e câmera.

## Regras da casa (o usuário pode mudar)

- Português do Brasil.
- Sem legenda nem texto dentro do desenho.
- Uma voz só, num tom firme e rápido.
- Piadas são fatos reais pesquisados.
- A história, os bonecos e a voz são sempre do usuário. Nunca copie roteiro, personagem ou cena de um vídeo de outra pessoa, e nunca cite canais de referência.
- Mixagem: voz sem tratamento, trilha +3 dB e efeitos -6 dB em relação ao nível "natural" de cada um.
- Entrega final em vertical 2K (1440x2560).
- Salve o trabalho depois de cada etapa.

## O que tem nesta pasta

| Caminho | O que é |
|---|---|
| `referencias/manual-do-estilo.md` | O estilo em números e regras: roteiro, contorno, cor, luz, profundidade, texturas, bonecos, movimento, efeitos |
| `referencias/modelo-roteiro.md` | Modelo de roteiro: fatos com fonte, frases por batida, palavras-chave e plano das cenas |
| `referencias/quadros/`, `referencias/folhas/` | Quadros renderizados dos três exemplos, para comparar lado a lado |
| `codigo/montar-projeto.sh` | Monta um projeto pronto para renderizar |
| `codigo/projeto/` | A base do projeto Remotion (`package.json`, `tsconfig.json`, `src/Root.tsx`, script de fotos) |
| `codigo/motor/` | O visual compartilhado: contorno, lente, correção de cor, luzes, sombreado, texturas pintadas e o desenho dos bonecos 2D |
| `codigo/historias/` | Os três exemplos: `pisa/` (2D, 12,6 s), `ponte/` (2D, 67 s) e `dumont3d/` (3D, 20 s) |
| `codigo/som/` | Trilha, efeitos e mixagem feitos por código (o exemplo completo é o da ponte) |
| `codigo/ferramentas/` | Fotos de conferência, lado a lado, medidor de estilo, conferência quadro a quadro, junção de cópias, referência pessoal |
| `LICENSE`, `CREDITOS.md` | Licença MIT do código de base e os créditos |

## Preparar o projeto (primeira vez)

1. Confira se o computador tem **Node**, **ffmpeg**, **Google Chrome** e **Python 3** com `numpy`, `scipy` e `pillow` (`pip install numpy scipy pillow`).
2. Monte o projeto numa pasta com espaço em disco:
   `bash <pasta-da-skill>/codigo/montar-projeto.sh ~/Videos/animacao`
   O script copia a base, o motor (para `src/motor/`), os três exemplos (para `src/videos/`), o som e as ferramentas, e roda o `npm install`.
3. Teste: `COMP=PisaShort node scripts/fotos.mjs out/teste/x_ 120 0.5` deve gerar uma foto da Torre de Pisa.

Na Mac, o script de fotos usa o Chrome instalado e GPU por ANGLE. Em Linux sem GPU, use `GL=swangle` e `CHROME=<caminho do chrome>`.

## Passo a passo

### 1. Tema e fatos
- Escolha uma história verdadeira e surpreendente, com causa e efeito **físicos** (precisa dar para mostrar) e uma comparação do dia a dia que explique o mecanismo.
- Pesquise na web e escreva os fatos, cada um com a fonte, no topo de `out/<nome>/ROTEIRO.md` (copie `referencias/modelo-roteiro.md`). Confira cada data e número antes de escrever o roteiro.

### 2. Roteiro
- Siga a fórmula da seção 1 do manual: gancho, cenário, escalada, mistério, "Sabe por quê?", final irônico.
- Ritmo de ~3,7 palavras por segundo. Curto também funciona: a Torre de Pisa tem 5 frases.
- Na escalada cabe uma linha dupla seca ("Por sorte... / Por azar...").
- Nunca descreva o que a pessoa já está vendo.
- Mostre o roteiro ao usuário e espere o "ok" antes de animar.

### 3. Voz e tempo de cada palavra
- A voz vem da pessoa (gravada), do ElevenLabs (se ela tiver conta) ou de uma voz grátis local (Piper ou Kokoro, ambas com vozes em português).
- Salve em `voice/voice.wav` e tire o tempo de cada palavra em `voice/words.json`, com qualquer transcrição que dê tempo por palavra (por exemplo faster-whisper com `word_timestamps`). Confira os tempos à mão.
- Tudo é sincronizado pelo `words.json`.

### 4. Plano das cenas
Copie o exemplo de partida para `src/videos/<nome>/`, renomeie a composição e registre-a em `src/Root.tsx`. No modo 2D, a história mora no `story.ts`:
- `TOTAL`: duração em quadros (30 por segundo).
- Os tempos das palavras-chave no topo (na Pisa, `T_SINK`, `T_WAR`...).
- `SHOTS`: cada cena com início e fim em quadros, luz (`day` ou `golden`) e o que a multidão faz.
- `XFADE`: fusões nas trocas de lugar ou de tempo. `FLASH_AT`: um flash branco depois do gancho.
- `CAMS`: a câmera de cada cena, com chaves `{f, dur?, cut?, s: f => {pos, look, fov, roll}}`.
- `KICKS`: tremidas de impacto. `DOF` e `dofAt`: desfoque por batida. `FOREGROUND`: objetos em primeiro plano.
- Toda reação visual cai de 0 a 3 quadros **antes** da palavra dela.
- Regras de câmera, desfoque e enquadramento nas seções 5 e 8 do manual.

### 5. Mundo
- `src/motor/lights.ts`: luzes e paleta de céu, rio e nuvens para cada luz.
- `src/motor/shade.ts`: o sombreado em dois tons (sombra colorida, nunca cinza ou marrom).
- `src/videos/<nome>/build.ts`: cidade, casas e objetos, sem nada bloqueando a câmera. A altura do chão é o `D0` do `story.ts`.
- `src/motor/paint.ts`: texturas pintadas em Canvas2D, com frestas e rejuntes como tons escuros finos.
- `src/videos/<nome>/world.ts`: céu em shader, névoa da cor do horizonte, água, a pose de tudo em cada quadro e o sol fixo por cena, relativo à câmera. Na Pisa, a torre é montada andar por andar (`FLOOR_H`, `poseTower`) para afundar, inclinar e entortar (`CURVE`).
- A ponte carrega objetos do pacote gratuito Kenney (CC0) de `public/bridge/kenney/`, se existirem. Sem eles, faça árvores e objetos simples em código. Materiais do Kenney chegam verde-azulados: recolora pelo nome do material.
- Cores, céu, névoa e texturas: seções 3, 4, 5 e 6 do manual.

### 6. Bonecos 2D
- `src/motor/toon.ts`: a caneta de desenho (`Pen`) em Canvas2D, numa tela de 600x1000 com a sola em y = 975. Cabeça de feijão, braços de palito, contorno ameixa de espessura variável e a biblioteca de rostos.
- `src/videos/<nome>/cast.ts`: cartões virados para a câmera, multidões, cartões de efeito, piscadas e caminhada, todos na camada `NOINK`. Na Pisa: turistas, pedreiros com martelo (que se assustam na palavra "afundar") e soldados marchando.
- `src/motor/cardshade.ts`: os cartões recebem a luz da cena, sem emissão.
- Proporções, rostos e movimento: seções 7 e 8 do manual.

### 7. Acabamento
- Fica no componente da composição (`Pisa.tsx`, `Bridge.tsx`) mais `motor/ink.ts`, `motor/lensblur.ts` e `motor/grade.ts`.
- Ordem: contorno → desfoque de lente → bloom → tone map NEUTRAL → correção de cor, com MSAA 4.
- Todo parâmetro em pixel escala com a altura de saída dividida por 1920.
- Monte o `EffectComposer` do pacote `postprocessing` à mão (veja "Consertos"). Nunca use o `<EffectComposer>` do `@react-three/postprocessing`.

### 8. Som
- `som/` é uma trilha completa feita por código: `sfx_gen.py` sintetiza os efeitos, `instruments.py` os instrumentos, `music.py` compõe a trilha, `sfx.py` posiciona os efeitos nos quadros, `timeline.py` espelha a linha do tempo da imagem e `mix.py` mixa tudo (48 kHz, duração exata, volume final medido).
- O exemplo é o da ponte (`som/exemplo_cues_ponte.md` mostra o resultado). Para uma história nova, copie `som/` para `som_<nome>/` e reescreva a tabela de eventos do `timeline.py`, as seções da trilha em `music.py` e a lista de efeitos em `sfx.py`. A voz vem de `voice/voice.wav` e `voice/words.json` na raiz do projeto.
- Saídas: `mix.wav`, as trilhas separadas (voz, música, efeitos) e uma folha de deixas.
- Trave os tempos da imagem antes de fazer o som. Se o tempo mudar depois, refaça o som.

### 9. Conferência do visual
- Fotos de quadros escolhidos: `COMP=<Composição> node scripts/fotos.mjs out/<nome>/x_ 100,400 0.5`.
- Lado a lado com as referências: `python ferramentas/lado_a_lado.py out/<nome>/sbs.jpg --nosso out/<nome>/x_100.jpg ... --ref <skill>/referencias/quadros/pisa_140.jpg ...`.
- Medidor de estilo: `python ferramentas/medidor_estilo.py fotos 'out/<nome>/x_*.jpg'` (use `--luz dourada` para cenas de pôr do sol). Corrija primeiro o que sair como `!!`.
- Olhe foto por foto: câmera dentro de parede, boneco cortado na borda, boneco sumido, cor errada.

### 10. Render final
- Mac: `TMPDIR=<pasta com espaço> npx remotion render src/index.ts <Composição> out/<nome>/video.mp4 --codec h264 --crf 16 --scale 1.3333 --gl=angle --browser-executable "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`.
- Linux sem GPU: troque por `--gl=swangle` e o caminho do Chrome. É bem mais lento.
- **Sempre com `--concurrency 1`** no comando de render. Com várias abas renderizando ao mesmo tempo, algumas abas saem com brilho diferente e o vídeo fica piscando (conferido em 10/12/2026). É mais lento, mas sai certo.
- O Remotion grava uma faixa de áudio muda. Junte o som assim:
  `ffmpeg -i out/<nome>/video.mp4 -i som/mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -shortest out/<nome>/final.mp4`.

### 11. Conferência do vídeo e entrega
- Gere o mapa das cenas: `python ferramentas/cenas_json.py src/videos/<nome>/story.ts out/<nome>/cenas.json` (no 3D, passe os flashes com `--flash`).
- Conferência quadro a quadro: `python ferramentas/conferir_video.py out/<nome>/final.mp4 out/<nome>/qa out/<nome>/cenas.json`. Ela procura quadros pretos, brancos, congelados e saltos (ignorando flashes e fusões planejados), mede o volume e gera folhas de 2 s.
- Medidor no vídeo inteiro: `python ferramentas/medidor_estilo.py video out/<nome>/final.mp4` (inclui câmera parada e desfoque).
- Entregue o `final.mp4` e anote no `ROTEIRO.md` o que foi feito e o que ficou fora do alvo.

## Consertos já conhecidos

- **Vídeo piscando (claro e escuro alternando).** Foi renderizado em paralelo. Refaça com `--concurrency 1`. Para conferir, a ferramenta `conferir_video.py` acusa os saltos de brilho.
- **Vídeo todo branco, só com o céu.** Com React 19 e @react-three/fiber 9, o `<EffectComposer>` do `@react-three/postprocessing` 3.x não desenha nada. Para diagnosticar: um cubo vermelho sem efeitos aparece, e a cena aparece com `--props='{"nopost":true}'`. O conserto já está nos exemplos: criar à mão `new EffectComposer(gl, { multisampling: 4, frameBufferType: HalfFloatType })` com `RenderPass` e as passadas de contorno, lente, bloom e cor, renderizar em `useFrame(..., 1)` e usar `alpha: false` no `gl` do `ThreeCanvas`.
- **Bonecos sumindo.** Andar com a câmera em direção a um ponto distante faz ela passar pelos bonecos da frente. Nas esperas, aproxime com zoom de lente (mexendo no `fov`; veja `dolly()` na Pisa) e deixe a câmera e a multidão mais para trás.
- **Inclinação que não aparece.** Uma inclinação real pequena (a da torre é ~4°) some no vídeo. Exagere como desenho animado faz (na Pisa: 4,8° no toco, 7° pronta).
- **Pé cortado embaixo.** Abaixe o ponto para onde a câmera olha (`look` y) até os pés entrarem.
- **Downloads do Kenney bloqueados.** O carregamento é opcional; sem ele, objetos simples em código.
- **Mac:** renderize com `TMPDIR` numa pasta com espaço, o Chrome instalado (`--browser-executable`) e `--gl=angle`.

## Armadilhas

- Câmera dentro de casa: o filtro de linha de visão remove o que bloqueia a câmera.
- Contorno na mesma passada do desfoque é apagado: o contorno é uma passada própria, antes do desfoque.
- Parâmetros em pixel escalam com a resolução (fotos a 0,5, final a 1,333).
- **Disco:** cada render copia `public/` para a pasta temporária e não apaga. Use `TMPDIR` ou `REMOTION_TMP` num disco com espaço e apague as pastas `remotion-webpack-bundle-*` antigas quando nada estiver renderizando.
- Arquivos `.ts` de rascunho dentro de `out/` quebram o `tsc`: use `.txt`.
- Granulação deixa o arquivo 4x maior e vira borrão no YouTube. Deixe desligada.
- Balanço desenhado com uma corda só parece enforcamento: use sempre duas.
- Objeto a menos de ~2 m da lente vira uma mancha gigante cortada na borda.
- Placa pintada com o sol de lado fica cinza e ilegível: use material sem luz na face da placa.
- Espera parada parece vídeo congelado: toda espera precisa de um avanço lento.
- Depois de mexer no código, rode `npx tsc` antes de renderizar.

## Modo 3D (bonecos com volume)

Parta de `src/videos/dumont3d/` (composição `Dumont3D`). O mundo, a luz, o contorno, a lente e a cor vêm do mesmo `src/motor/` do 2D; mudam os bonecos e a câmera.

**`chars.ts`: os bonecos**
- `new Char(look)` com `shirt`, `skin`, `hat` (`panama`, `top`, `bowler`, `cap`, `bun`, `curly`, `hair`, `none`), `hatCol`, `hair`, `mustache`, `collar`, `tie`, `skirt` e `scale`.
- Corpo de feijão inteiro na cor da roupa, sem pescoço; cabeça cor de pele com cabelo; braços e pernas de dois pedaços com **cotovelo e joelho que dobram**; mãozinha e sapato redondos.
- Rosto desenhado em canvas na frente da cabeça (camada `NOINK`): `smile`, `grin`, `laugh`, `shock`, `proud`, `neutral`, `cheer` e `talk` (a boca mexe com `mouth`).
- `pose({...})` a cada quadro: `walk` (fase da caminhada, com joelho dobrando e ginga), `armL`/`armR` (abrir para o lado), `fwdL`/`fwdR` (levantar para a frente), `elbowL`/`elbowR`, `lean`, `hop`, `squash`, `tilt`, `nod`, `face`, `blink`. Respiração e chapéu balançando já vêm prontos.
- `hold`: um grupo preso na mão direita (a mala do exemplo é `suitcase()`); `roller(cor)` é mala de rodinha.
- Sombreado em 3 degraus pela textura `GRAD`. Rosto sujo ou escuro: clareie o degrau mais escuro.

**`scene.ts`: o mundo e a história**
- `T`: o instante de cada palavra-chave (s). `SHOTS`: cenas com início, fim e luz. `FLASHES`: flashes brancos nas trocas de lugar ou de tempo.
- `DumontWorld.update(f)` posiciona tudo no quadro `f`; cada cena é um `if (s.id === ...)`.
- `gest(t0, d)` dá impulso aos gestos (recua antes, passa do ponto depois). `flap()` mexe a boca enquanto o boneco fala.
- `KEYS`: a câmera por cena `{t, pos, look, fov, roll}`, com `CUTS` para cortes secos; `camAt` desliza com smootherstep e treme nos impactos (`kick`).
- `ANCH` + `warpF`: estica a coreografia para o tempo da SUA narração. Grave a voz, tire o tempo das palavras e ponha `[tempo na voz, tempo na coreografia]` para cada palavra-chave.
- Dois lugares num mundo só: o aeroporto fica na origem e Paris em `x + 1000` (`PX`). Use o mesmo truque para mudar de lugar sem recarregar nada.

**`Dumont.tsx`:** a composição, com a mesma cadeia de acabamento do 2D.

**Conferência e render:** `COMP=Dumont3D node scripts/fotos.mjs out/<nome>/x_ 30,120,200,290,375,460 0.4`; render como no passo 10, com a composição `Dumont3D`.

**Consertos do 3D**
- **Bonecos com cara de manequim** (cabeça branca, braço duro, movimento robótico): cabeça cor de pele com cabelo, corpo na cor da roupa, cotovelo e joelho, ginga na caminhada, respiração e gestos com impulso.
- **Câmera dentro da cabeça de alguém:** nos diálogos, um plano de cada um (câmera atrás e ao lado de quem escuta, olhando para quem fala), nunca entre os dois. Distância mínima de 0,8 m até cada cabeça.
- **Lugar pálido e vazio:** gente andando ao fundo (longe da câmera), cartazes coloridos, plantas, painéis; cores mais quentes.
- **Objeto antigo parecendo um monte de caixas:** construa pela estrutura real (o 14-Bis do exemplo é pipa de pano e bambu: células abertas com pano translúcido, varas finas em todas as arestas; veja `bis14()`).
- **Figurante ou planta tapando o plano:** tire da linha de visão.

**Personagem do canal:** crie um `Char` com o cabelo, a roupa e o jeito da pessoa (cachos = várias esferas de cabelo sobrepostas) e mostre de frente, de lado e de costas antes de usar na história.

## Ajustar o visual com vários agentes

Quando valer a pena dividir o trabalho de aproximar o visual de um alvo:
1. **Meça antes.** Rode o medidor e compare com o manual; anote os números, não adjetivos.
2. **Uma cópia por dono.** Cada agente trabalha numa cópia própria (`cp -R src copias/<papel>/src`) e só mexe nos arquivos do seu papel: câmera (`story.ts`/`scene.ts`), mundo (`world.ts`, `lights.ts`, `shade.ts`, `grade.ts`), materiais (`paint.ts`, `build.ts`), bonecos (`toon.ts`, `cast.ts`, `chars.ts`, `cardshade.ts`) e acabamento (`ink.ts`, `lensblur.ts`, o `.tsx` da composição). Divida arquivos, não só tarefas.
3. **Junte** com `python ferramentas/juntar_copias.py <historia>` (faz backup antes), rode `npx tsc` e atualize as cópias.
4. **Confira** com um agente novo: folhas lado a lado, nota de 0 a 10 por área e uma lista numerada de correções.

## Referências de estilo

- `referencias/quadros/` e `referencias/folhas/` são quadros dos três exemplos desta skill e podem ir junto quando ela for compartilhada.
- Para estudar outro estilo, cada pessoa cria a **própria** referência, só no computador dela: `bash ferramentas/referencia_pessoal.sh referencias-pessoais video1.mp4 video2.mp4`. Esses quadros pertencem a quem fez os vídeos: nunca entram na skill, no projeto compartilhado nem em publicações.
- Depois que um vídeo seu ficar bom, os melhores quadros dele viram a melhor referência para os próximos.

## Créditos

O código de base (motor, exemplos, som e ferramentas originais) vem do projeto Animated 2D/3D, de Mr omi e Davi Xavier, sob licença MIT (veja `LICENSE` e `CREDITOS.md`).
