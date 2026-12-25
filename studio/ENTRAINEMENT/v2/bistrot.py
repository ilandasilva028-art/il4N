from commun import *
W,H=2551,3579;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H
p=lire('boule.jpg');h,w=p.shape[:2];k=W*1.12/w;p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);h,w=p.shape[:2]
bx,by,br=int(w*.548),int(h*.742),int(w*.088)   # boule
CX,CY=int(W*.66),int(H*.392);X=max(0,min(bx-CX,w-W));Y=by-CY;CX=bx-X
im=np.zeros((H,W,3),np.float32);s=p[Y:Y+H,X:X+W];im[:s.shape[0]]=s
im=np.clip(im*np.array([.92,1.06,1.16],np.float32)*1.15,0,1)
T=texte(W,H,[('TU TIRES',.075*W,.198*H,.85*W),('OU TU MANGES ?',.075*W,.303*H,.85*W)],'fonts/anton-400.ttf')
im=im*(1-.42*rampe(-v,-.36,-.10))[...,None]
im*=(1-.55*np.clip(G(T,45),0,1)*(1-T))[...,None]
col=c('#fff1cf')*(1-rampe(v,.17,.31)[...,None])+c('#ffc24a')*rampe(v,.17,.31)[...,None];im=mix(im,col,T)
# poussière soulevée par l’impact : vraie fumée teintée, devant le bas des lettres
f=lire('fumee.jpg');f=cv2.rotate(f,cv2.ROTATE_90_CLOCKWISE);f=cv2.resize(f,(W,int(W*f.shape[0]/f.shape[1]))).mean(2);f=np.maximum(f,f[:,::-1])
F=np.zeros((H,W),np.float32);yb=int(H*.40);f=f[::1];n=min(f.shape[0],yb);F[yb-n:yb]=f[-n:]
env=np.exp(-(((u-CX/W)/.42)**2+((v-.36)/.12)**2));po=np.clip((F-.05)*1.5,0,1)*env
im=mix(im,np.zeros_like(im)+c('#e0b069'),po*.85)
rs=np.random.RandomState(4);g=np.zeros((H,W),np.float32)
for _ in range(420):
    a=rs.uniform(-np.pi,0);d=abs(rs.normal(0,1))*W*.20+br;x=int(CX+np.cos(a)*d);y=int(CY+br*.6+np.sin(a)*d*.75);r=max(1,int(abs(rs.normal(0,1))*7))
    if 0<x<W and 0<y<H: cv2.ellipse(g,(x,y),(r,max(1,int(r*.7))),rs.uniform(0,180),0,360,float(rs.uniform(.4,1)),-1,cv2.LINE_AA)
im=mix(im,np.zeros_like(im)+c('#c08c4c'),G(g,1.6))
# la carte : papier froissé déchiré, posé sur le terrain
y0=.418*H+G(np.cumsum(rs.randn(W)).astype(np.float32)[None],14)[0]*0+bruit(W,8,90,2)[4]*16+bruit(W,8,22,3)[4]*7+bruit(W,8,6,8)[4]*3
pap=rampe(yy-y0[None],-1.5,1.5);bl=rampe(yy-y0[None]-26-bruit(W,8,30,6)[4][None]*9,-3,3)
om=np.clip(G(pap,38),0,1)*(1-pap);im=im*(1-.75*om[...,None])
pl=np.zeros((H,W),np.float32)
for i in range(16):
    t=rs.uniform(0,np.pi);d=(xx-rs.uniform(0,W))*np.sin(t)+(yy-rs.uniform(.45,1)*H)*np.cos(t);pl+=np.tanh(d/rs.uniform(12,30))*rs.uniform(.25,1)*np.exp(-np.abs(d)/420)
pl=G(pl,3);tx=1+.020*pl+.012*bruit(W,H,3,11)+.006*bruit(W,H,60,12)
P=c('#f3e3bf')*tx[...,None];P=P*(1-.20*rampe(np.abs(u-.5),.36,.52)[...,None]*np.array([1.4,1,.7],np.float32))
P=mix(np.zeros_like(P)+c('#fffaf0')*tx[...,None],P,bl);im=mix(im,P,pap)
# la boule, détourée, mord sur le papier avec son ombre
dy=0;R=np.hypot((xx-CX),(yy-CY-dy))
sh=np.exp(-(((xx-CX-br*.35)/(br*1.35))**2+((yy-CY-dy-br*.86)/(br*.42))**2)*1.3);im=im*(1-.78*np.clip(sh*1.2,0,1)[...,None]*rampe(v,.40,.43)[...,None])
B=np.zeros((H,W,3),np.float32);sB=np.clip(p[Y:Y+H-dy,X:X+W]*np.array([1.0,1.05,1.10],np.float32)*1.22,0,1);B[dy:dy+sB.shape[0]]=sB
np.save('/tmp/boule_dbg.npy',np.array([CX,CY+dy,br]));cv2.imwrite('/tmp/bdbg.jpg',(B[CY+dy-2*br:CY+dy+2*br,CX-2*br:CX+2*br]*255).astype(np.uint8))
mk=1-rampe(R,br*1.02-3,br*1.02+2);im=mix(im,B,mk)
sauve('img/bistrot.jpg',im,W,H)
