#!/usr/bin/env bash
# Assemble un film : musique → normalisation -14 LUFS / -1 dBTP → MP4 1080×1920 60 i/s yuv420p → poster.png → contrôles.
# Usage (dans reels/2026-12-demos) : bash outils/assemble.sh <bistrot|coiffeur|macon|bonus> <durée_s> <instant_poster_s>
set -euo pipefail
F=$1; D=$2; P=$3
python3 outils/musique.py "$F" "$D"
# normalisation en deux passes (EBU R128)
M=$(ffmpeg -hide_banner -i "$F/audio_brut.wav" -af loudnorm=I=-14:TP=-2.2:LRA=9:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$M" | python3 -c "import sys,json;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i "$F/audio_brut.wav" -af "loudnorm=I=-14:TP=-2.2:LRA=9:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a pcm_s16le "$F/audio.wav"
mkdir -p "$F/livraison"
ffmpeg -hide_banner -loglevel error -y -framerate 60 -i "$F/images/f%04d.jpg" -i "$F/audio.wav" \
  -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -r 60 -profile:v high -c:a aac -b:a 192k -ar 48000 \
  -shortest -movflags +faststart "$F/livraison/final.mp4"
I=$(python3 -c "print(f'f{round($P*60):04d}.jpg')")
ffmpeg -hide_banner -loglevel error -y -i "$F/images/$I" "$F/livraison/poster.png"
echo "== $F"
ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,pix_fmt -show_entries format=duration -of compact "$F/livraison/final.mp4"
ffmpeg -hide_banner -i "$F/livraison/final.mp4" -af ebur128=peak=true -f null - 2>&1 | grep -E '^\s+(I:|Peak:)' | tr -s ' '
