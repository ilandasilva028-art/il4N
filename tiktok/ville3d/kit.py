"""Kit 3D original « La ville » : personnages cubiques, maisons, monstre, ciel. Blender (bpy) en local, 0 €.
/home/user/blender-env/bin/python ville3d/test_image.py sortie.png [largeur] [échantillons]"""
import bpy,math,random
from mathutils import Vector
def neuf():
    bpy.ops.wm.read_factory_settings(use_empty=True);return bpy.context.scene
_m={}
def mat(c,rug=.75,emi=0,nom=None):
    k=(c,rug,emi)
    if k in _m:return _m[k]
    m=bpy.data.materials.new(nom or c);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    r=[int(c[i:i+2],16)/255 for i in(1,3,5)];r=[x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in r]+[1]
    b.inputs['Base Color'].default_value=r;b.inputs['Roughness'].default_value=rug
    if emi:b.inputs['Emission Color'].default_value=r;b.inputs['Emission Strength'].default_value=emi
    _m[k]=m;return m
def boite(p,t,c,parent=None,rot=(0,0,0),bis=.04,rug=.75,emi=0):
    x,y,z=[v/2 for v in t];me=bpy.data.meshes.new('b')
    me.from_pydata([(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)])
    o=bpy.data.objects.new('b',me);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot
    me.materials.append(mat(c,rug,emi))
    if bis:
        d=o.modifiers.new('b','BEVEL');d.width=min(bis,min(t)*.3);d.segments=2
    if parent:o.parent=parent
    return o
def vide(p=(0,0,0),rot=(0,0,0),parent=None,ech=1):
    o=bpy.data.objects.new('v',None);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot;o.scale=(ech,)*3
    if parent:o.parent=parent
    return o
def prisme(p,l,prof,h,c,parent=None,rot=(0,0,0)):
    me=bpy.data.meshes.new('t');x,y=l/2,prof/2
    me.from_pydata([(-x,-y,0),(x,-y,0),(0,-y,h),(-x,y,0),(x,y,0),(0,y,h)],[],[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)])
    o=bpy.data.objects.new('t',me);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=rot;me.materials.append(mat(c))
    if parent:o.parent=parent
    return o
