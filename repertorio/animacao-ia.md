# Animação IA: shorts animados com história real

**Data da ficha:** 10/12/2026
**Veredito:** funciona de verdade. Testamos e saiu imagem e som. Mas não é "aperta um botão e sai o vídeo": precisa de um computador preparado e de paciência para conferir cada etapa.

![Quadro de teste da Torre de Pisa, renderizado por nós](animacao-ia-teste-pisa.jpg)

## O que é

Uma skill para o Claude que faz vídeos verticais curtos (15 a 75 segundos) contando uma história real com uma virada no fim.
Os bonecos são simpáticos, o mundo é 3D colorido, tem narração, efeitos e música. Tudo é desenhado por código
(three.js dentro do Remotion), sem gerador de vídeo por IA. Por isso o resultado é sempre igual e dá para corrigir detalhe por detalhe.

Dois modos:
- **2D:** bonecos chapados, tipo figurinha, andando num mundo 3D.
- **3D:** bonecos com volume, cotovelo e joelho, e a câmera girando em volta.

Vem com três exemplos prontos: Torre de Pisa (2D, 12,6 s), uma ponte que caiu (2D, 67 s) e Santos Dumont (3D, 20 s).

## De onde veio

- Código de base: projeto **Animated 2D/3D**, de Mr omi e Davi Xavier, licença MIT (pode usar, mudar e repassar, desde que a licença vá junto).
- Guia de instalação em PDF: @ofernandorank. O guia não está neste repositório porque é material dele; esta ficha é a nossa versão.

## O que testamos (10/12/2026, num computador Linux na nuvem, sem placa de vídeo)

| Etapa | Resultado |
|---|---|
| Conferir se o código tem algo estranho (baixar coisa da internet, rodar comando escondido) | Limpo. Só chama o ffmpeg, que é o esperado. |
| Montar o projeto com o script da skill (`montar-projeto.sh`) | Funcionou. Instala uns 500 MB de pacotes. |
| Conferência do código (`npx tsc`) | Zero erros. |
| Fotos de quadros da Torre de Pisa | Funcionou, 5 s por foto. A imagem acima é uma delas. |
| Trilha, efeitos e mixagem por código (exemplo da ponte) | Funcionou em 55 s. Saiu `mix.wav` com volume certo (-15 LUFS). |
| Vídeo inteiro da Pisa em meia resolução | Funcionou, mas levou uns 15 min sem placa de vídeo. Num Mac com Chrome é bem mais rápido. |

## O que precisa

- **Claude Code** no computador (Mac é o caminho mais fácil), ou o app do Claude com execução de código ligada.
- Node, ffmpeg, Google Chrome e Python 3 com `numpy`, `scipy` e `pillow`.
- Espaço em disco (cada render copia arquivos para uma pasta temporária).
- Uma voz: gravação própria, ElevenLabs ou voz grátis no computador (Piper ou Kokoro).

## Limites que o guia não conta

1. **O app do Claude no navegador ou no celular não renderiza o vídeo.** A skill precisa rodar programas no computador. O caminho confiável é o Claude Code num computador.
2. **Só a história da ponte tem som pronto.** Para uma história nova, o Claude precisa reescrever a lista de efeitos, a trilha e a linha do tempo do som. Ele faz, mas é a etapa mais trabalhosa.
3. **Sem placa de vídeo é lento.** 12 segundos de vídeo em meia resolução levaram uns 15 minutos.
4. **Licença do Remotion.** O Remotion (programa que monta o vídeo) é grátis para pessoa física, ONG e empresa com até 3 funcionários. Empresa maior que use para fins comerciais precisa da licença paga ([licença do Remotion](https://www.remotion.dev/docs/license)).
5. **Render em paralelo faz o vídeo piscar.** O primeiro teste, feito com 4 abas ao mesmo tempo, saiu alternando claro e escuro. Com `--concurrency 1` sai certo (já está na skill). A ferramenta `conferir_video.py` acusa o problema como "POPS".
6. **Cada vídeo novo é uma obra.** O Claude escreve roteiro, mundo, bonecos e câmera do zero partindo de um exemplo. Conte com várias rodadas de conferência por vídeo.

## Como instalar

**No Claude Code**, com este repositório como marketplace:

```
/plugin marketplace add brunormachado-ctrl/BRUNUS_IA
/plugin install brunus-ia@brunus-ia
```

Depois peça: `/animacao-ia crie uma animação 2D sobre como surgiu o micro-ondas`.

**No app do Claude** (Configurações, Capacidades, ligar "Execução de código"; depois Skills, Enviar skill): compacte a pasta
`skills/animacao-ia` em .zip e envie. Lembre do limite 1: o app sozinho não renderiza o vídeo.

## Como ela trabalha (resumo)

1. Pergunta se é 2D ou 3D.
2. Pesquisa os fatos, com fonte, e escreve o roteiro. **Só anima depois do seu ok.**
3. Pega a voz e o tempo de cada palavra; tudo sincroniza por aí.
4. Monta cenas, mundo, bonecos, acabamento e som.
5. Tira fotos de conferência, mede o estilo, renderiza em 1440x2560 e confere o vídeo quadro a quadro.

## Dica de tema

Funciona melhor com história real que tenha uma virada que dá para mostrar: a cola fraca que virou o Post-it,
o carrapicho que inspirou o velcro, a torre que entortou porque a obra parou por 100 anos.
