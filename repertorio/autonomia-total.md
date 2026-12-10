# Autonomia total: a IA trabalha sem pedir autorização

**Data:** 10/12/2026
**De onde veio:** o padrão "overnight full autonomy" do Claude Code que circula nas redes. A pessoa diz "tome todas as
decisões, faça tudo, não me peça nada", e a IA grava essa autorização em 3 lugares (arquivo de estado com a seção
"Owner authorization... READ FIRST ON RESUME", memória que carrega em toda sessão e diário de decisões com o motivo de
cada escolha), trabalha com vários agentes e no modo Bypass permissions.
**Funciona?** Sim, desde que se use as duas peças juntas. A skill tira as perguntas que a IA faz. As janelinhas de
"permitir?" são do programa e só somem mudando o modo de permissão.
**Conferido em:** documentação oficial do Claude Code, páginas permission-modes e auto-mode-config (10/12/2026).
**Skill:** [`skills/autonomia-total`](../skills/autonomia-total) (MIT).

## Passo 1: a skill
No começo da conversa: `/autonomia-total` e o pedido. A IA grava a autorização em 3 lugares, decide sozinha
(preferindo o caminho que dá para desfazer), testa e no fim entrega um relatório com as decisões e como desfazer cada uma.
"Desliga a autonomia" volta ao normal.

## Passo 2: o modo de permissão

| Onde | O que fazer | Resultado |
|---|---|---|
| Nuvem (claude.ai/code, celular) | Seletor embaixo da caixa de texto: **Auto** (no celular: **+**, depois **Permission**) | Quase nenhuma pergunta. Bypass não existe na nuvem. |
| App Desktop | Configurações: ligar **Allow bypass permissions mode**, depois escolher **Bypass** na aba | Nenhuma pergunta |
| Terminal | `claude --dangerously-skip-permissions` (Bypass) ou `claude --permission-mode auto` | Bypass: nenhuma. Auto: quase nenhuma |
| Padrão para toda aba nova | `"defaultMode": "auto"` em `~/.claude/settings.json` | Já abre no Auto |

**Recomendação:** Auto como padrão. Ele tem um vigia que só barra o que pode virar desastre. Bypass só quando quiser
zero parada, e de preferência em ambiente isolado (a própria Anthropic recomenda contêiner ou máquina virtual).

`auto` e `bypassPermissions` no `.claude/settings.json` de um repositório não valem: tem que ser no arquivo pessoal
`~/.claude/settings.json`. Assim um repositório baixado da internet não consegue se liberar sozinho.

### Modelo de `~/.claude/settings.json`
```json
{
  "permissions": {
    "defaultMode": "auto",
    "allow": ["mcp__NomeDoConector"]
  },
  "autoMode": {
    "environment": [
      "Repositórios confiáveis: github.com/sua-conta/*",
      "Hospedagem com deploy automático a partir do main"
    ],
    "allow": [
      "Push para o main dos meus repositórios faz parte do fluxo de publicação"
    ]
  }
}
```
Se o arquivo já existe, junte as chaves às que estão lá. `claude auto-mode defaults` mostra as regras do vigia;
`/permissions`, aba "Recently blocked", mostra o que foi barrado e deixa liberar.

## O que fica sem volta
1. **Push forçado**: apaga trabalho de outra pessoa ou aba. A skill manda criar ramo novo.
2. **Apagar arquivo ou dado** sem cópia. A skill manda copiar antes.
3. **Gastar dinheiro**: plano pago, crédito de API, anúncio.
4. **Mandar mensagem para fora**: e-mail, WhatsApp, post publicado.

Mesmo no Bypass, o Claude Code ainda trava apagar a pasta inteira do computador. No Auto, o vigia barra por padrão
push forçado, reescrever histórico, juntar PR sem humano, migração e deploy de produção e enviar dados sensíveis
para fora; libere no `autoMode.allow` o que for rotina para você.

## Freios opcionais
Não vêm ligados. Com "autonomia com freios", a IA para só em: apagar dado de cliente, gastar dinheiro, mensagem
para fora, senha ou variável de ambiente. Para trava de ferro (que a compactação da conversa não apaga), use uma
regra `deny`, por exemplo `"deny": ["Bash(git push --force*)"]`.
