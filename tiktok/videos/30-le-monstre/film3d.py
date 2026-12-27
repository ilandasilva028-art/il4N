"""python film3d.py <dossier sortie> <largeur> <échantillons> <images/s> [t1,t2,…]   (reprend où il s'est arrêté)"""
import sys,os,time,random,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../ville3d'))
from kit import *
OUT,LARG,ECH,FPS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);TS=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
DUREE=20.8;F=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../moteur/fonts/Inter-900.ttf'))
os.makedirs(OUT,exist_ok=True);neuf();R=random.Random(2)
ciel((.035,.04,.16),(.9,.32,.16),.75);boite((0,10,-.1),(60,70,.2),'#4b4658',bis=0)
for i in range(-7,8):
    for j in range(-12,22):
        if R.random()<.8:boite((i*.95+(j%2)*.45,j*.8,R.uniform(.0,.035)),(.86,.7,.08),R.choice(['#6d6678','#5e586b','#7a7284','#544e62']),bis=.04)
maison((-5.6,3,0),4.4,4,5,'#d9c3a0','#8c3b32',38,graine=1);maison((5.7,3.4,0),4.4,4,5.2,'#b9c4c9','#2f5d6e',-38,graine=2)
maison((-6.6,9.5,0),5,5,7.4,'#cda98a','#5b3a6b',28,graine=3);maison((6.8,10,0),5,5,7.4,'#dcc9a4','#7d4a2b',-28,graine=5)
maison((-4.4,17,0),5,4,7.6,'#b7a6b8','#34476b',8,graine=6);maison((4.8,18,0),5,4,8,'#c9b08c','#8c3b32',-8,graine=7)
for x,y in((-3.1,.3),(3.2,.7)):
    boite((x,y,1.3),(.14,.14,2.6),'#2b2530');boite((x,y,2.75),(.36,.36,.46),'#ffc46b',emi=14);boite((x,y,3.02),(.5,.5,.1),'#2b2530');lampe('POINT',(x,y-.35,2.7),(1,.62,.28),160,.2)
for _ in range(70):boite((R.uniform(-22,22),38,R.uniform(13,36)),(R.uniform(.05,.13),)*3,'#fff2d0',bis=0,emi=6)
m=monstre((.1,7.4,0),ech=1.5);h=heros((0,-.9,0));B=boutique((0,7.0,0),police=F)
V=[heros((0,-60,0),haut=a,bas=b,chev=c,peau=d,echarpe=None,humeur='peur') for a,b,c,d in(('#3f7d58','#4a3a2c','#c9893a','#f0c39c'),('#5a6fb0','#30303c','#17131d','#8a5638'),('#b0485a','#3a3348','#5b2f1c','#e2ab80'),('#d8c25a','#3d4a5c','#3a2416','#c98a5e'),('#8a5fa8','#2c2a3a','#9a9aa6','#f0c39c'))]
soleil=lampe('SUN',(-9,16,8),(1,.55,.32),2.6,vers=(0,0,0));face=lampe('AREA',(3.5,-6.5,5),(.72,.78,1),520,4,(0,0,1.5));yeuxL=lampe('POINT',(.1,4.0,7),(1,.75,.2),420,.6);chaud=lampe('AREA',(0,2.6,3.2),(1,.6,.28),0,3,(0,-1.5,1.2))
c=camera((.5,-7.3,1.15),(.05,3,3.35),27,(0,0,1),5);cd=c.data
# feuille du héros : portrait en cubes, titre, page (sert au gros plan et dans ses mains)
def feuille(par,page,vide_=False):
    f=vide(parent=par);boite((0,0,0),(1.5,.03,2.0),'#fffaf0',f,bis=.01)
    texte3d('MON PROJET',(0,-.03,.80),'#17131d',.2,f,emi=0,police=F,gras=0)
    boite((0,-.03,.12),(1.0,.02,.95),'#cfe0ea',f,bis=0);boite((0,-.05,-.16),(.52,.03,.34),'#e8762c',f,bis=.02);boite((0,-.06,.03),(.42,.03,.09),'#ffd23f',f,bis=.01);boite((0,-.055,.27),(.5,.03,.42),'#c98a5e',f,bis=.03);boite((0,-.065,.47),(.56,.03,.13),'#2a1a14',f,bis=.02)
    for s in(-1,1):boite((s*.11,-.08,.28),(.07,.02,.12),'#17131d',f,bis=0)
    boite((0,-.08,.13),(.18,.02,.03),'#5b2a22',f,bis=0);texte3d(page,(0,-.03,-.78),'#c4452f',.24,f,emi=0,police=F,gras=0);return f
