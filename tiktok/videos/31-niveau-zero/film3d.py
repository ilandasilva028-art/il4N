"""Épisode 2 de « La ville » : chaque échec rapporte un niveau.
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
tag('h','NIV. 1');tag('p','+1',1.1);[tag('v%d'%i,x) for i,x in enumerate(('NIV. 48','NIV. 52','NIV. 50'))];tag('N','999',2.9)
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
T1,T2,T3,T4,T5,T6,T7,T8,T9,T10,T11=1.35,3.05,4.55,5.95,7.35,8.95,10.55,12.45,14.2,16.6,18.35
CASSE=6.75
def image(t):
    sec=0;h.racine.rotation_euler=(0,0,0);h.racine.location=(0,-.9,0)
    for v in V:v.racine.location=(0,-60,0);v.racine.rotation_euler=(0,0,0)
    for n in TAG:TAG[n][0].location=TAG[n][1].location=(0,-80,0)
    for o in C:o.location=(0,-60,0)
    cache(G.racine,t<T6 or T9<=t<T11);cache(h.racine,T5<=t<T6 or T7<=t<T8);G.racine.rotation_euler=(0,0,0);roc.location=(0,-60,0);cache(E1,h.racine.hide_render or not(T4<=t<T5 or t>=T11));cache(E2,not T10<=t<T11);cache(bv,True);cache(L1,t<T11);cache(L2,True);cache(bout,not(T4<=t<CASSE))
    devant.data.energy=0;or_.data.energy=0;rouge.data.energy=0;soleil.data.energy=3.6;gerbe(t,-9,(0,0,0));clin=math.sin(t*2.1+.6)>.985
    ro=S(seg(t,9,9.6));  # la lumière tourne à l'orage quand le géant arrive
    bg=bpy.context.scene.world.node_tree.nodes['Background'];bg.inputs[1].default_value=lerp(.85,.34,ro);soleil.data.energy=lerp(3.6,1.25,ro);contre.data.energy=lerp(1.6,3.0,ro);contre.data.color=(1,lerp(.6,.32,ro),lerp(.36,.16,ro))
    if t<T1:   # image 0 : il s'écrase devant nous
        k=S(seg(t,0,.16));u=seg(t,.16,.42);h.racine.location=(-.1,lerp(-1.6,-2.5,k),0);h.racine.rotation_euler=(g(lerp(62,86,k)),0,g(lerp(-16,-6,k)));h.pose((165,150),(lerp(26,8,u),lerp(-20,-4,u)),0,-34,0,lerp(.62,.30,k)+.10*math.sin(math.pi*u),14);h.visage('peur',t>.16 and t<.8)
        gerbe(t,.10,(-.1,-3.2,.1),1.25);cam(L3((.9,-7.6,1.15),(.75,-7.1,1.0),t/T1),(-.05,-2.6,.75),27,(0,-3.6,.6),7,.10*math.exp(-max(0,t-.1)*6)*(t>=.0),t)
        if t>.55:met('p',(.1,-3.2,1.75+.5*S(seg(t,.55,1.2))),rebond(seg(t,.55,.78)))
    elif t<T2: # +1 au-dessus de sa tête, il ne comprend pas
        k=S(seg(t,T1,T2));h.racine.location=(0,-2.2,-.42);h.racine.rotation_euler=(0,0,g(10));h.pose((12,-10),(86,80),lerp(-14,10,k),lerp(-6,-20,S(seg(t,2.0,2.4))),0,-.44,16);h.visage('neutre' if t<2.1 else 'emu',clin,pz=.03 if t>2.1 else 0)
        cam(L3((.7,-6.6,1.2),(.45,-5.7,1.15),k),(0,-2.2,1.35),29,(0,-2.8,1.3),5);u=seg(t,T1+.1,T1+.35);met('h',(0,-2.3,2.78+.03*math.sin(t*5)),1.35*rebond(u),'NIV. 2' if t>1.95 else 'NIV. 1')
    elif t<T3: # les forts passent, personne ne regarde
        u=t-T2;h.racine.location=(0,.1,0);h.pose((0,0),(0,0),lerp(-24,24,S(u/1.5)),4);h.visage('emu',clin)
        for i,(x,y) in enumerate(((-1.45,-.9),(1.5,-1.4))):
            a=math.sin(2*math.pi*1.2*t+i);V[i].racine.location=(x,y-1.0*u,0);V[i].pose((22*a,-22*a),(26*a,-26*a),0,-8);V[i].visage('decide')
        cam((.25,-7.2-.2*u,1.45),(0,0,1.95),27,(0,-.8,1.6),7)
        for i in(0,1):q=V[i].racine.location;met('v%d'%i,(q.x*.86,q.y,3.1),.92)
        met('h',(0,.1,3.12),.85,'NIV. 2')
    elif t<T4: # il rate tout : la pile de caisses s'effondre
        u=t-T3;k=seg(u,.42,1.3);h.racine.location=(-.35,-1.2,0);h.racine.rotation_euler=(0,0,g(-28));fa=S(seg(u,.4,.7));h.pose((lerp(78,150,fa),lerp(78,140,fa)),(lerp(10,46,fa),-8),0,-10*fa,lerp(-4,14,fa),0,10*fa);h.visage('peur' if u>.3 else 'decide')
        for i,o in enumerate(C):
            r0=(.18+(i%2)*.03,-1.95,1.05+i*.60) if i<5 else (1.7,-.6,.32);sw=.10*math.sin(u*9)*i*(1-fa);kk=clamp((u-.42-(4-i)*.05)/.62) if i<5 else 0
            z=max(.32,r0[2]+(.9+.2*i)*kk-(r0[2]+1.3+.2*i)*kk*kk);o.location=(r0[0]+sw+(1.35-.62*i)*kk*1.05,r0[1]-(.35+.3*(i%3))*kk,z);o.rotation_euler=(kk*(3+i),kk*(2-i),kk*2)
        cam((.35,-7.6,1.7),(.05,-1,1.95),27,(0,-1.8,1.6),7,.04*(k>0)*(1-k),t)
        if u>.95:met('p',(-.5,-1.6,3.45+.3*(u-.95)),.72*rebond(seg(u,.95,1.15)))
    elif t<T5: # l'épée casse sur le rocher
        w=S(seg(t,T4,6.4));f=seg(t,CASSE-.14,CASSE);u=t-CASSE;h.racine.location=(-.55,-1.0,0);h.racine.rotation_euler=(0,0,g(52));roc.location=(1.05,-1.75,0)
        h.pose((lerp(lerp(60,178,w),62,f**2)+(10*math.exp(-u*6)*math.sin(u*40) if u>0 else 0),20),(14,-16),0,lerp(0,8,f),lerp(-4,12,f));h.visage('decide' if u<0 else 'peur')
        if u>=0:
            cache(bv,False);bv.location=(.7+1.0*u,-2.1-2.2*u,1.7+3.2*u-4.6*u*u);bv.rotation_euler=(u*13,u*5,.6);gerbe(t,CASSE,(.75,-1.9,1.2),1);sec=.09*math.exp(-u*7)
        cam(L3((.55,-6.8,1.4),(.45,-6.2,1.45),seg(t,T4,T5)),(.15,-1.2,1.55),28,(.1,-1.6,1.5),7,sec,t)
    elif t<T6: # tout le monde rit
        u=t-T5
        for i,(x,y) in enumerate(((-1.12,-1.3),(1.14,-1.3),(.02,-.3))):
            a=abs(math.sin(t*11+i*1.1));V[i].racine.location=(x,y,0);V[i].racine.rotation_euler=(0,0,g(-x*9));V[i].pose((74 if i==1 else 28,74 if i==0 else 28),(3,-3),0,-12+8*a,-6*a,.05*a,4);V[i].visage('rire')
        cam(L3((.1,-6.9,1.15),(-.05,-6.1,1.35),S(u/1.6)),(0,-1,1.75),27,(0,-1.8,1.7),7)
        for i in range(3):q=V[i].racine.location;met('v%d'%i,(q.x*.9,q.y,3.1+(.2 if i==2 else 0)),.80)
    elif t<T7: # le géant
        u=t-T6;pas=max(math.exp(-(u-a)*7) if u>=a else 0 for a in(.12,.85));G.racine.location=(0,lerp(13.5,8.6,S(u/1.6)),abs(math.sin(u*4.3))*.22);G.pose((40+25*math.sin(u*4.3),40-25*math.sin(u*4.3)),lerp(4,34,S(seg(u,.7,1.1))),6,lerp(6,-8,S(seg(u,.6,1.1))),4*math.sin(u*4),10)
        rouge.location=(0,G.racine.location.y-6,5);rouge.data.energy=700;h.racine.location=(-.95,-1.6,0);h.racine.rotation_euler=(0,0,g(176));h.pose((0,0),(0,0),0,-24);h.visage('peur')
        cam(L3((.55,-6.4,.7),(.45,-6.0,.75),u/1.6),(.05,3,4.2),23,(0,2,4),9,.13*pas,t)
    elif t<T8: # les plus forts fuient
        u=t-T7;G.racine.location=(0,lerp(11,8.2,u/1.9),abs(math.sin(u*4.3))*.2);G.pose((70+20*math.sin(u*4.3),70-20*math.sin(u*4.3)),24,8,-4,0,12);rouge.location=(0,2.5,5);rouge.data.energy=600
        for i,(x,y) in enumerate(((-1.35,1.7),(1.4,1.1),(.05,3.0))):V[i].racine.location=(x,y-2.35*u,0);court(V[i],t,ph=i*.33);q=V[i].racine.location;
        cam((.25,-5.6-.6*u,1.05),(0,1.5,2.75),24,(0,-1,1.6),7,.03,t)
        for i in range(3):q=V[i].racine.location;met('v%d'%i,(q.x*.92,q.y,3.12),.8)
    elif t<T9: # lui lève les yeux vers son niveau
        u=t-T8;k=S(u/1.75);n=int(lerp(3,999,S(seg(u,.55,1.75))**1.6));h.racine.location=(0,-1.6,0);h.pose((0,0),(0,0),0,lerp(6,-26,S(seg(u,.2,.6))));h.visage('emu',0,pz=.035);G.racine.location=(.6,10,0);G.pose((30,30),14,6,0,0,10)
        or_.location=(0,-2.6,2.9);or_.data.energy=lerp(10,260,k);rouge.location=(0,4,5);rouge.data.energy=350
        cam(L3((.45,-6.3,1.5),(.25,-5.1,1.45),k),(0,-1.5,2.0),30,(0,-2.1,1.8),4.5);met('h',(0,-1.7,3.16),1.05+.10*k,'NIV. %d'%n)
    elif t<T10: # 999
        u=t-T9;b=rebond(seg(u,0,.3));h.racine.location=(0,-1.5,0);h.pose((-12,-12),(9,-9),0,-10,0,0,14);h.visage('decide' if u>.35 else 'peur');G.racine.location=(0,12.5,0);G.pose((20,20),10,-2,-6,0,20)
        or_.location=(0,.4,3.0);or_.data.energy=1300*b;devant.data.energy=420*b;sec=.10*math.exp(-u*5);cam(L3((.25,-6.3,.62),(.1,-7.0,.75),S(u/2.4)),(0,-1,2.75),25,(0,-1.8,1.5),7,sec,t);gerbe(t,T9,(0,-1.5,.1),1.5)
        met('N',(0,-.6,4.05),b*(.78+.02*math.sin(t*8)))
    elif t<T11: # la moitié d'épée
        u=t-T10;k=S(seg(u,.15,.65));l=S(seg(u,1.15,1.65));a=u>=.72;E2.location=(lerp(.28,-.02,l),-2.45,lerp(.1,1.05,l));E2.rotation_euler=(g(lerp(0,-70,l)),0,g(lerp(24,0,l)));cache(L2,u<.72)
        h.racine.location=(.65,-1.85,0);h.racine.rotation_euler=(0,0,g(-34));h.pose((lerp(lerp(10,58,k),84,l),-14),(lerp(6,38,k)*(1-l),-lerp(6,24,k)*(1-l)),0,lerp(0,14,k)*(1-l),lerp(0,34,k)*(1-l)+2,-.18*k*(1-l));h.visage('decide')
        or_.location=(.2,-3.0,lerp(.7,1.6,l));or_.data.energy=90+45*a+10*l;cam(L3((.1,-5.7,.75),(.25,-6.0,1.0),S(u/1.75)),L3((.25,-2.1,.65),(.3,-1.8,1.35),l),28,(.3,-2.5,.8),5)
    else:      # face à face : le poing tombe, coupé net
        u=t-T11;k=u/2.25;p=S(seg(u,1.1,2.1));h.racine.location=(-.25,-2.3,0);h.racine.rotation_euler=(0,0,g(158));h.pose((lerp(40,118,S(seg(u,.1,.5))),-12),(12,-12),0,-14,0,0,8);h.visage('decide')
        G.racine.location=(.1,lerp(5.6,4.6,k),0);G.pose((lerp(60,175,S(seg(u,0,.9)))-86*p,30),lerp(10,36,S(seg(u,.3,1))),lerp(-4,20,p),lerp(-10,10,p),0,8);G.b[0].rotation_euler.z=g(34*p);G.b[0].rotation_euler.y=0;rouge.location=(.3,-1.2,6);rouge.data.energy=520;or_.location=(-.1,-2.7,3.0);or_.data.energy=190
        cam(L3((1.35,-6.9,.75),(1.0,-6.0,.7),S(k)),(.05,1.2,3.75),22,(0,-2,2),9,.02+.05*p,t)
T=TS or [i/FPS for i in range(int(DUREE*FPS))];t0=time.time();n=0
for i,t in enumerate(T):
    f=os.path.join(OUT,('t%05.2f' % t if TS else '%05d'%i)+'.png')
    if os.path.exists(f) and not TS:continue
    image(t);rendu(f,LARG,ECH,.08);n+=1
print('FAIT',n,'images en %.0f s'%(time.time()-t0))
