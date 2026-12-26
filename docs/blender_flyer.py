# Plans forts du flyer en 3D réaliste (Blender/Cycles), 30 images par seconde.
# /home/user/blender-env/bin/python docs/blender_flyer.py accroche|prix SORTIE L H ECHANTILLONS 0,12,20|0-47
# accroche : le flyer trop plein se froisse et finit à la poubelle. prix : « 21 € » tombe devant le bon flyer (choc à l'image 28).
import bpy, math, sys, time, random
a=sys.argv; PLAN,OUT,W,H,SPP,IMAGES=a[1],a[2],int(a[3]),int(a[4]),int(a[5]),a[6]; D='/tmp/claude-0/s/895820969657/scratchpad/bl/'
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

from mathutils import geometry,Matrix
import os
R.use_persistent_data=True; R.use_motion_blur=True; R.motion_blur_shutter=.45; R.fps=30; cam=S.camera
_,ii=min((math.hypot(q,w),n) for n,(q,w) in enumerate(zip(x,y))); SOL=float(co[ii,2])
def papier(nom,img):
    M,b=mat(nom,(1,1,1),0,.6); b.inputs['Specular IOR Level'].default_value=.18; N=M.node_tree; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+img); g=N.nodes.new('ShaderNodeNewGeometry'); m=N.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; m.inputs['B'].default_value=(.5,.46,.39,1)
    N.links.new(g.outputs['Backfacing'],m.inputs['Factor']); N.links.new(t.outputs[0],m.inputs['A']); N.links.new(m.outputs['Result'],b.inputs['Base Color']); return M
lis=lambda q:(lambda u:u*u*(3-2*u))(min(1,max(0,q)))
class Feuille:
    """feuille de papier triangulée : à plat -> en boule, plis nets"""
    def __init__(f,w,h,M,seed,n=420):
        r=random.Random(seed); P2=[Vector((-1,-1)),Vector((1,-1)),Vector((1,1)),Vector((-1,1))]+[Vector((e,2*i/12-1)) for i in range(1,12) for e in(-1,1)]+[Vector((2*i/9-1,e)) for i in range(1,9) for e in(-1,1)]
        while len(P2)<n:
            c=max((Vector((r.uniform(-.97,.97),r.uniform(-.97,.97))) for _ in range(6)),key=lambda c:min((c-p).length_squared for p in P2)); P2.append(c)
        v,_,T,*_=geometry.delaunay_2d_cdt(P2,[],[],0,1e-6); f.v=v; f.plat=[Vector((p.x*w/2,0,p.y*h/2)) for p in v]; f.j=[Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))) for _ in v]; f.r=[r.random() for _ in v]
        me=bpy.data.meshes.new('f'); me.from_pydata(f.plat,[],[tuple(t) for t in T]); u=me.uv_layers.new()
        for l in me.loops: p=v[l.vertex_index]; u.data[l.index].uv=((p.x+1)/2,(p.y+1)/2)
        me.materials.append(M); f.o=bpy.data.objects.new('f',me); S.collection.objects.link(f.o); f.R=w*.31
        f.boule=[]
        for p,j,q in zip(v,f.j,f.r):
            d=min(1.25,math.hypot(p.x,p.y*1.0)); a=math.atan2(p.y,p.x); ph=d/1.25*2.75; rr=f.R*(.7+.38*q)*(1-.12*d); f.boule.append(Vector((rr*math.sin(ph)*math.cos(a),-rr*math.cos(ph),rr*math.sin(ph)*math.sin(a)))+j*f.R*.05)
    def pose(f,k):
        out=[]
        for p,A,B,j,q in zip(f.v,f.plat,f.boule,f.j,f.r):
            d=math.hypot(p.x,p.y)/1.42; e=lis(k*1.55-.55*(1-d)*.9-.1*q); c=A.lerp(B,e); out.append(c+j*f.R*.16*math.sin(math.pi*min(1,k*1.25))*(.4+.6*q)*(1-e*.6)+Vector((0,.05*math.sin(p.x*2.2)*(1-e),0)))
        return out
    def fige(f,k):
        for v,c in zip(f.o.data.vertices,f.pose(k)): v.co=c
    def anime(f,K,n):
        f.o.shape_key_add(name='b')
        fin=next(i for i in range(n) if K(i)>=1-1e-6)
        for i in range(fin+1):
            if i and abs(K(i)-K(i-1))<1e-6 and abs(K(i)-K(i+1))<1e-6: continue
            s=f.o.shape_key_add(name=str(i)); [setattr(d,'co',c) for d,c in zip(s.data,f.pose(K(i)))]
            for g,z in((i-1,0),(i,1),(i+1,1 if i==fin else 0)): s.value=z; s.keyframe_insert('value',frame=g)
        lineaire(f.o.data.shape_keys)
