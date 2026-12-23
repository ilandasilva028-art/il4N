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
