"""Sous-titres mot à mot : /home/user/tts-env/bin/python moteur/mots.py videos/NN-nom → mots.json
Lit narration.json (l'orthographe vient du texte écrit) et voix.wav (les temps viennent de faster-whisper, MIT, 0 €)."""
import sys,json,re,unicodedata,difflib
from faster_whisper import WhisperModel
d=sys.argv[1];N=json.load(open(f'{d}/narration.json'))
n=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower().replace('œ','oe').replace('999','neufcentquatrevingtdixneuf')).encode('ascii','ignore').decode())
W=[w for s in WhisperModel('small',device='cpu',compute_type='int8').transcribe(f'{d}/voix.wav',language='fr',word_timestamps=True,initial_prompt=' '.join(p['texte'] for p in N))[0] for w in s.words]
# whisper coupe « l'enseigne » en deux : on compare lettre à lettre
let=[(c,w.start+(w.end-w.start)*i/len(n(w.word)),w.start+(w.end-w.start)*(i+1)/len(n(w.word))) for w in W if n(w.word) for i,c in enumerate(n(w.word))]
mots=[];tx=''
for i,p in enumerate(N):
    for m in re.sub('« ','«\u00a0',re.sub(' ([»?!:])','\u00a0\\1',p['texte'])).split(' '):
        if n(m):mots.append([i,m,len(tx),len(tx)+len(n(m))]);tx+=n(m)
C={}
for a,b,k in difflib.SequenceMatcher(None,tx,''.join(l[0] for l in let),autojunk=False).get_matching_blocks():
    for q in range(k):C[a+q]=let[b+q]
out=[]
for i,p in enumerate(N):
    L=[dict(m=m,a=C[a][1] if a in C else None,b=C[b-1][2] if b-1 in C else None) for j,m,a,b in mots if j==i]
    prev=p['t']
    for q,m in enumerate(L):
        if m['a'] is None or m['a']<prev-.05 or m['a']>p['max']+.3:m['a']=prev
        m['a']=round(max(m['a'],prev),3);prev=m['a']+.08
    for q,m in enumerate(L):m['b']=L[q+1]['a'] if q+1<len(L) else round(max(m['a']+.3,m['b'] or 0),3)
    L=L[p.get('saute',0):]   # « saute »:2 = ne pas afficher les 2 premiers mots (déjà écrits à l'écran)
    out.append(dict(a=L[0]['a'],b=L[-1]['b'],mots=L))
json.dump(out,open(f'{d}/mots.json','w'),ensure_ascii=False);print('mots reconnus :',sum(a in C for _,_,a,_ in mots),'/',len(mots));[print(f"{o['a']:.2f}-{o['b']:.2f}",' '.join(m['m'] for m in o['mots'])) for o in out]
