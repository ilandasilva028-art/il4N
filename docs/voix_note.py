# Note les prises : mots faux, blancs, intonation, débit, attaque coupée, naturel DNSMOS (1 à 5). usage : PYTHONPATH=…/mos tts-env/bin/python docs/voix_note.py texte.txt prises…
import sys,re,unicodedata,difflib,numpy as np,librosa,parselmouth as pm
from faster_whisper import WhisperModel
from speechmos import dnsmos
M=WhisperModel('small',device='cpu',compute_type='int8'); nu=lambda x:re.sub(r'[^a-z0-9 ]',' ',unicodedata.normalize('NFD',x.lower().replace('’',"'")).encode('ascii','ignore').decode()).split()
T=nu(open(sys.argv[1]).read())
for f in sys.argv[2:]:
    x,_=librosa.load(f,sr=16000); x=x/max(1e-6,abs(x).max())*.9; g,_=M.transcribe(f,language='fr',word_timestamps=True); W=[w for s in g for w in s.words]; t=' '.join(w.word.strip() for w in W); h=nu(t); er=1-difflib.SequenceMatcher(None,T,h,False).ratio()
    q=pm.Sound(f).to_pitch(None,60,400).selected_array['frequency']; q=q[q>0]; st=12*np.log2(q/np.median(q)); d=dnsmos.run(x,16000); pa=max([b.start-a.end for a,b in zip(W,W[1:])]+[0]); du=W[-1].end-W[0].start
    at=np.sqrt((x[160:640]**2).mean())>.02
    print(f"{f} |{' DÉBUT COUPÉ, à jeter |' if at else ''} erreur {er*100:.0f}% | {du:.1f}s | {len(T)/du:.1f} mots/s | plus long blanc {pa:.2f} | ton {np.median(q):.0f}Hz var {np.percentile(st,95)-np.percentile(st,5):.1f} | voix {d['sig_mos']:.2f} global {d['ovrl_mos']:.2f} | {t}",flush=True)
