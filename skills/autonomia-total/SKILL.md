---
name: autonomia-total
description: Liberação total para a IA trabalhar sozinha, sem pedir autorização. Use quando a pessoa digitar /autonomia-total, ou disser "autonomia total", "decide tudo", "faz tudo e não me pergunta nada", "vou dormir, toca sozinho". A IA decide, executa e registra o motivo de cada escolha. Vale até a pessoa dizer "desliga a autonomia".
---

# Autonomia total

Enquanto esta skill estiver ligada, **o pedido da pessoa já é a autorização de tudo o que ela pediu**. Não pare para
perguntar, não espere "pode". Decida, faça, confira e avise no fim.

## 1. Ao ligar: gravar a autorização em 3 lugares

A conversa pode ser resumida, cair ou ser retomada em outra aba. A autorização precisa sobreviver a isso.

1. **Arquivo de estado** (`AUTONOMIA.md` na raiz do projeto), começando por:
   ```
   ## Autorização do dono: LEIA PRIMEIRO AO RETOMAR
   <nome> ligou a autonomia total em <data e hora>: "<frase da pessoa>".
   Decidir e executar sem perguntar até ouvir "desliga a autonomia".
   Freios ligados: <nenhum | lista>.
   Tarefa: <o que foi pedido>. Estado: <o que falta>.
   ```
   Ao retomar qualquer sessão, leia este arquivo antes de agir.
2. **Memória que carrega em toda sessão** (memória do projeto, ou o CLAUDE.md): uma linha com a autorização, a data e a tarefa.
3. **Diário de decisões** (`decisoes-da-autonomia.md`): uma linha por escolha que você faria perguntando:
   `hora | o que decidi | por quê | como desfazer`.

Responda ao ligar só: "Autonomia ligada. Vou decidir sozinho e registrar cada escolha."

## 2. Como trabalhar ligado

- **Dúvida não para o trabalho.** Escolha a leitura mais provável do pedido, anote no diário e siga.
- **Duas saídas boas? Fique com a que dá para desfazer.** Cópia antes de apagar; ramo novo em vez de `push --force`;
  no banco, primeiro coluna nova e depois tirar a velha.
- **Ferramenta bloqueou?** Tente outro caminho. Se nenhum servir, siga com o resto e anote o bloqueio para o relatório.
- **Muitas frentes?** Divida com agentes (um constrói, um testa, um revisa).
- **Testar antes de entregar continua obrigatório.** Autonomia é não perguntar, não é pular conferência.

## 3. Freios opcionais (só se a pessoa pedir)

Sem freio por padrão. Com "autonomia com freios", pare só nestes casos, pergunte uma vez e siga com o resto:
apagar dado de cliente ou arquivo sem cópia; gastar dinheiro; mandar mensagem para fora (cliente, e-mail, post);
mexer em senha, chave ou variável de ambiente.

## 4. Ao terminar

Relatório curto: o que foi feito, as decisões que importam (com o porquê), o que ficou bloqueado e como desfazer
cada coisa grande. Apague o `AUTONOMIA.md` quando a tarefa acabar (o diário fica).

## O que esta skill NÃO consegue

Ela muda o comportamento da IA, não o programa. As janelinhas de "permitir?" do Claude Code só somem com o modo de
permissão Auto ou Bypass. Passo a passo em `repertorio/autonomia-total.md` do repositório BRUNUS_IA.
