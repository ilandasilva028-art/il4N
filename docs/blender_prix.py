import bpy, math, sys, time, random
a=sys.argv; OUT,W,H,SPP=a[1],int(a[2]),int(a[3]),int(a[4]); D='/tmp/claude-0/s/895820969657/scratchpad/bl/'
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; F=bpy.data.fonts.load(D+'archivo.ttf')
def mat(n,c,m=0,r=.5,**k):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=next(x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Metallic'].default_value=m; b.inputs['Roughness'].default_value=r
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
    return M,b
def txt(s,z,size,M,prof=.12,y=0):
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.font=F; c.size=size; c.extrude=prof; c.bevel_depth=.022; c.bevel_resolution=4; c.align_x='CENTER'; o=bpy.data.objects.new(s,c); o.location=(0,y,z); o.rotation_euler=(math.pi/2,0,0); c.materials.append(M); S.collection.objects.link(o); return o
or_,b=mat('or',(.83,.5,.2),1,.2); iv,_=mat('ivoire',(.8,.76,.68),.55,.24)
# rayures fines du métal
N=or_.node_tree; n=N.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=45; n.inputs['Detail'].default_value=8; r=N.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.17; r.inputs['To Max'].default_value=.25; N.links.new(n.outputs[0],r.inputs[0]); N.links.new(r.outputs[0],b.inputs['Roughness'])
txt('Votre flyer',3.85,1.0,iv,.1); txt('dès',2.95,.6,iv,.07); p=txt('21 €',.55,2.75,or_,.34); p.rotation_euler[2]=math.radians(-9)
# sol lunaire : relief réel, cratères
bpy.ops.mesh.primitive_grid_add(x_subdivisions=700,y_subdivisions=700,size=60,location=(0,18,0)); g=bpy.context.object; me=g.data; random.seed(4)
from mathutils import noise,Vector
C=[(random.uniform(-14,14),random.uniform(-9,30),.18+1.7*random.random()**5) for _ in range(260)]
import numpy as np
co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); x,y=co[:,0],co[:,1]+18; z=np.zeros(len(x))
for cx,cy,R in C:
    d=np.hypot(x-cx,y-cy)/R; z+=np.where(d<.9,-.24*R*(1-(d/.9)**2),0)+.1*R*np.clip(1-np.abs(d-1)/.4,0,1)
