"""09 · snack « La Dalle », trois fonds au choix. python3 snack-fonds.py feu|cheddar|vichy [px/mm]"""
import sys
from commun import *
V=sys.argv[1];S=float(sys.argv[2]) if len(sys.argv)>2 else 300/25.4
W,H=round(216*S),round(303*S);Y,X=np.mgrid[0:H,0:W].astype(np.float32)/S
b=lambda g,s:bruit(W,H,g*S,s)
g=lambda a,mm:G(a,max(mm*S,.3))
dist=lambda m:cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/S
CX,CY=101,106;UN=np.ones(3,np.float32)
def ombrage(h,nx=0,ny=0,k=1.0):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*S*k+nx;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*S*k+ny
    n=1/np.sqrt(gx*gx+gy*gy+1);return -gx*n,-gy*n,n
L=np.array([-.45,-.62,.64]);L/=np.linalg.norm(L)
def fromage(im,m,ep,ombre=.6,liss=.20):
    d=dist(m);hh=ep*np.sqrt(np.clip(1-(1-np.clip(d/(ep*1.7),0,1))**2,0,1))+b(9,41)*.07+b(3,42)*.025;hh=g(hh,liss)
    a,e,n=ombrage(hh);dif=np.clip(a*L[0]+e*L[1]+n*L[2],0,1)
    Hv=L+np.array([0,0,1]);Hv/=np.linalg.norm(Hv);nh=np.clip(a*Hv[0]+e*Hv[1]+n*Hv[2],0,1)
    sp=.95*nh**60*(1-.0*d)+.30*nh**12*(1-rampe(nh,.97,1)*0)*rampe(d*-1,-ep*1.9,-.1)
    fond=mix(c('#e0640a')*np.ones(3,np.float32),c('#ffbe2e')*np.ones(3,np.float32),np.clip(.15+.95*dif,0,1))
    col=fond*(.52+.74*dif)[...,None];col=ecran(col,sp[...,None]*c('#fff3d0'))
    al=np.clip(g(m,.05),0,1)
    sh=g(cv2.warpAffine(m,np.float32([[1,0,.9*S],[0,1,1.3*S]]),(W,H)),.8)
    return mix(im*(1-ombre*sh)[...,None],col,al)

lettres=texte(W,H,[('LA DALLE',(18.5 if V=='vichy' else 12.5)*S,71*S,(179 if V=='vichy' else 191)*S)],'fonts/anton-400.ttf')
if V=='feu':
    fe=lire('feu.jpg');k=236*S/fe.shape[1];M=np.float32([[k,0,-10*S],[0,k,(172-fe.shape[0]*k/S)*S]])
    fe=cv2.warpAffine(G(fe,.5/k*.5) if k<1 else fe,M,(W,H),flags=cv2.INTER_CUBIC)
    fe=np.clip((fe-.06)*1.45,0,1)*(rampe(Y,20,120)*(1-rampe(Y,140,171)))[...,None]
    im=c('#0e0b0a')*np.ones((H,W,3),np.float32)
    im=ecran(im,(.42*np.exp(-((X-CX)/95)**2-((Y-120)/62)**2))[...,None]*c('#ff5a12'));im=ecran(im,fe)
    et=lire('braises.jpg');et[:, :int(et.shape[1]*.17)]=0;et=np.clip((et-.06)*1.5,0,1);eh,ew=et.shape[:2];ex,ey=np.meshgrid(np.arange(ew)/ew,np.arange(eh)/eh);et=et*(rampe(ex,.17,.30)*(1-rampe(ey,.72,.97)))[...,None].astype(np.float32)
    for fx,oy,ox in [(1,5,-20),(-1,-10,236)]:
        kk=230*S/et.shape[1];im=ecran(im,cv2.warpAffine(et,np.float32([[fx*kk,0,ox*S],[0,kk,oy*S]]),(W,H),flags=cv2.INTER_AREA)*.95*rampe(Y,19,40)[...,None])
    m=lettres;sh=g(m,2.2);im=im*(1-.75*sh)[...,None];im=mix(im,c('#fff3dd')*(1-.10*rampe(Y,20,72))[...,None],m)
elif V=='cheddar':
    base=c('#fff3df')*(1+.010*b(.4,1)+.012*b(18,2))[...,None]
    bordb=161+1.6*np.sin(X/17+.6)+1.1*np.sin(X/7.3)
    m=np.clip((bordb-Y)*S+.5,0,1).astype(np.float32)
    for x,l,q in [(4,30,3.0),(9.5,14,2.0),(61,5,2.0),(92,7,2.2),(101,18,2.6),(108.5,62,3.4),(115,10,2.0),(166,5,2.2),(206,16,2.2),(212.5,38,3.0)]:
        for k in range(int((l+4)*S)+1): u=k/((l+4)*S);cv2.circle(m,(int(x*S),int(157*S)+k),max(1,int(S*q*(1.25-.62*np.sin(np.pi*min(u,1)*.62)+.12*u**6))),1,-1,cv2.LINE_AA)
    m=rampe(g(m,1.3),.42,.58)
    im=fromage(base,m,3.2,.30,.8)
    on=b(40,5)*.55+b(17,6)*.22;on=g(on,2.5);a,e,n=ombrage(on*3.2);lu=np.clip(.80+.9*(a*L[0]+e*L[1]),.55,1.25)
    im=mix(im,np.clip(im*(1+.55*(lu-.80))[...,None]*1.05,0,1),m)
    im=np.clip(im,0,1)
    r_=c('#a8170c')*(1+.03*b(12,8))[...,None]
    im=mix(im,r_,lettres)
