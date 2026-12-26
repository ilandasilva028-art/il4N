# début réel de la dernière phrase + temps forts du son, calculés comme dans film.js
import json,re
def n(x): return x.lower()
for f in ['logo','flyer','menu','insta','site']:
    p=f'cosmos-{f}/'; s=open(p+'voix.js').read(); V=json.loads(re.search(r'V = (.*);',s).group(1)); M=json.loads(re.search(r'MOTS = (.*);',s).group(1))
    e=[t for w,t in M if w.startswith(('écrivez','ecrivez'))]
    if e and V[-1][0]-e[-1]>.05: V[-1][0]=e[-1]; s=re.sub(r'V = .*;','V = '+json.dumps(V)+';',s,1); open(p+'voix.js','w').write(s)
    T=[v[0] for v in V]; d=lambda m,df,a=0: next((t for w,t in M if w.startswith(m) and t>=a-.05),df); fi=T[-1]-.14; C={"fin":fi,"appel":fi+.3}
    if f=='logo': C|={"but":T[2]-.06,"bpm":108,"balais":[[T[1]-.1,.6]],"touches":[T[2]+.1+.09*i for i in range(9)],"frappes":[d('trait',T[2]+.8,T[2])+.1,T[3]-.1,d('camion',0,T[3])-.35,T[4]-.08,d('cartes',T[4]+.5,T[4])-.1,d('plaquette',T[4]+1,T[4])-.1,d('cent',T[4]+1.7,T[4])-.12]}
    if f=='flyer': C|={"but":T[3]-.06,"bpm":112,"balais":[[T[1]-.1,.7],[T[2]-.05,.6]],"touches":[T[1]+.05*i for i in range(12)],"frappes":[d('message',0,T[2])-.1,d('prix',0,T[2])-.1,d('contact',0,T[2])-.1,T[4]-.06,d('vingt',T[4]+1.4,T[4])-.12]}
    if f=='menu': C|={"but":d('s’aligne',T[2]+1,T[2])-.25,"bpm":112,"balais":[[T[1]-.1,.4],[T[2]+.02,.6]],"touches":[.27*i+.05 for i in range(6)]+[T[2]+.2+.12*i for i in range(7)],"frappes":[T[1]-.05,d('perd',T[1]+.8,T[1])-.05,T[3]-.06,d('vue',T[3]+1,T[3])-.05,T[4]-.06,d('trente',T[4]+.6,T[4])-.12]}
    if f=='insta': C|={"but":d('change',T[2]+.9,T[2])-.1,"bpm":104,"balais":[[d('passe',T[1]+1.5,T[1])-.14,.45],[T[2]-.15,1.0]],"touches":[.05+.06*i for i in range(9)],"frappes":[T[1]-.05,T[3]-.06,d('cinquante',T[3]+.8,T[3])-.12]}
    if f=='site': C|={"but":d('site',T[3]+.4,T[3])-.12,"bpm":108,"balais":[[.35,1.0],[T[2]-.1,.6]],"touches":[.12+.1*i for i in range(12)],"frappes":[T[1]-.06,d('voisin',T[2]+.8,T[2])-.12,T[4]-.08,d('prix',T[4]+.8,T[4])-.12,d('adresse',T[4]+1.6,T[4])-.12,T[5]-.06]}
    r=lambda x: round(max(0,x),3) if isinstance(x,(int,float)) else [r(y) for y in x]
    json.dump({k:r(v) for k,v in C.items()},open(p+'temps.json','w')); print(f,json.load(open(p+'film.json'))['duration'],V); print('   ',[w for w,_ in M])
