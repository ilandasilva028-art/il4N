import bpy, math, random, sys
from mathutils import Vector
W,H,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; col=sc.collection
def lin(h): 
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def mat(n,c,rough=.5,metal=0,bump=0,scale=(8,8,8),emit=0,var=.0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links
    b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=lin(c); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=lin(c); b.inputs['Emission Strength'].default_value=emit
    if bump or var:
        tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale
        no=N.new('ShaderNodeTexNoise'); no.inputs['Detail'].default_value=9; no.inputs['Scale'].default_value=4
        L.new(tc.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],no.inputs['Vector'])
        bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004
        L.new(no.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        if var:
            r=N.new('ShaderNodeValToRGB'); a=lin(c); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=tuple(x*(1-var) for x in a[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in a[:3])+(1,)
            L.new(no.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    return m
def box(x,y,z,sx,sy,sz,m,bev=.006,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z)); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,scale=True)
    o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=4; bpy.ops.object.shade_smooth()
    if parent: o.parent=parent
    return o
green=mat('g','#1F5A47',.38,0,.35,(40,40,2.2),0,.18,.25); wall=mat('w','#22253A',.9,0,1.0,(9,9,9),0,.25)
brass=mat('br','#D9A441',.22,1); cream=mat('c','#FBF6EA',.5,0,.12,(30,30,30)); red=mat('r','#F0321E',.35,0,0,(1,1,1),0,0,.3)
wood=mat('wo','#7A4A26',.55,0,.4,(2,30,30),0,.35); floor=mat('f','#4A2C18',.5,0,.2,(20,2,2),0,.3); rope=mat('ro','#CDB58A',.9)
# mur extérieur autour de la porte
box(0,.06,2.4,4,.12,1.6,wall,0); box(-1.55,.06,.3,2,.12,2.6,wall,0); box(1.55,.06,.3,2,.12,2.6,wall,0)
# encadrement et battant
box(0,-.02,1.625,1.10,.12,.09,green); box(0,-.05,1.685,1.18,.17,.035,green)
for s in(-1,1): box(s*.515,-.02,.6,.075,.12,2.0,green)
for s in(-1,1): box(s*.425,.0,.6,.10,.05,1.98,green)
box(0,0,1.535,.76,.05,.085,green); box(0,0,.10,.76,.05,.44,green); box(0,-.03,.17,.60,.02,.18,green,.01)
for s in(-1,1): box(s*.372,-.018,.92,.012,.03,1.16,green,.003)
# poignée
bpy.ops.mesh.primitive_cylinder_add(radius=.013,depth=.30,location=(.425,-.085,.72),vertices=48); bpy.context.object.data.materials.append(brass); bpy.ops.object.shade_smooth()
for z in(.59,.85):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.02,location=(.425,-.085,z)); bpy.context.object.data.materials.append(brass); bpy.ops.object.shade_smooth()
    box(.425,-.05,z,.018,.07,.018,brass,.004)
