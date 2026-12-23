# Contours des visuels -> tracés au crayon (coordonnées 0..1), + géométrie 3D projetée -> traces.js
import cv2, numpy as np, json, sys, os
A=os.path.dirname(os.path.abspath(__file__)); G=sys.argv[1]; T={}
PAL=np.array([[int(h[i:i+2],16) for i in(5,3,1)] for h in['#E9A93A','#17382E','#FBF3E2','#F6CF7E','#C96F2B']],float)
for n in('affiche','menu','rond','carte','carte2','site'):
    im=cv2.imread(f'{A}/{n}.png')[:,:,:3].astype(float); H,W=im.shape[:2]; k=np.argmin(((im[:,:,None]-PAL)**2).sum(3),2).astype(np.uint8); k=cv2.medianBlur(k,5); L=[]
    seen=np.zeros((H,W),np.uint8)
    for c in(1,2,0,3,4):
        for q in cv2.findContours((k==c).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.contourArea(q)<W*W*.00016 or len(q)<30: continue
            p=q[:,0]; b=(p[:,0]<4)|(p[:,1]<4)|(p[:,0]>W-5)|(p[:,1]>H-5)
            if seen[p[:,1],p[:,0]].mean()>.5 or b.mean()>.35: continue
            cv2.polylines(seen,[q],True,1,9); a=cv2.approxPolyDP(q,W*.0016,True)[:,0]; L.append([[round(x/W,4),round(y/H,4)] for x,y in a]+[[round(a[0][0]/W,4),round(a[0][1]/H,4)]])
    L.sort(key=lambda l:(round(min(p[1] for p in l)*9),min(p[0] for p in l)))
    if n!='rond': L.insert(0,[[0,0],[1,0],[1,1],[0,1],[0,0]])
    T[n]=L; print(n,len(L),sum(map(len,L)))
a=json.load(open(G+'/f_apres.json')); t=json.load(open(G+'/f_table.json')); s=sorted(a['enseigne'],key=lambda l:min(p[0] for p in l)); print('enseigne',len(s),a['plans'])
open(A+'/traces.js','w').write('export const T='+json.dumps(T,separators=(',',':'))+';\nexport const P='+json.dumps({**a['plans'],**t['plans']})+';\nexport const E='+json.dumps(s,separators=(',',':'))+';\n')