main=feuille(h.corps,'10 / 10');main.location=(0,-.95,.12);main.scale=(.62,)*3
# décor du gros plan, loin de la place
G=vide((200,0,0));boite((0,.4,0),(9,.5,12),'#3a2f5c',G);Q=random.Random(8)
for k in range(34):
    x,z=Q.uniform(-3,3),Q.uniform(-4.6,4.6)
    boite((x,.12-k*.004,z),(Q.uniform(.7,1.4),.03,Q.uniform(.6,1.2)),Q.choice(['#d8cfbd','#c4b592','#a07748','#7fa3c0']),G,(0,math.radians(Q.uniform(-35,35)),0),.01)
f1=feuille(G,'PAGE 9 / 10');f1.location=(-.85,-.3,.15);f1.scale=(1.05,)*3;f1.rotation_euler=(0,math.radians(-4),0)
trou=vide((.95,-.28,-.05),(0,math.radians(5),0),G,1.05)
for x,z,w,k in((0,1,1.5,.05),(0,-1,1.5,.05),(-.75,0,.05,2),(.75,0,.05,2)):boite((x,0,z),(w,.04,k),'#ffd23f',trou,bis=0,emi=2.2)
q=texte3d('?',(0,-.05,0),'#ffd23f',1.2,trou,emi=2.5,police=F)
page=vide((.95,-.36,-.05),(0,math.radians(5),0),G);boite((0,0,0),(1.5,.03,2),'#fffaf0',page,bis=.01);tx=texte3d('PAGE 10',(0,-.03,.78),'#17131d',.22,page,emi=0,police=F,gras=0)
lignes=[boite((0,-.03,.42-k*.24),(1.1,.02,.07),'#2c3350',page,bis=0) for k in range(4)];ok=texte3d('FINI !',(0,-.05,-.66),'#1f8a4c',.36,page,emi=0,police=F,gras=.004)
mainG=vide((0,0,0),parent=G);boite((.55,-.5,-.75),(.5,.45,.6),'#c98a5e',mainG,(0,math.radians(-30),0),.08);boite((1.0,-.5,-1.5),(.62,.55,1.3),'#e8762c',mainG,(0,math.radians(-30),0),.1);boite((.12,-.42,-.12),(.16,.16,1.0),'#ffd23f',mainG,(0,math.radians(35),0),.02);boite((-.19,-.42,-.56),(.09,.09,.14),'#17131d',mainG,(0,math.radians(35),0),.02)
lampe('AREA',(198,-5,3),(1,.86,.6),300,3,(200,0,0))
# les autres monstres, dans le noir
Y=[];z=random.Random(12)
for x,y,zz,e in((-4.6,4.5,6.6,.5),(5.0,4.8,7.0,.55),(-2.6,13.5,7.4,1.1),(2.9,14,8.0,1.2),(-6.2,8,10.6,.9),(6.6,8.6,11,.9),(.2,19,11.5,1.9),(-3.0,3.6,1.2,.45),(3.3,4.4,1.3,.45),(-4.6,20,12.5,1.5),(5.2,21,13.5,1.6),(-8.3,12,13.5,1.2),(8.6,13,14,1.2)):
    v=vide((x,y,zz),(math.radians(-12),0,0),ech=e);boite((0,.3,-2.2),(2.2,.8,6),'#2a1f4a',v,bis=.2)
    for s in(-1,1):boite((s*.5,-.16,.12),(.5,.1,.32),'#ffcf3a',v,(0,math.radians(s*16),0),.03,emi=8)
    Y.append((v,e))
