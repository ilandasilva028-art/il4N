"""09 · snack « La Dalle » : le burger casse le carrelage, quatre grandes dalles portent le menu. python3 snack-carrelage.py [px/mm]"""
import sys
from commun import *
S=float(sys.argv[1]) if len(sys.argv)>1 else 300/25.4
W,H=round(216*S),round(303*S);R=np.random.RandomState(4)
Y,X=np.mgrid[0:H,0:W].astype(np.float32)/S
b=lambda g,s:bruit(W,H,g*S,s)
g=lambda a,mm:G(a,max(mm*S,.3))
dist=lambda m:cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/S
CX,CY=101,106
# ---------- fissures ----------
def trait(pts,l0,l1,sd,amp=.085):
    """ligne brisée fractale (déplacement du milieu), largeur l0 -> l1 en mm"""
    r=np.random.RandomState(sd)
    def frac(p,q,k):
        L=np.hypot(q[0]-p[0],q[1]-p[1])
        if L<1.6: return [p]
        t=r.uniform(.38,.62);d=r.normal(0,amp)*L*k;m=(p[0]+(q[0]-p[0])*t-(q[1]-p[1])/L*d,p[1]+(q[1]-p[1])*t+(q[0]-p[0])/L*d)
        return frac(p,m,1)+frac(m,q,1)
    P=sum([frac(p,q,.6) for p,q in zip(pts,pts[1:])],[])+[pts[-1]]
    m=np.zeros((H,W),np.uint8);N=len(P)-1;e=np.interp(np.arange(N),np.arange(0,N+9,9),r.uniform(.6,1.45,len(np.arange(0,N+9,9))))
    for i in range(N):
        a,z=[tuple(int(v*S*8) for v in P[j]) for j in(i,i+1)];cv2.line(m,a,z,255,max(1,round((l0+(l1-l0)*i/N)*S*e[i])),cv2.LINE_AA,3)
    return m.astype(np.float32)/255
gros=np.zeros((H,W),np.float32);fin=gros.copy()
# coulée lisse entre les dalles + gouttes
wx,wy=b(38,91)*.45,b(30,92)*.35
gros=np.clip((np.interp(Y,[140,150,164,200,228,262,278],[7.5,5.2,3.0,2.5,2.9,1.9,1.5])-np.abs(X-np.interp(Y,[140,160,303],[103,108,108])-wx))*S+.5,0,1)*(Y<278)*(Y>138)
gros=np.maximum(gros,np.clip((np.interp(np.abs(X-108),[0,8,60,92,97],[3.6,2.5,2.1,1.6,.9])-np.abs(Y-228+wy))*S+.5,0,1)*(np.abs(X-108)<97)).astype(np.float32)
cv2.circle(gros,(int((108+wx[int(278*S),int(108*S)])*S),int(278*S)),int(2.1*S),1,-1,cv2.LINE_AA)
for x,l,q in [(56,8,1.7),(62,4.5,1.3),(76,11,1.8),(98,6,1.5),(152,9,1.7),(160,5,1.3),(172,12,1.9),(196,6,1.5),(20,3.5,1.2)]:
    for k in range(int(l*S)+1): u=k/(l*S);cv2.circle(gros,(int(x*S),int((228.5)*S)+k),max(1,int(S*q*(1-.36*np.sin(np.pi*u)+.12*u))),1,-1,cv2.LINE_AA)
gros=rampe(g(gros,.8),.42,.58)
for p,a,z,s in [([(60,92),(24,84),(-3,88)],1.1,.3,6),([(158,90),(192,82),(219,87)],1.1,.3,7),([(80,70),(64,30),(70,-3)],.8,.2,8),([(140,70),(152,34),(146,-3)],.8,.2,9),([(50,135),(22,150),(-3,146)],.9,.25,4)]: fin=np.maximum(fin,trait(p,a,z,s))
# ---------- éclats autour de l'impact (Voronoï) ----------
q=max(1,int(S/4));xs,ys=X[::q,::q],Y[::q,::q]
gr=[]
for ray,n in((.30,7),(.55,13),(.80,19),(1.02,25),(1.25,30)):
    for i in range(n):
        t=2*np.pi*(i+R.uniform(-.3,.3))/n;k=ray*R.uniform(.9,1.1);gr.append((CX+92*k*np.cos(t),CY+55*k*np.sin(t)))
