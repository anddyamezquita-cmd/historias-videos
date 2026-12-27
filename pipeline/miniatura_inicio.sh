#!/bin/bash
# Pone la miniatura en los 3 primeros fotogramas (0,1 s) sin alargar el video ni mover el audio.
# Uso: miniatura_inicio.sh video.mp4 miniatura.png salida.mp4
set -e
[ "$1" != "$3" ] || { echo "La salida debe ser otro archivo"; exit 1; }
ffmpeg -v error -y -i "$1" -i "$2" -filter_complex "[0:v][1:v]overlay=enable='lt(n,3)',format=yuv420p[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 19 -c:a copy -movflags +faststart "$3"
