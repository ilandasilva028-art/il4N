import sys,glob,soundfile as sf
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
for f in sorted(glob.glob(sys.argv[1]+"/*.wav")):
    s,_=m.transcribe(f,language="fr",word_timestamps=True);s=list(s);w=[x for k in s for x in k.words];d=(w[-1].end-w[0].start) if w else 0
    print(f.split("/")[-1],round(sf.info(f).duration,2),"s",round(len(w)/d,1) if d else 0,"mots/s |"," ".join(k.text.strip() for k in s),flush=True)
