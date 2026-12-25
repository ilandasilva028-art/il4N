from commun import *
W,H=1819,2551;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H
p=cv2.cvtColor(np.array(Image.open('../img/pizza.webp').convert('RGBA')),cv2.COLOR_RGBA2BGRA);p=cv2.rotate(p,cv2.ROTATE_90_COUNTERCLOCKWISE)
al=p[...,3]>128;lab=cv2.cvtColor(p[...,:3],cv2.COLOR_BGR2LAB);froid=((lab[...,2]<137)&(lab[...,0]>60))|~al
froid=cv2.copyMakeBorder(froid.astype(np.uint8),1,0,1,1,cv2.BORDER_CONSTANT,value=1);n,L=cv2.connectedComponents(froid);ext=(L==L[0,0])[1:,1:-1]
m=(~ext).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,9)));n,L,st,_=cv2.connectedComponentsWithStats(m);m=(L==1+st[1:,4].argmax()).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15)));m=cv2.erode(m,np.ones((5,5)))
ys,xs=np.where(m);p=p[ys.min():,xs.min():xs.max()+1];m=m[ys.min():,xs.min():xs.max()+1]
L=int(W*1.06);h=int(p.shape[0]*L/p.shape[1]);p=cv2.resize(p[...,:3],(L,h)).astype(np.float32)/255;m=G(cv2.resize(m.astype(np.float32),(L,h)),1.2)
Y0=int(H*.50);X0=(W-L)//2;P=np.zeros((H,W,3),np.float32);M=np.zeros((H,W),np.float32);a,b=max(0,-X0),0;hh=min(h,H-Y0);P[Y0:Y0+hh]=p[:hh,a:a+W];M[Y0:Y0+hh]=m[:hh,a:a+W]
im=np.zeros((H,W,3),np.float32)+c('#120605');im+=np.exp(-(((u-.5)/.55)**2+((v-.62)/.34)**2))[...,None]*c('#8a1f08')
feu=lire('feu.jpg',W,int(W*1.5),0,0,1);fh=feu.shape[0];F=np.zeros((H,W,3),np.float32)
feu*=rampe(-np.arange(fh)/fh,-1,-.80)[:,None,None]
def pose(img,y): 
    o=np.zeros((H,W,3),np.float32);a=max(0,-y);n=min(img.shape[0]-a,H-max(0,y));o[max(0,y):max(0,y)+n]=img[a:a+n];return o
f1=pose(feu,int(H*.66)-fh);f2=pose(feu[:,::-1],int(H*.80)-fh)
im=ecran(im,np.clip(f2-.10,0,1)*1.0)
T=texte(W,H,[('TOUT FEU',.075*W,.235*H,.85*W),('TOUT FLAMME',.075*W,.388*H,.85*W)],'fonts/anton-400.ttf')
chaud=rampe(v,.23,.42)[...,None];col=c('#fff3dc')*(1-chaud)+c('#ffc531')*chaud
im*=(1-.80*np.clip(G(T,30)*1.25,0,1)[...,None]);im=mix(im,np.broadcast_to(col,im.shape),T)
lum=np.clip(f1.max(2)*1.9-1.0,0,1);dev=lum*(rampe(v,.345,.395)*(1-T)+T*rampe(v,.352,.392)*.75)          # flammes devant le bas des lettres
im=mix(im,np.clip((f1-.08)*1.2,0,1),dev)
om=np.clip(G(M,45)*1.2,0,1);im=mix(im,im*.3,om*(1-M)*.75)
bord=np.clip(M-G(M,60),0,1)*rampe(-v,-.80,-.50);P2=np.clip((P-.03)*1.16,0,1)*(np.array([.84,.97,1.1],np.float32));P2=ecran(P2,bord[...,None]*c('#ff7a1c')*1.5)
im=mix(im,P2,M)
f3=pose(feu[:,::-1],int(H*.70)-fh);bd=np.clip(M-G(M,38),0,1)*2.2;dv=np.clip(np.clip(f3.max(2)*2-.85,0,1)*bd,0,1)*.85*(v<.72);im=mix(im,np.clip(f3*1.1,0,1),dv)
br=lire('braises.jpg',W,H,.0,0,.475);br=np.clip(br-.05,0,1);k=(1-.95*T)*(1-.75*M)*rampe(-v,-.74,-.55);im=ecran(im,br*k[...,None]*1.25)
im*=(1-.97*rampe(v,.74,.87)**.8)[...,None];im+=(rampe(v,.74,.87)[...,None]*c('#120605'))
sauve('img/pizza.jpg',im,W,H)
