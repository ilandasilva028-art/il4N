from commun import *
W,H=2386,3354;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H;rs=np.random.RandomState(5)
ph=lire('boxe.jpg',W,H,0,0,1)
# détourage boxeur + sac
s=6;q=cv2.resize((ph*255).astype(np.uint8),(W//s,H//s),interpolation=cv2.INTER_AREA);hh,ww=q.shape[:2];g=np.full((hh,ww),cv2.GC_PR_BGD,np.uint8)
R=lambda x0,y0,x1,y1,k:g.__setitem__((slice(int(y0*hh),int(y1*hh)),slice(int(x0*ww),int(x1*ww))),k)
g[:]=cv2.GC_BGD;R(.56,.255,.80,.47,cv2.GC_PR_FGD);R(.17,.25,.95,1,cv2.GC_PR_FGD);R(.45,.45,.78,.9,cv2.GC_FGD);R(.60,.285,.74,.40,cv2.GC_FGD);R(.21,.29,.31,.35,cv2.GC_FGD);R(.36,.20,.58,.36,cv2.GC_BGD);R(.80,.2,1,.42,cv2.GC_BGD);R(.17,.55,.36,1,cv2.GC_BGD)
cv2.grabCut(q,g,None,np.zeros((1,65)),np.zeros((1,65)),8,cv2.GC_INIT_WITH_MASK);m=((g==1)|(g==3)).astype(np.uint8);n,L,st,_=cv2.connectedComponentsWithStats(m);m=(L==1+st[1:,4].argmax()).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
sac=np.zeros((hh,ww),np.uint8);cv2.fillPoly(sac,[(np.array([[0,0],[.262,0],[.268,.04],[.245,.12],[.205,.27],[.18,.34],[.13,.46],[.06,.56],[0,.6]])*[ww,hh]).astype(np.int32)],1);m=np.maximum(m,sac)
m=np.clip((G(cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),5)-.35)*3,0,1);
corps=m*rampe(u,.47,.50)
gris=(ph@np.array([.12,.55,.33],np.float32))[...,None]
base=np.clip(gris*.62+ph*.38,0,1);base=np.clip((base-.02)*1.22,0,1)
rouge=np.clip((ph[...,2]-np.maximum(ph[...,0],ph[...,1])*1.55-.06)*7,0,1)*(v>.24)*(v<.66)*((u<.40)|(v>.462));rouge=G(rouge,2)
im=mix(base,np.clip(ph*np.array([.7,.65,1.35],np.float32),0,1),rouge)
im=im*(1-.55*np.clip(rampe(np.abs(u-.55),.3,.62),0,1))[...,None]
# titre, pulvérisé vers la droite
T=texte(W,H,[('EN GARDE',.06*W,.292*H,.88*W)],'fonts/big-shoulders-display-900.ttf')
nz=(bruit(W,H,5,1)*.35+bruit(W,H,22,2)*.45+bruit(W,H,90,3)*.6);seuil=rampe(u+.22*(.29-v)/.24,.80,1.16)*2.5-2.0
gard=np.clip((nz-seuil)*3.2+.5,0,1);usure=np.clip((bruit(W,H,3,7)*.6+bruit(W,H,60,8)*.7+2.3)*2,0,1);Tm=T*gard*(.86+.14*usure)
im=mix(im,np.broadcast_to(c('#e8231c'),im.shape)*(.88+.24*np.clip(gris,0,1)),Tm*(1-corps))
# poussière d'origine repassée DEVANT les lettres
dust=np.clip((gris[...,0]-.20)*1.7,0,1)*(v<.42)*(1-rouge)*(1-m);dust=np.clip(dust,0,1)*(1-.88*Tm);im=ecran(im,(dust*.85)[...,None]*c('#f6e9d8'))
# éclats rouges arrachés aux lettres
pts=np.argwhere((T>.5)&(gard<.5)&(np.arange(W)[None]>.55*W));idx=rs.randint(0,len(pts),5200);E=np.zeros((H,W),np.float32)
for (y,x) in pts[idx]:
    d=rs.exponential(.055)*W;a=rs.normal(-.45,.5);X,Y=int(x+d*np.cos(a)),int(y+d*np.sin(a));r=max(1.2,rs.exponential(2.6))
    if 0<=X<W and 0<=Y<H: 
        z=(np.array([[-1,-.5],[.2,-1],[1,.1],[.1,.9]])*r*(1+rs.rand(4,2)*.7)+[X,Y]).astype(np.int32);cv2.fillPoly(E,[z],1.,cv2.LINE_AA)
im=mix(im,np.broadcast_to(c('#f0291f'),im.shape),E*(1-corps)*.95)
# bas : affiche déchirée rouge
bord=.755*H-.035*H*(u[0]-.5)+bruit(W,H,130,11)[0]*13+bruit(W,H,26,12)[0]*6+bruit(W,H,6,13)[0]*3;b2=bord+16+np.abs(bruit(W,H,40,14)[0])*13
im*=(1-.75*rampe(v,.60,.76))[...,None]
om=np.exp(-np.clip(bord[None]-yy,0,None)/28)*.7;im*=(1-om)[...,None]
fib=1+bruit(W,H,2.2,15)*.035+bruit(W,H,300,16)*.025;pap=np.clip(yy-bord[None],0,1);im=mix(im,np.broadcast_to(c('#f2e6d3'),im.shape)*fib[...,None],pap)
enc=np.clip(yy-b2[None],0,1);pli=1-.10*np.exp(-((u-.52+.02*(v-.8))/.004)**2)+.06*np.exp(-((u-.53+.02*(v-.8))/.006)**2);im=mix(im,np.broadcast_to(c('#d81f19'),im.shape)*(fib*pli)[...,None],enc)
sauve('img/boxe.jpg',im,W,H)