# vitre avec givre sur les bords
g=bpy.data.materials.new('v'); g.use_nodes=True; t=g.node_tree; N=t.nodes; L=t.links; N.clear()
o=N.new('ShaderNodeOutputMaterial'); tr=N.new('ShaderNodeBsdfTransparent'); gl=N.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03
fr=N.new('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45; mx=N.new('ShaderNodeMixShader'); L.new(fr.outputs[0],mx.inputs[0]); L.new(tr.outputs[0],mx.inputs[1]); L.new(gl.outputs[0],mx.inputs[2])
df=N.new('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.75,.85,1,1); m2=N.new('ShaderNodeMixShader')
tc=N.new('ShaderNodeTexCoord'); sp=N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'],sp.inputs[0])
def M(op,a,b=None):
    n=N.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((a,b)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: L.new(v,n.inputs[i])
    return n.outputs[0]
ex=M('MULTIPLY',M('ABSOLUTE',M('SUBTRACT',sp.outputs[0],.5)),2.); ez=M('SUBTRACT',1.,sp.outputs[2])
no=N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=14; no.inputs['Detail'].default_value=12; L.new(tc.outputs['Object'],no.inputs['Vector'])
e=M('MAXIMUM',M('POWER',ex,7.),M('POWER',ez,5.)); fz=M('MINIMUM',M('MULTIPLY',e,M('MULTIPLY',no.outputs[0],1.1)),.75)
L.new(fz,m2.inputs[0]); L.new(mx.outputs[0],m2.inputs[1]); L.new(df.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],o.inputs[0])
box(0,.005,.92,.76,.006,1.16,g,0)
# intérieur du magasin
wi=mat('wi','#B98A58',.9,0,.3,(6,6,6),0,.12)
box(0,2.6,1,4,.05,3.2,wi,0); box(0,1.4,-.32,4,2.5,.05,floor,0); box(-1.5,1.4,1,.05,2.5,3.2,wi,0); box(1.5,1.4,1,.05,2.5,3.2,wi,0)
cols=['#C9502E','#E8D9B8','#3F6B54','#D7A04A','#8C3B2A','#F1EBDD','#51607A']; ms=[mat('o%d'%i,c,.35) for i,c in enumerate(cols)]
for z in(.35,.78,1.21,1.62):
    box(0,2.3,z,2.6,.34,.035,wood)
    x=-1.2
    while x<1.2:
        w=random.uniform(.06,.13); h=random.uniform(.12,.30)
        if random.random()<.55:
            bpy.ops.mesh.primitive_cylinder_add(radius=w/2,depth=h,location=(x+w/2,2.25,z+.018+h/2)); q=bpy.context.object; q.data.materials.append(random.choice(ms)); bpy.ops.object.shade_smooth()
        else: box(x+w/2,2.25,z+.018+h/2,w,.12,h,random.choice(ms))
        x+=w+random.uniform(.015,.06)
box(.25,1.5,.12,1.5,.5,.85,wood); box(.25,1.5,.56,1.6,.58,.04,cream)
bulb=mat('bu','#FFC070',.5,0,0,(1,1,1),22)
for i in range(17):
    x=-1.2+i*.15; z=1.36+.10*math.cos(x*5); bpy.ops.mesh.primitive_uv_sphere_add(radius=.011,location=(x,1.9,z)); bpy.context.object.data.materials.append(bulb)
# panneau FERMÉ
P=bpy.data.objects.new('pan',None); col.objects.link(P); P.location=(0,-.075,1.36); P.rotation_euler=(0,0,0)
def plate(w,h,d,r,m,y,z):
    b=box(0,y,z,w,d,h,m,0,P); b.modifiers.clear()
    c=bpy.data.curves.new('p','CURVE'); bpy.data.objects.remove(b); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=d/2; c.bevel_depth=.004; c.bevel_resolution=4
    s=c.splines.new('POLY'); pts=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(13): a=math.radians(a0+k*7.5); pts.append((cx+r*math.cos(a),cz+r*math.sin(a)))
    s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(q[0],q[1],0,1)
    s.use_cyclic_u=True; ob=bpy.data.objects.new('p',c); col.objects.link(ob); c.materials.append(m); ob.rotation_euler=(math.pi/2,0,0); ob.location=(0,y,z); ob.parent=P; return ob
Z=-.27
plate(.74,.32,.012,.03,cream,0,Z); plate(.695,.275,.003,.022,red,-.0095,Z); plate(.67,.25,.003,.014,cream,-.0125,Z)
c=bpy.data.curves.new('t','FONT'); c.body='FERMÉ'; c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-Black.otf'); c.size=.225; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.006; c.bevel_depth=.0015; c.bevel_resolution=3; c.space_character=.97
to=bpy.data.objects.new('t',c); col.objects.link(to); c.materials.append(red); to.rotation_euler=(math.pi/2,0,0); to.parent=P; to.location=(0,-.022,Z-.01)
for s in(-1,1):
    k=bpy.data.curves.new('f','CURVE'); k.dimensions='3D'; k.bevel_depth=.0045; k.bevel_resolution=4; q=k.splines.new('POLY'); q.points.add(1); q.points[0].co=(0,-.002,.0,1); q.points[1].co=(s*.25,-.002,Z+.135,1); ob=bpy.data.objects.new('f',k); col.objects.link(ob); k.materials.append(rope); ob.parent=P
    bpy.ops.mesh.primitive_torus_add(major_radius=.011,minor_radius=.003,location=(s*.25,-.012,Z+.13),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(brass); bpy.context.object.parent=P
bpy.ops.mesh.primitive_uv_sphere_add(radius=.018,location=(0,-.075,1.36)); bpy.context.object.data.materials.append(brass); bpy.ops.object.shade_smooth()
# neige posée et neige qui tombe
snow=mat('s','#F4F8FF',.7,0,.5,(20,20,20))
for i in range(60):
    x=random.uniform(-.57,.57); bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.018,.036),location=(x,random.uniform(-.12,-.03),1.703)); q=bpy.context.object; q.scale=(1.7,1,.5); q.data.materials.append(snow); bpy.ops.object.shade_smooth()
fl=mat('fl','#FFFFFF',.8,0,0,(1,1,1),.5)
for i in range(120):
    y=random.uniform(-2.6,-.25); k=(4+y)/4; bpy.ops.mesh.primitive_uv_sphere_add(radius=random.uniform(.0025,.006),location=(random.uniform(-.75,.75)*k,y,1.15+random.uniform(-1.1,1.1)*k),segments=10,ring_count=6); bpy.context.object.data.materials.append(fl)
def area(loc,to,size,e,c):
    l=bpy.data.lights.new('l','AREA'); l.size=size; l.energy=e; l.color=c; ob=bpy.data.objects.new('l',l); col.objects.link(ob); ob.location=loc; ob.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-1.6,-2.2,2.9),(0,0,1.1),.7,42,(.80,.88,1)); area((.9,-1.3,2.3),(0,0,1.1),.25,24,(1,.84,.62)); area((0,1.5,2.5),(0,1.9,.6),1.0,62,(1,.66,.34)); area((0,.5,2.2),(0,2.3,1),.5,20,(1,.7,.4))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.07,1); w.node_tree.nodes['Background'].inputs[1].default_value=.8
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); col.objects.link(co); sc.camera=co; co.location=(-.38,-4,1.2); co.rotation_euler=(Vector((0,0,1.155))-co.location).to_track_quat('-Z','Y').to_euler()
cam.sensor_fit='HORIZONTAL'; cam.lens=36*4/1.3; cam.dof.use_dof=True; cam.dof.focus_distance=(Vector((0,-.09,1.1))-co.location).length; cam.dof.aperture_fstop=1.6
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; r.resolution_x=W; r.resolution_y=H; r.filepath=OUT; r.threads_mode='FIXED'; r.threads=4
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35
MODE=sys.argv[5]
kids=set(P.children_recursive)|{o for o in bpy.data.objects if o.type=='MESH' and (o.location-Vector((0,-.075,1.36))).length<.001}
if MODE=='panneau':
    for l in bpy.data.lights: l.energy*=2.1
    r.film_transparent=True; cam.dof.use_dof=False
for o in bpy.data.objects:
    if o.type in('LIGHT','CAMERA','EMPTY'): continue
    fl_=bool(o.data.materials) and o.data.materials[0].name=='fl'
    o.hide_render = fl_ or ((o in kids) if MODE=='decor' else (o not in kids))
from bpy_extras.object_utils import world_to_camera_view as wv
bpy.context.view_layer.update(); v=wv(sc,co,P.location); print('PIVOT',v.x*W,(1-v.y)*H)
bpy.ops.render.render(write_still=True)