else:
    t_=9.0;f=lambda v:np.clip((np.abs(((v/t_)%2)-1)-.5)*t_*S*.8+.5,0,1)
    tis=.93+.05*np.sin(X*2*np.pi/.62)*np.sin(Y*2*np.pi/.62)+.02*b(.4,3)
    v1,v2=f(X+b(40,4)*.5),f(Y+b(40,5)*.5);im=mix(mix(c('#fffaf0')*np.ones((H,W,3),np.float32),c('#d8261c')*UN,.52*v1),c('#c8180f')*UN,.55*v2)*(tis*(1+.05*b(30,6)))[...,None]
    A=np.deg2rad(-.5);u=(X-108)*np.cos(A)+(Y-151.5)*np.sin(A);v=-(X-108)*np.sin(A)+(Y-151.5)*np.cos(A)
    m=(np.clip((97+.25*b(5,7)-np.abs(u))*S+.5,0,1)*np.clip((143+.25*b(5,8)-np.abs(v))*S+.5,0,1)).astype(np.float32)
    im*=(1-.55*g(cv2.warpAffine(m,np.float32([[1,0,1*S],[0,1,2*S]]),(W,H)),2))[...,None]
    r=np.random.RandomState(2);h=np.zeros((H,W),np.float32)
    for i in range(34):
        x,y,t=r.uniform(0,216),r.uniform(0,303),r.uniform(0,np.pi);d=(X-x)*np.cos(t)+(Y-y)*np.sin(t);w=np.exp(-((-(X-x)*np.sin(t)+(Y-y)*np.cos(t))/r.uniform(20,60))**2)
        h+=r.uniform(.12,.4)*r.choice([-1,1])*np.exp(-np.abs(d)/r.uniform(1.5,6))*w
    a,e,n=ombrage(g(h,.12));pl=np.clip(1+.42*(a*L[0]+e*L[1]),.8,1.12)
    im=mix(im,c('#fbeed4')*(pl*(1+.012*b(.4,9)))[...,None],m)
    im=mix(im,im*c('#c01c10')*1.02,lettres*(1-.10*np.clip(b(.5,10)-1.2,0,1)))
# ---------- burger ----------
ph=lire('smash.jpg');hp,wp=ph.shape[:2];y0=int(hp*.28);ph=ph[y0:int(hp*.80)];k=wp/780
P=np.array([(64,250),(72,205),(95,165),(130,128),(180,95),(250,65),(330,46),(400,40),(480,46),(550,64),(605,92),(645,130),(667,170),(669,205),(655,240),(692,258),(697,295),(686,318),(716,330),(719,390),(745,405),(752,440),(738,490),(700,522),(600,538),(500,543),(380,547),(270,547),(180,543),(110,525),(75,505),(52,480),(62,440),(60,425),(56,400),(70,372),(92,362),(86,320),(72,290)],np.float32)
mk=np.full(ph.shape[:2],cv2.GC_BGD,np.uint8);pp=(P*k).astype(np.int32);f=.25
z=np.zeros(ph.shape[:2],np.uint8);cv2.fillPoly(z,[pp],1);e1=cv2.dilate(z,np.ones((3,3)),iterations=int(5*k));e2=cv2.erode(z,np.ones((3,3)),iterations=int(8*k))
mk[e1>0]=cv2.GC_PR_FGD;mk[(e1>0)&(z==0)]=cv2.GC_PR_BGD;mk[e2>0]=cv2.GC_FGD
sm=cv2.resize((ph*255).astype(np.uint8),(0,0),fx=f,fy=f,interpolation=cv2.INTER_AREA);ms=cv2.resize(mk,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_NEAREST)
cv2.setRNGSeed(1);cv2.grabCut(sm,ms,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
al=np.isin(ms,(1,3)).astype(np.float32);al=cv2.resize(G(al,1.6),(ph.shape[1],ph.shape[0]),interpolation=cv2.INTER_CUBIC);al=rampe(al,.45,.75)
LARG=118;ech=LARG*S/(700*k);M=np.float32([[ech,0,(CX-405*k*ech/S)*S],[0,ech,(CY+3-295*k*ech/S)*S]])
if ech<1: ph=G(ph,.4/ech*.6)
bu=cv2.warpAffine(ph,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);ab=np.clip(cv2.warpAffine(al,M,(W,H)),0,1)
om=np.maximum(g(cv2.warpAffine(ab,np.float32([[1,0,3*S],[0,1,5*S]]),(W,H)),4)*.85,g(cv2.warpAffine(ab,np.float32([[1,0,1*S],[0,1,1.6*S]]),(W,H)),1.1)*.8)
im*=(1-om)[...,None]
bu=np.clip(bu*1.12,0,1)**.94
im=mix(im,bu,ab)
# ---------- ticket de caisse ----------
tw,th=41,50;A=np.deg2rad(5);tx,ty=(181.5 if V=='vichy' else 183.5),127
u=(X-tx)*np.cos(A)+(Y-ty)*np.sin(A);v=-(X-tx)*np.sin(A)+(Y-ty)*np.cos(A)
dent=np.abs(((u+tw/2)/2.2)%1-.5)*2.0
m=np.clip((tw/2-np.abs(u))*S+.5,0,1)*np.clip((th/2-dent-np.abs(v))*S+.5,0,1)
im*=(1-.65*g(cv2.warpAffine(m,np.float32([[1,0,1.3*S],[0,1,2.0*S]]),(W,H)),1.5))[...,None]
pap=c('#fbf6ea')*(1+.012*b(9,60)+.008*b(.5,61)-.07*np.exp(-((v+4+u*.05)/.5)**2)+.03*np.exp(-((v+3+u*.05)/.6)**2)-.10*rampe(v,14,26)-.05*rampe(u,10,23))[...,None]
im=mix(im,pap,m)
sauve(f'img/snack-{V}.jpg',im,W,H)
