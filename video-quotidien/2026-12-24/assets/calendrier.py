import bpy, math, random, sys, json, os
from mathutils import Vector
PLAN,W,H,SPP,OUT=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
A=os.path.dirname(os.path.abspath(__file__)); random.seed(11)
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
# Calendrier de l'avent « maison » (24/12). usage : calendrier.py ferme|ouvert W H SPP SORTIE
# 1 px de l'image 1080×1920 = 1 mm sur la façade (plan y=0) : les battants sont ensuite animés dans film.js.
X=lambda p:(p-540)/1000
Z=lambda p:(960-p)/1000
OUV=PLAN=='ouvert'; PORTES=[(c,r) for r in (670,880,1090) for c in (110,510)]
rouge=mat('r','#A81F2B',.55,0,.35,(3,40,3),0,.16); creme=mat('c','#F6EBD6',.6,0,.2,(20,20,20)); neige=mat('n','#F4F8FF',.75,0,.5,(6,6,6)); toit=mat('t','#5A2A22',.7,0,.4,(20,4,4),0,.2)
vert=mat('v','#1F5B43',.6,0,.5,(30,30,30),0,.3); bois=mat('b','#8A5A34',.6,0,.5,(3,30,3),0,.25); laiton=mat('l','#E9B44C',.25,.9); fond=mat('f','#FFF3DA',.8,0,0,(8,8,8),.55 if OUV else 0)
def pan(x0,x1,y0,y1,m,d=.16,y=.0,bev=.003): return box((X(x0)+X(x1))/2,y+d/2,(Z(y0)+Z(y1))/2,abs(X(x1)-X(x0)),d,abs(Z(y0)-Z(y1)),m,bev)
# façade percée : montants et traverses
for a,b in((40,110),(490,510),(890,960)): pan(a,b,640,1300,rouge)
for a,b in((640,670),(850,880),(1060,1090),(1270,1400)): pan(41,959,a,b,rouge,.158,.001)
pan(40,960,640,1400,fond,.02,.12)
for c,r in PORTES:      # cadre crème en relief autour de chaque fenêtre
    for a,b,p,q in((c-12,c,r-12,r+192),(c+380,c+392,r-12,r+192),(c,c+380,r-12,r),(c,c+380,r+180,r+192)): pan(a,b,p,q,creme,.02,-.014,.004)
    if not OUV:
        pan(c+3,c+377,r+3,r+177,vert,.014,-.004,.004)
        for a,b,p,q in((c+16,c+364,r+14,r+22),(c+16,c+364,r+158,r+166),(c+16,c+24,r+14,r+166),(c+356,c+364,r+14,r+166)): pan(a,b,p,q,creme,.006,-.008,.002)
        ball(X(c+(345 if c<300 else 35)),-.016,Z(r+90),.011,laiton)
    pan(c-18,c+398,r+192,r+204,neige,.05,-.04,.006)
# pignon
import bmesh
me=bpy.data.meshes.new('pig'); bm=bmesh.new(); pts=[(X(40),Z(642)),(X(960),Z(642)),(X(500),Z(415))]
f0=[bm.verts.new((x,0,z)) for x,z in pts]; f1=[bm.verts.new((x,.16,z)) for x,z in pts]; bm.faces.new(f0); bm.faces.new(f1[::-1])
for i in range(3): bm.faces.new((f0[i],f1[i],f1[(i+1)%3],f0[(i+1)%3]))
bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); o=bpy.data.objects.new('pig',me); col.objects.link(o); me.materials.append(rouge)
cyl(X(500),-.004,Z(548),.062,.02,creme,(math.pi/2,0,0),64); cyl(X(500),-.010,Z(548),.050,.02,mat('oe','#FFD98C',.4,emit=2.2 if OUV else 1.1),(math.pi/2,0,0),64)
for r in(0,math.pi/2): box(X(500),-.022,Z(548),.1,.006,.008,creme,.001,(0,r,0))
# toit + neige en vagues
L=math.hypot(.54,.267); an=math.atan2(.267,.54)
for s in(-1,1):
    cx=X(500)+s*.27; cz=Z(398)-.133; box(cx,.06,cz,L+.03,.30,.03,toit,.006,(0,s*an,0))
    for k in range(19):
        t=(k+.3)/19; ball(X(500)+s*.54*t,-.03+.05*random.random(),Z(398)-.267*t+.022,.045+.016*random.random(),neige,(1.25,2.6,.62))
    for k in range(13):     # guirlande lumineuse
        t=(k+.6)/13; c=('#FFB43A','#FF5648','#7FE0FF','#FFF0B8')[k%4]; ball(X(500)+s*.53*t,-.115,Z(398)-.267*t-.036-.010*math.sin(k*1.3),.0105,mat('g%d%d'%(s,k),c,.3,emit=3.5))
box(X(745),.10,Z(430),.09,.09,.17,mat('ch','#8E3B30',.8,0,.6,(20,20,20),0,.25),.004); box(X(745),.10,Z(342),.115,.115,.028,neige,.012)
# sol enneigé et sapins
for x,y,z,r,s in((0,.2,-1.02,.62,(2.6,1.6,1)),(-.62,-.15,-.92,.44,(1.3,.8,.98)),(.66,-.2,-.95,.46,(1.3,.8,1)),(.05,-.45,-1.42,.75,(1.8,.7,1))): ball(x,y,z,r,neige,s)
def sapin(x,y,z,h):
    cyl(x,y,z+.04,.018,.1,bois)
    for k in range(6):
        t=k/6; zz=z+.07+h*t; rr=.17*h/.5*(1-t)+.018
        for q in range(16): a=q/16*2*math.pi+k*.3; ball(x+math.cos(a)*rr*.62,y+math.sin(a)*rr*.62,zz-.01,rr*.42,vert,(1,1,.62))
        cyl(x,y,zz+.03,rr*.8,.12*h/.5,vert,r2=.01)
        for q in range(6): a=random.random()*6.28; ball(x+math.cos(a)*rr*.8,y+math.sin(a)*rr*.8,zz+.028,rr*.26,neige,(1.2,1.2,.5))
    ball(x,y,z+h+.10,.02,mat('et','#FFD060',.3,emit=3))
sapin(-.47,-.16,-.60,.36); sapin(.50,-.18,-.60,.48); sapin(.36,-.24,-.62,.22)
bg.inputs[0].default_value=lin('#8FA9DA'); bg.inputs[1].default_value=.42
area((-1.6,-3,2.4),(0,0,0),1.2,95,(1,.80,.58)); area((2.2,-2.2,.6),(0,0,0),1.6,28,(.60,.74,1)); area((0,1.6,1.6),(0,0,.4),1,26,(.7,.8,1))
if OUV:
    for c,r in PORTES: area((X(c+190),.03,Z(r+14)),(X(c+190),.1,Z(r+180)),.12,.55,(1,.82,.5))
co.location=(0,-6,0); co.rotation_euler=(math.pi/2,0,0); cam.lens=36*6/1.08
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.render.film_transparent=True; sc.render.resolution_x,sc.render.resolution_y=W,H; sc.render.image_settings.color_mode='RGBA'
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.45; sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
