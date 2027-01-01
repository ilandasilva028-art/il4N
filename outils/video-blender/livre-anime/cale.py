# découpe la prise Hugo en phrases (creux de son) et les pose sur les repères de l'image
import json,numpy as np
from scipy.io import wavfile
SR,a=wavfile.read('v/hugoC.wav'); a=a.astype(float)/32768
w="Vous .08 .16|payez .24 .48|encore .6 .8|votre .88 1.12|site 1.2 1.36|mille 1.52 1.68|euros 1.72 2|Moi, 2.47 2.84|je 2.88 2.92|vous 2.96 3.04|propose 3.16 3.44|ça. 3.68 3.931|Votre 4 4.24|boutique, 4.36 4.84|vos 4.88 5.04|produits, 5.16 5.64|vos 5.68 5.84|prix. 6.04 6.28|Un 6.32 6.4|bouton 6.52 6.72|pour 6.8 6.88|vous 6.96 7.04|appeler. 7.08 7.64|Votre 7.88 7.92|site 8 8.08|vitrine, 8.12 8.76|deux 8.8 8.907|cent 8.96 9.04|quatre-vingt-dix 9.12 9.52|euros. 9.6 10.091|Je 10.16 10.2|vous 10.24 10.32|fais 10.36 10.48|un 10.52 10.56|exemple 10.72 10.88|gratuit. 10.96 11.56|Écrivez-moi 11.6 12.053|en 12.107 12.16|privé. 12.24 12.64"
W=[(x.split(' ')[0],float(x.split(' ')[1]),float(x.split(' ')[2])) for x in w.split('|')]
deb=[0,7,12,18,23,30]; pose=[.10,2.60,4.317,6.831,8.50,10.95]
def creux(t,l=.11): 
    i0,i1=int((t-l)*SR),int((t+.05)*SR); e=np.convolve(a[i0:i1]**2,np.ones(480)/480,'same'); return (i0+int(np.argmin(e)))
c=[0]+[creux(W[d][1]) for d in deb[1:]]+[len(a)]
V=np.zeros(int(16*SR)); T=[]
for k,d in enumerate(deb):
    s=a[c[k]:c[k+1]].copy(); f=int(.008*SR); s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f); off=pose[k]-W[d][1]; j=int(off*SR)+c[k]; q=s[max(0,-j):]; j=max(0,j); V[j:j+len(q)]+=q
    for x in W[d:(deb+[len(W)])[k+1]]: T.append([x[0],round(x[1]+off,3),round(x[2]+off,3)])
json.dump(T,open('hugo/temps.json','w'),ensure_ascii=False); wavfile.write('hugo/voix.wav',SR,(V[:int((T[-1][2]+.5)*SR)]*32767).astype('int16')); print([round(x/SR,2) for x in c],T[-1],T[22],T[26])
