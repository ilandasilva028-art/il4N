from commun import *
from scipy.ndimage import distance_transform_edt as edt
W,H=2150,1441;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rs=np.random.RandomState(6)
def laque(im,m,ep,coul,omb=.34):
    """vernis épais : relief par distance au bord, reflets de fenêtre"""
    d=edt(m>.5).astype(np.float32);h=G(ep*np.sqrt(np.clip(1-(1-np.clip(d/ep,0,1))**2,0,1)),5)
    gx=cv2.Sobel(h,5,1,0,ksize=3)/8;gy=cv2.Sobel(h,5,0,1,ksize=3)/8;n=np.stack([-gx,-gy,np.full_like(h,.62)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)
    l=np.array([-.45,-.62,.64]);l/=np.linalg.norm(l);dif=np.clip((n*l).sum(-1),0,1);r=2*(n@np.array([0,0,1.]))[...,None]*n-np.array([0,0,1.]);sp=np.clip((r*l).sum(-1),0,1)
    fen=rampe(sp,.93,.955)*.95+sp**14*.22;reb=np.clip(n[...,1],0,1)**2*.30
    col=coul*(.30+.86*dif)[...,None];col=ecran(col,fen[...,None]*np.array([1,1,1.]));col=ecran(col,reb[...,None]*c('#ff9db0'))
    o=G(cv2.warpAffine(m,np.float32([[1,0,ep*.55],[0,1,ep*.75]]),(W,H)),ep*.5);im=im*(1-omb*(o*(1-m))[...,None]*np.array([.8,1.1,1.0]))
    return mix(im,col.astype(np.float32),m)
R=c('#d10a26')
# recto : photo à droite, mur prolongé à gauche
p=lire('mains.jpg');k=2750/p.shape[0];p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);ph,pw=p.shape[:2];p=p[500:500+H]
X=W-pw+90;im=np.zeros((H,W,3),np.float32);im[:,X:]=p[:,:W-X];bord=G(p[:,:40].mean(1,keepdims=True),30);im[:,:X]=bord
t=rampe(xx,X,X+320)[...,None];im=im*t+bord*(1-t)
im=np.clip(im*np.array([1.0,.965,1.0])*1.03+0,0,1).astype(np.float32)
im[:]=mix(im,im*c('#ffe3e6'),np.clip(1.25-xx/W*1.4,0,1)*.9)
F='fonts/outfit-700.ttf'
T=np.maximum(texte(W,H,[('Dix',150,640,690)],F),texte(W,H,[('sur Dix',150,1000,840)],F))
# coulures : partent du bas des lettres
D=T.copy()
bas=np.where(T[880:1002].max(0)>.5)[0]
for x,L,w in []:
    col=np.where(T[:,x]>.5)[0]
    if not len(col): continue
    y=col.max()-14;cv2.line(D,(x,y),(x,y+L),1.,w,cv2.LINE_AA);cv2.circle(D,(x,y+L),int(w*.74),1.,-1,cv2.LINE_AA)
    cv2.fillPoly(D,[np.array([[x-w*1.5,y],[x+w*1.5,y],[x+w*.45,y+w*2.2],[x-w*.45,y+w*2.2]],np.int32)],1.,cv2.LINE_AA)
D=rampe(G(D,4),.42,.58)
im=laque(im,D,40,R);sauve('img/ongles-recto.jpg',im,W,H)
# verso : dix faux ongles posés, le dixième est verni
bg=c('#ffdfe2')*np.ones((H,W,3),np.float32)*(1.02-.10*(xx/W)-.05*(yy/H))[...,None]
u=np.load('/dev/null') if 0 else None
def ongle(cx,base,w,h,a):
    q=[];n=60
    P=[(-w/2,0),(-w/2,h*.30),(w/2,h*.30),(w/2,0)];B=lambda P,t:sum(np.array(p)*b for p,b in zip(P,((1-t)**3,3*(1-t)**2*t,3*(1-t)*t*t,t**3)))
    q=[B(P,i/n) for i in range(n+1)]+[B([(w/2,-h*.6),(w*.42,-h*1.04),(-w*.42,-h*1.04),(-w/2,-h*.6)],i/n) for i in range(n+1)]
    a=np.deg2rad(a);M=np.array([[np.cos(a),-np.sin(a)],[np.sin(a),np.cos(a)]]);m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[(np.array(q)@M.T+[cx,base]).round().astype(np.int32)],1.,cv2.LINE_AA);return rampe(G(m,2),.3,.7)
K=W/91;main=[(4,9.6,13,-10),(1,10.6,14.6,-5),(0,11,15.2,0),(1.2,10.6,14.6,5),(5,12,14.2,16)];XX=[14,28.8,44,59.2,75.4];V=np.zeros((H,W),np.float32)
for i,(dy,w,h,a) in enumerate(main): V=np.maximum(V,ongle(XX[i]*K,(26.5+dy)*K,w*.92*K,h*.9*K,a))
for i,(dy,w,h,a) in enumerate(reversed(main)):
    o=ongle((91-XX[4-i])*K,(43.2+dy*.7)*K,w*.92*K,h*.9*K,-a)
    if i==4: dix=o
    else: V=np.maximum(V,o)
bg=laque(bg,V,44,c('#ffeeea')*1.10,.30);bg=laque(bg,dix,44,R)
sauve('img/ongles-verso.jpg',bg,W,H)
