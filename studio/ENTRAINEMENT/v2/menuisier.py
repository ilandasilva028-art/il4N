from commun import *
W,H=2150,1441;K=W/91;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rs=np.random.RandomState(3)
n=cv2.resize(lire('noyer.jpg'),(W,W));L=n.mean(2);d=np.clip((L-G(L,60))/.10,-2.4,2.4)
def bois(a,b,dy=0,f=1):
    t=np.roll(d,dy,0)[:H]*.5+.5;t=np.clip(.5+(t-.5)*f,0,1);return c(a)*(1-t[...,None])+c(b)*t[...,None]
clair=bois('#c98d49','#f0c88a',0,.75)*(1+.03*bruit(W,H,300,2))[...,None]
def grave(im,m,prof,brul):
    """gravure : ombre en haut à gauche, lumière en bas à droite, fond brûlé"""
    im=mix(im,im*brul,m);o=lambda k:cv2.warpAffine(m,np.float32([[1,0,k],[0,1,k]]),(W,H))
    s=m*(1-G(o(prof),prof*.35));im=im*(1-.72*s[...,None]);b=np.clip(o(prof*.38)-m,0,1);return ecran(im,b[...,None]*c('#ffe9c4')*.55)
F='fonts/saira-condensed-800.ttf'
# recto : la poutre vue de côté, le rabot passe dessus
Y=int(27.5*K);fond=np.zeros((H,W,3),np.float32)+c('#17251f');fond+=np.exp(-(((xx/W-.62)/.5)**2+((yy/H-.30)/.45)**2))[...,None]*c('#3f5c48')*.9
im=fond.copy();im[Y:]=clair[:H-Y]
ar=rampe(yy,Y,Y+10)*(1-rampe(yy,Y+10,Y+34));im=ecran(im,(ar*(yy>=Y)*.40)[...,None]*c('#fff1d6'))
im[Y:]*=(1-.30*rampe(yy[Y:],Y+300,H))[...,None]
im=grave(im,texte(W,H,[('VASSEUR',8*K,48*K,75*K)],F),13,np.array([.42,.50,.60],np.float32))
# rabot détouré
r=lire('rabot.jpg');s=(r*255).astype(np.uint8);hs=cv2.cvtColor(s,cv2.COLOR_BGR2HSV);m=np.full(s.shape[:2],0,np.uint8);x0,y0,x1,y1=225,130,1080,680;m[y0:y1,x0:x1]=2;m[(hs[...,1]>90)&(hs[...,2]>70)]=1;m[:y0]=0;m[:,:x0]=0;m[y1:]=0;m[:,x1:]=0
cv2.grabCut(s,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK);m=((m==1)|(m==3)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5)));q,LL,st,_=cv2.connectedComponentsWithStats(m);m=(LL==1+st[1:,4].argmax()).astype(np.float32)
ys,xs=np.where(m>0);r=r[ys.min():ys.max()+1,xs.min():xs.max()+1];m=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
k=23.5*K/r.shape[0];r=cv2.resize(r,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);m=rampe(G(cv2.resize(m,(r.shape[1],r.shape[0])),2.2),.45,.8);rh,rw=m.shape
RX=int(41*K);RY=Y-rh+6;P=np.zeros_like(im);M=np.zeros((H,W),np.float32);P[RY:RY+rh,RX:RX+rw]=r;M[RY:RY+rh,RX:RX+rw]=m
# copeaux : rubans enroulés (spirales) texturés bois, éclairés
def copeau(im,cx,cy,R0,tours,larg,a0,sens,aplat=.86,q=.22):
    """ruban de bois enroulé, vu presque de profil"""
    N=700;t=np.linspace(0,1,N);an=a0+sens*t*tours*2*np.pi;ra=R0*(1-(1-q)*t**.8);px=cx+ra*np.cos(an);py=cy+ra*np.sin(an)*aplat
    ox,oy=larg*.80,-larg*.50;sh=np.zeros((H,W),np.float32)
    for i in range(N-1): cv2.fillConvexPoly(sh,np.array([[px[i],py[i]],[px[i+1],py[i+1]],[px[i+1]+ox,py[i+1]+oy],[px[i]+ox,py[i]+oy]],np.int32),1.)
    im=(im*(1-.38*(G(cv2.warpAffine(sh,np.float32([[1,0,16],[0,1,20]]),(W,H)),18)*(1-sh))[...,None])).astype(np.float32).copy()
    fib=1+.05*G(rs.randn(1,24).astype(np.float32),1.2)[0]*2
    # du fond vers l'avant : la bande arrière du ruban est la plus haute
    for i in np.argsort(py-.25*px):
        if i>=N-1: continue
        nx,ny=np.cos(an[i]),np.sin(an[i]);inte=(nx*ox+ny*oy)>0;lu=(.60+.34*np.clip(-(nx*-.5+ny*.85),-1,1)) if inte else (.86+.26*np.clip(nx*-.5+ny*-.85,-1,1))
        for j in range(24):
            f0,f1=j/24,(j+1)/24+.01;co=np.clip(c('#f3cc8e')*lu*fib[j]*(1.12 if j in(0,1) else 1),0,1)
            Q=np.array([[px[i]+ox*f0,py[i]+oy*f0],[px[i+1]+ox*f0,py[i+1]+oy*f0],[px[i+1]+ox*f1,py[i+1]+oy*f1],[px[i]+ox*f1,py[i]+oy*f1]]);cv2.fillConvexPoly(im,(Q*16).astype(np.int32),tuple(float(z) for z in co),cv2.LINE_AA,4)
    return im
for a in [(RX-560,Y-52,54,1.35,52,2.6,1),(RX-335,Y-74,76,1.7,60,1.0,-1),(RX-95,Y-104,106,1.9,66,2.9,1),(RX+300,RY+75,105,1.8,64,2.2,1)]: im=copeau(im,*a)
g=np.zeros((H,W),np.float32)
for _ in range(170):
    x,y=rs.uniform(0,RX+500),Y-abs(rs.normal(0,1))*260;z=abs(rs.normal(0,1))*3+1;cv2.ellipse(g,(int(x),int(y)),(int(z*1.6)+1,int(z*.6)+1),rs.uniform(0,180),0,360,float(rs.uniform(.3,.9)),-1,cv2.LINE_AA)
im=mix(im,np.zeros_like(im)+c('#f3cf95'),G(g,1.2)*.8)
om=G(cv2.warpAffine(M,np.float32([[1,0,16],[0,1,14]]),(W,H)),16);im=im*(1-.55*(om*(1-M))[...,None]);im=mix(im,np.clip(P*np.array([.92,1.0,1.06])*1.04,0,1).astype(np.float32),M)
sauve('img/menuisier-recto.jpg',im,W,H)
# verso : planche gravée au laser, vrai réglet de 85 mm
v=bois('#c98d49','#f0c88a',700,.75);v*=(1.03-.12*(yy/H))[...,None]
m=np.zeros((H,W),np.float32)
for i in range(86):
    l=8.2 if i%10==0 else 5.6 if i%5==0 else 3.6;x=(3+i)*K;m[:int((3+l)*K)]=np.maximum(m[:int((3+l)*K)],(np.abs(xx[:int((3+l)*K)]-x)<.11*K).astype(np.float32))
v=grave(v,G(m,.8),4,np.array([.22,.28,.36],np.float32))
sauve('img/menuisier-verso.jpg',v,W,H)
