#!/usr/bin/env bash
# Monta um projeto pronto para renderizar a partir desta skill.
# Uso: bash montar-projeto.sh <pasta-do-projeto> [--sem-install]
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:?Informe a pasta do projeto, ex.: bash montar-projeto.sh ~/Videos/animacao}"
if [ -e "$DEST/package.json" ]; then echo "Ja existe um projeto em $DEST; nada foi alterado."; exit 1; fi
mkdir -p "$DEST"
cp -R "$AQUI/projeto/." "$DEST/"
mkdir -p "$DEST/src/motor" "$DEST/src/videos" "$DEST/som" "$DEST/ferramentas" "$DEST/out" "$DEST/public"
cp "$AQUI/motor/"*.ts "$DEST/src/motor/"
for h in pisa ponte dumont3d; do mkdir -p "$DEST/src/videos/$h"; cp "$AQUI/historias/$h/"* "$DEST/src/videos/$h/"; done
cp "$AQUI/som/"*.py "$AQUI/som/"*.md "$DEST/som/"
cp "$AQUI/ferramentas/"*.py "$AQUI/ferramentas/"*.sh "$DEST/ferramentas/"
echo "Projeto montado em $DEST"
for p in node npm ffmpeg python3; do command -v "$p" >/dev/null 2>&1 || echo "AVISO: '$p' nao foi encontrado; instale antes de renderizar."; done
if [ "${2:-}" != "--sem-install" ]; then (cd "$DEST" && npm install); fi
