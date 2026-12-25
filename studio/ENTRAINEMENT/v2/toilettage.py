from commun import *
W,H=1080*2,1350*2;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H
g=lire('golden.jpg');gh,gw=g.shape[:2]
r=1830/gh;g=cv2.resize(g,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);gh,gw=g.shape[:2]
# détourage : graine couleur chaude puis grabCut
s=.35;p=cv2.resize((g*255).astype(np.uint8),None,fx=s,fy=s);hsv=cv2.cvtColor(p,cv2.COLOR_BGR2HSV)
ch=((hsv[...,2]>95)&(hsv[...,0]<28)).astype(np.uint8);ch=cv2.morphologyEx(ch,cv2.MORPH_OPEN,np.ones((5,5)))
n,L,st,_=cv2.connectedComponentsWithStats(ch);ch=(L==1+st[1:,4].argmax()).astype(np.uint8);ch=cv2.morphologyEx(ch,cv2.MORPH_CLOSE,np.ones((31,31)))
inv=cv2.copyMakeBorder(1-ch,1,0,1,1,cv2.BORDER_CONSTANT,value=1);n,L=cv2.connectedComponents(inv);ch=(L!=L[0,0]).astype(np.uint8)[1:,1:-1]
m=np.full(ch.shape,2,np.uint8);m[ch>0]=3;m[cv2.erode(ch,np.ones((25,25)))>0]=1;m[cv2.dilate(ch,np.ones((23,23)))==0]=0
cv2.grabCut(p,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK);m=((m==1)|(m==3)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7)))
n,L,st,_=cv2.connectedComponentsWithStats(m);m=(L==1+st[1:,4].argmax()).astype(np.float32)
m=G(cv2.resize(m,(gw,gh)),3);m=rampe(m,.42,.80);lum=g.max(2);m=m*np.maximum(rampe(lum,.10,.30),rampe(G(m,14),.80,.97))
X=int(.5*gw)-W//2;Y0=H-gh+0
D=np.zeros((H,W,3),np.float32);M=np.zeros((H,W),np.float32);D[Y0:]=g[:,X:X+W];M[Y0:]=m[:,X:X+W]
im=c('#0a56d8')*(1-v[...,None])+c('#021a5c')*v[...,None];im=im+np.exp(-(((u-.5)/.5)**2+((v-.45)/.3)**2))[...,None]*c('#12b4ff')*.85
T=texte(W,H,[('BON.',.055*W,.405*H,.89*W)],'fonts/anton-400.ttf')
ea=lire('eau1.jpg',W,int(W*1.2),0,.06,1);eh=ea.shape[0]
def eau(y,f=1,flip=False,seuil=.16):
    e=ea[:,::-1] if flip else ea;o=np.zeros((H,W,3),np.float32);a=max(0,-y);n=min(eh-a,H-max(0,y));o[max(0,y):max(0,y)+n]=e[a:a+n];return np.clip((o-seuil)/(1-seuil),0,1)*f
im=ecran(im,eau(int(H*.02),.95,True)*rampe(-v,-.62,-.30)[...,None])                      # gerbe derrière
im*=(1-.45*np.clip(G(T,40),0,1)*(1-T))[...,None];im=mix(im,np.broadcast_to(c('#ffffff')*(1-.12*rampe(v,.2,.42)[...,None]),im.shape),T)
om=np.clip(G(M,55)*1.15,0,1)*(1-M);im=im*(1-.55*om[...,None])
b=np.clip(M-G(M,45),0,1);D2=np.clip((D-.02)*1.12,0,1);D2=ecran(D2,b[...,None]*c('#4cc6ff')*1.0*rampe(np.abs(u-.5),.05,.3)[...,None]);im=mix(im,D2,M)
fr=eau(int(H*.50),1,False,.20);im=ecran(im,fr*(1-.0*M[...,None])*rampe(v,.60,.74)[...,None])          # gerbe devant
bas=rampe(v,.76,.86);im=mix(im,np.broadcast_to(c('#021a5c'),im.shape),bas)
sauve('img/toilettage.jpg',cv2.resize(im,(W*3//4,H*3//4),interpolation=cv2.INTER_AREA),W*3//4,H*3//4)
