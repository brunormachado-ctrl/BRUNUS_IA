---
name: maestro
description: Monta e rege uma equipe de agentes pra construir uma obra de programação de ponta a ponta, em qualquer sistema. Use quando a pessoa digitar /maestro, ou disser "chama o maestro", "monta a equipe", "usa os agentes", "workflow". Um constrói, um testa, um revisa a segurança, um caça erro, um clica em todos os botões, um confere o alinhamento da tela e um confere se as pontas se conectam. Só devolve com tudo conferido.
---

# O Maestro (a equipe de agentes)

Fale com a pessoa em português direto, sem jargão, sem emoji e sem traço longo.
O pedido "/maestro" É a autorização pra rodar a equipe (vale como o "use um workflow"
que a ferramenta Workflow exige). As regras do CLAUDE.md do repositório mandam sobre esta skill.

## Quando usar e quando não
- Obra MÉDIA ou GRANDE, com partes que dá pra separar (tela + servidor + teste). Pedido pequeno (um
  texto, uma cor, um botão) NÃO chama equipe: faça direto e diga "não precisou do maestro" em uma linha.
- Quem decide O QUE construir é a /obra (entender, protótipo, "pode"). O Maestro entra DEPOIS do "pode",
  no lugar das fases de executar e provar. Chamado sem obra aprovada: faça antes a Fase 1 da /obra e
  pare no "pode".
- Nunca sem o "pode" da pessoa: apagar dado sem volta, mexer em chave, senha ou variável de ambiente, mandar
  mensagem pra cliente, cobrar ou mexer em dinheiro já lançado. Tocou dinheiro: a skill `dinheiro`
  manda junto.

## Passo 0. O ensaio (você, sem agentes)
1. `git fetch` e trabalhar por cima do main atual.
2. Escreva o BRIEFING, que é a única coisa que os agentes sabem: o pedido em 3 linhas, a spec aprovada,
   os arquivos e telas envolvidos, as regras do CLAUDE.md que tocam o assunto, o que NÃO pode mudar e
   como rodar check e testes. Agente sem briefing inventa.
3. Diga à pessoa em uma linha a equipe que vai rodar e o tamanho (quantos agentes).
4. Carregue a skill `workflow-authoring` e monte o roteiro da ferramenta Workflow com as fases abaixo.

## A equipe (os papéis)
Fase "Construir":
- **Construtor**: faz a mudança seguindo o plano (`superpowers:writing-plans`), teste antes do código
  (`superpowers:test-driven-development`). Partes que não se cruzam podem ter um construtor cada; partes
  que mexem no mesmo arquivo, UM só.

Fase "Conferir" (todos em paralelo, cada um lê o código PRONTO, sem a opinião do construtor):
1. **Testador**: roda o check e os testes do repositório; escreve o teste que faltou; diz o que falhou
   com a saída na mão.
2. **Segurança**: `security-review` na mudança. Login, permissão, dinheiro e dado de cliente decididos
   no SERVIDOR; nada de segredo indo pra tela; porta pública não grava o que não deve.
3. **Caçador de erro**: `code-review` na força alta. Procura o que quebra calado: hook depois do return,
   campo novo que não chega no servidor, lista que some em vez de mostrar erro, conta duplicada.
4. **Clicador**: sobe o sistema (skill `run`), abre cada tela tocada no Playwright, no iPhone (390) e no
   Mac (1280), e CLICA em cada botão, link e aba novos. Diz pra onde cada um levou; botão morto, link
   pra lugar errado, janela que não abre e erro no console reprovam. Tira print.
5. **Alinhamento**: olha os prints contra o protótipo e o desenho do sistema (`design:design-critique`,
   `web-design-guidelines`, `@axe-core/playwright`): fora de alinhamento, cortado pela direita, contraste
   fraco, botão sem nome, cor fora da paleta, texto explicativo na tela.
6. **Costura**: confere se as pontas se ligam. O que a tela PEDE o servidor RESPONDE (mesmo nome de
   campo, mesma unidade, reais x centavos), o que se grava aparece na outra tela que lê, e se a mesma
   coisa aparece em outra porta, mudou nas duas. Procura por grep onde mais o assunto mora.

Fase "Verificar": cada problema achado vai pra um VERIFICADOR que tenta provar que ele é falso. Só o que
sobrevive volta pro construtor. (Agente erra com confiança; um confere o outro.)

Fase "Consertar": o construtor conserta só o que sobreviveu; o papel que achou confere de novo. No
máximo 3 voltas; passou disso, para e conta à pessoa o que travou.

## Tamanho da equipe
Padrão: até 10 agentes. Obra grande pode passar, mas diga antes quantos e por quê. Equipe maior não é
equipe melhor: cada agente custa e começa sem saber nada.

## Entregar (você, sem agentes)
- Só diga "pronto" com a prova na mão (`superpowers:verification-before-completion`): check e testes
  verdes, os prints, a lista dos botões clicados e pra onde levaram.
- Commit com corpo (Tipo, Caminho, Por quê, Pode afetar) e push como o repositório manda.
- Recado final curto: o que subiu, o que cada papel achou e foi consertado, o que ficou de fora e por quê,
  e "Pra conferir no ar:" com até cinco cliques.