def lineaire(o):
    ac=o.animation_data.action
    for L in ac.layers:
        for st in L.strips:
            for cb in st.channelbags:
                for c in cb.fcurves:
                    for q in c.keyframe_points: q.interpolation='LINEAR'
def cle(o,f,l,r=None):
    o.location=l; o.keyframe_insert('location',frame=f)
    if r is not None: o.rotation_euler=r; o.keyframe_insert('rotation_euler',frame=f)
def vise(f,l,v,roulis=0): cam.location=l; m=(Vector(v)-Vector(l)).to_track_quat('-Z','Y').to_matrix()@Matrix.Rotation(roulis,3,'Z'); cam.rotation_euler=m.to_euler('XYZ',cam.rotation_euler); cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
def ressort(q,a,k,w): return 0 if q<0 else a*math.exp(-k*q)*math.sin(w*q)
if PLAN=='accroche':
    NB=60; M=papier('trop','trop.png'); FX=Feuille(3.3,4.61,M,3); FX.o.scale=(1,)*3
    # poubelle en métal cannelé
    rim=1.02; hb=1.95; n=144; V=[];F_=[]; prof=[(.0,.80),(.05,.84),(.14,.83),(.2,.80),(1.62,.95),(1.7,.99),(1.78,1.0),(1.84,.985),(1.92,1.03),(1.95,1.0),(1.9,.955),(.1,.76),(.08,0.001)]
    for zi,(z_,r_) in enumerate(prof):
        for i in range(n):
            t_=2*math.pi*i/n; c_=.03*math.cos(t_*24) if zi in(3,4) else 0; V.append(((r_+c_)*math.cos(t_),(r_+c_)*math.sin(t_),z_))
    for zi in range(len(prof)-1):
        for i in range(n): F_.append((zi*n+i,zi*n+(i+1)%n,(zi+1)*n+(i+1)%n,(zi+1)*n+i))
    mb=bpy.data.meshes.new('p'); mb.from_pydata(V,[],F_); [setattr(q,'use_smooth',True) for q in mb.polygons]; ac,ab=mat('acier',(.5,.47,.43),1,.24); mb.materials.append(ac); po=bpy.data.objects.new('p',mb); S.collection.objects.link(po); po.location=(0,0,SOL-.04)
    HB=SOL-.04+1.95
    pl2=papier('pap2','trop.png'); PIL=[]
    for i,(X_,Y_,Z_,s_) in enumerate([(-.33,-.24,.0,.52),(.35,-.2,-.02,.5),(.04,.37,.06,.54),(-.36,.22,.0,.46),(.37,.26,-.04,.46),(.0,-.05,-.3,.66)]):
        b=Feuille(3.0,4.19,pl2,20+i,300); b.fige(1); b.o.scale=(s_,)*3; b.o.location=(X_,Y_,HB+Z_); b.o.rotation_euler=(i*1.3,i*2.1,i*.7); PIL.append(b)
    for i,(X_,Y_,s_) in enumerate([(-1.95,-1.5,.62),(2.0,.4,.6),(1.55,-2.6,.55)]):
        b=Feuille(3.0,4.19,pl2,40+i,300); b.fige(1); b.o.scale=(s_,)*3; q_=min(range(len(x)),key=lambda n_:(x[n_]-X_)**2+(y[n_]-Y_)**2); b.o.location=(X_,Y_,float(co[q_,2])+.93*s_*.6); b.o.rotation_euler=(i*1.9+1,i*.8,i*2.2)
    FR=lambda f:lis((f-11)/15)
    FX.anime(FR,NB)
    CH,CO=25,34.5; Z0=HB+2.5; Z1=HB+.52
    for f in range(-1,NB+2):
        q=f/30; e=FR(f); u=max(0,(f-CH)/(CO-CH)); z_=Z0+.22*lis((f-11)/14) if u<=0 else Z0+.22-(Z0+.22-Z1)*min(1,u)**2; r=(f-CO)/30
        if r>0: z_=Z1+.62*max(0,(1-((r-.17)/.17)**2)) if r<.34 else Z1+.12*max(0,1-((r-.43)/.09)**2) if r<.52 else Z1
        tw=max(0,f-14)*.075 if f<CO else (CO-14)*.075+min(r,.5)*2.4
        cle(FX.o,f,(.1*math.sin(q*2)*(1-e)+(.12*min(1,max(0,r)*3)),-.35*e-.25*(1-e),z_),(math.radians(-4+3*math.sin(q*3))*(1-e)+tw*.8,math.radians(3*math.sin(q*2.4+1))+tw*.5,math.radians(-13+9*q)*(1-e)+tw*.4)); s_=1-.36*lis((f-14)/20); FX.o.scale=(s_,)*3; FX.o.keyframe_insert('scale',frame=f)
        po.rotation_euler=(ressort(r,.05,7,38),ressort(r,.035,6,31),0); po.keyframe_insert('rotation_euler',frame=f)
        for i,b in enumerate(PIL):
            if f==-1: b.l=b.o.location.copy()
            cle(b.o,f,b.l+Vector((0,0,-.07*(1-math.exp(-9*max(0,r)))+abs(ressort(r,.13,8,16+i)))))
        d=14.0-1.7*lis(f/38)-.5*q; h=-.2+.26*lis(f/50); w_=ressort(r,.06,8,46)
        vise(f,(d*math.sin(h),-d*math.cos(h),2.1+1.5*lis((f-18)/22)),(0,0,2.75-.35*lis((f-16)/20)+w_),.02*math.sin(q*2))
    foc=lambda:None
