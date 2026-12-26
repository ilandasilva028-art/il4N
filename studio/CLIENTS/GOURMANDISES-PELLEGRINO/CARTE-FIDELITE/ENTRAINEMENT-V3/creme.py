from matiere import *
GV='fonts/GreatVibes-Regular.ttf'
CREME,CUIVRE,NOIR=hexa('#fbeedd'),hexa('#dd9a6c'),hexa('#1a1412')
def ganache(seed):
    h=bruit(34,seed,1)*1.9
    d=Y*.92-X*.30+bruit(40,seed+2)*5              # traces de spatule, longues et souples
    h+=.10*np.sin(d*.55)+.012*bruit(60,seed+3)
    st=cv2.resize(np.random.default_rng(seed).normal(size=(160,1)).astype(np.float32),(1,4000),interpolation=cv2.INTER_CUBIC)[:,0]
    h+=.012*st[np.clip(((d+60)*20).astype(int),0,3999)]
    b=eclaire(blur(h,.16),hexa('#37211a'),amb=.35,dif=.62,spec=.42,p=34,teinte=(1,.82,.7),ao=0)
    return b
# ---------- RECTO ----------
b=ganache(5)
b*= (1-.35*ss(26,58,np.hypot(X-42,(Y-28)*1.25)))[...,None]
# bordure pochée en coquilles, en haut et en bas (comme un gâteau)
def coquilles(y0,pas,R,sens):
    h=np.zeros((H,W),np.float32)
    for i in range(-1,int(91/pas)+3):
        cx=i*pas+(.5*pas if sens<0 else 0);u=(X-cx);v=(Y-y0)*sens
        r=np.hypot(u/(R*(1.0-.32*np.clip((u/R+.2),-1,1))**0+0),v/R*1.0)
        ang=np.arctan2(v,u+R*1.05)
        dome=np.sqrt(np.clip(1-r**2,0,1))*R*.8
        cote=.80+.20*np.abs(np.cos(ang*8.5))
        h=np.maximum(h,dome*cote)
    return blur(h,.05)
hb=coquilles(2.6,5.35,3.9,1)
mb=ss(.05,.35,hb)
b=ombre(b,mb,.35,.7,.55,.75);b=pose(b,eclaire(hb,CREME,amb=.5,dif=.62,spec=.10,p=30,ao=.55,aomm=.6,chaud=DOUX),mb)
# nom écrit à la poche
m1=texte('Les Gourmandises',GV,8.8,17.4,18.0,.13);m2=texte('Pellegrino',GV,19.2,10.6,36.2,.2)
for m,R,c,sp in ((m1,.42,CREME,.22),(m2,.8,CUIVRE,.34)):
    h=tube(m,R);a=blur(m,.02)
    b=ombre(b,m,.28,.42,.28,.8);b=ombre(b,m,.08,.12,.08,.6)
    b=pose(b,eclaire(h,c,amb=.46,dif=.66,spec=sp,p=34,teinte=(1,.95,.88),ao=.35,aomm=.35,chaud=DOUX if c is CREME else (.8,1,1.15)),np.clip(a,0,1))
