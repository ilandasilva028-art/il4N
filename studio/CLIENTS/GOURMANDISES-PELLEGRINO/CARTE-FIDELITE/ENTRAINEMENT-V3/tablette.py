from matiere import *
def carres(cols,ligs,creux=.9,haut=1.5,rond=.9):
    """relief de tablette : carrés biseautés"""
    h=np.zeros((H,W),np.float32)
    for (x0,x1) in cols:
        for (y0,y1) in ligs:
            d=np.minimum(np.minimum(X-x0,x1-X),np.minimum(Y-y0,y1-Y))
            q=np.clip(d/1.7,0,1);h=np.maximum(h,np.where(d>0,haut*ss(0,1,q),0))
    return h
def froisse(seed,n=46,amp=.11):
    r=np.random.default_rng(seed);z=np.zeros((H,W),np.float32)
    wx,wy=X+bruit(14,seed+3)*1.6,Y+bruit(14,seed+4)*1.6
    for _ in range(n):
        a=r.uniform(0,np.pi);px,py=r.uniform(0,91),r.uniform(0,61)
        z+=r.normal(0,amp)*np.abs((wx-px)*np.cos(a)+(wy-py)*np.sin(a))
    for _ in range(230):                       # petits plis courts
        a=r.uniform(0,np.pi);px,py=r.uniform(0,91),r.uniform(0,61);R=r.uniform(3,9)
        d=np.hypot(wx-px,wy-py);z+=r.normal(0,.13)*np.abs((wx-px)*np.cos(a)+(wy-py)*np.sin(a))*np.clip(1-d/R,0,1)
    return z
def alu(seed):
    n=normales(blur(froisse(seed),.045));t=n[...,0]*.75+n[...,1]*.66
    t=t/np.percentile(np.abs(t),97)
    pal=np.array([hexa(c) for c in('#5a2f1c','#a4613c','#d08e62','#f0bd97','#ffe9d6')])
    v=np.clip(.5-.5*t,0,1)*4;i=np.clip(v.astype(int),0,3);f=(v-i)[...,None];return np.float32(pal[i]*(1-f)+pal[i+1]*f)
# ---------- RECTO ----------
cols=[(61.2+i*15.2,61.2+(i+1)*15.2) for i in range(-1,4)];ligs=[(-3+i*16.75,-3+(i+1)*16.75) for i in range(5)]
h=blur(carres(cols,ligs),.09)+bruit(12,8)*.05
# le cupcake du client, frappé dans chaque carré
import cairosvg,io
svg=open('../SOURCES/icone_cupcake.svg').read()
import re
svg=re.sub('fill="#d89a73"','fill="none"',svg)
k=round(8.2*S);ic=np.float32(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(),output_height=k))))[...,3]/255
for x0,x1 in cols:
    for y0,y1 in ligs:
        px,py=round((x0+x1)/2*S)-ic.shape[1]//2,round((y0+y1)/2*S)-k//2
        a0,a1,b0,b1=max(py,0),min(py+k,H),max(px,0),min(px+ic.shape[1],W)
        if a1>a0 and b1>b0:h[a0:a1,b0:b1]+=.22*cv2.GaussianBlur(ic,(0,0),1.6)[a0-py:a1-py,b0-px:b1-px]
ch=eclaire(h,hexa('#4a2c20')*(1.12-.32*ss(5,58,Y)+.10*bruit(22,9))[...,None],amb=.38,dif=.72,spec=.3,p=22,teinte=(1,.86,.74),ao=.55,aomm=1)
b=ch
# papier cuivre déchiré
xa=61.5+bruit(17,31)[H//2][:1]*0
bord=63.2+3.0*bruit(15,33)+1.1*bruit(4,34)+.35*bruit(1.2,35)+ (Y-30)*-.10
ma=(X<bord).astype(np.float32);b=ombre(b,ma,.9,.9,.9,.85);b=ombre(b,ma,.2,.2,.15,.6)
al=alu(12);lis=np.exp(-((bord-X)/.16)**2)*(X<bord);al=np.clip(al+lis[...,None]*.35,0,1)
b=pose(b,al,blur(ma,.02))
# étui noir mat, coupe franche
mp=(X<55.0).astype(np.float32);b=ombre(b,mp,.7,.35,.8,.75)
pap=np.broadcast_to(hexa('#1a1412'),b.shape)*(1+.10*bruit(.35,51)[...,None]+.05*bruit(20,52)[...,None])
pap=pap+(np.exp(-((55.0-X)/.12)**2)*(X<55.0))[...,None]*np.float32([.24,.2,.18])
b=pose(b,np.float32(pap),mp)
sauve(grain(b,.005),'img/tablette-recto.jpg')
# ---------- VERSO ----------
yb=3+30.7;cols=[(3+i*17,3+(i+1)*17) for i in range(5)];cols[0]=(0.6,20);cols[4]=(71,90.4)
ligs=[(.4,3+15.3),(3+15.3,yb-.2)]
h=blur(carres(cols,ligs,haut=1.25),.10)
iv=eclaire(h,hexa('#fdeed8'),amb=.58,dif=.5,spec=.08,p=24,ao=.5,aomm=1,chaud=DOUX)
b=np.ones((H,W,3),np.float32)*hexa('#c9a27f');b=iv
# dernier carré : emballé de cuivre, étoile en relief
m=((X>71.15)&(X<90.6)&(Y>18.45)&(Y<yb-.35)).astype(np.float32);m=(blur(m,.35)>.5).astype(np.float32)
al=alu(40);n=eclaire(h,np.float32([1,1,1])*.95,amb=.5,dif=.62,spec=0,ao=.4,chaud=DOUX)
b=ombre(b,m,.25,.35,.3,.4);b=pose(b,np.clip(al*n*1.02,0,1),blur(m,.02))
cx,cy=79.5,(18.3+yb)/2-.1
im=Image.new('L',(W,H));pts=[((cx+(5 if k%2==0 else 2.15)*np.sin(k*np.pi/5))*S,(cy+.35-(5 if k%2==0 else 2.15)*np.cos(k*np.pi/5))*S) for k in range(10)]
ImageDraw.Draw(im).polygon(pts,fill=255);ms=(blur(np.float32(im)/255,.2)>.5).astype(np.float32)
b=ombre(b,ms,.25,.4,.25,.7,(.2,.08,.03));b=pose(b,eclaire(tube(ms,.6),hexa('#2b1812'),amb=.5,dif=.7,spec=.5,p=26,ao=0),blur(ms,.025))
# étui noir en bas + liseré de cuivre
mb=(Y>yb+.9).astype(np.float32);bd=yb+.15+.35*bruit(5,61)+.12*bruit(1,62);mf=(Y>bd).astype(np.float32)
b=ombre(b,mf,0,-.35,.5,.55);b=pose(b,alu(44),blur(mf,.02))
b=ombre(b,mb,0,-.15,.2,.5);b=pose(b,np.float32(np.broadcast_to(hexa('#1a1412'),b.shape)*(1+.10*bruit(.35,51)[...,None])),mb)
sauve(grain(b,.004),'img/tablette-verso.jpg')
