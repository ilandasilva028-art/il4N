"""Épisode 4 de « La ville » (suite du 32) : l'inconnu, c'est lui avec un échec de plus. Et le géant aussi vient d'échouer.
python film3d.py <dossier sortie> <largeur> <échantillons> <images/s> [t1,t2,…]   (reprend où il s'est arrêté)"""
import sys,os,time,random,math;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../ville3d'))
from kit import *
OUT,LARG,ECH,FPS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);TS=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
DUREE=20.6;F=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../moteur/fonts/Inter-900.ttf'))
os.makedirs(OUT,exist_ok=True);neuf();R=random.Random(2);g=math.radians
ciel((.05,.22,.62),(1,.62,.34),.85);boite((0,10,-.1),(60,70,.2),'#6d6552',bis=0)
for i in range(-7,8):
    for j in range(-12,22):
        if R.random()<.82:boite((i*.95+(j%2)*.45,j*.8,R.uniform(.0,.035)),(.86,.7,.08),R.choice(['#a3967c','#93876f','#b0a288','#867b66']),bis=.04)
maison((-5.6,3,0),4.4,4,5,'#ecd9b0','#b8433a',38,graine=1);maison((5.7,3.4,0),4.4,4,5.2,'#cfdfe2','#2f7a8c',-38,graine=2)
maison((-6.6,9.5,0),5,5,7.4,'#e0b48f','#74509a',28,graine=3);maison((6.8,10,0),5,5,7.4,'#f0dcb4','#b8713a',-28,graine=5)
for s in(-1,1):   # grande porte de la ville, au fond
    boite((s*3.6,18,4.6),(2.4,2.4,9.2),'#8d8aa0');[boite((s*3.6+k*.8,17,9.5),(.55,.6,.7),'#8d8aa0') for k in(-1,0,1)];boite((s*3.6,16.75,6),(1.1,.1,3),'#c8372f');boite((s*3.6,16.68,6.3),(.5,.06,.5),'#ffd23f',rot=(0,g(45),0))
boite((0,18,7.6),(5,1.8,1.6),'#7f7c94')
for x,y in((-3.1,.3),(3.2,.7)):
    boite((x,y,1.3),(.14,.14,2.6),'#3b2f2a');boite((x,y,2.75),(.36,.36,.46),'#ffc46b',emi=5);boite((x,y,3.02),(.5,.5,.1),'#3b2f2a')
for k in range(9):   # fanions
    x=-3.6+k*.9;boite((x,3.2,4.35-.5*(1-((k-4)/4)**2)),(.42,.03,.42),['#ffd23f','#e8762c','#4f8fd0'][k%3],rot=(0,g(45),0),bis=.01)
G=monstre((0,40,0),ech=1.9,c='#4a2430',c2='#8c3440',oeil='#ff9a2e')
for o,_,_ in G.papiers:o.scale=(.001,)*3
for s in(-1,1):boite((s*1.75,-.3,3.45),(1.5,1.7,.5),'#6a6d7c',G.corps,(0,g(s*14),0),.1);[boite((s*(1.35+k*.5),-.3,3.95),(.22,.22,.6),'#d9cfb8',G.corps,(0,g(s*14),0),.05) for k in range(3)]
boite((0,-1.35,1.5),(2.2,.2,1.5),'#6a6d7c',G.corps,(g(-6),0,0),.08);boite((0,-1.5,1.55),(.7,.1,.7),'#ff9a2e',G.corps,(g(-6),g(45),0),.05,emi=4)
h=heros((0,-.9,0))
V=[heros((0,-60,0),haut=a,bas=b,chev=c,peau=d,echarpe=None,humeur='rire') for a,b,c,d in(('#3f8f5e','#4a3a2c','#c9893a','#f0c39c'),('#4b6fc4','#30303c','#17131d','#8a5638'),('#b8405a','#3a3348','#5b2f1c','#e2ab80'))]
for v in V:   # les « forts » : épaulettes et plastron
    for s in(-1,1):boite((s*.56,0,.80),(.42,.5,.2),'#c3cadb',v.corps,(0,g(s*8),0),.05,rug=.3)
    boite((0,-.28,.5),(.6,.08,.5),'#c3cadb',v.corps,bis=.04,rug=.3);boite((0,-.33,.5),(.16,.04,.3),'#ffd23f',v.corps,bis=.02)