clamp=lambda x:max(0,min(1,x));seg=lambda t,a,b:clamp((t-a)/(b-a));S=lambda x:x*x*(3-2*x);lerp=lambda a,b,k:a+(b-a)*k;L3=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
def rebond(x):x=clamp(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def cache(o,v):
    o.hide_render=v
    for e in o.children_recursive:e.hide_render=v
T1,T2,T3,T4,T5,T6,T7,T8,T9,T10=1.5,3.0,4.85,6.65,8.0,9.4,11.0,12.2,14.55,16.75
def cam(p,v,foc,net,f=5,sec=0,t=0):
    if sec:p=(p[0]+sec*math.sin(t*37),p[1],p[2]+sec*math.sin(t*29+1))
    c.location=p;c.rotation_euler=(Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler();cd.lens=foc;cd.dof.focus_distance=(Vector(net)-Vector(p)).length;cd.dof.aperture_fstop=f
def image(t):
    gros=T6<=t<T8;apres=t>=13.05
    cache(m.racine,t>=13.1);cache(B.racine,not apres);cache(main,not T9<=t<T10);cache(h.racine,t<T3 or gros)
    if T9<=t<T10:cache(main,False)
    elif t>=T3:cache(main,True)
    for i,(v,e) in enumerate(Y):
        a=17.0+i*.17;cache(v,t<a);v.scale=(e*rebond(seg(t,a,a+.25)),)*3
    for v in V:v.racine.location=(0,-80,0)
    h.racine.location=(0,-.9,0);h.racine.rotation_euler=(0,0,math.radians(14));m.racine.scale=(1.5,)*3;m.racine.location=(.1,7.4,0);yeuxL.data.energy=420;chaud.data.energy=0;face.data.energy=520;face.location=(3.5,-6.5,5)
    B.racine.location=(0,7,0);clin=math.sin(t*2.1+.6)>.985
    marche=math.sin(2*math.pi*1.1*t)
    if t<T1:   # le monstre surgit, dès la première image
        k=S(seg(t,0,.5));m.racine.location=(.1,lerp(5.6,4.6,seg(t,0,T1)),abs(marche)*.12)
        m.pose((lerp(95,120,k)+6*marche,lerp(120,95,k)-6*marche),lerp(30,38,k)+4*math.sin(t*30),8,-14+3*math.sin(t*24),4*marche,16);yeuxL.location=(.1,.6,7.2)
        for i,(x,y) in enumerate(((-1.35,.7),(1.4,.2),(.25,2.1))):V[i].racine.location=(x*(1+.1*t),y-2.6*t,0);V[i].racine.rotation_euler=(0,0,math.radians(-x*5));court(V[i],t,ph=i*.37)
        cam(L3((.55,-6.4,.8),(.45,-7.0,.95),t/T1),(.05,3,3.95),24,(0,1,2),6,.03,t)
    elif t<T2: # gros plan : il est fait de cartons et de papiers
        k=S(seg(t,T1,T2));m.racine.location=(.1,6.2,0);m.pose((30,40),lerp(6,30,S(seg(t,2.1,2.4)))+3*math.sin(t*30)*seg(t,2.2,2.4),lerp(4,12,k),lerp(2,-6,k),lerp(-10,8,k));yeuxL.location=(.1,1.5,6.6)
        cam(L3((2.6,-1.6,2.3),(1.5,-1.2,3.2),k),L3((0,4.6,5.2),(0,4.6,6.1),k),26,(0,4.0,6),4,.02+.03*seg(t,2.2,2.4),t)
    elif t<T3: # tout le monde court
        u=t-T2;m.racine.location=(.1,lerp(9,6.8,u/1.85),abs(marche)*.15);m.pose((70+25*marche,70-25*marche),22,8,-6,5*marche,8);yeuxL.location=(.1,3.8,7)
        for i,(x,y) in enumerate(((-1.5,1.4),(1.55,1.0),(.1,2.4),(-.9,4.0),(1.1,3.7))):V[i].racine.location=(x,y-2.5*u,0);V[i].racine.rotation_euler=(0,0,math.radians(6*math.sin(i*2)));court(V[i],t,ph=i*.29)
        cam((.3+.1*math.sin(t),-5.0-.75*u,1.0),(0,2,2.75),24,(0,-1,1.6),6,.02,t)
    elif t<T4: # lui reste là
        u=t-T3;m.racine.location=(.1,lerp(8.8,7.6,u/1.8),abs(marche)*.12);m.pose((50+20*marche,50-20*marche),14,6,-2,4*marche,6)
        for i,(x,y) in enumerate(((-1.75,2.6),(1.8,1.9))):V[i].racine.location=(x*(1+.12*u),y-3.0*u,0);V[i].racine.rotation_euler=(0,0,math.radians(-x*4));court(V[i],t,ph=i*.4)
        h.pose((-6,8),(6,-6),lerp(0,-10,S(seg(u,.3,.6)))+lerp(0,16,S(seg(u,1.0,1.3))),-3);h.visage('decide' if u>.9 else 'neutre',clin)
        k=S(u/1.8);cam(L3((.45,-7.3,1.15),(.3,-5.7,1.35),k),L3((.05,3,3.1),(.02,2,2.7),k),27,(0,-1.2,1.9),5)
    elif t<T5: # face à face
        k=S(seg(t,T4,T4+.7));m.racine.location=(.1,5.0,0);m.pose((20,20),lerp(34,10,seg(t,7.1,7.7)),lerp(4,20,k),lerp(-6,14,k),0,14);yeuxL.location=(.1,.9,5.2);yeuxL.data.energy=300
        h.racine.rotation_euler=(0,0,math.radians(172));h.pose((-4,5),(5,-5),0,lerp(0,-20,k));face.location=(4.5,-4,5)
        cam(L3((1.5,-5.2,1.0),(1.25,-4.6,.95),seg(t,T4,T5)),(.1,2.4,3.5),24,(0,-.9,1.8),7,.012,t)
    elif t<T6: # il lit
        k=S(seg(t,T5,T6));m.racine.location=(.2,5.6,0);m.pose((15,15),3,6,6,-14+4*k,20);h.racine.location=(-.35,1.5,0);h.racine.rotation_euler=(0,0,math.radians(122));h.pose((lerp(10,104,S(seg(t,8.25,8.75))),lerp(-4,8,k)),(4,-4),lerp(-44,-30,k),-10);h.visage('emu',clin,px=.035+.015*math.sin(t*7),pz=.03);yeuxL.location=(1.6,1.6,4.6);yeuxL.data.energy=190;face.location=(4.5,-2,4)
        cam(L3((2.9,-2.3,1.7),(2.6,-1.7,1.9),k),(.2,2.2,2.55),27,(-.2,1.3,2.1),4.5)
    elif gros:
        w=seg(t,T7+.1,T7+.95);cache(page,t<T7);cache(trou,t>=T7+.12);q.scale=(1+.12*math.sin(t*9),)*3;page.scale=(1.05*rebond(seg(t,T7,T7+.22)),)*3
        for i,l in enumerate(lignes):x=seg(w,i/4,(i+1)/4);l.scale=(max(.001,x),1,1);l.location.x=-.55*(1-x)
        fi=seg(t,T7+.92,T7+1.05);cache(ok,t<T7+.92);ok.scale=(rebond(fi),)*3
        ln=min(3,int(w*4));fx=(w*4)%1 if w<1 else 1;cache(mainG,t<T7-.12)
        en=1-S(seg(t,T7-.12,T7+.1))+.9*S(seg(t,T7+.98,T7+1.15));mainG.location=(.95+.19-.5+fx*1.05+en*2.2,-.1,-.05+.57+.42-ln*.24-en*1.6)
        k=S(seg(t,T6,T7));z=S(seg(t,T7-.1,T7+.2));cam(L3((199.6,-6.6,.4),(200.2,-6.0,.3),k) if t<T7 else L3((200.2,-6.0,.3),(200.55,-5.4,.25),z),(200+lerp(-.05,.12,k)+.35*z,0,.45),30,(200,0,0),9)
    elif t<T9: # il se transforme
        k=S(seg(t,T8,13.1));m.racine.location=(.1,6.4,0);m.racine.scale=(1.5*(1+.10*math.sin(min(1,k*1.3)*math.pi))*(1-.93*S(seg(t,12.75,13.1))),)*3;m.racine.rotation_euler=(0,0,math.radians(-3+260*S(seg(t,12.7,13.1))));m.pose((10,10),2,lerp(10,0,k),lerp(16,-10,k),0,lerp(8,50,k))
        B.racine.scale=(1.15*rebond(seg(t,13.05,13.45)),)*3;b=seg(t,13.05,13.2);yeuxL.location=(0,2.6,4);yeuxL.data.energy=lerp(420,2600,S(seg(t,12.5,13.05)))*(1-S(seg(t,13.1,13.6)))+60;yeuxL.data.color=(1,.8,.4);chaud.data.energy=520*b
        for i,(o,p0,ph) in enumerate(m.papiers):e=S(seg(t,T8+.02*i%.4,13.0));o.location=(p0[0]*(1+1.2*e),p0[1]-2.0*e-.5*math.sin(ph)*e,p0[2]+2.6*e*(.5+.5*math.sin(ph*3)));o.rotation_euler=(ph+e*5,ph*2+e*4,0) if e>.02 else o.rotation_euler
        u=S(seg(t,13.15,13.5));h.racine.location=(-.95,-.9,0);h.racine.rotation_euler=(0,0,math.radians(196));h.pose((lerp(70,155,u),lerp(-4,155,u)),(5,-5),0,-14,lerp(0,4,u),.25*math.sin(math.pi*seg(t,13.25,13.6)),lerp(5,18,u))
        cam(L3((1.0,-7.0,1.2),(.8,-7.6,1.5),S(seg(t,T8,T9))),(.1,2.6,3.15),25,(0,3,2.5),7,.03*(1-seg(t,13.1,13.5)),t)
    elif t<T10: # c'était le sien
        k=S(seg(t,T9,T10));chaud.data.energy=520;B.racine.scale=(1.15,)*3;B.racine.location=(2.5,7,0);yeuxL.data.energy=0;h.racine.location=(-.45,-.9,0);h.racine.rotation_euler=(0,0,math.radians(8));h.pose((62,62),(3,-3),0,lerp(16,-2,S(seg(t,15.3,15.7))),0,0,-9);h.visage('emu' if t<15.5 else 'rire',clin,pz=-.03 if t<15.3 else 0)
        main.rotation_euler=(math.radians(-6),0,0);cam(L3((.5,-5.9,1.5),(.3,-4.9,1.6),k),(.1,0,2.25),27,(-.4,-1.7,1.5),7)
    else:      # et il en reste plein
        k=S(seg(t,T10,21.2));Y[4][0].scale=tuple(x*(1+.45*S(seg(t,18.9,20.7))) for x in Y[4][0].scale);chaud.data.energy=520;B.racine.scale=(1.15,)*3;yeuxL.data.energy=0;face.data.energy=lerp(520,170,S(seg(t,17,18.5)));soleil.data.energy=lerp(2.6,.7,S(seg(t,17,18.5)))
        u=S(seg(t,18.0,18.4));h.racine.rotation_euler=(0,0,math.radians(lerp(14,150,u)));h.pose((-5,6),(5,-5),lerp(0,18,S(seg(t,17.4,17.7)))*(1-u)+lerp(0,-22,S(seg(t,19,19.4))),lerp(0,-16,u));h.visage('rire' if t<17.3 else 'peur' if t<18.2 else 'decide',clin)
        cam(L3((.35,-5.6,1.7),(.2,-10.4,2.3),k),L3((0,1,2.6),(0,5,5.4),k),25,(0,0,2),8)
    if t<T10:soleil.data.energy=2.6
T=TS or [i/FPS for i in range(int(DUREE*FPS))];t0=time.time();n=0
s=bpy.context.scene
for i,t in enumerate(T):
    f=os.path.join(OUT,('t%05.2f' % t if TS else '%05d'%i)+'.png')
    if os.path.exists(f) and not TS:continue
    image(t);rendu(f,LARG,ECH,.08);n+=1
print('FAIT',n,'images en %.0f s'%(time.time()-t0))
