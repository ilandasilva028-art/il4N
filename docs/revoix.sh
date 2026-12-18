#!/bin/bash
# Refait la voix d'une vidéo quotidienne avec 6 prises choisies (Qwen3-TTS ou la vraie voix d'Ilan)
# usage : docs/revoix.sh 2026-12-15 "texte du script" p1.wav ... p6.wav
set -e
D=$1; T=$2; shift 2
R=/home/user/il4N; V=$R/video-quotidien; SK=$(cat /tmp/claude-0/SK)
for p in "$@"; do [ -f "$p.words.json" ] || /home/user/tts-env/bin/python /tmp/claude-0/wh.py "$p" >/dev/null 2>&1; done
# chaîne « voix humaine » douce (recherche 16/12) : corps +2 dB, creux −2 dB à 3 kHz, de-esser doux, compression 2.5:1
export CHAIN="highpass=f=80,equalizer=f=180:t=q:w=1:g=2,equalizer=f=3000:t=q:w=1.2:g=-2,deesser=i=0.3:m=0.5:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=6:release=90:makeup=4,equalizer=f=10000:t=h:w=2000:g=1.5,alimiter=limit=0.89"
cd $V/$D/audio
TBASE=${TBASE:-1.0} /home/user/tts-env/bin/python vo_sync_dyn.py "$@"
/home/user/tts-env/bin/python /tmp/claude-0/wh.py vo.wav >/dev/null 2>&1
SCRIPT=$R/posts/quotidien/$D/script.txt python3 subs_make.py | tail -2
cd $V && node $SK/scripts/render.mjs --film $D --format 9x16 --video-only 2>&1 | tail -1
node $SK/scripts/mix.mjs $D --music-db -4 --sfx-db -2 --vo-db 4 2>&1 | tail -1
cd $R && /home/user/tts-env/bin/python docs/qa_video.py $V/out/$D/final.mp4 "$T" > /tmp/claude-0/qa_$D.txt 2>&1; grep -E "❌|SCORE|Débit|Voix =" /tmp/claude-0/qa_$D.txt | cut -c1-220