# épée : garde + demi-lame (toujours là) et bout de lame (celui qui casse)
def epee(par,p=(0,0,0),rot=(0,0,0)):
    e=vide(p,rot,par);boite((0,.02,0),(.11,.36,.11),'#6b3f26',e,bis=.02);boite((0,-.2,0),(.46,.1,.16),'#ffd23f',e,bis=.03,rug=.3)
    a=boite((0,-.62,0),(.2,.76,.07),'#dfe6f4',e,bis=.02,rug=.25);boite((.03,-1.0,.0),(.13,.2,.06),'#dfe6f4',e,(0,0,g(28)),.01,rug=.25)
    lu=boite((0,-.64,0),(.24,.84,.11),'#ffd23f',e,bis=.02,emi=3.2);return e,a,lu
E1,_,L1=epee(h.b[0],(0,-.02,-.68));bout=vide(parent=E1);boite((0,-1.4,0),(.2,.76,.07),'#dfe6f4',bout,bis=.02,rug=.25);prisme((0,-1.78,0),.2,.07,.24,'#dfe6f4',bout,(g(90),0,0))
E2,_,L2=epee(None,(0,0,.1));bv=vide();boite((0,0,0),(.2,.8,.07),'#dfe6f4',bv,bis=.02,rug=.25);prisme((0,-.4,0),.2,.07,.24,'#dfe6f4',bv,(g(90),0,0))
roc=vide((.0,-60,0));boite((0,0,.5),(1.3,1.1,1.0),'#77748a',roc,bis=.16);boite((.12,-.05,1.12),(.8,.8,.5),'#8d8aa0',roc,(0,0,g(20)),.12)
C=[boite((0,-60,0),(.62,.62,.62),c,bis=.05) for c in['#b98a58','#a07748','#c99b66','#b07f4c','#c49360','#9c7042']]
ecl=[boite((0,-60,0),(.13,.13,.13),c,bis=.02) for c in['#a3967c','#b0a288','#867b66']*6]
TAG={}
def tag(nom,t,taille=.42,c='#ffc21a'):
    o=texte3d(t,(0,-80,0),c,taille,emi=.75,police=F,gras=.008);f=texte3d(t,(0,-80,0),'#17131d',taille,emi=0,police=F,gras=.045);TAG[nom]=(o,f);return o
tag('h','NIV. 1000',.5);tag('p','+1',2.6);tag('G','NIV. 1001',1.5)
def met(nom,p,ech=1,txt=None):
    r=c.rotation_euler.copy();o,f=TAG[nom];d=Vector((0,0,-1));d.rotate(r)
    for q,k in((o,0),(f,.045)):
        q.location=Vector(p)+d*k;q.rotation_euler=r;q.scale=(max(.001,ech),)*3
        if txt and q.data.body!=txt:q.data.body=txt
soleil=lampe('SUN',(-7,-8,11),(1,.86,.66),3.6,vers=(0,0,0));contre=lampe('SUN',(6,14,9),(1,.6,.36),1.6,vers=(0,0,0));or_=lampe('POINT',(0,-60,0),(1,.75,.2),0,.5);rouge=lampe('POINT',(0,-60,0),(1,.3,.1),0,.8)
devant=lampe('AREA',(1.5,-7,3.2),(1,.86,.62),0,3,(0,-1.5,1.6))
c=camera((.5,-7.3,1.15),(.05,3,3.35),27,(0,0,1),5);cd=c.data
clamp=lambda x:max(0,min(1,x));seg=lambda t,a,b:clamp((t-a)/(b-a));S=lambda x:x*x*(3-2*x);lerp=lambda a,b,k:a+(b-a)*k;L3=lambda a,b,k:tuple(lerp(x,y,k) for x,y in zip(a,b))
def rebond(x):x=clamp(x);return 1+2.7*(x-1)**3+1.7*(x-1)**2
def cache(o,v):
    o.hide_render=v
    for e in o.children_recursive:e.hide_render=v
