"""Matières calculées (relief + lumière) pour les cartes Pellegrino v3. 600 ppp, 91x61 mm fond perdu compris."""
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
S=600/25.4; W,H=round(91*S),round(61*S)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx/S,yy/S   # en mm, depuis le bord du fond perdu
hexa=lambda h:np.array([int(h[i:i+2],16) for i in (1,3,5)],np.float32)/255
blur=lambda a,mm:cv2.GaussianBlur(a.astype(np.float32),(0,0),max(mm*S,.3))
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def bruit(mm,seed,oct=1):
    r=np.random.default_rng(seed);o=np.zeros((H,W),np.float32);a=1
    for k in range(oct):
        c=mm/2**k;g=r.normal(size=(int(61/c)+4,int(91/c)+4)).astype(np.float32)
        o+=a*cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC);a*=.5
    return o/np.abs(o).max()
DOUX=(.42,.78,1.2)
L=np.array([-.45,-.6,.66]);L/=np.linalg.norm(L);HV=L+[0,0,1];HV/=np.linalg.norm(HV)
def normales(h):                      # h en mm
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*S;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*S
    n=np.dstack([-gx,-gy,np.ones_like(h)]);return n/np.linalg.norm(n,axis=2,keepdims=True)
def eclaire(h,coul,amb=.45,dif=.75,spec=.3,p=40,teinte=(1,1,1),ao=.5,aomm=.8,chaud=(1,1,1)):
    n=normales(h);d=np.clip(n@L,0,1)/L[2];s=np.clip(n@HV,0,1)**p
    occ=1-ao*np.clip((blur(h,aomm)-h)/aomm*1.6,0,1)
    c=coul if getattr(coul,'ndim',1)==3 else np.broadcast_to(coul,(H,W,3))
    o=np.clip((amb+dif*d*.8)*occ,.02,1.4)[...,None]**np.float32(chaud)   # ombres chaudes : la crème ne vire pas au gris
    return np.clip(c*o+(spec*s*occ)[...,None]*np.array(teinte),0,1).astype(np.float32)
def pose(b,c,m):m=m[...,None];return b*(1-m)+c*m
def ombre(b,m,dx,dy,flou,op,coul=(.03,.015,.01)):
    M=np.float32([[1,0,dx*S],[0,1,dy*S]]);a=blur(cv2.warpAffine(m.astype(np.float32),M,(W,H)),flou)*op
    return pose(b,np.broadcast_to(np.float32(coul),b.shape),np.clip(a,0,1))
def texte(t,font,mm,x,y,gras=0,ancre='ls'):
    im=Image.new('L',(W,H));f=ImageFont.truetype(font,round(mm*S))
    ImageDraw.Draw(im).text((x*S,y*S),t,font=f,fill=255,anchor=ancre,stroke_width=round(gras*S));return np.float32(im)/255
def tube(m,R):                        # boudin de crème depuis un masque
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/S;t=np.clip(d/R,0,1)
    return blur(np.sqrt(1-(1-t)**2)*R,.05)
def grain(b,a,seed=1):return np.clip(b+np.random.default_rng(seed).normal(0,a,(H,W,1)).astype(np.float32),0,1)
def sauve(b,n):Image.fromarray((np.clip(b,0,1)*255).round().astype(np.uint8)).save(n,quality=95,dpi=(600,600),subsampling=0)
