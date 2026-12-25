# rendu4.sh FILM : quatre navigateurs en parallèle (un par cœur), puis assemblage sans réencodage
P=/tmp/claude-0/s/895820969657/scratchpad; SK=$(cat /tmp/claude-0/SK); cd /home/user/il4N/video-quotidien; f=$1; O=out/$f
D=$(python3 -c "import json;print(json.load(open('$f/film.json'))['duration'])"); rm -f $O/mix.wav $f/audio/mix.wav $O/range*.mp4
python3 -c "
n=8;F=round($D*60);c=[round(F*i/n)/60 for i in range(n+1)]
for a,b in zip(c,c[1:]): print(f'{a:.6f}:{b:.6f}')" > $P/parts_$f
xargs -P4 -I{} sh -c "node $SK/scripts/render.mjs --film $f --format 9x16 --range {} --workers 1 > $P/r4_${f}_{}.log 2>&1" < $P/parts_$f
: > $P/l_$f; python3 - "$f" >> $P/l_$f <<'Y'
import sys,glob,os
f=sys.argv[1]; L=glob.glob(f'/home/user/il4N/video-quotidien/out/{f}/range*.mp4'); L.sort(key=lambda p: float(os.path.basename(p).split('_')[-1].split('-')[0])); [print(f"file '{p}'") for p in L]
Y
cat $P/l_$f; ffmpeg -v error -y -f concat -safe 0 -i $P/l_$f -c copy $O/video_9x16.mp4; ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets,duration -of csv=p=0 $O/video_9x16.mp4
node $SK/scripts/mix.mjs $f --music-db -5 --sfx-db -3 --vo-db 5 | tail -2; echo "$f termine"
