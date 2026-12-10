#!/usr/bin/env bash
# Cria uma referencia PESSOAL de estilo a partir de videos que voce escolher (para estudo, so no seu computador).
# Tira 1 quadro a cada 2 s e monta folhas de 2 s (60 quadros) de cada video, para comparar com lado_a_lado.py
# e medir com medidor_estilo.py. Nada disso vai junto quando voce compartilhar a skill ou o projeto.
# Uso: bash ferramentas/referencia_pessoal.sh <pasta-saida> video1.mp4 [video2.mp4 ...]
set -euo pipefail
OUT="${1:?Informe a pasta de saida, ex.: referencias-pessoais}"; shift
[ "$#" -gt 0 ] || { echo "Informe ao menos um video."; exit 1; }
command -v ffmpeg >/dev/null || { echo "Instale o ffmpeg primeiro."; exit 1; }
mkdir -p "$OUT"
printf '%s\n' "Referencia pessoal de estudo. Nao publique nem compartilhe estes quadros: eles pertencem a quem fez os videos." > "$OUT/LEIA-ME.txt"
n=0
for v in "$@"; do
  n=$((n + 1)); nome="$(printf '%02d' "$n")"
  mkdir -p "$OUT/$nome/quadros" "$OUT/$nome/folhas"
  ffmpeg -v error -y -i "$v" -vf "fps=0.5,scale=540:-2" -q:v 3 "$OUT/$nome/quadros/q_%04d.jpg"
  ffmpeg -v error -y -i "$v" -vf "fps=30,scale=180:-2,tile=10x6" -q:v 4 "$OUT/$nome/folhas/f_%03d.jpg"
  echo "$v -> $OUT/$nome ($(ls "$OUT/$nome/quadros" | wc -l | tr -d ' ') quadros, $(ls "$OUT/$nome/folhas" | wc -l | tr -d ' ') folhas)"
done
echo "Pronto. Para medir: python ferramentas/medidor_estilo.py fotos '$OUT/*/quadros/*.jpg'"
