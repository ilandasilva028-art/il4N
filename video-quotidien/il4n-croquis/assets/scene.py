# Devanture et table d'un commerce IMAGINAIRE (« Pois Chiche »). usage: scene.py PLAN W H SPP SORTIE [geo.json]   PLAN: avant|apres|affiche|menu|table|tablevide
import bpy, math, random, sys, json, os
from mathutils import Vector
PLAN,W,H,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
A=os.path.dirname(os.path.abspath(__file__)); random.seed(11); AP=PLAN!='avant'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; col=sc.collection
def lin(h): c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(n,c,rough=.5,metal=0,bump=0,scale=(8,8,8),emit=0,var=0,coat=0,tex=None):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if tex:
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(A+'/'+tex); L.new(i.outputs[0],b.inputs['Base Color'])
        if emit: L.new(i.outputs[0],b.inputs['Emission Color'])
        L.new(i.outputs[1],b.inputs['Alpha']); b.inputs['Specular IOR Level'].default_value=.12
    elif emit: b.inputs['Emission Color'].default_value=lin(c)
    b.inputs['Emission Strength'].default_value=emit
    if bump or var:
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; no=N.new('ShaderNodeTexNoise'); no.inputs['Detail'].default_value=10; no.inputs['Scale'].default_value=4
        L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],no.inputs['Vector']); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.006
        L.new(no.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        if var:
            r=N.new('ShaderNodeValToRGB'); a=lin(c); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=tuple(x*(1-var) for x in a[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in a[:3])+(1,); L.new(no.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    return m
def box(x,y,z,sx,sy,sz,m,bev=.006,rot=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,scale=True); o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=3; bpy.ops.object.shade_smooth()
    if rot: o.rotation_euler=rot
    return o
def cyl(x,y,z,r,d,m,rot=(0,0,0),v=48,r2=None):
    bpy.ops.mesh.primitive_cone_add(radius1=r,radius2=r if r2 is None else r2,depth=d,location=(x,y,z),rotation=rot,vertices=v); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') else None; return o
def ball(x,y,z,r,m,s=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=24,ring_count=14); o=bpy.context.object; o.scale=s; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
GEO={}
def plan(n,c,w,h,m,rx=math.pi/2,ry=0,rz=0,curve=0):   # image à plat ; coins enregistrés pour le croquis
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; o.scale=(w,h,1); bpy.ops.object.transform_apply(scale=True,location=False); o.location=c; o.rotation_euler=(rx,ry,rz); o.data.materials.append(m)
    bpy.context.view_layer.update(); GEO[n]=[tuple(o.matrix_world@Vector((sx*w/2,sy*h/2,0))) for sx,sy in((-1,1),(1,1),(1,-1),(-1,-1))]; return o
def area(loc,to,size,e,c):
    l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=e; l.color=c; o=bpy.data.objects.new('l',l); col.objects.link(o); o.visible_glossy=False; o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); sc.camera=co; cam.sensor_fit='HORIZONTAL'
def vise(loc,to,larg,f=None,roll=0):
    co.location=loc; d=(Vector(to)-Vector(loc)); co.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); cam.lens=36*d.length/larg
    if f: cam.dof.use_dof=True; cam.dof.focus_distance=d.length; cam.dof.aperture_fstop=f
SIGN=[]
if PLAN.startswith('table'):
    wood=mat('wo','#8A5A34',.45,0,.35,(1.2,26,26),0,.38,.15)
    for i in range(9): box(0,-.8+i*.16,-.02,2.4,.157,.04,wood,.003)
    if PLAN=='table':
        noir=mat('n','#0B0B0D',.25,.4,0,(1,1,1),0,0,.6); a=math.radians(9)
        box(-.055,.075,.005,.079,.166,.009,noir,.0044,(0,0,a)); plan('site',(-.055,.075,.0100),.0725,.157,mat('si','#ffffff',.18,0,0,(1,1,1),.85,0,0,'site.png'),0,0,a)
        plan('carte',(.063,.018,.0018),.085,.055,mat('c1','#ffffff',.6,tex='carte.png'),0,0,math.radians(-14)); box(.063,.018,.0008,.085,.055,.0014,mat('ca','#EFE7D6',.8),.0002,(0,0,math.radians(-14)))
        plan('carte2',(.052,-.052,.0036),.085,.055,mat('c2','#ffffff',.6,tex='carte2.png'),0,0,math.radians(7)); box(.052,-.052,.0026,.085,.055,.0014,mat('cb','#EFE7D6',.8),.0002,(0,0,math.radians(7)))
    ceram=mat('ce','#ECE3D0',.3,0,.05,(20,20,20),0,.05,.4); pois=mat('po','#D9A860',.55,0,.5,(60,60,60),0,.2)
    c=cyl(-.075,-.128,.021,.030,.042,ceram,r2=.052); 
    for i in range(70):
        r=.046*math.sqrt(random.random()); t=random.random()*6.28; ball(-.075+r*math.cos(t),-.128+r*math.sin(t),.040+.010*(1-(r/.046)**2)+random.random()*.003,.0064,pois,(1,1,.93))
    for x,y in((-.008,-.118),(.012,-.142),(.118,.082),(.104,.097)): ball(x,y,.006,.0064,pois)
    bg.inputs[0].default_value=(.6,.7,.9,1); bg.inputs[1].default_value=.22
    area((-.7,.75,.75),(0,.02,0),.22,14,(1,.88,.72)); area((.6,-.3,.9),(0,0,0),.6,2.4,(.8,.88,1))
    vise((.0,-.20,.72),(0,.012,0),.275,None)
else:
    mur=mat('m','#D8BE93',.92,0,.9,(3,3,3),0,.16); pierre=mat('pi','#B9AA92',.85,0,.8,(5,5,5),0,.2); vert=mat('v','#1F4A3D',.38,0,.12,(30,30,3),0,.14,.3); vert2=mat('v2','#193E33',.42,0,.12,(30,30,3),0,.14,.25)
    laiton=mat('l','#C99A45',.25,1); noir=mat('n','#15171A',.5,.3); sol=mat('s','#8D877C',.8,0,.7,(4,4,4),0,.2); bois=mat('b','#7A4E2C',.5,0,.3,(2,24,24),0,.3); creme=mat('cr','#FBF3E2',.45); jaune=mat('j','#E9A93A',.4,0,0,(1,1,1),.05); plinthe=pierre
    # mur, devanture en bois : vitrine à gauche, porte à droite
    box(0,.15,4.2,6,.3,2.7,mur,0); box(-2.55,.15,1.5,2,.3,3.2,mur,0); box(2.55,.15,1.5,2,.3,3.2,mur,0)
    for i in range(16): box(-2.6+i*.35+(0),.0,-.03,.34,.34,.06,sol,.01)
    for j in range(1,16):
        for i in range(12): box(-2.9+i*.52+(j%2)*.26,.0-j*.36,-.04,.51,.35,.06,sol,.01)
    box(0,-.03,2.70,3.10,.14,.52,vert,.01); box(0,-.09,3.0,3.24,.30,.07,vert2,.014); box(0,-.06,2.43,3.16,.2,.05,vert2,.01)
    for x in(-1.48,.36,1.48): box(x,-.02,1.2,.14 if x!=.36 else .11,.13,2.45,vert,.008)
    box(-.56,-.01,.33,1.75,.09,.66,vert,.006); box(-.56,-.07,.69,1.8,.2,.05,vert2,.01)
    for x in(-1.0,-.12): box(x,-.065,.33,.72,.03,.42,vert2,.012)
    box(-.56,-.0,2.36,1.75,.08,.1,vert,.006)
    for x in(.47,1.36): box(x,.0,1.2,.10,.06,2.35,vert2,.008)
    box(.915,.0,2.33,.86,.06,.14,vert2,.008); box(.915,.0,.27,.86,.06,.5,vert2,.008); box(.915,-.035,.27,.60,.02,.28,vert,.01)
    cyl(1.33,-.09,1.12,.014,.42,laiton)
    for z in(.95,1.29): cyl(1.33,-.055,z,.01,.07,laiton,(math.pi/2,0,0))
    # vitres
    g=bpy.data.materials.new('verre'); g.use_nodes=True; t=g.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputMaterial'); mx=t.nodes.new('ShaderNodeMixShader'); fr=t.nodes.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; tr=t.nodes.new('ShaderNodeBsdfTransparent'); gl=t.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03
    t.links.new(fr.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(gl.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    for x,ww,z,hh in((-.56,1.72,1.51,1.62),(.915,.82,1.39,1.76)):
        bpy.ops.mesh.primitive_plane_add(size=1,location=(x,.02,z),rotation=(math.pi/2,0,0)); q=bpy.context.object; q.scale=(ww,hh,1); q.data.materials.append(g)
    # intérieur
    mi=mat('mi','#C8A77C',.9,0,.2,(3,3,3),0,.12); box(0,3.0,1.6,4,.1,3.4,mi,0); box(-1.7,1.5,1.6,.1,3,3.4,mi,0); box(1.7,1.5,1.6,.1,3,3.4,mi,0); box(0,1.5,-.0,3.4,3,.06,bois,0); box(0,1.6,3.1,3.4,3,.06,mi,0)
    box(-.3,2.1,.52,2.4,.5,1.04,vert2,.01); box(-.3,2.1,1.06,2.5,.6,.05,bois)
    for z in(1.5,1.95):
        box(-.2,2.86,z,2.6,.24,.04,bois)
        for i in range(17): cc=random.choice(['#E9A93A','#C96F2B','#6E8F3A','#EDE3CC','#8C3B2A']); hh=random.uniform(.14,.27); cyl(-1.4+i*.15,2.84,z+.02+hh/2,random.uniform(.04,.062),hh,mat('p%d%f'%(i,z),cc,.35))
    for x in(-1.0,-.1): 
        cyl(x,1.0,2.62,.006,.9,noir); cyl(x,1.0,2.14,.17,.17,jaune if AP else noir,r2=.04); ball(x,1.0,2.06,.045,mat('am%f'%x,'#FFD08A',.5,0,0,(1,1,1),16 if AP else 1.2))
    for x in(-1.15,-.55,.05): box(x,.42,.78,.4,.4,.03,bois); cyl(x,.42,.39,.022,.78,noir)
    # plante à droite, applique
    pot=mat('pot','#B5653A',.8,0,.3,(8,8,8),0,.15); cyl(1.22,-.55,.17,.12,.34,pot,r2=.17); feu=[mat('f%d'%i,c,.55) for i,c in enumerate(['#5F7F45','#7C9A5A','#4A6B3B','#93AA72'])]; tronc=mat('tr','#6B563E',.9); cyl(1.22,-.55,.62,.014,.7,tronc,r2=.009)
    for i in range(520):
        th=random.random()*6.28; ph=math.acos(random.uniform(-1,1)); R=.27*random.random()**.4; bpy.ops.mesh.primitive_uv_sphere_add(radius=.028,segments=8,ring_count=5,location=(1.22+R*math.sin(ph)*math.cos(th),-.55+R*math.sin(ph)*math.sin(th),1.10+R*1.1*math.cos(ph))); q=bpy.context.object; q.scale=(1.25,.38,.12); q.rotation_euler=(random.random()*6,random.random()*6,random.random()*6); q.data.materials.append(random.choice(feu))
    # chevalet
    a=math.radians(-13); mx0,my0=-.74,-1.15
    def chev(x,y,z,sx,sy,sz,m): return box(x,y,z,sx,sy,sz,m,.006,(a,0,0))
    chev(mx0,my0,.55,.66,.035,1.02,bois); box(mx0,my0+.36,.5,.6,.03,1.0,bois,.006,(math.radians(16),0,0))
    nrm=Vector((0,-math.cos(a),-math.sin(a))); 
    pm=Vector((mx0,my0,.57))+nrm*.0195
    if AP: plan('menu',tuple(pm),.58,.87,mat('me','#ffffff',.6,tex='menu.png'),math.pi/2+a)
    else: plan('ardoise',tuple(pm),.58,.87,mat('ar','#26282A',.85,0,.2,(6,6,6),0,.35),math.pi/2+a)
    if AP:
        plan('affiche',(-.93,.008,1.52),.60,.848,mat('af','#ffffff',.55,tex='affiche.png')); plan('rond',(.915,.008,1.50),.40,.40,mat('ro','#ffffff',.5,tex='rond.png'))
        f=bpy.data.fonts.load(A+'/../fonts/Caprasimo-Regular.ttf'); k=bpy.data.curves.new('e','FONT'); k.body='Pois Chiche'; k.font=f; k.size=.47; k.align_x='CENTER'; k.align_y='CENTER'; e=bpy.data.objects.new('e',k); col.objects.link(e); e.rotation_euler=(math.pi/2,0,0); e.location=(-.0,-.125,2.705); bpy.context.view_layer.update()
        me=bpy.data.meshes.new_from_object(e.evaluated_get(bpy.context.evaluated_depsgraph_get())); n={}
        for ed in me.edges: pass
        cnt={}
        for p in me.polygons:
            for ek in p.edge_keys: cnt[ek]=cnt.get(ek,0)+1
        # arêtes du bord -> boucles
        co_=[tuple(round(c,5) for c in v.co) for v in me.vertices]; ce={}
        for (i,j),c in cnt.items(): ky=tuple(sorted((co_[i],co_[j]))); ce[ky]=ce.get(ky,0)+c
        for (p,q),c in ce.items():
            if c==1: n.setdefault(p,[]).append(q); n.setdefault(q,[]).append(p)
        vu=set()
        for s0 in list(n):
            if s0 in vu: continue
            lp=[s0]; vu.add(s0); cur=s0
            while True:
                nx=[q for q in n[cur] if q not in vu]
                if not nx: break
                cur=nx[0]; vu.add(cur); lp.append(cur)
            if len(lp)>5: SIGN.append([tuple(e.matrix_world@Vector(p)) for p in lp+[s0]])
        k.extrude=.018; k.bevel_depth=.003; k.materials.append(creme)
    else: plan('papier',(-.80,.008,1.45),.21,.297,mat('pa','#ffffff',.8,tex='papier.png'),math.pi/2,math.radians(5))
    bg.inputs[0].default_value=(.55,.66,.95,1); bg.inputs[1].default_value=.55 if AP else .75
    area((-3.6,-4.6,5.2),(0,0,1.4),1.0,430 if AP else 150,(1,.80,.58) if AP else (.86,.92,1)); area((3,-5,3.5),(0,0,1.6),3,110 if AP else 190,(.80,.88,1))
    area((-.5,1.3,2.9),(-.5,1.5,0),1.4,95 if AP else 10,(1,.72,.42)); 
    if AP: area((-.6,-.7,3.3),(-.2,0,2.6),.6,16,(1,.82,.55)); area((-.9,-.9,2.2),(-.93,0,1.5),.5,7,(1,.9,.75))
    if PLAN=='affiche': vise((-.25,-1.9,1.42),(-.80,0,1.46),.98,2.0)
    elif PLAN=='menu': vise((-1.20,-3.1,1.05),(-.70,my0,.62),1.02,2.4)
    else: vise((0,-9.2,1.75),(0,0,1.98),2.98)
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.transparent_max_bounces=12; r.resolution_x=W; r.resolution_y=H; r.filepath=OUT; r.threads_mode='FIXED'; r.threads=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=.42
if len(sys.argv)>6:
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); pj=lambda p:(lambda v:(round(v.x*1080,2),round((1-v.y)*1920,2)))(wv(sc,co,Vector(p)))
    json.dump({'plans':{k:[pj(p) for p in v] for k,v in GEO.items()},'enseigne':[[pj(p) for p in l] for l in SIGN]},open(sys.argv[6],'w'))
bpy.ops.render.render(write_still=True)
