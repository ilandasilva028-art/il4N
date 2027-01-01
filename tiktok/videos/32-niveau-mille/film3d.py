"""Épisode 3 de « La ville » (suite du 999) : le poing casse, le géant tombe, quelqu'un applaudit.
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
tag('h','NIV. 999',.5);tag('n','0',2.1);tag('m','1000',2.3);[tag('v%d'%i,x) for i,x in enumerate(('NIV. 49','NIV. 53','NIV. 51'))];[tag('p%d'%i,'+1',.8) for i in range(3)]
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
frag=[boite((0,-60,0),(.5+.3*(k%3)/2,)*3,cc,bis=.08) for k,cc in enumerate(['#4a2430','#8c3440','#6b2c38','#8c3440']*5)]
griffes=[o for o in G.b[0].children][1:]
T1,T2,T3,T4,T5,T6,T7,T8=2.0,4.25,6.55,8.25,9.8,12.95,15.35,18.05
CASSE=4.95
def fr(t,t0,p):
    u=t-t0
    for k,o in enumerate(frag):
        if u<0 or u>3:o.location=(0,-60,0);continue
        a=k*2.4;v=1.4+1.9*((k*7)%5)/5;o.location=(p[0]+math.cos(a)*v*u,p[1]+math.sin(a)*v*u*.8,max(.25,p[2]+(1.6+(k%4)*.9)*u-4.9*u*u));m=min(u,1.1);o.rotation_euler=(m*6+k,m*5,k)
def clap(t,f=2.1):return abs(math.sin(math.pi*f*t))
def image(t):
    sec=0;h.racine.rotation_euler=(0,0,0);h.racine.location=(0,-.9,0);h.b[0].rotation_euler=(0,0,0)
    for v in V+[Z]:v.racine.location=(0,-60,0);v.racine.rotation_euler=(0,0,0)
    for n in TAG:TAG[n][0].location=TAG[n][1].location=(0,-80,0)
    for o in C:o.location=(0,-60,0)
    G.racine.rotation_euler=(0,0,0);roc.location=(0,-60,0);gerbe(t,-9,(0,0,0));fr(t,-9,(0,0,0));clin=math.sin(t*2.1+.6)>.985
    gv=t<T4 or T6<=t<T8;cache(G.racine,not gv);hv=not(T4<=t<T5 or T6<=t<T7 or t>=T8);cache(h.racine,not hv)
    cache(E2,True);cache(bv,True);cache(E1,not hv);cache(bout,True);cache(L1,not(hv and t<T3))
    if gv and t>=CASSE:
        for o in griffes:o.hide_render=True
    ro=1-S(seg(t,7.4,8.25));nu=S(seg(t,T7-.1,T7+.9))   # l'orage s'en va, puis la nuit tombe d'un coup
    bg=bpy.context.scene.world.node_tree.nodes['Background'];bg.inputs[1].default_value=lerp(lerp(.85,.34,ro),.20,nu);soleil.data.energy=lerp(lerp(3.6,1.25,ro),.7,nu);contre.data.energy=lerp(lerp(1.6,3.0,ro),2.2,nu);contre.data.color=(1,lerp(.6,.32,ro),lerp(.36,.16,ro))
    devant.data.energy=0;or_.data.energy=0;rouge.data.energy=0
    if t<T1:    # image 0 : le poing tombe sur lui
        p=S(seg(t,-.5,1.9));h.racine.location=(-.25,-2.3,0);h.racine.rotation_euler=(0,0,g(158));h.pose((98+6*p,-12),(12,-12),0,-14-6*p,0,0,8);h.b[0].rotation_euler.z=g(-38);h.visage('decide')
        G.racine.location=(.1,lerp(5.3,4.4,p),0);G.pose((175-82*p,30),36,lerp(-2,20,p),lerp(-8,10,p),0,8);G.b[0].rotation_euler.z=g(34*p);rouge.location=(.3,-1.2,6);rouge.data.energy=620;or_.location=(-.1,-2.7,3.0);or_.data.energy=210
        cam(L3((1.3,-6.7,.72),(.9,-5.9,.62),S(t/T1)),(.05,1.2,3.75),22,(0,-2,2),9,.02+.05*p,t)
    elif t<T2:  # il ne recule pas
        u=t-T1;k=S(u/2.25);h.racine.location=(0,-1.9,0);h.racine.rotation_euler=(0,0,g(-8));tr=1.5*math.sin(t*31);h.pose((lerp(70,150,S(seg(u,1.0,1.7)))+tr,-10),(8,-8),0,lerp(4,-12,k),0,0,8);h.visage('peur' if u<.95 else 'decide',clin,pz=.03)
        G.racine.location=(.5,5.2,0);G.pose((165-12*k,40),34,8,4,0,10);rouge.location=(0,1.5,5);rouge.data.energy=520;devant.data.energy=130;or_.location=(-.9,-3,2.6);or_.data.energy=90
        cam(L3((.55,-7.0,1.25),(.3,-5.7,1.45),k),(-.05,-1.7,1.95),29,(0,-2.3,1.8),5,.012,t);met('h',(.15,-2.0,3.2),rebond(seg(u,.1,.4)),'NIV. 999')
    elif t<T3:  # le poing casse
        u=t-CASSE;f=seg(t,T2,CASSE)**2;h.racine.location=(-.25,-2.3,0);h.racine.rotation_euler=(0,0,g(128));h.pose((lerp(80,112,f) if u<0 else 112-14*math.exp(-u*9),-14),(16,-16),0,-12,-4,0,6);h.visage('decide');h.b[0].rotation_euler.z=g(-20)
        rec=S(seg(u,.0,.5));G.racine.location=(.35,lerp(3.9,4.9,rec),0);G.pose((lerp(lerp(128,62,f),128,rec),lerp(30,95,rec)),36,lerp(lerp(2,20,f),-14,rec),lerp(4,-16,rec),0,8);G.b[0].rotation_euler.z=g(lerp(lerp(14,40,f),0,rec))
        rouge.location=(.8,-1.5,6);rouge.data.energy=420;or_.location=(-.2,-2.9,3.1);or_.data.energy=160+(1500*math.exp(-u*4) if u>=0 else 0);fr(t,CASSE,(-.1,-2.3,3.35));gerbe(t,CASSE,(-.2,-2.4,2.9),1.5);sec=.14*math.exp(-u*5) if u>=0 else .02
        cam(L3((2.9,-8.0,1.0),(2.6,-7.5,1.1),seg(t,T2,T3)),(-.5,.0,2.9),20,(0,-2,2),9,sec,t)
    elif t<T4:  # le géant s'écroule
        u=t-T3;a=seg(u,.1,.95)**2.2;x=u-.95;G.racine.location=(.2,lerp(5.2,6.4,a),.35*a);G.racine.rotation_euler=(g(-84*a),0,0);G.pose((lerp(128,170,a),lerp(95,165,a)),30,-8,-10,0,20);h.racine.location=(-.95,-1.9,0);h.racine.rotation_euler=(0,0,g(172));h.pose((20,-8),(0,0),0,-10);h.visage('decide');rouge.location=(0,2,5);rouge.data.energy=300*(1-a)
        sec=.16*math.exp(-x*5) if x>=0 else 0;gerbe(t,T3+.95,(.3,2.2,.2),2.2);cam(L3((.9,-6.7,1.0),(.8,-6.3,1.1),u/1.7),(.1,3,3.0),23,(0,1,2),9,sec,t)
    elif t<T5:  # bouche bée
        u=t-T4
        for i,(x,y) in enumerate(((-1.12,-1.3),(1.14,-1.3),(.02,-.3))):
            V[i].racine.location=(x,y,0);V[i].racine.rotation_euler=(0,0,g(-x*9));V[i].pose((6,6),(3,-3),0,lerp(-4,8,S(seg(u,.1+.12*i,.5+.12*i)))+3*math.sin(t*9+i)*(i==1),0,0,4);V[i].visage('peur' if u<.25+.1*i or i==1 else 'emu',clin)
        cam(L3((.1,-6.9,1.15),(-.05,-6.1,1.35),S(u/1.6)),(0,-1,1.75),27,(0,-1.8,1.7),7)
    elif t<T6:  # le compteur d'échecs
        u=t-T5;k=S(u/3.15);n=int(998*S(seg(u,.35,2.1)));h.racine.location=(0,-1.9,0);h.racine.rotation_euler=(0,0,g(8*math.sin(t*.9)));h.pose((-10+4*math.sin(t*3),22),(5,-5),lerp(12,0,k),lerp(4,-8,k),0,0,8);h.visage('rire' if u>2.3 else 'neutre',clin)
        devant.data.energy=120;or_.location=(0,-2.4,4.2);or_.data.energy=160*k;cam(L3((.5,-7.3,1.2),(.1,-6.6,1.1),k),(0,-1.6,2.45),27,(0,-2.3,1.8),6);met('n',(0,-1.4,4.0),rebond(seg(u,.1,.4))*(1+.06*(u>2.1)*math.exp(-(u-2.1)*6)),str(n))
    elif t<T7:  # toute la ville tombe exprès
        u=t-T6
        for i,(x,y,d) in enumerate(((-1.25,-1.5,.15),(1.3,-1.2,.5),(.05,-.1,.85))):
            a=clamp((u-d)/.38)**1.6;r=u-d-.38;V[i].racine.location=(x,y-.5*a,0);V[i].racine.rotation_euler=(g(82*a-(6*math.exp(-r*6)*abs(math.sin(r*16)) if r>0 else 0)),0,g(-x*12));V[i].pose((lerp(20,160,a),lerp(20,150,a)),(lerp(16,4,a),lerp(-16,-4,a)),0,-30*a,0,0,10);V[i].visage('rire' if r<0 else 'emu')
            if r>0:met('p%d'%i,(x*.9,y-1.0,1.55+.7*S(seg(r,0,.9))+(.5 if i==2 else 0)),1.1*rebond(seg(r,0,.2)))
        G.racine.location=(.2,7.4,.35);G.racine.rotation_euler=(g(-84),0,0);G.pose((170,165),30,-8,-10,0,20);sec=sum(.05*math.exp(-(u-d-.38)*8) for d in(.15,.5,.85) if u>d+.38)
        cam(L3((.2,-7.5,1.9),(.1,-7.0,1.7),u/2.4),(0,-1.2,1.35),26,(0,-2,1),8,sec,t)
    elif t<T8:  # derrière, quelqu'un applaudit
        u=t-T7;k=S(u/2.7);h.racine.location=(-.95,-2.6,0);h.racine.rotation_euler=(0,0,g(lerp(60,176,S(seg(u,.25,.7)))));h.pose((0,0),(0,0),0,-4);h.visage('peur');G.racine.location=(2.9,7.6,.35);G.racine.rotation_euler=(g(-84),0,g(-30));G.pose((170,165),30,-8,-10,0,20)
        q=clap(t);Z.racine.location=(.55,lerp(13.2,8.4,k),0);a=math.sin(t*6.5);Z.pose((84,84),(14*a,-14*a),0,8);[setattr(b.rotation_euler,'z',g(sg*lerp(12,46,1-q)*-1)) for b,sg in zip(Z.b,(-1,1))];Z.visage('decide')
        contre.data.energy=2.6;or_.location=(.55,Z.racine.location.y+2.2,2.8);or_.data.energy=520;cam(L3((.35,-6.6,1.5),(.5,-4.9,1.6),k),(.45,8,2.0),lerp(27,40,k),(.5,9,1.6),8,.01,t)
    else:       # niveau mille, même écharpe
        u=t-T8;k=S(u/2.3);q=clap(t) if u<.9 else 1;Z.racine.location=(0,-1.9,0);Z.pose((lerp(84,0,S(seg(u,.95,1.3))),lerp(84,0,S(seg(u,.95,1.3)))),(0,0),0,lerp(20,-8,S(seg(u,.5,1.2))))
        if u<.95:[setattr(b.rotation_euler,'z',g(sg*lerp(12,46,1-q)*-1)) for b,sg in zip(Z.b,(-1,1))]
        Z.visage('decide');or_.location=(0,.2,3.6);or_.data.energy=900;devant.data.energy=150;cam(L3((.35,-7.0,.95),(.05,-5.9,1.1),k),(0,-1.5,2.45),27,(0,-2.4,1.8),6,.012,t);b=rebond(seg(t,18.6,18.9));met('m',(0,-1.2,4.0),b*(.72+.02*math.sin(t*8)))
T=TS or [i/FPS for i in range(int(DUREE*FPS))];t0=time.time();n=0
for i,t in enumerate(T):
    f=os.path.join(OUT,('t%05.2f' % t if TS else '%05d'%i)+'.png')
    if os.path.exists(f) and not TS:continue
    image(t);rendu(f,LARG,ECH,.08);n+=1
print('FAIT',n,'images en %.0f s'%(time.time()-t0))
