---
name: obra
description: O começo padrão de toda obra de programação, em qualquer sistema. Use quando ele digitar /obra, ou disser "começar uma obra", "vamos programar", "nova ideia pro sistema". Liga a economia de tokens, faz o brainstorm, confere o que já existe, desenha com agentes de design, entrega um protótipo clicável, espera o "pode", executa, testa clicando, revisa e só então entrega.
---

# A obra (o começo padrão)

O usuário pode não ser programador: português direto, sem jargão, sem emoji e sem traço longo. Hora do fuso
do usuário. Esta janela EXECUTA: nunca mande ele abrir outra janela; obra grande se divide em etapas
aqui mesmo, cada uma com o "pode" dele.

Siga as fases em ordem. Não pule nenhuma, nem quando o pedido parecer pequeno.

## Fase 0. Ligar a casa (antes de responder qualquer coisa)
1. Se o plugin Ponytail estiver instalado, ligue `/ponytail lite` e diga em uma linha o que ligou.
2. Descubra o sistema: qual repositório está ligado e qual é o assunto. Leia o CLAUDE.md DAQUELE
   repositório inteiro: as regras dele mandam sobre esta skill. Se houver uma pasta de memória
   do projeto, leia o que ela diz sobre o assunto.
3. O mapa do código: se o repositório tiver `scripts/mapa/gerar.sh`, rode e use `perguntar.sh`. Se não
   tiver, use 2 ou 3 agentes Explore em paralelo pra levantar as telas, os arquivos e as regras do
   assunto.
4. Faça `git fetch` e trabalhe por cima do main atual.

## Fase 1. Entender (nada se constrói)
- Use `superpowers:brainstorming`. Repita o pedido em duas linhas e diga quem usa (dono, equipe, cliente).
- Uma pergunta por vez, sempre com a sua recomendação e o porquê.
- ISTO JÁ EXISTE? Procure no código antes de desenhar. Se existe, comece pelo caminho de onde está e
  proponha estender, nunca refazer.
- Se o pedido for confuso, redundante ou tiver caminho mais simples, diga antes (`grilling` ajuda).

## Fase 2. Desenhar (o protótipo clicável)
- Dois caminhos em esboço, lado a lado, pra ele escolher.
- Do escolhido, um PROTÓTIPO CLICÁVEL publicado (skill `artifact-design`): navega como o sistema de
  verdade, botões funcionando, no tamanho do iPhone (390) e do Mac (1280).
- Desenho com `frontend-design`, DENTRO da identidade visual do sistema (cores, botões e fontes que o
  repositório já usa). Componentes pelo shadcn MCP se estiver ligado.
- O jeito padrão: minimalista e compacto, menor espaço possível, bonito e organizado; nada de texto
  explicativo na tela (a explicação mora num "i" que abre no clique); rótulo é campo e valor; botão que
  o cliente clica nunca é vermelho.
- Crítica com agentes em paralelo, cada um num papel: `web-design-guidelines`, `design:design-critique`,
  `design:ux-copy`, `design:accessibility-review`. Conserte o protótipo com o que eles acharem.
- Confira o protótipo contra o desenho do sistema com `design:design-system` (as mesmas cores, botões,
  espaçamentos e tamanhos de letra que as outras telas usam; nada nasce com cara própria).
- Do protótipo aprovado, tire a ficha de medidas e estados com `design:design-handoff` (tamanhos,
  cores por papel, cada estado do botão, vazio, carregando, erro). O código segue a ficha.
- Escreva a spec curta (o que muda, o que não muda, a lista de botões, o que pode quebrar, a ordem da
  obra) no lugar onde aquele repositório guarda specs.
- PARE e espere o "pode". Nada de código antes disso.

## Fase 3. Executar (depois do "pode")
- `superpowers:writing-plans` pra quebrar em tarefas.
- `superpowers:subagent-driven-development`, com agentes em paralelo só no que não se cruza.
- `superpowers:test-driven-development`: o teste nasce antes do código.
- O menor conserto que resolve. Mexeu em dinheiro, login ou permissão: quem decide é o servidor.

## Fase 4. Provar (nunca pular)
- Rode as checagens do repositório (o check e os testes que o CLAUDE.md dele mandar).
- Rode o sistema (skill `run`) e teste no navegador como gente: abra as telas, clique em cada botão
  novo, no iPhone e no Mac, e tire print. Se o repositório tiver um passeio ou vigia próprio, use.
- Acessibilidade automática no teste do navegador: instale no projeto, se ainda não tiver, o
  `@axe-core/playwright` (como dependência só de teste) e rode em cada tela nova; reprova botão sem
  nome, contraste fraco e campo sem rótulo.
- Comparação de prints: o teste tira foto de cada tela tocada antes da mudança e depois dela (o
  `toHaveScreenshot` do Playwright, ou dois prints comparados) e aponta o que mudou sem querer. Mudou
  algo fora do pedido: volta pra Fase 3.
- Compare a tela pronta com o protótipo e com a ficha do handoff, lado a lado. Diferença sem motivo
  volta pra Fase 3.
- Enxugue com `simplify`: tira o código repetido e o que sobrou.
- Revisão antes de entregar: `code-review` na força alta (high) sobre a mudança inteira, mais
  `superpowers:requesting-code-review` (um agente procura o que quebrou fora do pedido) e
  `security-review` se tocar dinheiro, login ou permissão. Conserte o que eles acharem antes de subir.
- `superpowers:verification-before-completion`: só diga "pronto" com a prova na mão.

## Fase 5. Entregar
- Commit com corpo (Tipo, Caminho, Por quê, Pode afetar) e push no main na mesma rodada, se o
  repositório manda subir direto. Diga em uma linha se subiu.
- Decisão nova do usuário e ideia solta vão para o arquivo de memória do projeto, se houver.
- Termine com "Pra conferir no ar:" e até cinco cliques.

## O que nunca fazer sem o "pode"
Apagar dado sem volta, mexer em chave, senha ou variável de ambiente, mandar mensagem pra cliente,
cobrar ou mexer em dinheiro já lançado.
