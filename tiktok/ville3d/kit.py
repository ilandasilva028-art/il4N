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
def heros(p,cap=0,ech=1,peau='#c98a5e',haut='#e8762c',bas='#2c3350',chev='#2a1a14',humeur='decide',bras=(0,0),jambes=(0,0),echarpe='#ffd23f',regard=0,baisse=0):
    """Regarde vers -Y. bras/jambes = angles en degrés (avant positif)."""
    r=vide(p,(0,0,math.radians(cap)),ech=ech);g=math.radians
    for s,a in((-1,jambes[0]),(1,jambes[1])):
        h=vide((s*.21,0,.78),(-g(a),0,0),r);boite((0,0,-.33),(.37,.4,.68),bas,h);boite((0,-.07,-.69),(.4,.56,.2),'#f4f0e8',h);boite((0,-.07,-.77),(.42,.58,.06),'#17131d',h)
    boite((0,0,1.18),(.88,.5,.86),haut,r,bis=.08);boite((0,-.262,1.02),(.5,.04,.24),haut,r,bis=.02);boite((0,0,.8),(.9,.52,.1),bas,r)
    for s,a in((-1,bras[0]),(1,bras[1])):
        h=vide((s*.58,0,1.5),(-g(a),g(-s*5),0),r);boite((0,0,-.28),(.3,.36,.62),haut,h,bis=.07);boite((0,0,-.66),(.27,.32,.2),peau,h,bis=.06)
    if echarpe:boite((0,0,1.64),(.74,.62,.17),echarpe,r,bis=.06);boite((.22,-.32,1.4),(.2,.07,.44),echarpe,r,(g(-6),0,g(4)),.03)
    t=vide((0,0,1.68),(g(baisse),0,g(regard)),r);boite((0,0,.5),(1.02,.96,.94),peau,t,bis=.1)
    boite((0,.05,1.0),(1.1,1.02,.24),chev,t,bis=.08);boite((0,.44,.66),(1.1,.24,.7),chev,t,bis=.08)
    for x,z,w,a in((-.36,.86,.3,8),(-.06,.84,.34,-5),(.3,.87,.36,10)):boite((x,-.49,z),(w,.14,.2),chev,t,(0,g(a),0),.05)
    for s in(-1,1):
        boite((s*.23,-.485,.45),(.2,.03,.27),'#fffdf8',t,bis=.02,rug=.3);boite((s*.21,-.503,.43),(.12,.03,.19),'#17131d',t,bis=.02,rug=.2);boite((s*.21+.03,-.522,.49),(.045,.01,.055),'#ffffff',t,bis=0,emi=1)
        a={'decide':-16,'peur':18,'neutre':0,'rire':8}[humeur];boite((s*.23,-.5,.66),(.26,.05,.065),chev,t,(0,g(s*a),0),.015)
    if humeur=='rire':boite((0,-.485,.19),(.34,.03,.15),'#4a1a1e',t,bis=.02);boite((0,-.5,.24),(.3,.02,.045),'#ffffff',t,bis=.005)
    elif humeur=='peur':boite((0,-.485,.18),(.15,.03,.15),'#4a1a1e',t,bis=.02)
    else:boite((.03,-.487,.2),(.26,.03,.05),'#5b2a22',t,(0,g(-6),0),.01)
    return r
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
    """Le « Projet abandonné » : fait de cartons, planches et papiers, ouvrage jamais fini."""
    R=random.Random(4);r=vide(p,(0,0,math.radians(cap)),ech=ech);g=math.radians
    boite((0,0,2.2),(3,2,2.6),c,r,(g(-6),0,0),.2);boite((0,-.2,3.5),(3.7,2.2,1.3),c,r,(g(-6),0,0),.25)
    for s in(-1,1):
        boite((s*.85,0,.55),(1,1.3,1.1),c,r,bis=.15);boite((s*2.1,-.3,2.9),(1,1.1,1.9),c2,r,(g(-12),g(-s*14),0),.18);boite((s*2.35,-.8,1.3),(1.2,1.3,1.7),c,r,(g(-20),0,0),.2)
        for k in(-1,0,1):boite((s*2.35+k*.38,-1.4,.5),(.28,.55,.34),'#efe6d2',r,(g(20),0,0),.05)
        boite((s*.85,-1.62,4.75),(.62,.1,.42),oeil,r,(0,g(s*16),0),.04,emi=9);boite((s*1.1,.0,5.9),(.32,.32,1.1),'#efe6d2',r,(0,g(s*24),0),.08)
    boite((0,-.55,4.6),(2.7,2,1.7),c2,r,bis=.2);boite((0,-1.55,4.02),(1.9,.16,.46),'#150c22',r,bis=.03)
    for k in range(6):boite((-.75+k*.3,-1.64,4.16-(k%2)*.2),(.19,.12,.24),'#efe6d2',r,bis=.03)
    for k in range(26):  # plans, papiers et planches collés : ce projet n'a jamais été fini
        x,z=R.uniform(-1.7,1.7),R.uniform(1.4,3.9);boite((x,-1.12-(.25 if z>2.9 else 0),z),(R.uniform(.35,.7),.05,R.uniform(.3,.6)),R.choice(['#f4f0e8','#e9dcc0','#b98a58','#8fb7d9']),r,(g(R.uniform(-8,8)),g(R.uniform(-35,35)),0),.01)
    return r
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
def rendu(sortie,larg=540,ech=48):
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=ech;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.04
    s.render.use_persistent_data=True;s.render.resolution_x=larg;s.render.resolution_y=larg*16//9;s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    s.render.image_settings.file_format='PNG';s.render.filepath=sortie;bpy.ops.render.render(write_still=True)