class Rig:pass
def heros(p,cap=0,ech=1,peau='#c98a5e',haut='#e8762c',bas='#2c3350',chev='#2a1a14',humeur='decide',bras=(0,0),jambes=(0,0),echarpe='#ffd23f',regard=0,baisse=0):
    """Regarde vers -Y. Rend un Rig : r.pose(bras,jambes,regard,baisse,lean,saut) et r.visage(humeur,clin) à chaque image."""
    R=Rig();r=R.racine=vide(p,(0,0,math.radians(cap)),ech=ech);g=math.radians;R.ech=ech
    c=R.corps=vide((0,0,.78),parent=r);R.j=[];R.b=[]
    for s in(-1,1):
        h=vide((s*.21,0,.78),parent=r);R.j.append(h);boite((0,0,-.33),(.37,.4,.68),bas,h);boite((0,-.07,-.69),(.4,.56,.2),'#f4f0e8',h);boite((0,-.07,-.77),(.42,.58,.06),'#17131d',h)
    boite((0,0,.40),(.88,.5,.86),haut,c,bis=.08);boite((0,-.262,.24),(.5,.04,.24),haut,c,bis=.02);boite((0,0,.02),(.9,.52,.1),bas,c)
    for s in(-1,1):
        h=vide((s*.58,0,.72),(0,g(-s*5),0),c);R.b.append(h);boite((0,0,-.28),(.3,.36,.62),haut,h,bis=.07);boite((0,0,-.66),(.27,.32,.2),peau,h,bis=.06)
    if echarpe:boite((0,0,.86),(.74,.62,.17),echarpe,c,bis=.06);boite((.22,-.32,.62),(.2,.07,.44),echarpe,c,(g(-6),0,g(4)),.03)
    t=R.tete=vide((0,0,.90),parent=c);boite((0,0,.5),(1.02,.96,.94),peau,t,bis=.1)
    boite((0,.05,1.0),(1.1,1.02,.24),chev,t,bis=.08);boite((0,.44,.66),(1.1,.24,.7),chev,t,bis=.08)
    for x,z,w,a in((-.36,.86,.3,8),(-.06,.84,.34,-5),(.3,.87,.36,10)):boite((x,-.49,z),(w,.14,.2),chev,t,(0,g(a),0),.05)
    R.yeux=[];R.pup=[];R.sour=[]
    for s in(-1,1):
        e=vide((s*.23,-.485,.45),parent=t);R.yeux.append(e);boite((0,0,0),(.2,.03,.27),'#fffdf8',e,bis=.02,rug=.3)
        q=vide((-s*.02,-.018,-.02),parent=e);R.pup.append((q,-s*.02));boite((0,0,0),(.12,.03,.19),'#17131d',q,bis=.02,rug=.2);boite((.03,-.019,.06),(.045,.01,.055),'#ffffff',q,bis=0,emi=1)
        R.sour.append((boite((s*.23,-.5,.66),(.26,.05,.065),chev,t,bis=.015),s))
    R.bouche={'rire':[boite((0,-.485,.19),(.34,.03,.15),'#4a1a1e',t,bis=.02),boite((0,-.5,.24),(.3,.02,.045),'#ffffff',t,bis=.005)],
      'peur':[boite((0,-.485,.18),(.17,.03,.17),'#4a1a1e',t,bis=.02)],'decide':[boite((.03,-.487,.2),(.26,.03,.05),'#5b2a22',t,(0,g(-6),0),.01)]}
    def pose(bras=(0,0),jambes=(0,0),regard=0,baisse=0,lean=0,saut=0,ecart=5):
        c.rotation_euler=(g(lean),0,0);r.location.z=saut
        for h,a,s in zip(R.b,bras,(-1,1)):h.rotation_euler=(-g(a),g(-s*ecart),0)
        for h,a in zip(R.j,jambes):h.rotation_euler=(-g(a),0,0)
        t.rotation_euler=(g(baisse),0,g(regard))
    def visage(h='decide',clin=0,px=0,pz=0):
        for k,v in R.bouche.items():
            for o in v:o.hide_render=k!={'neutre':'decide','emu':'decide'}.get(h,h)
        a={'decide':-16,'peur':18,'neutre':0,'rire':8,'emu':14}[h]
        for o,s in R.sour:o.rotation_euler=(0,g(s*a),0);o.location.z=.66+(.05 if h in('peur','emu','rire') else 0)
        for e in R.yeux:e.scale=(1,1,.12 if clin else 1)
        for q,x in R.pup:q.location.x=x+px;q.location.z=-.02+pz
    R.pose=pose;R.visage=visage;pose(bras,jambes,regard,baisse);visage(humeur);return R
def court(R,t,v=2.6,ph=0):  # course paniquée
    a=math.sin(2*math.pi*(v*t+ph));R.pose((150+12*a,150-12*a),(52*a,-52*a),8*a,-4,-10,abs(math.cos(2*math.pi*(v*t+ph)))*.16*R.ech,12);R.visage('peur')