xs=np.where(m2>.5);i=np.argmax(xs[1]);tip=(xs[1][i]/S,xs[0][i]/S);print('fin du nom',tip)
# douille en cuivre qui termine le o
def douille(b,tx,ty,ang,L_=30,r0=.9,r1=4.6):
    ca,sa=np.cos(ang),np.sin(ang);u=(X-tx)*ca+(Y-ty)*sa;v=-(X-tx)*sa+(Y-ty)*ca
    r=r0+(r1-r0)*np.clip(u/13,0,1);col=(u>13)
    r=np.where(col,r1+.35,r)
    dents=.35*np.abs(np.sin(v/r0*2.6))*(np.abs(v)<r0)
    mk=((u>dents)&(u<15.4)&(np.abs(v)<r)).astype(np.float32);t=np.clip(v/r,-1,1)
    g=np.interp(t,[-1,-.82,-.6,-.42,-.15,.2,.55,.8,.93,1],[.28,.55,1.08,1.35,.82,.5,.34,.46,.72,.4]).astype(np.float32)
    c=hexa('#d08d63')*g[...,None];c+=np.clip(g-1,0,1)[...,None]*.8
    c*=(1-.35*np.exp(-((u-13)/.35)**2)-.3*np.exp(-((u-15)/.4)**2))[...,None]
    # poche en tissu écru derrière la bague
    rp=r1+.2+(u-15)*.42;pli=np.sin(np.clip(v/np.maximum(rp,.1),-1,1)*9+bruit(8,77)*2.2)
    mp=((u>=15)&(np.abs(v)<rp)).astype(np.float32);tp=np.clip(v/np.maximum(rp,.1),-1,1)
    cp=hexa('#fbeedd')*np.clip(np.interp(tp,[-1,-.5,.1,1],[.74,1,.88,.45])*(1+.07*pli),.05,1.1)[...,None]**np.float32(DOUX)
    tot=np.maximum(mk,mp);b=ombre(b,tot,1.1,1.9,1.3,.7)
    b=pose(b,np.float32(cp),blur(mp,.03));return pose(b,np.float32(np.clip(c,0,1)),blur(mk,.025))
b=douille(b,tip[0]-.15,tip[1]+.05,np.radians(-62))
sauve(grain(b,.006),'img/creme-recto.jpg')
# ---------- VERSO ----------
b=ganache(21)*.86
COL=[3+4+6.9+i*(85-8-13.8)/4 for i in range(5)];LIG=[19.2,32.7]
R0=6.5
h=np.zeros((H,W),np.float32);mc=h.copy();fond=h.copy()
for j,cy in enumerate(LIG):
    for i,cx in enumerate(COL):
        dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy);a=np.arctan2(dy,dx)
        pl=np.cos(a*34)                       # plis de la caissette
        bord=R0+.16*pl
        z=1.7*ss(4.75,R0,r)+ .17*pl*ss(4.7,5.6,r)
        z=np.where(r<bord,z,0);h=np.maximum(h,z);mc=np.maximum(mc,(r<bord).astype(np.float32));fond=np.maximum(fond,1-ss(4.65,4.95,r))
b=ombre(b,mc,.45,.8,.6,.85)
cp=eclaire(blur(h,.04),hexa('#f6e2cb'),amb=.55,dif=.5,spec=.05,p=20,ao=.35,aomm=.9,chaud=DOUX)
cp=pose(cp,np.broadcast_to(hexa('#fff6ea'),cp.shape),fond*.92)
b=pose(b,cp,blur(mc,.03))
# la 10e caissette est garnie : rosace de crème cuivre
cx,cy=COL[4],LIG[1];dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);RR=5.9
sp=np.cos(8*(a+r*.42)/1.0)
hz=np.sqrt(np.clip(1-(r/RR)**2,0,1))*3.0*(.86+.14*sp)+.55*np.clip(1-r/RR,0,1)*sp
mz=(r<RR*(.95+.05*sp)).astype(np.float32);b=ombre(b,mz,.3,.5,.35,.55)
b=pose(b,eclaire(blur(hz,.07),hexa('#e8a878'),amb=.52,dif=.62,spec=.28,p=30,ao=.6,aomm=.6),blur(mz,.03))
# étoile en chocolat posée dessus
im=Image.new('L',(W,H));pts=[((cx+(3.9 if k%2==0 else 1.7)*np.sin(k*np.pi/5))*S,(cy-(3.9 if k%2==0 else 1.7)*np.cos(k*np.pi/5))*S) for k in range(10)]
ImageDraw.Draw(im).polygon(pts,fill=255);ms=np.float32(im)/255;ms=(blur(ms,.16)>.5).astype(np.float32)
b=ombre(b,ms,.22,.4,.22,.75,(.2,.08,.03));b=pose(b,eclaire(tube(ms,.45),hexa('#2b1812'),amb=.5,dif=.7,spec=.55,p=30,ao=0),blur(ms,.025))
b=b*(1-.42*ss(39,42,Y))[...,None]
sauve(grain(b,.005),'img/creme-verso.jpg')
