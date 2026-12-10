# Modelo de roteiro

Copie para `out/<nome>/ROTEIRO.md` em cada história nova e preencha na ordem. O exemplo usa a Torre de Pisa (`src/videos/pisa/`).

## 1. Fatos (com fonte)

Cada fato numa linha, com a fonte. Confira datas e números antes de escrever o roteiro.

- A construção começou em 1173; no 2º andar (por volta de 1178) a torre começou a afundar no solo mole. Fonte: ...
- Guerras pararam a obra por quase 100 anos, e nesse tempo o solo se assentou. Fonte: ...
- Na retomada, os andares de cima foram feitos tortos para o outro lado, para compensar; por isso a torre é curva. Fonte: ...

**Comparação do dia a dia:** (a ideia física explicada com algo que todo mundo já viveu)

## 2. Roteiro

Uma frase por linha, marcando a batida da fórmula (manual do estilo, seção 1). Ritmo de ~3,7 palavras por segundo.

| # | Batida | Frase | Duração estimada |
|---|---|---|---|
| 1 | Gancho | A torre mais famosa da Itália só tá de pé porque uma guerra parou a obra. | 3,9 s |
| 2 | Ação / estalo | No segundo andar, ela começou a afundar. | 1,9 s |
| 3 | Explicação | A guerra parou tudo por cem anos, o barro firmou... | 2,7 s |
| 4 | Virada | Quando voltaram, fizeram o resto torto pro outro lado, pra disfarçar... | 2,9 s |
| 5 | Final | ...e ela não caiu. | 1,2 s |

Roteiros mais longos seguem a fórmula completa: gancho, cenário, escalada (3 a 6 batidas), mistério, "Sabe por quê?" com a comparação, final irônico.

## 3. Palavras-chave e cenas

Depois da voz gravada e do `words.json`, anote o instante de cada palavra em que algo acontece na tela. Elas viram as constantes do topo do `story.ts`, e cada reação cai 0 a 3 quadros antes da palavra.

| Palavra | Tempo na voz | O que acontece |
|---|---|---|
| "afundar" | 5,06 s | a torre afunda; os pedreiros se assustam |
| "guerra" | 5,50 s | soldados marcham passando pelo toco |
| "firmou" | 7,66 s | luz do fim de tarde; o solo assenta |
| "não caiu" | 11,50 s | a torre pronta; os turistas comemoram |

| Cena | Quadros | Luz | Câmera | Quem aparece |
|---|---|---|---|---|
| 1 | 0 a 108 | dia | avanço lento na torre inclinada | turistas fazendo pose |
| 2 | 108 a 163 | dia | ... | pedreiros |
| ... | | | | |

## 4. Anotações de entrega

- O que ficou fora do alvo no medidor de estilo e por quê:
- Fontes da trilha e dos efeitos (se não forem todos feitos por código):
