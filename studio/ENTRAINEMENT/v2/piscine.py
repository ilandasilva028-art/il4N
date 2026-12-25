from commun import *
W,H=1240,2551;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H
p=lire('piscine.jpg');h,w=p.shape[:2]  # 1867x2800
k=2050/h;q=cv2.resize(p,None,fx=k*1.0,fy=k);qh,qw=q.shape[:2];x0=int(qw*.46-W/2);x0=max(0,min(x0,qw-W));q=q[:,x0:x0+W]
DY=H-qh;im=np.zeros((H,W,3),np.float32);im[DY:]=q;ciel=q[:6].mean((0,1));im[:DY]=ciel
im[:DY+400]=mix(im[:DY+400],np.zeros((DY+400,W,3),np.float32)+ciel,1-rampe(yy[:DY+400],DY,DY+400))
im*=(1-.38*rampe(-v,-.45,0))[...,None]*np.array([1.05,.98,.86],np.float32)
im=np.clip((im-.5)*1.10+.5,0,1)
ligne=int(H*.735)
T=texte(W,H,[('PLOUF',.045*W,ligne+.045*H,.91*W)],'fonts/anton-400.ttf')
# léger basculement
A=cv2.getRotationMatrix2D((W/2,ligne),-5,1);T=cv2.warpAffine(T,A,(W,H))
e=lire('eau1.jpg');eh,ew=e.shape[:2];kk=W*1.18/ew;e=cv2.resize(e,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA);eh,ew=e.shape[:2]
def eau(cr,flip,seuil,ax=.5):  # cr = ligne de crête dans la page (crête photo à 40 %)
    s=e[:,::-1] if flip else e;xa=int((ew-W)*ax);s=s[:,xa:xa+W];Y=cr-int(eh*.42);o=np.zeros((H,W,3),np.float32);a=max(0,-Y);n=min(eh-a,H-max(0,Y));o[max(0,Y):max(0,Y)+n]=s[a:a+n];return np.clip((o-seuil)/(1-seuil),0,1)
env=np.exp(-((u-.5)/.42)**4)
d=eau(int(H*.625),True,.22);al=np.clip(d.max(2)*1.7,0,1)*env*rampe(-v,-.80,-.70);im=mix(im,np.clip(d*1.25+.12,0,1),al)          # gerbe derrière
om=cv2.warpAffine(T,np.float32([[1,0,18],[0,1,26]]),(W,H));im=mix(im,im*.35,np.clip(G(om,22),0,1)*.75*(1-T))
bis=np.clip(T-cv2.warpAffine(T,np.float32([[1,0,-9],[0,1,-9]]),(W,H)),0,1)
col=c('#ff4a26')*(1-.30*rampe(v,.58,.76)[...,None])+c('#5cc3d8')*.30*rampe(v,.58,.76)[...,None]
im=mix(im,col,T);im=mix(im,np.zeros_like(im)+c('#ffa58c'),bis)
f=eau(int(H*.800),False,.18,.3);al=np.clip(f.max(2)*1.9-.05,0,1)*np.exp(-((u-.5)/.50)**6)*rampe(-v,-.93,-.80);im=mix(im,np.clip(f*1.2+.08,0,1),al)
gt=eau(int(H*.60),False,.30,.9);im=ecran(im,gt*env[...,None]*rampe(-v,-.66,-.58)[...,None]*1.2)
im=mix(im,np.zeros_like(im)+c('#063049'),rampe(v,.80,.90)*.94)
sauve('img/piscine.jpg',im,W,H)
# verso : la même eau, de la surface au fond
z=lire('piscine.jpg')[2010:2790,480:1290];z=cv2.resize(z,(W,int(W*z.shape[0]/z.shape[1])));z=np.concatenate([z,z[::-1],z],0)[:H]
z=G(z,1.2);L=z.mean(2,keepdims=True);n=(L-G(L,120)[...,None]) if L.ndim==3 else L
prof=[(0,'#a5e6ee'),(.17,'#6fcfe0'),(.27,'#0f6c90'),(.5,'#0c5f85'),(.75,'#094a6e'),(1,'#062c48')]
base=np.stack([np.interp(v[:,0],[a for a,_ in prof],[c(b)[i] for _,b in prof]) for i in range(3)],-1)[:,None].astype(np.float32)
o=base*(1+n*2.0*(1-.72*rampe(v,.1,.3)[...,None]))
ray=np.clip(G(np.clip(bruit(W,H,170,5)[int(H*.3)][None].repeat(H,0),0,2),20),0,2);M2=cv2.getRotationMatrix2D((W/2,0),12,1.3);ray=cv2.warpAffine(ray,M2,(W,H),borderMode=cv2.BORDER_REFLECT)
o=ecran(o,(ray*.22*(1-v))[...,None]*c('#dffaff'))
sauve('img/piscine-verso.jpg',o,W,H)
