# début réel de la dernière phrase + temps forts du son, calculés comme dans film.js
import json,re
def n(x): return x.lower()
import sys
for f in sys.argv[1:] or ['nom','logo','flyer','menu','insta','site']:
    p=f'cosmos-{f}/'; s=open(p+'voix.js').read(); V=json.loads(re.search(r'V = (.*);',s).group(1)); M=json.loads(re.search(r'MOTS = (.*);',s).group(1))
    e=[t for w,t in M if w.startswith(('écrivez','ecrivez'))]
    if f!='nom' and e and V[-1][0]-e[-1]>.05: V[-1][0]=e[-1]; s=re.sub(r'V = .*;','V = '+json.dumps(V)+';',s,1); open(p+'voix.js','w').write(s)
    T=[v[0] for v in V]; d=lambda m,df,a=0: next((t for w,t in M if w.startswith(m) and t>=a-.05),df); fi=T[-1]-.14; C={"fin":fi,"appel":fi+.3}
    if f=='logo': C|={"but":T[2]-.06,"bpm":108,"balais":[[T[1]-.1,.6]],"touches":[T[2]+.1+.09*i for i in range(9)],"frappes":[d('trait',T[2]+.8,T[2])+.1,T[3]-.1,d("net",T[3]+.8,T[3]+.3),T[4]-.08,d('cartes',T[4]+.5,T[4])-.1,d('plaquette',T[4]+1,T[4])-.1,d('cent',T[4]+1.7,T[4])-.12]}
    if f=='flyer': C|={"but":T[3]-.06,"bpm":112,"balais":[[T[1]-.1,.7],[T[2]-.05,.6]],"touches":[T[1]+.05*i for i in range(12)],"frappes":[d('message',0,T[2])-.1,d('prix',0,T[2])-.1,d('contact',0,T[2])-.1,T[4]-.06,d('vingt',T[4]+1.4,T[4])-.12]}
    if f=='menu': C|={"but":d('s’aligne',T[2]+1,T[2])-.25,"bpm":112,"balais":[[T[1]-.1,.4],[T[2]+.02,.6]],"touches":[.27*i+.05 for i in range(6)]+[T[2]+.2+.12*i for i in range(7)],"frappes":[T[1]-.05,d('perd',T[1]+.8,T[1])-.05,T[3]-.06,d('vue',T[3]+1,T[3])-.05,T[4]-.06,d('trente',T[4]+.6,T[4])-.12]}
    if f=='insta': C|={"but":d('change',T[2]+.9,T[2])-.1,"bpm":104,"balais":[[d('passe',T[1]+1.5,T[1])-.14,.45],[T[2]-.15,1.0]],"touches":[.05+.06*i for i in range(9)],"frappes":[T[1]-.05,T[3]-.06,d('cinquante',T[3]+.8,T[3])-.12]}
    if f=='site': C|={"but":d('site',T[3]+.4,T[3])-.12,"bpm":108,"balais":[[.35,1.0],[T[2]-.1,.6]],"touches":[.12+.1*i for i in range(12)],"frappes":[T[1]-.06,d('voisin',T[2]+.8,T[2])-.12,T[4]-.08,d('prix',T[4]+.8,T[4])-.12,d('adresse',T[4]+1.6,T[4])-.12,T[5]-.06]}
    if f=='nom':
        H=T[1]-.04; ME=T[4]-.08; fi=T[5]-.16; vi=d('vidéos',9.1)-.06; pa=(ME-.22-(T[3]+.05))/4; C={"but":H,"fin":fi,"appel":d('écrivez',11.6)-.1,"bpm":112,"touches":[.05]+[max(.05,-.32+i*.158) for i in range(11)],"frappes":[d('flyer',3.6)-.14,d('site',4.4)-.14,d('carte',5)-.14,ME,d('affiches',8.6,T[4])-.06,vi,vi+.2,vi+.34,vi+.48],"balais":[[T[3]+.05+k*pa,pa*.95] for k in range(4)]}
    if f=='flyer': C["touches"]=[.03*i+.04 for i in range(0,38,3)]+C["touches"]
    if f=='flyer': po=d('poubelle',T[0]+1.2,T[0])+.12; k=po/34.5; C|={"froisse":[11*k,26*k],"poubelle":[[po,1],[po+.34,.4]],"choc":C["frappes"][4]}; C["touches"]=[]; C["frappes"]=C["frappes"][:4]+[C["frappes"][4]-.02]
    g=lambda k: C["frappes"][k]
    C["sauts"]={'nom':lambda:[[C["but"]-.12,.95,1],[T[3]-.45,.8,.7],[T[4]-.43,.7,.7],[fi-.3,.9,1]],'logo':lambda:[[T[2]-.26,1.1,1.1],[T[3]-.4,.7,.6],[T[4]-.43,.7,.7],[fi-.3,.9,1]],'flyer':lambda:[[T[2]-.11,1.1,.6],[T[3]-.26,.9,1],[T[4]-.31,.8,.8],[fi-.3,.9,1]],'menu':lambda:[[T[2]-.26,.9,.8],[C["but"]+.1,.8,.8],[T[4]-.31,.8,.8],[fi-.3,.9,1]],'insta':lambda:[[C["balais"][0][0]-.05,.9,.8],[C["but"]-.1,.9,1],[T[3]-.31,.8,.8],[fi-.3,.9,1]],'site':lambda:[[T[2]-.21,.8,.5],[C["but"]-.1,1,.9],[T[4]-.33,.7,.6],[fi-.3,.9,1]]}[f]()
    r=lambda x: round(max(0,x),3) if isinstance(x,(int,float)) else [r(y) for y in x]
    json.dump({k:r(v) for k,v in C.items()},open(p+'temps.json','w')); print(f,json.load(open(p+'film.json'))['duration'],V); print('   ',[w for w,_ in M])
