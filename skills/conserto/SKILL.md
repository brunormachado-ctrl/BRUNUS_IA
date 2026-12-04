---
name: conserto
description: Conserto de erro em qualquer sistema. Use quando ele digitar /conserto, colar um erro, mandar print de algo quebrado, ou disser "não está funcionando", "sumiu", "deu erro". Acha a causa e de onde ela nasceu, conserta o mínimo, prova que o erro sumiu e que nada mais quebrou. Sem protótipo.
---

# O conserto

O usuário pode não ser programador: português direto, sem emoji e sem traço longo. Hora do fuso do usuário.

1. Ligar a casa: `/ponytail lite` se estiver instalado; o CLAUDE.md do repositório; `git fetch`.
2. Título: se o repositório numera erros, abra com o número certo.
3. Achar a causa com `superpowers:systematic-debugging`. Se o repositório tiver rastreador (ex.:
   `node scripts/vigia/de-onde-veio.mjs "sintoma"`), use. Se tiver leitura do banco no ar (ex.: um
   registro real), confira o dado de verdade antes de dar palpite.
4. Diga de onde nasceu: qual mudança, em que data, de qual pedido; ou "não achei".
5. Conserto pequeno (texto, um campo, uma condição sem efeito em mais nada): segue direto, dizendo
   isso numa linha. Conserto que mexe em regra, dinheiro, permissão ou mais de uma tela: mostre o plano
   numa tabela curta (o que muda, o que não muda, o risco) e espere o "pode".
6. Teste primeiro (`superpowers:test-driven-development`): um teste que mostra o erro, depois o conserto
   que faz o teste passar. Teste-guarda que impede o erro de voltar.
7. Provar: as checagens do repositório; o sistema rodando e o caminho do erro clicado no navegador
   (iPhone e Mac); o vigia ou passeio do repositório, se houver; `code-review` na força média sobre a
   mudança. Só diga "consertado" com a prova (`superpowers:verification-before-completion`).
8. Entregar: commit com corpo (Tipo, Caminho, Por quê, Pode afetar), push no main na mesma rodada se o
   repositório manda, registro no histórico do repositório e "Pra conferir no ar:" em até três cliques.
Nunca sem o "pode": apagar dado sem volta, mexer em chave ou variável, mensagem a cliente, dinheiro já
lançado.