def maison(p,l,prof,h,mur,toit,cap=0,lum='#ffb84d',graine=0):
    R=random.Random(graine);r=vide(p,(0,0,math.radians(cap)));boite((0,0,h/2),(l,prof,h),mur,r,bis=.05);boite((0,0,.2),(l+.16,prof+.16,.4),'#5a5566',r)
    b='#4a3022';y=-prof/2
    for x in(-l/2,l/2):boite((x*.98,y,h/2),(.2,.16,h),b,r,bis=.03)
    n=max(1,int(h//2.4))
    for k in range(n+1):boite((0,y-.01,min(h-.08,k*2.4+(.4 if not k else 0))),(l+.1,.16,.18),b,r,bis=.03)
    for k in range(n):
        z=k*2.4+1.45;xs=[-l*.27,l*.27]
        for x in xs:
            if k==0 and x<0:
                boite((x,y-.05,1.1),(1,.14,1.9),'#6b3f26',r,bis=.03);boite((x,y-.06,2.12),(1.2,.2,.14),b,r);boite((x+.32,y-.15,1.1),(.1,.08,.1),'#d6a96a',r,rug=.3);continue
            on=R.random()<.75;boite((x,y-.04,z),(.9,.1,1.05),lum if on else '#2a3150',r,bis=0,emi=3.2 if on else 0,rug=.3)
            boite((x,y-.1,z),(.07,.06,1.05),b,r,bis=0);boite((x,y-.1,z),(.9,.06,.07),b,r,bis=0);boite((x,y-.12,z-.6),(1.1,.26,.1),b,r,bis=.02)
            for s in(-1,1):boite((x+s*.62,y-.07,z),(.26,.07,1.1),toit,r,bis=.02)
    H=l*.62;prisme((0,0,h),l+.7,prof+.7,H,toit,r)
    pente=math.atan2(H,(l+.7)/2);L=math.hypot(H,(l+.7)/2)
    for s in(-1,1):
        for i in range(6):
            f=(i+.5)/6;boite((s*(l+.7)/2*(1-f),0,h+H*f+.05),(L/6*1.12,prof+.8,.09),toit,r,(0,s*pente,0),.03)
    boite((l*.25,prof*.1,h+H*.75),(.55,.55,1.3),'#6a5a62',r);boite((l*.25,prof*.1,h+H*.75+.7),(.7,.7,.14),'#4a4050',r)
    return r
def monstre(p,cap=0,ech=1,c='#3a2f5c',c2='#57468a',oeil='#ffcf3a'):
    """Le « Projet abandonné » : cartons, plans et papiers, jamais fini. Rig : m.pose(bras,gueule,penche,tete)"""
    M=Rig();A=random.Random(4);g=math.radians;r=M.racine=vide(p,(0,0,g(cap)),ech=ech);co=M.corps=vide((0,0,.9),parent=r);M.papiers=[];M.b=[]
    boite((0,0,1.3),(3,2,2.6),c,co,(g(-6),0,0),.2);boite((0,-.2,2.6),(3.7,2.2,1.3),c,co,(g(-6),0,0),.25)
    for s in(-1,1):
        boite((s*.85,0,.55),(1,1.3,1.1),c,r,bis=.15)
        h=vide((s*2.0,-.3,2.9),parent=co);M.b.append(h);boite((s*.15,0,-.8),(1,1.1,1.9),c2,h,(0,g(-s*8),0),.18);boite((s*.35,-.25,-2.3),(1.2,1.3,1.7),c,h,(g(-14),0,0),.2)
        for k in(-1,0,1):boite((s*.35+k*.38,-.75,-3.15),(.28,.55,.34),'#efe6d2',h,(g(20),0,0),.05)
    t=M.tete=vide((0,-.95,3.55),parent=co);boite((0,-.1,.72),(2.7,2,1.2),c2,t,bis=.2)
    for s in(-1,1):boite((s*.85,-1.12,.85),(.62,.1,.42),oeil,t,(0,g(s*16),0),.04,emi=9);boite((s*1.1,.45,1.75),(.32,.32,.9),'#efe6d2',t,(0,g(s*24),0),.08)
    m=M.gueule=vide((0,.6,.2),parent=t);boite((0,-.75,-.22),(2.5,1.8,.34),c2,m,bis=.1);boite((0,-.7,-.02),(2.1,1.5,.08),'#5b1f3a',m,bis=.02);fond=boite((0,.05,-.5),(2.2,.9,1.1),'#150c22',t,bis=0)
    for k in range(6):boite((-.9+k*.36,-1.06,.08),(.2,.14,.3),'#efe6d2',t,bis=.03)
    for k in range(5):boite((-.72+k*.36,-1.58,.08),(.18,.14,.26),'#efe6d2',m,bis=.03)
    for k in range(30):
        x,z=A.uniform(-1.6,1.6),A.uniform(.3,3.0);o=boite((x,-1.1-(.24 if z>2 else 0)-k*.004,z),(A.uniform(.35,.75),.04,A.uniform(.3,.6)),A.choice(['#f4f0e8','#e9dcc0','#b98a58','#8fb7d9']),co,(g(A.uniform(-8,8)),g(A.uniform(-35,35)),0),.01);M.papiers.append((o,o.location.copy(),A.uniform(0,6)))
    def pose(bras=(0,0),gueule=0,penche=0,tete=0,cote=0,ecart=0):
        co.rotation_euler=(g(penche),0,0);t.rotation_euler=(g(tete),0,g(cote));m.rotation_euler=(g(gueule),0,0);k=max(.05,min(1,gueule/34));fond.scale=(1,1,k);fond.location.z=.08-.55*k
        for h,a,s in zip(M.b,bras,(-1,1)):h.rotation_euler=(-g(a),g(-s*ecart),0)
    M.pose=pose;pose();return M
def boutique(p,cap=0,ech=1,police=None):
    B=Rig();r=B.racine=vide(p,(0,0,math.radians(cap)),ech=ech);g=math.radians
    boite((0,.9,1.7),(4,1.8,3.4),'#f0e2c4',r,bis=.06);boite((0,0,.5),(3.6,.6,1),'#b8743c',r);boite((0,-.05,1.04),(3.8,.8,.1),'#6b3f26',r)
    boite((0,-.02,1.85),(3.3,.1,1.5),'#ffc978',r,bis=0,emi=2.6)
    for k in range(9):boite((-1.45+k*.36,-.2,1.24),(.2,.2,.3+.12*(k%3)),['#e8762c','#ffd23f','#5a6fb0','#3f7d58'][k%4],r,bis=.03)
    for k in range(8):boite((-1.75+k*.5,-.55,2.78),(.5,1.2,.1),['#e8762c','#fffdf8'][k%2],r,(g(24),0,0),.03);boite((-1.75+k*.5,-1.1,2.42),(.5,.06,.26),['#e8762c','#fffdf8'][k%2],r,bis=.02)
    boite((0,-.1,3.75),(3.2,.2,.95),'#17131d',r,bis=.05);texte3d('OUVERT',(0,-.23,3.74),'#ffd23f',.72,r,emi=5,police=police)
    for s in(-1,1):boite((s*1.95,-.1,1.7),(.16,.3,3.4),'#6b3f26',r)
    return B
def texte3d(t,p,c,taille,parent=None,rot=(90,0,0),emi=2,police=None,gras=.012):
    cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=taille;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.03;cu.offset=gras
    if police:cu.font=bpy.data.fonts.load(police)
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=[math.radians(a) for a in rot];cu.materials.append(mat(c,emi=emi))
    if parent:o.parent=parent
    return o
def lampe(genre,p,c,e,t=1,vers=None):
    l=bpy.data.lights.new('l',genre);l.energy=e;l.color=c
    if genre=='AREA':l.size=t
    elif genre=='SUN':l.angle=.06
    else:l.shadow_soft_size=t
    o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=p
    if vers:o.rotation_euler=(Vector(vers)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    return o
def ciel(haut,bas,force=1):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;n=w.node_tree.nodes;L=w.node_tree.links
    co=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');r=n.new('ShaderNodeValToRGB');L.new(co.outputs['Generated'],s.inputs[0]);L.new(s.outputs['Z'],r.inputs[0]);L.new(r.outputs[0],n['Background'].inputs[0])
    r.color_ramp.elements[0].color=(*bas,1);r.color_ramp.elements[0].position=.02;r.color_ramp.elements[1].color=(*haut,1);r.color_ramp.elements[1].position=.5;n['Background'].inputs[1].default_value=force
def camera(p,vers,foc=35,flou=None,f=2.8):
    c=bpy.data.cameras.new('c');c.lens=foc;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(vers)-Vector(p)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.camera=o
    if flou:c.dof.use_dof=True;c.dof.focus_distance=(Vector(flou)-Vector(p)).length;c.dof.aperture_fstop=f
    return o
def rendu(sortie,larg=540,ech=48,seuil=.04):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=ech;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=seuil
    s.render.use_persistent_data=True;s.render.resolution_x=larg;s.render.resolution_y=larg*16//9;s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    s.render.image_settings.file_format='PNG';s.render.filepath=sortie;bpy.ops.render.render(write_still=True)