def cam(p,v,foc,net,f=6,sec=0,t=0):
    if sec:p=(p[0]+sec*math.sin(t*37),p[1],p[2]+sec*math.sin(t*29+1))
    c.location=p;c.rotation_euler=(Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler();cd.lens=foc;cd.dof.focus_distance=(Vector(net)-Vector(p)).length;cd.dof.aperture_fstop=f
def gerbe(t,t0,p,v=1):
    u=t-t0
    for i,o in enumerate(ecl):
        if u<0 or u>.8:o.location=(0,-60,0);continue
        a=i*2.4;r=(1.2+1.2*((i*7)%5)/5)*v;o.location=(p[0]+math.cos(a)*r*u*1.6,p[1]+math.sin(a)*r*u*1.6,max(.05,p[2]+(2.2+(i%4)*.6)*v*u-4.4*u*u));o.rotation_euler=(u*9+i,u*7,i)
# l'inconnu : tout en noir, même écharpe que le héros, yeux qui brillent
Z=heros((0,-60,0),haut='#1d1a2b',bas='#14121d',chev='#0d0b14',peau='#3a3346')
for e in Z.yeux:boite((0,-.03,0),(.2,.03,.14),'#ffd23f',e,bis=.02,emi=6)
# le même, éclairé : c'est lui, en plus vieux (mèche blanche, cape)
Z2=heros((0,-60,0),haut='#c2571c',bas='#232942',chev='#2a1a14')
boite((-.06,-.5,.84),(.3,.15,.22),'#f4f0e8',Z2.tete,(0,g(-5),0),.05);boite((0,.33,.2),(.86,.07,1.25),'#7d2f2a',Z2.corps,(g(7),0,0),.03);boite((.3,-.49,.36),(.05,.02,.3),'#8a4a34',Z2.tete,(0,g(22),0),.005)
# sa moitié à lui : le bout de la lame, tenu à la main
def pointe(par):
    e=vide((0,-.02,-.68),parent=par);boite((0,-.1,0),(.2,.3,.16),'#6b3f26',e,bis=.02);boite((0,-.55,0),(.2,.76,.07),'#dfe6f4',e,bis=.02,rug=.25);prisme((0,-.93,0),.2,.07,.24,'#dfe6f4',e,(g(90),0,0));boite((0,-.55,0),(.24,.8,.11),'#ffd23f',e,bis=.02,emi=3.2);return e
P1=pointe(Z.b[0]);P2=pointe(Z2.b[0])
# l'épée entière
EN=vide((0,-60,0));boite((0,0,0),(.12,.12,.4),'#6b3f26',EN,bis=.02);boite((0,0,.24),(.56,.18,.12),'#ffd23f',EN,bis=.03,rug=.3);boite((0,0,1.05),(.22,.08,1.5),'#eef3ff',EN,bis=.02,rug=.2,emi=.7);prisme((0,0,1.8),.22,.08,.3,'#eef3ff',EN)
YG=[o for o in G.tete.children if o.active_material and o.active_material.name=='#ff9a2e']
T1,T2,T3,T4,T5,T6,T7,T8=2.0,4.75,6.45,9.2,11.45,13.6,16.0,18.1
JOINT=9.95
def image(t):
    sec=0
    for v in[h,Z,Z2]+V:v.racine.location=(0,-60,0);v.racine.rotation_euler=(0,0,0);v.racine.hide_render=False;[setattr(b.rotation_euler,'z',0) for b in v.b]
    for n in TAG:TAG[n][0].location=TAG[n][1].location=(0,-80,0)
    for o in C:o.location=(0,-60,0)
    EN.location=(0,-60,0);roc.location=(0,-60,0);gerbe(t,-9,(0,0,0));clin=math.sin(t*2.1+.6)>.985
    for o in(E2,bv):cache(o,True)
    cache(E1,t>=JOINT);cache(bout,True);cache(L1,True);cache(P1,t>=T2);cache(P2,t>=JOINT);G.pose((170,165),30,-8,-10,0,20);G.racine.location=(.9,8.6,.35);G.racine.rotation_euler=(g(-84),0,g(-12));[setattr(o,'hide_render',t<16.55) for o in YG]
    j=S(seg(t,JOINT,JOINT+.5))*(1-S(seg(t,13.7,15.6)))   # nuit, puis victoire au soleil, puis l'orage
    bg=bpy.context.scene.world.node_tree.nodes['Background'];bg.inputs[1].default_value=lerp(.26 if t<T6 else .32,.9,j);soleil.data.energy=lerp(1.0,3.8,j);contre.data.energy=2.4;contre.data.color=(1,lerp(.34,.62,j),lerp(.18,.38,j));devant.data.energy=0;or_.data.energy=0;rouge.data.energy=0
    if t<T1:    # image 0 : il sort de l'ombre, lame levée, droit sur nous
        p=S(t/T1);q=t*1.55;y=lerp(-2.5,-3.75,p);a=math.sin(2*math.pi*q);Z.racine.location=(.16,y,0);Z.pose((lerp(64,80,S(seg(t,0,.9))),-26*a),(34*a,-34*a),4*a,lerp(10,2,p),-6,abs(a)*.05,8);Z.b[0].rotation_euler.z=g(14);Z.visage('decide')
        h.racine.location=(-1.12,-4.5,0);h.racine.rotation_euler=(0,0,g(192));h.pose((lerp(10,64,S(seg(t,.3,.8))),-20),(-14,18),0,-6,8,0,10)
        contre.data.energy=3.4;or_.location=(.2,y+1.9,3.0);or_.data.energy=520;devant.data.energy=45;cam(L3((.62,-7.5,.85),(.5,-7.0,.95),p),(.05,-2.3,1.95),24,(.1,y-.3,1.9),6,.015+.05*math.exp(-t*5),t)
    elif t<T2:  # les deux moitiés se répondent
        u=t-T1;k=S(u/2.75);w=S(seg(u,.3,1.5));h.racine.location=(-1.22,-1.9,0);h.racine.rotation_euler=(0,0,g(84));Z.racine.location=(1.22,-1.9,0);Z.racine.rotation_euler=(0,0,g(-84));h.pose((lerp(30,52,w),-8),(10,-10),0,0,2,0,6);Z.pose((lerp(60,52,w),-8),(10,-10),0,0,0,0,6);h.visage('peur');Z.visage('decide')
        or_.location=(0,-2.9,2.5);or_.data.energy=150+120*w;devant.data.energy=60;cam(L3((.1,-7.4,1.45),(0,-6.1,1.6),k),(0,-1.9,1.75),29,(0,-2.1,1.8),7,.01,t)
    elif t<T3:  # « T'es qui, toi ? »
        u=t-T2;k=S(u/1.7);h.racine.location=(0,-1.9,0);h.racine.rotation_euler=(0,0,g(12));h.pose((58+3*math.sin(t*26),-8),(6,-6),-10*math.sin(u*2),lerp(4,-5,k),lerp(0,6,k),0,8);h.visage('peur',clin,pz=.02);or_.location=(1.2,-3.2,2.4);or_.data.energy=130;devant.data.energy=90;cam(L3((-.3,-5.9,1.75),(-.1,-5.0,1.85),k),(0,-1.9,1.95),33,(0,-2.3,1.9),5)
    elif t<T4:  # la lumière se fait : c'est lui
        u=t-T3;k=S(u/2.75);eclair=7.05;z=Z if t<eclair else Z2;z.racine.location=(0,-1.9,0);z.racine.rotation_euler=(0,0,g(-8));e=S(seg(t,eclair,eclair+.5));z.pose((lerp(40,24,e),6),(5,-5),lerp(8,-3,e),lerp(14,-5,e),0,0,8);z.visage('decide' if t<eclair+.7 else 'rire',clin and t>eclair+1)
        or_.location=(-.8,-4.2,3.3);or_.data.energy=(700*math.exp(-(t-eclair)*3.5)+230) if t>=eclair else 60;devant.data.energy=150*e;cam(L3((.25,-6.9,1.3),(.05,-6.0,1.45),k),(0,-1.9,2.15),29,(0,-2.3,1.9),6)
        if t>7.35:met('h',(0,-1.5,3.45),1.25*rebond(seg(t,7.35,7.65)),'NIV. 1000')
    elif t<T5:  # les deux moitiés se recollent
        u=t-T4;f=S(seg(t,T4,JOINT));m=S(seg(t,JOINT+.05,JOINT+.75));dx=lerp(1.12,.80,f);a=lerp(40,lerp(66,148,m),f)
        for z,s in((h,-1),(Z2,1)):z.racine.location=(s*dx,-1.9,0);z.racine.rotation_euler=(0,0,g(-s*lerp(84,52,m)));z.pose((a,0) if s<0 else ((a,0)),(8,-8),0,lerp(0,-16,m),0,0,4);z.visage('decide' if t<JOINT+.15 else 'rire')
        if t>=JOINT:EN.location=(0,-2.15,lerp(1.5,2.75,m));EN.rotation_euler=(0,0,g(200*m));sec=.10*math.exp(-(t-JOINT)*6);gerbe(t,JOINT,(0,-2.2,1.9),1.2)
        or_.location=(0,-3.0,lerp(2.0,3.4,m));or_.data.energy=90+260*f+(2200*math.exp(-(t-JOINT)*5) if t>=JOINT else 0);devant.data.energy=90;cam(L3((.5,-6.2,1.2),(.1,-7.0,1.0),S(u/2.25)),L3((0,-1.9,1.7),(0,-1.9,2.55),S(u/2.25)),28,(0,-2.2,1.8),7,sec,t)
    elif t<T6:  # la ville crie victoire
        u=t-T5
        for i,(x,y) in enumerate(((-1.25,-1.3),(1.3,-1.1),(.02,-.2))):
            f=abs(math.sin((t+i*.17)*6.6));V[i].racine.location=(x,y,0);V[i].racine.rotation_euler=(0,0,g(-x*10));V[i].pose((158+14*math.sin(t*9+i),158-14*math.sin(t*9+i)),(10*f,-10*f),8*math.sin(t*4+i),-10,0,.34*f,16);V[i].visage('rire')
        for i,o in enumerate(C):o.scale=(.16,)*3;v=(u*.9+i*.31)%1.5;o.location=((i-2.5)*.72,-2.1-.2*(i%2),4.6-3.0*v);o.rotation_euler=(t*5+i,t*3,i)
        cam(L3((.5,-7.2,.85),(-.2,-6.6,.8),S(u/2.15)),(0,-.9,2.05),26,(0,-1.3,1.8),8)
    elif t<T7:  # derrière eux, un « +1 » s'allume au-dessus du géant
        u=t-T6;k=S(u/2.4);r=S(seg(u,.75,1.15));sec=.03*S(seg(u,.9,1.2))
        for i,(x,y) in enumerate(((-1.5,-2.2),(1.55,-2.0))):f=abs(math.sin((t+i*.17)*6.6))*(1-r);V[i].racine.location=(x,y,0);V[i].racine.rotation_euler=(0,0,g(lerp(-x*10,180+x*8,S(seg(u,.8+.1*i,1.25+.1*i)))));V[i].pose((lerp(155,8,r),lerp(155,8,r)),(0,0),0,-8*r,0,.3*f,10);V[i].visage('rire' if r<.3 else 'peur')
        G.racine.location=(.15,7.2,.35);G.racine.rotation_euler=(g(-84),0,0);rouge.location=(0,4.2,4.6);rouge.data.energy=900*S(seg(u,.55,1));cam(L3((0,-7.3,1.9),(0,-5.7,2.1),k),(0,4,2.75),lerp(26,31,k),(0,4,2.5),9,sec,t)
        met('p',(0,3.4,4.5+.25*S(seg(u,.6,2.4))),1.0*rebond(seg(u,.55,.85)))
    elif t<T8:  # son œil se rouvre
        u=t-T7;k=S(u/2.1);o=S(seg(u,.5,.7));G.racine.location=(0,4.6,-.9);G.racine.rotation_euler=(g(lerp(-14,-4,k)),0,0);G.pose((20,20),lerp(2,18,S(seg(u,1.1,1.7))),lerp(10,0,k),lerp(16,2,k),0,6);rouge.location=(0,-2.6,8.0);rouge.data.energy=110+900*o;contre.data.energy=3.2;sec=.02+.05*math.exp(-abs(u-.55)*6);cam(L3((.9,-5.6,7.2),(.25,-3.9,7.9),k),(0,.6,8.9),27,(0,0,8.9),9,sec,t)
    else:       # il se relève, plus haut que les maisons
        u=t-T8;k=S(seg(u,0,1.5));G.racine.location=(0,lerp(6.2,3.9,k),lerp(-4.6,0,k));G.racine.rotation_euler=(g(lerp(16,0,k)),0,0);G.pose((lerp(10,62,k),lerp(10,62,k)),lerp(8,38,S(seg(u,.8,1.3))),lerp(24,-4,k),lerp(14,-12,k),4*math.sin(t*5),26);rouge.location=(0,-.5,6);rouge.data.energy=980;contre.data.energy=3.2
        for z,s in((h,-1),(Z2,1)):z.racine.location=(s*.98,-2.3,0);z.racine.rotation_euler=(0,0,g(180-s*8));z.pose((20,20),(8*s,-8*s),0,-16*k,lerp(0,-5,k),0,8)
        or_.location=(0,-4.4,2.8);or_.data.energy=70;sec=.05+.05*S(seg(u,.8,1.2));cam(L3((.3,-7.2,.8),(.1,-7.5,.55),S(u/2.5)),(0,1.2,4.25),20,(0,-1,2.5),10,sec,t);met('G',(0,-1.9,4.0),.68*rebond(seg(t,18.95,19.25)),'NIV. 1001')
T=TS or [i/FPS for i in range(int(DUREE*FPS))];t0=time.time();n=0
for i,t in enumerate(T):
    f=os.path.join(OUT,('t%05.2f' % t if TS else '%05d'%i)+'.png')
    if os.path.exists(f) and not TS:continue
    image(t);rendu(f,LARG,ECH,.08);n+=1
print('FAIT',n,'images en %.0f s'%(time.time()-t0))
