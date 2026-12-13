---
name: dinheiro
description: Obra que mexe em dinheiro em qualquer sistema: preço, desconto, juros, parcela, frete, comissão, cobrança, pagamento, caixa. Use quando ele digitar /dinheiro ou o pedido tocar valor que o cliente paga ou que a empresa recebe. Exemplo em números antes, tabela de hoje e depois, o passado nunca muda, simulador antes de cobrar.
---

# O dinheiro (obra que mexe em valor)

Leia `.claude/skills/obra/SKILL.md` e siga as Fases 0 a 5, com estas travas a mais (elas vencem):
- Modelo mais forte disponível, força máxima.
- Fase 1: repita o pedido com um EXEMPLO EM NÚMEROS (produto, desconto, frete, forma de pagamento,
  total, parcela) e pergunte se é isso.
- Fase 2: além do protótipo, a TABELA DE EXEMPLOS com pelo menos 8 casos, o valor de HOJE e o valor
  DEPOIS, e os cantos (desconto zero, centavo que não fecha, parcela única). Linha que muda sem ele ter
  pedido aparece escrita. `operations:risk-assessment` lista os riscos.
- A ordem da obra é regra: (1) um ponto de volta (uma branch que nunca recebe commit); (2) a tela que só
  OLHA: um simulador que calcula pela regra nova sem cobrar, atrás de chave, só o dono vê; (3) só com o
  SEGUNDO "pode", olhando o simulador com casos de verdade, o conserto que cobra.
- Fase 3: a tabela vira teste antes do código; um teste do PASSADO prova que o que já foi vendido,
  recalculado pela regra nova, dá o mesmo valor de antes; a tela e a cobrança usam a MESMA conta; nome de
  campo diz a unidade (centavos); quem decide valor é o servidor.
- Fase 4: `code-review` na força alta procurando "onde o valor da tela e o cobrado podem divergir";
  `security-review` sempre; o teste no navegador confere que o total na tela do vendedor bate com o total
  que o cliente vê.
- Nunca: mexer em dinheiro já lançado, cobrar, estornar ou mudar chave de pagamento sem o "pode".
