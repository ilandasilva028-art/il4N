# recale débuts de phrases (V, MOTS, SUBS) sur l'énergie réelle de la voix
import json,re,sys,soundfile as sf,numpy as np
for f in sys.argv[1:]:
    p=f'cosmos-{f}/'; y,s=sf.read(p+'audio/vo.wav'); y=y if y.ndim==1 else y.mean(1); n=s//50; e=np.array([np.sqrt((y[i:i+n]**2).mean()) for i in range(0,len(y)-n,n)]); on=e>.012; D=[i/50 for i in range(len(on)) if on[i] and not on[max(0,i-5):i].any()]; fin=max(i for i in range(len(on)) if on[i])/50
    J=open(p+'voix.js').read(); V=json.loads(re.search(r'V = (.*);',J).group(1)); M=json.loads(re.search(r'MOTS = (.*);',J).group(1)); L=[re.findall(r"[\w’'-]+",l.replace('*','')) for l in open(p+'affichage.txt') if l.strip()]; k=0
    nb=[len(l) for l in L]; assert sum(nb)==len(M),(f,sum(nb),len(M))
    for i,c in enumerate(nb):
        av=M[k-1][1] if k else -1; d=[x for x in D if av+.12<x<=V[i][0]+.12 and x>V[i][0]-.75]; a=max(.02,(d[0] if i==len(nb)-1 else d[-1]) if d else V[i][0]); V[i][0]=round(a,2); b=[m[1] for m in M[k:k+c]]
        if i==len(nb)-1: q=fin-a; b=[a,a+.52*q,a+.64*q]; V[i][1]=round(fin,2)
        else: b[0]=a
        for j in range(c): M[k+j][1]=round(max(b[j],b[j-1]+.07 if j else 0) if j==0 else max(b[j],M[k+j-1][1]+.07),3)
        k+=c
    open(p+'voix.js','w').write('// prise entière, débuts calés sur le son\nexport const V = '+json.dumps(V)+';\nexport const MOTS = '+json.dumps(M,ensure_ascii=False)+';\n')
    S=json.loads(re.search(r'SUBS = (.*);',open(p+'subs.js').read(),re.S).group(1)); A=[m[1] for m in M]; W=[w for g in S for w in g['words']]; assert len(W)==len(A),(f,len(W),len(A)); [w.__setitem__('a',a) for w,a in zip(W,A)]
    for i,g in enumerate(S): g['t0']=round(max(0,g['words'][0]['a']-.06),3); 
    for i,g in enumerate(S): g['t1']=round(S[i+1]['t0'] if i+1<len(S) else fin+.35,3)
    open(p+'subs.js','w').write('export const SUBS = '+json.dumps(S,ensure_ascii=False)+';\n'); print(f,V)