z=z*1.5-.55+np.array([.15*noise.fractal(Vector((q*.5,w*.5,0)),.8,2.1,8) for q,w in zip(x,y)]); z-=.011*np.clip(np.hypot(x,y-4)-5,0,None)**2; co[:,2]=z-.02*(z*0+1); me.vertices.foreach_set('co',co.ravel()); me.update()
for f in me.polygons: f.use_smooth=True
lu,_=mat('lune',(.03,.028,.027),0,1); me.materials.append(lu); L=lu.node_tree; q=L.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value=60; q.inputs['Detail'].default_value=12; u=L.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.9; u.inputs['Distance'].default_value=.12; L.links.new(q.outputs[0],u.inputs['Height']); L.links.new(u.outputs[0],next(k for k in L.nodes if k.type=='BSDF_PRINCIPLED').inputs['Normal'])
def aire(l,s,e,c,v):
    d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=s; d.color=c; o=bpy.data.objects.new('l',d); o.location=l; o.rotation_euler=(Vector(v)-Vector(l)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
aire((-5,-6,8),1.2,520,(1,.93,.84),(0,0,2)); aire((7,1.5,3),1,900,(1,.66,.34),(0,0,2)); aire((-7,2,4),1,500,(.7,.8,1),(0,0,2)); 
d=bpy.data.lights.new('s','SUN'); d.energy=9; d.angle=.012; d.color=(1,.8,.56); o=bpy.data.objects.new('s',d); o.rotation_euler=Vector((-.45,-1,-.32)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o)
aire((0,-16,9),9,1300,(1,.95,.88),(0,0,2)); aire((-9,-10,2),2.5,700,(.75,.84,1),(0,0,1.5))
# planète éclairée par la tranche, avec son air
bpy.ops.mesh.primitive_uv_sphere_add(segments=160,ring_count=90,radius=15,location=(7,62,19)); pl=bpy.context.object; bpy.ops.object.shade_smooth(); pm,pb=mat('planete',(.11,.085,.06),0,.9); G=pm.node_tree; k=G.nodes.new('ShaderNodeTexNoise'); k.inputs['Scale'].default_value=.22; k.inputs['Detail'].default_value=14; k.inputs['Distortion'].default_value=1.2; e=G.nodes.new('ShaderNodeValToRGB'); e.color_ramp.elements[0].position=.35; e.color_ramp.elements[0].color=(.035,.028,.024,1); e.color_ramp.elements[1].position=.68; e.color_ramp.elements[1].color=(.42,.3,.19,1); tc=G.nodes.new('ShaderNodeTexCoord'); G.links.new(tc.outputs['Object'],k.inputs['Vector']); G.links.new(k.outputs[0],e.inputs[0]); G.links.new(e.outputs[0],pb.inputs['Base Color']); pl.data.materials.append(pm)
sb=bpy.data.lights.new('sb','SPOT'); sb.energy=9e5; sb.shadow_soft_size=2; sb.spot_size=1.2; sb.color=(1,.82,.6); so=bpy.data.objects.new('sb',sb); so.location=(-46,84,48); so.rotation_euler=(Vector((7,62,19))-Vector(so.location)).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(so)
W_=bpy.data.worlds.new('w'); S.world=W_; W_.use_nodes=True; T=W_.node_tree; bg=next(k for k in T.nodes if k.type=='BACKGROUND'); v=T.nodes.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=170; ra=T.nodes.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.0; ra.color_ramp.elements[0].color=(3,2.7,2.3,1); ra.color_ramp.elements[1].position=.066; ra.color_ramp.elements[1].color=(.003,.0035,.006,1); T.links.new(v.outputs['Distance'],ra.inputs[0]); T.links.new(ra.outputs[0],bg.inputs[0])
c=bpy.data.cameras.new('c'); c.lens=50; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.dof.use_dof=True; c.dof.focus_distance=14.2; c.dof.aperture_fstop=.55; o=bpy.data.objects.new('c',c); o.location=(1.5,-14.2,1.35); o.rotation_euler=(Vector((0,0,2.2))-o.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(o); S.camera=o
R=S.render; R.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.denoiser='OPENIMAGEDENOISE'; R.resolution_x,R.resolution_y=W,H; R.resolution_percentage=100; R.threads_mode='FIXED'; R.threads=4; R.filepath=OUT; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'
R.use_persistent_data=True
if len(a)<=5: t=time.time(); bpy.ops.render.render(write_still=True); print('TEMPS',round(time.time()-t,1),'s'); sys.exit()
# séquence : le prix tombe, rebondit, la caméra tourne et avance
R.use_motion_blur=True; R.motion_blur_shutter=.5; N0=int(a[5]); S.frame_end=N0; cam=S.camera; R.fps=24
for f in range(-1,N0+2):
    q=f/24; k=min(1,max(0,(q-.55)/.32)); k=k**3; b=0 if q<.87 else .32*math.exp(-6*(q-.87))*abs(math.sin(11*(q-.87)))
    p.location.z=.55+7*(1-k)+b; p.rotation_euler=(math.pi/2,0,math.radians(-9-70*(1-k)+3*q)); p.keyframe_insert('location',frame=f); p.keyframe_insert('rotation_euler',frame=f)
    h=.32*math.cos(min(1,q/3)*math.pi)-.02; d=14.2-1.1*q/3; w=0 if q<.87 else .05*math.exp(-7*(q-.87))*math.sin(45*(q-.87))
    cam.location=(d*math.sin(h)*.75,-d*math.cos(h),1.35+.25*q); cam.rotation_euler=(Vector((0,0,2.2+w))-cam.location).to_track_quat('-Z','Y').to_euler(); cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
t=time.time()
import os
for f in range(N0):
    n=f'{OUT}_{f:03d}.png'
    if os.path.exists(n): continue
    S.frame_set(f); R.filepath=n; bpy.ops.render.render(write_still=True); print('IMAGE',f,round(time.time()-t),'s',flush=True)
print('FINI')
