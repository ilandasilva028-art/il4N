# Photos du salon : version nuit / version allumée, mousse à raser procédurale. Rien n'est ajouté au lieu.
import cv2, numpy as np, sys
s,o=sys.argv[1:3]
def up(p):
    i=cv2.imread(p).astype(np.float32); i=cv2.resize(i,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_LANCZOS4)
    return np.clip(i+.55*(i-cv2.GaussianBlur(i,(0,0),2.2)),0,255)/255
a=up(s+'/v3/images/salon-1-1600.webp'); b=up(s+'/v3/images/salon-2-1600.webp')
def curve(x,g,c): x=np.clip(x,0,1)**g; return np.clip((x-.5)*c+.5,0,1)
def sat(x,k): g=x.mean(2,keepdims=True); return g+(x-g)*k
day=curve(sat(a,.86),1.32,1.13)*np.array([.93,.985,1.0]); night=curve(sat(a,.45),1.75,1.05)*np.array([.60,.47,.40])*.62
h=cv2.cvtColor(b.astype(np.float32),cv2.COLOR_BGR2HSV); hu=(h[...,0]+180)%360-180; m=np.clip((19-np.abs(hu+4))/7,0,1)*np.clip((h[...,1]-.08)/.10,0,1); m=cv2.GaussianBlur(cv2.dilate(m.astype(np.float32),np.ones((9,9))),(0,0),9); h[...,1]*=1-.93*np.clip(m*1.25,0,1)
b2=curve(sat(cv2.cvtColor(h,cv2.COLOR_HSV2BGR),.86),1.4,1.13)*np.array([.93,.985,1.0])
for n,i in (('jour',day),('nuit',night),('salon2',b2)): cv2.imwrite(f'{o}/{n}.jpg',np.clip(i*255,0,255).astype(np.uint8),[1,92])
r=np.random.default_rng(7); H,W=1920,1080; z=np.zeros((H,W),np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); z-=1e3
for R0,R1,n in ((120,210,70),(60,115,170),(26,55,260)):      # bulles et volutes qui se fondent (maximum adouci)
    for _ in range(n):
        R=r.uniform(R0,R1); cx,cy=r.uniform(-60,W+60),r.uniform(-60,H+60); e=r.uniform(.6,1.0); q=r.uniform(0,3.14)
        dx,dy=xx-cx,yy-cy; u=dx*np.cos(q)+dy*np.sin(q); v=(-dx*np.sin(q)+dy*np.cos(q))/e
        d2=1-(u*u+v*v)/(R*R); hh=np.where(d2>0,np.sqrt(np.maximum(d2,0))*R*.45+r.uniform(0,34),-1e3); k=9.
        t=np.clip(.5+.5*(hh-z)/k,0,1); z=np.where(hh<-500,z,z*(1-t)+hh*t+k*t*(1-t))
z=np.maximum(z,0).astype(np.float32); z=cv2.GaussianBlur(z,(0,0),7); gx=cv2.Sobel(z,5,1,0,ksize=3)/8; gy=cv2.Sobel(z,5,0,1,ksize=3)/8; g=(-gx*.55-gy*.85)
f=np.clip(.93+.075*np.tanh(g*1.5),0,1); f=f[...,None]*np.array([.945,.972,.99])
bub=np.zeros((H,W),np.float32)
for _ in range(900): cv2.circle(bub,(int(r.integers(W)),int(r.integers(H))),int(r.integers(1,4)),float(r.uniform(.3,1)),-1,cv2.LINE_AA)
f-=.05*cv2.GaussianBlur(bub,(0,0),.8)[...,None]; cv2.imwrite(o+'/mousse.jpg',np.clip(f*255,0,255).astype(np.uint8),[1,93])
L=cv2.imread(s+'/v4/images/logo.webp',-1); L=cv2.resize(L,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); cv2.imwrite(o+'/logo.png',L)
