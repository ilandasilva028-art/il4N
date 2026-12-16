#!/bin/bash
# Traitement « voix humaine » (d'après docs/RECHERCHE : rythme d'abord, puis timbre, avec retenue)
# usage : docs/voix_post.sh entree.wav sortie.wav
# 1 coupe-bas 80 Hz · 2 corps +2 dB à 180 Hz · 3 creux −3 dB à 3 kHz (nasal/métallique des voix IA)
# 4 de-esser doux · 5 compression douce 2.5:1 · 6 léger air +1.5 dB à 10 kHz · 7 normalisation crête
ffmpeg -y -loglevel error -i "$1" -af "highpass=f=80,\
equalizer=f=180:t=q:w=1:g=2,\
equalizer=f=3000:t=q:w=1.2:g=-3,\
deesser=i=0.4:m=0.5:f=0.5,\
acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,\
equalizer=f=10000:t=h:w=2000:g=1.5,\
alimiter=limit=0.89" -ar 48000 -ac 1 "$2"
