# Brunus IA

Skills de IA em português, para qualquer pessoa usar.

## Skills

- **brunus-direto**: a IA responde com a ação primeiro, sem enrolação, e fecha toda resposta com o seu pedido principal, se ele acabou e 3 sugestões. Feita para quem tem TDAH ou pouco tempo. Adaptada da "i-have-adhd" de Ayoub Ghriss (MIT).
- **animacao-ia**: faz shorts animados verticais que contam uma história real com virada, em 2D ou 3D, com narração, efeitos e música feitos por código. Precisa de computador com Node, ffmpeg, Chrome e Python. Do projeto Animated 2D/3D, de Mr omi e Davi Xavier (MIT). Ficha com teste e limites em [`repertorio/animacao-ia.md`](repertorio/animacao-ia.md).

## Repertório de atualizações de IA

Novidades de IA que testamos e que valem a pena, cada uma com uma ficha: o que é, se funciona, o que precisa e os limites. Veja [`repertorio/`](repertorio/README.md).

## Como instalar

**No Claude Code**, cole estes dois comandos, um de cada vez:

```
/plugin marketplace add brunormachado-ctrl/BRUNUS_IA
/plugin install brunus-ia@brunus-ia
```

**Em outros programas de IA** (Cursor, Codex e outros), cole no terminal:

```
npx skills add brunormachado-ctrl/BRUNUS_IA
```

Depois é só digitar `/brunus-direto` para ligar, ou `/animacao-ia` seguido da história. Para desligar, diga "desliga o direto".

## Seu jeito pessoal

A skill é igual para todos. Suas preferências (tom, horário, o que nunca fazer) ficam no seu próprio arquivo CLAUDE.md, fora da skill.