D=np.stack([np.hypot(xs-x+bruit(xs.shape[1],xs.shape[0],8,31)*.35,ys-y) for x,y in gr]);lab=D.argmin(0);D.sort(0)
up=lambda a,i=cv2.INTER_LINEAR:cv2.resize(a.astype(np.float32),(W,H),interpolation=i)
ecart=up((D[1]-D[0])/2);ray=np.hypot((X-CX)/92,(Y-CY)/55);labh=up(lab,cv2.INTER_NEAREST).astype(int)
dedans=np.array([np.hypot((x-CX)/92,(y-CY)/55)<R.uniform(.82,1.02) for x,y in gr])
zone=up(dedans[lab]);bz=rampe(g(zone,.25),.35,.65)
larg=.32+1.5*np.clip(1.05-ray,0,1)
joint=np.clip((larg+.10*b(.6,33)-ecart)/.18,0,1)*bz
bord=np.clip(1-np.abs(g(zone,.35)-.5)*3.2,0,1)
nx=R.normal(0,.34,len(gr))[labh]*bz;ny=R.normal(0,.34,len(gr))[labh]*bz
ton=1+(R.normal(0,.13,len(gr))[labh])*bz
creux=np.clip(np.maximum.reduce([joint,g(fin,.06),bord*.9]),0,1)
# ---------- béton ----------
T=21.0;ux,uy=(X-3)%T,(Y-3+4)%T;iu,iv=((X-3)//T).astype(int),((Y+1)//T).astype(int)
bt=np.minimum(np.minimum(ux,T-ux),np.minimum(uy,T-uy))-.55+.03*b(3,71)      # distance au joint
rt=np.random.RandomState(3);tl=rt.normal(0,1,(24,24,3));tl=tl[iv%24,iu%24]
grout=1-np.clip(bt/.18+.5,0,1)
h=.75*(1-np.clip(1-bt/1.5,0,1)**2.2)+b(11,1)*.05+b(4,2)*.012
nx=nx+tl[...,0]*.018;ny=ny+tl[...,1]*.018
h-=1.5*g(creux,.22)
def ombrage(h,nx=0,ny=0,k=1.0):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*S*k+nx;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*S*k+ny
    n=1/np.sqrt(gx*gx+gy*gy+1);return -gx*n,-gy*n,n
L=np.array([-.45,-.62,.64]);L/=np.linalg.norm(L)
a,e,n=ombrage(h,nx,ny,.85);dif=np.clip(a*L[0]+e*L[1]+n*L[2],0,1)
haut=np.array([-.30,-.55,.78]);haut/=np.linalg.norm(haut)
spec=np.clip(a*haut[0]+e*haut[1]+n*haut[2],0,1)
base=c('#cf2a18')*(ton*(1+.075*tl[...,2])*(1+.03*b(2,12)))[...,None]
im=base*(.34+.92*dif)[...,None]
im=ecran(im,((.55*spec**90+.10*rampe(b(34,77)+(216-X-Y*.5)/90,.2,1.4))*(1-grout)+(1-grout)*(.20+.05*tl[...,0])*np.exp(-(((ux+uy*.9)-(12+1.6*tl[...,1]))/3.2)**2)*np.clip(1.15-Y/210,.25,1))[...,None]*c('#ffd9c8'))
im=mix(im,c('#8a3524')*(.75+.25*dif+.06*b(.35,14))[...,None],grout)
im*=(1-.90*g(creux,.10))[...,None]
im*=(1-.35*np.clip(g(creux,1.2),0,1))[...,None]
im*=(1-.38*np.clip((np.hypot((X-108)/150,(Y-115)/215)-.5)/.6,0,1))[...,None]
trou=np.exp(-((X-CX)/44)**4-((Y-CY-4)/33)**4);im=im*(1-.93*trou[...,None])
# ---------- cheddar fondu : titre + fissures ----------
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
for x0,y0,x1,y1 in [(9,163,106,226.5),(110,163,207,226.5),(9,229.5,106,284.5),(110,229.5,207,284.5)]:
    qx,qy=np.abs(X-(x0+x1)/2)-(x1-x0)/2+2,np.abs(Y-(y0+y1)/2)-(y1-y0)/2+2
    sd=2-np.hypot(np.maximum(qx,0),np.maximum(qy,0))-np.minimum(np.maximum(qx,qy),0)      # >0 dedans
    m=np.clip(sd*S+.5,0,1);ho=1.1*(1-np.clip(1-sd/1.8,0,1)**2.2)+b(20,81)*.05
    a,e,n=ombrage(ho);d_=np.clip(a*L[0]+e*L[1]+n*L[2],0,1);sp=np.clip(a*haut[0]+e*haut[1]+n*haut[2],0,1)**60
    co=c('#fff0d6')*(.42+.90*d_+.006*b(.5,82)+.010*b(14,83))[...,None];co=ecran(co,(.35*sp*np.clip(1-sd/2.5,0,1))[...,None]*np.ones(3,np.float32))
    om=g(cv2.warpAffine(m,np.float32([[1,0,.8*S],[0,1,1.6*S]]),(W,H)),1.2);im=mix(im*(1-.60*om)[...,None],co,m)
lettres=texte(W,H,[('LA DALLE',12.5*S,71*S,191*S)],'fonts/anton-400.ttf')
t=lettres.copy();bas=np.where(lettres.max(0)>.5)[0]
for x,l,r in [(20,9,1.9),(33,5,1.5),(47,13,2.1),(55,6,1.6),(75,7,1.6),(91,8,1.7),(112,7,1.7),(137,8,1.8),(153,14,2.2),(161,6,1.5),(181,10,2.0),(196,16,2.2),(203,7,1.5)]:
    X0=int(x*S)
    if lettres[int(69.8*S),X0]<.5: 
        k=[dx for dx in range(int(-6*S),int(6*S)) if lettres[int(69.8*S),X0+dx]>.5 and lettres[int(69.8*S),X0+dx-int(r*S)]>.5 and lettres[int(69.8*S),X0+dx+int(r*S)]>.5]
        if not k: continue
        X0+=min(k,key=abs)
    for j in range(0,int(l*S)+1): 
        u=j/(l*S);cv2.circle(t,(X0,int(70*S)+j),max(1,int(S*r*(1.0-.38*np.sin(np.pi*min(u*1.05,1))+.10*u))),1,-1,cv2.LINE_AA)
    cv2.circle(t,(X0,int((70+l)*S)),int(S*r*1.12),1,-1,cv2.LINE_AA)
t=rampe(g(t,.55),.42,.58)
dans=np.clip(np.maximum(gros,joint*rampe(1.02-ray+.10*b(12,44),.0,.12)),0,1)
dans=rampe(g((dist(dans)>.20).astype(np.float32),.22)+.05*b(5,45),.38,.6)
im=fromage(im,dans,1.9,.55,.5);im=fromage(im,t,2.8,.75,.62)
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
# ---------- éclats de béton projetés ----------
def eclat(im,x,y,r,s,flou=0):
    rr=np.random.RandomState(s);n=rr.randint(5,8);T=np.sort(rr.uniform(0,2*np.pi,n)+0);T=np.arange(n)*2*np.pi/n+rr.uniform(-.35,.35,n)
    pts=np.stack([x+r*rr.uniform(.7,1.15,n)*np.cos(T),y+r*rr.uniform(.6,1.0,n)*np.sin(T)],1)
    m=np.zeros((H,W),np.float32);cv2.fillPoly(m,[(pts*S).astype(np.int32)],1,cv2.LINE_AA)
    cx,cy=x-r*.12,y-r*.15;f=np.zeros((H,W),np.float32)
    for i in range(n):   # facettes
        a1,a2=pts[i],pts[(i+1)%n];mi=(a1+a2)/2-np.array([x,y]);v=.72-.42*(mi[0]*.45+mi[1]*.75)/r
        i1,i2=np.array([cx,cy])+(a1-[cx,cy])*.62,np.array([cx,cy])+(a2-[cx,cy])*.62
        cv2.fillPoly(f,[(np.array([a1,a2,i2,i1])*S).astype(np.int32)],float(v),cv2.LINE_AA);cv2.fillPoly(f,[(np.array([[cx,cy],i1,i2])*S).astype(np.int32)],.92,cv2.LINE_AA)
    sh=g(cv2.warpAffine(m,np.float32([[1,0,(1.2+r*.35)*S],[0,1,(1.8+r*.5)*S]]),(W,H)),.5+r*.22)
    im=im*(1-.6*sh)[...,None];col=c('#e23a24')*(f*(1+.07*b(.7,13)+.05*b(3,12)))[...,None]
    if flou: m,col=g(m,flou),np.dstack([g(col[...,i],flou) for i in range(3)])
    return mix(im,col,m)
for i,(x,y,r) in enumerate([(33,100,5.2),(20,112,2.4),(41,84,2.0),(168,90,3.6),(181,95,1.6),(29,137,3.8),(17,130,1.4),(56,154,2.4),(80,158,1.3),(160,78,1.5),(44,151,1.1),(192,91,1.0),(12,99,1.2),(124,157,1.9),(26,122,1.0)]): im=eclat(im,x,y,r,50+i)
# ---------- ticket de caisse ----------
tw,th=41,50;A=np.deg2rad(5);tx,ty=183.5,127
u=(X-tx)*np.cos(A)+(Y-ty)*np.sin(A);v=-(X-tx)*np.sin(A)+(Y-ty)*np.cos(A)
dent=np.abs(((u+tw/2)/2.2)%1-.5)*2.0
m=np.clip((tw/2-np.abs(u))*S+.5,0,1)*np.clip((th/2-dent-np.abs(v))*S+.5,0,1)
im*=(1-.65*g(cv2.warpAffine(m,np.float32([[1,0,1.3*S],[0,1,2.0*S]]),(W,H)),1.5))[...,None]
pap=c('#fbf6ea')*(1+.012*b(9,60)+.008*b(.5,61)-.07*np.exp(-((v+4+u*.05)/.5)**2)+.03*np.exp(-((v+3+u*.05)/.6)**2)-.10*rampe(v,14,26)-.05*rampe(u,10,23))[...,None]
im=mix(im,pap,m)
sauve('img/snack-carrelage.jpg',im,W,H)
