# Brunus IA

Skills de IA em português, para qualquer pessoa usar.

## Skills

- **brunus-direto**: a IA responde com a ação primeiro, sem enrolação, e fecha toda resposta com o seu pedido principal, se ele acabou e 3 sugestões. Feita para quem tem TDAH ou pouco tempo. Adaptada da "i-have-adhd" de Ayoub Ghriss (MIT).
- **animacao-ia**: faz shorts animados verticais que contam uma história real com virada, em 2D ou 3D, com narração, efeitos e música feitos por código. Precisa de computador com Node, ffmpeg, Chrome e Python. Do projeto Animated 2D/3D, de Mr omi e Davi Xavier (MIT). Ficha com teste e limites em [`repertorio/animacao-ia.md`](repertorio/animacao-ia.md).
- **autonomia-total**: liberação total para a IA decidir e fazer sem pedir autorização, gravando a autorização em 3 lugares e o motivo de cada escolha. Passo a passo do modo Auto e do Bypass em [`repertorio/autonomia-total.md`](repertorio/autonomia-total.md).
- **escrita**: a porta única para qualquer texto. Lê o pedido e escolhe entre simplificar, história, gancho, tirar cara de robô e voz própria. Funciona sozinha e fica melhor com o pacote social-media-skills instalado.
- **simplificar**: deixa texto difícil fácil de entender na primeira leitura, sem perder número, prazo ou condição.
- **obra**: o começo padrão de toda obra de programação: brainstorm, confere o que já existe, protótipo clicável, espera o "pode", executa com testes, prova clicando, revisa e entrega.
- **tela**: obra só de desenho e layout: três esboços, protótipo clicável, crítica de design e a tela pronta fiel ao protótipo.
- **conserto**: conserto de erro: acha a causa e de onde ela nasceu, conserta o mínimo e prova que o erro sumiu e que nada mais quebrou.
- **maestro**: monta e rege uma equipe de agentes depois do "pode" da obra: um constrói, e testador, segurança, caçador de erro, clicador, alinhamento e costura conferem em paralelo; só entrega com tudo provado.
- **dinheiro**: obra que mexe em dinheiro (preço, desconto, juros, parcela, frete, pagamento), com cuidado redobrado nas contas.
- **multicam**, **kinetic-multicam** e **cine-multicam-capcut**: transformam um vídeo de uma câmera só em edição com vários ângulos, gerando o prompt para a IA de vídeo.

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

Depois é só digitar `/brunus-direto` para ligar, `/animacao-ia` seguido da história, ou `/autonomia-total` para a IA trabalhar sem pedir autorização. Para desligar, diga "desliga o direto".

## Seu jeito pessoal

A skill é igual para todos. Suas preferências (tom, horário, o que nunca fazer) ficam no seu próprio arquivo CLAUDE.md, fora da skill.
