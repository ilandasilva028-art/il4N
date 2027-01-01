# scene.py SORTIE L H SPP images : livre animé sur un téléphone
import bpy,bmesh,math,sys,os,time,json,random
from mathutils import Vector
OUT,W,H,SPP,Q=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; D=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); import addon_utils; addon_utils.enable('cycles'); S=bpy.context.scene; C=S.collection
T=json.load(open(D+'temps.json')); tm=lambda i:T[i][1]
lin=lambda h:tuple((lambda v:v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def mat(n,c,r,**k):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=next(x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=r
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
    return M,b
def img(M,b,f,sock='Base Color',nc=False,alpha=False):
    N=M.node_tree; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+f)
    if nc: t.image.colorspace_settings.name='Non-Color'
    if sock: N.links.new(t.outputs[0],b.inputs[sock])
    if alpha: N.links.new(t.outputs[1],b.inputs['Alpha'])
    return N,t
def ob(n,m,l=(0,0,0)): o=bpy.data.objects.new(n,m); C.objects.link(o); o.location=l; return o
tranche,_=mat('tranche','#f3ecdf',.9)
def grain(M,b):
    N=M.node_tree; n=N.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=6; u=N.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=.10; u.inputs['Distance'].default_value=.05; c=N.nodes.new('ShaderNodeTexCoord'); N.links.new(c.outputs['Object'],n.inputs['Vector']); N.links.new(n.outputs[0],u.inputs['Height']); N.links.new(u.outputs[0],b.inputs['Normal'])
def carte(n,w,h,tex,ep=.07,pts=None,alpha=False,rough=.82,coul='#ffffff',dos=None):
    """carte debout : charnière en bas (z=0), face vers -y, textures sur toute la carte"""
    pts=pts or [(-w/2,0),(w/2,0),(w/2,h),(-w/2,h)]; v=[(x,-ep/2,z) for x,z in pts]+[(x,ep/2,z) for x,z in pts]; k=len(pts); f=[tuple(range(k)),tuple(range(2*k-1,k-1,-1))]+[(i,i+k,(i+1)%k+k,(i+1)%k) for i in range(k)]
    me=bpy.data.meshes.new(n); me.from_pydata(v,[],f if not alpha else f[:1]); u=me.uv_layers.new()
    for p in me.polygons:
        for l in p.loop_indices: q=me.vertices[me.loops[l].vertex_index].co; u.data[l].uv=(q.x/w+.5,q.z/h)
    M,b=mat(n,coul,rough); 
    if tex: img(M,b,tex,alpha=alpha)
    grain(M,b); me.materials.append(M); me.materials.append(tranche if dos in(None,2) else dos)
    for p in me.polygons: p.material_index=0 if p.index==0 or (p.index==1 and dos==2) else 1
    return ob(n,me)
# table en noyer
bois,b=mat('bois','#ffffff',.5); N,t=img(bois,b,'dl/w_diff.jpg',None); hs=N.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=.85; hs.inputs['Value'].default_value=1.25; N.links.new(t.outputs[0],hs.inputs['Color']); N.links.new(hs.outputs[0],b.inputs['Base Color']); img(bois,b,'dl/w_rough.jpg','Roughness',True)
m=bpy.data.meshes.new('ta'); P=((-60,-60),(60,-60),(60,60),(-60,60)); m.from_pydata([(x,y,-.47) for x,y in P],[],[(0,1,2,3)]); u=m.uv_layers.new()
for i,(x,y) in enumerate(P): u.data[i].uv=(y/40,x/40)
m.materials.append(bois); ob('table',m)
# téléphone
def dalle(w,h,z0,z1,r,M,bev):
    bm=bmesh.new(); pts=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(13): a=math.radians(a0+k*7.5); pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    f=bm.faces.new([bm.verts.new((x,y,z0)) for x,y in pts]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(0,0,z1-z0)); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bev: bmesh.ops.bevel(bm,geom=[x for x in bm.edges if abs(x.verts[0].co.z-x.verts[1].co.z)<.01],offset=bev,segments=3,affect='EDGES')
    me=bpy.data.meshes.new('d'); bm.to_mesh(me); me.materials.append(M); [setattr(p,'use_smooth',True) for p in me.polygons]; return ob('d',me)
metal,_=mat('metal','#3a3f45',.3,Metallic=1.); verre,_=mat('verre','#07080a',.12)
dalle(7.7,15.7,-.45,-.03,.95,metal,.12); dalle(7.5,15.5,-.1,-.012,.85,verre,.03)
EM,b=mat('ecran','#ffffff',.5); N,tx=img(EM,b,'t/ecran.png'); N.links.new(tx.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.25
def bascule(sock,cl):
    for t,v in cl: sock.default_value=v; sock.keyframe_insert('default_value',frame=t*30)
me=dalle(7,15,-.02,0,.6,EM,0).data; u=me.uv_layers.new()
for p in me.polygons:
    for l in p.loop_indices: q=me.vertices[me.loops[l].vertex_index].co; u.data[l].uv=(q.x/7+.5,q.y/15+.5)
# boutique
fac=carte('facade',7,5.8,'t/facade.png',.12); fac.location=(0,.9,.06)
sto=carte('store',7,2.0,'t/store.png',.05,dos=2); sto.parent=fac; sto.location=(0,-.10,2.80)
va=carte('val',7,.45,'t/val.png',alpha=True); va.parent=sto; va.location=(0,0,2.0)
# store : sa carte monte de la charnière ; retournée, elle pend contre la façade
CA=[carte(f'c{i}',2.2,3.06,f't/c{i}.png',alpha=True) for i in range(3)]; EP=[carte(f'e{i}',1.9,1.115,f't/e{i}.png',.08) for i in range(3)]
for i in range(3): CA[i].location=((i-1)*2.3,-4.5,.05+.0*i); EP[i].location=((i-1)*2.3,-5.75,.05)
# village
MA=json.load(open(D+'maisons.json')); VI=[]
for k,(i,x,y) in enumerate(((0,-7.4,3.6),(1,7.1,3.0),(2,-3.6,9.2),(3,1.2,9.6),(4,5.6,9.0))):
    w,h=MA[i]['w'],MA[i]['h']; g=.9+.25*(i%2); pts=[(-w/2,0),(w/2,0),(w/2,h-g),(0,h),(-w/2,h-g)] if i!=3 else [(-w/2,0),(w/2,0),(w/2,h-.7),(-w/2,h)]
    o=carte(f'm{k}',w,h,f't/m{i}.png',.12,pts); o.location=(x,y,-.40); VI.append(o)
    # toit : bande de tuiles devant
    import itertools
    for (x0,z0),(x1,z1) in zip(pts[2:],pts[3:]):
        L=math.hypot(x1-x0,z1-z0); r=carte(f't{k}',L+.5,.34,None,.34,coul='#b9573a'); r.parent=o; r.location=((x0+x1)/2,0,(z0+z1)/2-.1); r.rotation_euler=(0,-math.atan2(z1-z0,x1-x0),0)
random.seed(4)
def crete(w,h,a): return [(-w/2,0),(w/2,0)]+[(w/2-w*k/40,h*a(1-k/40)) for k in range(41)]
v1=carte('ventoux',64,11,None,.2,crete(64,11,lambda u:.20+.80*math.exp(-((u-.44)/.17)**2)+.05*math.sin(u*31)+.03*math.sin(u*67)),coul='#6f8fae'); v1.location=(0,24,-.45)
nei=carte('neige',64,11,None,.2,[(x,z) for x,z in crete(64,11,lambda u:.20+.80*math.exp(-((u-.44)/.17)**2)+.05*math.sin(u*31)+.03*math.sin(u*67)) if z>9.3]+[(-7.2+k*1.0,8.9+(.6 if k%2 else 0)) for k in range(8)],coul='#f5f3ee'); nei.parent=v1; nei.location=(0,-.25,0)
v2=carte('colline',64,7,None,.2,crete(64,7,lambda u:.62+.22*math.sin(u*9+1)+.10*math.sin(u*23)),coul='#56755a'); v2.location=(0,17,-.45)
ciel,b=mat('ciel','#9cc7dc',1); b.inputs['Emission Color'].default_value=(*lin('#9cc7dc'),1); b.inputs['Emission Strength'].default_value=.38
me=bpy.data.meshes.new('ci'); me.from_pydata([(-70,40,-1),(70,40,-1),(70,40,70),(-70,40,70)],[],[(0,1,2,3)]); me.materials.append(ciel); ob('ciel',me)
# ardoises
noir,_=mat('noir','#1d2b2a',.7)
def ard(n,tex,w): o=carte(n,w,w*.6143,tex,.16,rough=.6,dos=noir); return o
A1=ard('a1','t/mille.png',7.2); A2=ard('a2','t/prix.png',9.0)
def res(x,a=7,w=11): return 0 if x<=0 else 1-math.exp(-a*x)*(math.cos(w*x)+a/w*math.sin(w*x))
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
t_moi=tm(7); t_bou=tm(13); t_prod=tm(15); t_prix=tm(17); t_btn=tm(18); t_deux=tm(26)
PL=t_btn-.28  # le livre se referme
json.dump(dict(moi=t_moi,bou=t_bou,prod=t_prod,prix=t_prix,pl=PL,deux=t_deux,btn=t_btn,tap=tm(22)+.15),open(D+'reperes.json','w'))
def leve(t,t0,tf,a=7,w=11):  # angle de -90 (à plat vers le fond) à 0 (debout)
    x=res(t-t0,a,w); y=min(1,max(0,(t-tf)/.34))**2.2 if t>tf else 0; r=0
    if t>tf+.34: q=t-tf-.34; r=.05*abs(math.sin(q*16))*math.exp(-q*9)
    return math.radians(-90*(1-x*(1-y)-r))
CAM=[(0,(0,-.2,2.2),17,26),(.45,(0,-.2,2.3),17,25),(t_moi-.15,(0,-.1,2.4),18,23),(t_moi+.75,(0,.9,4.0),22,31.5),(PL-.3,(0,-.3,2.7),29,27.5),(PL+.95,(0,.9,0),89.2,33.5),(99,(0,.9,0),89.2,33.5)]
d=bpy.data.cameras.new('c'); d.lens=60; d.sensor_fit='VERTICAL'; d.sensor_height=36; cam=ob('cam',d); S.camera=cam; cam.rotation_mode='QUATERNION'
def key(o,f,*ch): [o.keyframe_insert(c,frame=f) for c in ch]
F1=int((t_deux+1.5)*30)
for f in range(-1,F1+1):
    t=max(-.02,f/30)
    fac.rotation_euler=(leve(t,t_moi-.02,PL+.10,6.5,10.5),0,0); key(fac,f,'rotation_euler')
    ou=res(t-t_bou+.12,6,10)*(1-ez((t-PL+.1)/.22)); sto.rotation_euler=(math.pi-math.radians(62)*ou,0,0); key(sto,f,'rotation_euler'); va.rotation_euler=(math.radians(62)*ou,0,0); key(va,f,'rotation_euler')
    for i in range(3):
        CA[i].rotation_euler=(leve(t,t_prod-.22+i*.11,PL+.03*i,8,13),0,0); EP[i].rotation_euler=(leve(t,t_prix-.10+i*.09,PL-.08+.03*i,9,15),0,0); key(CA[i],f,'rotation_euler'); key(EP[i],f,'rotation_euler')
    for k,o in enumerate(VI): o.rotation_euler=(leve(t,t_moi+.06+[.10,.16,.02,.08,.13][k],PL+[.22,.25,.30,.33,.36][k],6,9.5),0,0); key(o,f,'rotation_euler')
    v1.rotation_euler=(leve(t,t_moi-.1,PL+.55,6,8),0,0); v2.rotation_euler=(leve(t,t_moi-.04,PL+.5,6,8),0,0); key(v1,f,'rotation_euler'); key(v2,f,'rotation_euler')
    # ardoise 1 000 € : tombe, se pose en vibrant, est renversée par la boutique
    q=max(0,t); ch=max(0,1.15-26*q*q*1.6) if q<.166 else 0; rb=.34*abs(math.sin((q-.166)*11))*math.exp(-(q-.166)*6.5) if q>=.166 else 0; osc=.11*math.exp(-q*3.2)*math.cos(q*15); tr=.012*math.sin(t*95)*ez((t-t_moi+.45)/.3) if t<t_moi else 0
    x=max(0,t-t_moi-.02); an=min(math.pi/2,18*x*x*1.1); gl=max(0,x-.30); A1.location=(0,-1.3-95*gl*gl-2.2*min(x,.3),ch+rb+.02+(.5*math.sin(min(1,x/.3)*math.pi) if x else 0)); A1.rotation_euler=(an-.06*(1 if x==0 else 0),osc+tr,0); A1.hide_render=x>.95; key(A1,f,'location','rotation_euler','hide_render')
    # ardoise 290 € : tombe à plat sur le téléphone
    x=t-t_deux+.10; z=max(0,15*(1-(x/.30)**2)) if x<.30 else .55*abs(math.sin((x-.30)*12))*math.exp(-(x-.30)*7); inc=.5*(1-min(1,max(0,x/.30)))+(.07*math.exp(-(x-.3)*6)*abs(math.sin((x-.3)*12)) if x>.3 else 0)
    A2.hide_render=x<0; A2.location=(.1+.28,-2.5,z+.42); A2.rotation_euler=(-math.pi/2+inc,0,0); A2.rotation_mode='XYZ'
    A2.rotation_euler=(-math.pi/2+inc,0,math.radians(5)+inc*.5); key(A2,f,'location','rotation_euler','hide_render')
    # caméra
    k=max(i for i in range(len(CAM)-1) if t>=CAM[i][0] or i==0); a,bb=CAM[k],CAM[k+1]; e=ez((t-a[0])/(bb[0]-a[0])); ci=Vector(a[1]).lerp(Vector(bb[1]),e); el=math.radians(a[2]+(bb[2]-a[2])*e); di=a[3]+(bb[3]-a[3])*e
    im=t-.17; se=.10*math.exp(-im*9)*math.sin(im*55) if im>0 and im<1 else 0; im=t-t_deux-.20; se+=.16*math.exp(-im*9)*math.sin(im*55) if 0<im<1 else 0
    cam.location=ci+di*Vector((math.sin(.10*math.sin(t*.5))*math.cos(el)*(1-ez((t-PL+.3)/1.0)),-math.cos(el),math.sin(el)))+Vector((0,0,se)); cam.rotation_quaternion=(ci-cam.location).to_track_quat('-Z','Y'); key(cam,f,'location','rotation_quaternion')
def aire(l,s,e,c,v=(0,0,0)):
    d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=s; d.color=c; o=ob('l',d,l); o.rotation_euler=(Vector(v)-Vector(l)).to_track_quat('-Z','Y').to_euler()
aire((-24,-26,34),9,30000,(1,.90,.78),(0,3,2)); aire((26,-20,24),30,7000,(.82,.90,1),(0,2,2))
wo=bpy.data.worlds.new('w'); S.world=wo; wo.use_nodes=True; bg=next(k for k in wo.node_tree.nodes if k.type=='BACKGROUND'); bg.inputs[0].default_value=(.75,.86,1,1); bg.inputs[1].default_value=.45
R=S.render; R.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.06; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=3; cy.diffuse_bounces=2; cy.glossy_bounces=1; cy.transparent_max_bounces=8; cy.caustics_reflective=cy.caustics_refractive=False
R.resolution_x,R.resolution_y=W,H; R.use_persistent_data=True; R.use_motion_blur=True; R.motion_blur_shutter=.45; S.view_settings.view_transform='Standard'; S.view_settings.exposure=-.35; R.image_settings.file_format='PNG'
from bpy_extras.object_utils import world_to_camera_view as wv
S.frame_set(F1); json.dump([[wv(S,cam,Vector(v)).x,1-wv(S,cam,Vector(v)).y] for v in((-3.5,7.5,0),(3.5,7.5,0),(3.5,-7.5,0),(-3.5,-7.5,0))],open(D+'coins.json','w'))
for p in Q.split(','):
    q=p.split('-')
    for k in range(int(q[0]),int(q[-1])+1):
        fn=D+f'{OUT}/p_{k:03d}.png'
        if os.path.exists(fn) and OUT=='img': continue
        t0=time.time(); S.frame_set(k); R.filepath=fn; bpy.ops.render.render(write_still=True); print('IMG',k,round(time.time()-t0,1),flush=True)
