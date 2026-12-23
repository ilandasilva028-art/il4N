# Contours des visuels -> tracés au crayon (0..1). usage: traces.py
import cv2, numpy as np, json, os
A=os.path.dirname(os.path.abspath(__file__)); T={}
C={'porte_g':['#1B3FCB','#FF5A36','#FFFFFF','#8FD3FF'],'rois':['#B51F3E','#F2B632','#FFF1D8','#D9A441'],'pivoine_ecran':['#FBE9E4','#20402F','#E3A3B4','#C2264F','#F3CBD3']}; C['porte_d']=C['porte_g']
for n,pal in C.items():
    im=cv2.imread(f'{A}/{n}.png')[:,:,:3]; H,W=im.shape[:2]
    if n=='rois': cv2.circle(im,(500,916),372,(65,164,217),-1)      # la galette est déjà en place : seul le rond est dessiné
    if n=='pivoine_ecran': im=cv2.bilateralFilter(im,15,60,15)
    PAL=np.array([[int(h[i:i+2],16) for i in(5,3,1)] for h in pal],float); k=cv2.medianBlur(np.argmin(((im.astype(float)[:,:,None]-PAL)**2).sum(3),2).astype(np.uint8),5); L=[]; seen=np.zeros((H,W),np.uint8)
    for c in range(len(pal)):
        for q in cv2.findContours((k==c).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
            if cv2.contourArea(q)<W*W*.0003 or len(q)<34: continue
            p=q[:,0]; b=(p[:,0]<4)|(p[:,1]<4)|(p[:,0]>W-5)|(p[:,1]>H-5)
            if seen[p[:,1],p[:,0]].mean()>.5: continue
            cv2.polylines(seen,[q],True,1,9); a=cv2.approxPolyDP(q,W*.0016,True)[:,0]; a=np.vstack([a,a[:1]]); seg=[]
            for (x,y),(x2,y2) in zip(a[:-1],a[1:]):       # les bords du support ne sont pas redessinés
                bord=(x<4 and x2<4) or (y<4 and y2<4) or (x>W-5 and x2>W-5) or (y>H-5 and y2>H-5)
                if bord:
                    if len(seg)>1: L.append(seg)
                    seg=[]
                else:
                    if not seg: seg=[[round(x/W,4),round(y/H,4)]]
                    seg.append([round(x2/W,4),round(y2/H,4)])
            if len(seg)>1: L.append(seg)
    L.sort(key=lambda l:(round(min(p[1] for p in l)*9),min(p[0] for p in l)))
    if n=='rois': L.insert(0,[[0,0],[1,0],[1,1],[0,1],[0,0]])
    T[n]=L; print(n,len(L),sum(map(len,L)))
open(A+'/traces.js','w').write('export const T='+json.dumps(T,separators=(',',':'))+';\n')