else:
    aire((-3,-17,1.5),7,1150,(1,.86,.66),(0,-1,.5)); aire((5,-13,7),4,900,(1,.93,.82),(0,-1,.5)); b=next(k for k in or_.node_tree.nodes if k.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(1,.62,.24,1); b.inputs['Emission Color'].default_value=(1,.5,.14,1); b.inputs['Emission Strength'].default_value=.16
    NB=66; ga=bpy.data.meshes.new('g'); lw,lh,ep=1.325,1.85,.05
    import bmesh
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(2*lw,2*ep,2*lh),verts=bm.verts); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.025,segments=3,affect='EDGES'); bm.to_mesh(ga); bm.free(); u=ga.uv_layers.new()
    for l in ga.loops: c_=ga.vertices[l.vertex_index].co; u.data[l.index].uv=(c_.x/2/lw+.5,c_.z/2/lh+.5)
    bo,_=mat('bord',(.05,.05,.06),.6,.3); ga.materials.append(bo); ga.materials.append(papier('fini','fini.png'))
    for q in ga.polygons: q.material_index=1 if q.normal.y<-.9 else 0
    fl=bpy.data.objects.new('g',ga); S.collection.objects.link(fl)
    p=txt('21 €',0,2.22,or_,.3); de=txt('dès',1.0,.62,iv,.07,-.6); de.location.x=-1.8
    CH=28; Z1=SOL+.42; po=[]
    pm2,_=mat('grain',(.35,.27,.18),.2,.6); rnd=random.Random(5); mg=bpy.data.meshes.new('gr'); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); bm.to_mesh(mg); bm.free(); mg.materials.append(pm2)
    for i in range(150): o=bpy.data.objects.new('gr',mg); S.collection.objects.link(o); an=rnd.uniform(0,6.283); v_=rnd.uniform(1.2,4.5); po.append((o,Vector((rnd.uniform(-2.2,2.2),-.6+.3*math.sin(an),SOL)),Vector((v_*.7*math.cos(an),v_*.6*math.sin(an),rnd.uniform(1.5,5.2))),rnd.uniform(.012,.045)))
    for f in range(-1,NB+2):
        q=f/30; r=(f-CH)/30; k=min(1,max(0,(f-15)/(CH-15)))**2.2
        h=.24*math.cos(min(1,q/2.1)*math.pi)-.02; z_=Z1+7.5*(1-k)+(abs(ressort(r,.42,6.5,11)) if r>0 else 0)
        cle(p,f,(0,-1.1,z_),(math.pi/2+(ressort(r,.05,7,24)),0,-.05+.8*h-math.radians(60*(1-k))))
        cle(fl,f,(.35,.9,2.72+.05*math.sin(q*2.2)+ressort(r,.16,5,15)),(ressort(r,-.10,5,13)-.03,math.radians(1.5*math.sin(q*2)),math.radians(-15+13*lis(f/40)+3*math.sin(q*1.7))))
        de.location.z=1.0+ressort(r,.12,7,20); de.keyframe_insert('location',frame=f)
        for o,l,v_,s_ in po:
            t_=max(0,r); o.location=l+v_*t_*.9+Vector((0,0,-3.2*t_*t_)); o.scale=(s_ if r>0 and o.location.z>SOL-.2 else 0.0001,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
        h=.24*math.cos(min(1,q/2.1)*math.pi)-.02; d=14.3-.7*q/2
        vise(f,(d*math.sin(h)*.8,-d*math.cos(h),1.55+.35*q),(0,0,1.5+ressort(r,.08,8,46)),.012*math.sin(q*2.5))
L=[int(q) for q in IMAGES.split(',')] if '-' not in IMAGES else list(range(int(IMAGES.split('-')[0]),int(IMAGES.split('-')[1])+1)); S.frame_start,S.frame_end=-1,NB; t=time.time()
for f in L:
    n=f'{OUT}_{f:03d}.png'
    if os.path.exists(n): continue
    S.frame_set(f); cam.data.dof.focus_distance=(cam.matrix_world.translation-Vector((0,-.3,2.5))).length; R.filepath=n; bpy.ops.render.render(write_still=True); print('IMAGE',f,round(time.time()-t),'s',flush=True)
print('FINI')
