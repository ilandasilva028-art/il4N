# idées inédites. usage : ombre|ombre0|ana|chaos|champ LARGEUR ECH SORTIE
import sys
src=open('/tmp/claude-0/s/895820969657/scratchpad/pay/jardin.py').read(); C,W0,SP,OU=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; sys.argv=['x','apres','10','10','8','x']
exec(src.split('# ---------- sol ondulé')[0]); exec('def touffe'+src.split('def touffe')[1].split('def mur')[0]); random.seed(8)
from math import *
import numpy as np
H0=int(W0*16/9); r=sc.render; r.resolution_x,r.resolution_y=W0,H0
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); LK(co); sc.camera=co; cam.sensor_fit='HORIZONTAL'; cam.clip_end=900
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; BG=w.node_tree.nodes['Background']
def ciel(c,f): BG.inputs[0].default_value=lin(c); BG.inputs[1].default_value=f
def lampe(k,p,e,c,t=.05,vers=None,**a):
    l=bpy.data.lights.new('l',k); l.energy=e; l.color=c; o=bpy.data.objects.new('l',l); LK(o); o.location=p
    if k=='SUN': l.angle=t
    else:
        l.shadow_soft_size=t
        if k=='AREA': l.size=t
    for q,v in a.items(): setattr(l,q,v)
    if vers is not None: o.rotation_euler=(Vector(vers)-o.location).to_track_quat('-Z','Y').to_euler()
    return o
def vise(p,q,f): co.location=p; co.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); cam.lens=f
expo=0
if C.startswith('ombre'):
    ciel('#1a2030',.12); pl=mat('pl','#b99b74','#cdb48f',3,.9,.5,.012,.15); bois=mat('bo','#3b2415','#5d3a22',2.2,.45,.35,.004)
    bloc(0,.05,1.5,8,.1,5,pl,.001); bloc(0,-1.1,-.05,3.2,2.1,.1,bois,.008)
    for i in range(-8,9): bloc(i*.21,-1.1,.0015,.207,2.1,.004,bois,.0015)
    Lp=Vector((0,-2.35,.32)) if C=='ombre' else Vector((-1.5,-1.9,.6))
    REF=Vector((0,-2.35,.32)); cu=bpy.data.curves.new('t','FONT'); cu.body='OUVERT'; cu.font=bpy.data.fonts.load('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'); cu.size=.46; cu.align_x='CENTER'; cu.space_character=1.06; o=bpy.data.objects.new('t',cu); LK(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-5); bmesh.ops.triangulate(b,faces=b.faces); x0,x1=min(v.co.x for v in b.verts),max(v.co.x for v in b.verts)
    cou=[mat('c%d'%i,*q,6,.8,.4,.002,.3) for i,q in enumerate((('#a9814f','#b98f5c'),('#e9e2d2','#d8cfba'),('#7e2f22','#93402f'),('#2f4a45','#3b5b54'),('#c79a3c','#d8ad50')))]; lai=mat('lai','#c9a25a',rough=.25); lai.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    n=17; k=0
    for i in range(n):
        a,c=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n
        for j in range(2):
            q=b.copy(); inc=.35*sin(i*2.1); inc2=.35*sin((i+1)*2.1); mi=.152+.05*sin(i*1.7)
            def coupe(p,nn): bmesh.ops.bisect_plane(q,geom=q.verts[:]+q.edges[:]+q.faces[:],plane_co=p,plane_no=nn,clear_inner=True)
            sg=1 if j else -1
            if i: coupe((a-.0008,.15,0),(1,inc,0))
            if i<n-1: coupe((c+.0008,.15,0),(-1,-inc2,0))
            coupe((0,mi-.0008*sg,0),(.12*sg,sg,0))
            if not q.faces: q.free(); continue
            vs=[v.co.copy() for v in q.verts]; q.verts.index_update(); f=[[v.index for v in g.verts] for g in q.faces]; q.free(); cx=sum(v.x for v in vs)/len(vs); cy=sum(v.y for v in vs)/len(vs); k0=.40+.34*R(); gx,gy=U(-.5,.5),U(-.4,.4); V=[]
            for v in vs: p=Vector((v.x,0,1.36+v.y)); V.append(REF+(p-REF)*(k0+gx*(v.x-cx)+gy*(v.y-cy)))
            o=pose(maille('f',V,f,cou[k%5])); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.003; d.offset=0; k+=1
            m_=min(V,key=lambda v:v.z); 
            bas=Vector((m_.x,m_.y,0)); v_,f_=tube([bas,m_+Vector((0,0,.012))],[.0016,.0016],lai,8); pose(maille('tg',v_,f_,lai)); bloc(m_.x,m_.y,.008,.035,.035,.014,lai,.004,R())
    lampe('SPOT',Lp,120,(1,.83,.58),.006,(0,0,1.25),spot_size=radians(72),spot_blend=.5); lampe('AREA',(-2.2,-2.6,2.6),7,(.5,.66,1),1.2,(0,-.8,.3))
    vise((.55,-3.75,1.12),(.0,-.2,1.0),36*3.8/2.12); expo=.1
elif C in('ana','chaos'):
    ciel('#d9dde2',.35); bet=mat('be','#b8b2a8','#cbc6bc',1.6,.75,.35,.006,.3); sol=mat('so','#8d8880','#9f9a91',1.2,.28,.12,.002,.5)
    bloc(0,3.6,2.5,12,.2,7,bet,.01); bloc(-3.4,0,2.5,.2,12,7,bet,.01); bloc(0,0,-.1,12,14,.2,sol,.002)
    CA=Vector((0,-3.4,1.55)); im=bpy.data.images.load('/home/user/il4N/video-quotidien/il4n-croquis/assets/apres.jpg'); m=bpy.data.materials.new('v'); m.use_nodes=True; t=m.node_tree; te=t.nodes.new('ShaderNodeTexImage'); te.image=im; bs=t.nodes['Principled BSDF']; t.links.new(te.outputs[0],bs.inputs['Emission Color']); bs.inputs['Emission Strength'].default_value=.62; t.links.new(te.outputs[0],bs.inputs['Base Color']); bs.inputs['Roughness'].default_value=.6
    dos=mat('dos','#8a6a45','#a07d55',5,.7); fil=mat('fil','#202020',rough=.6)
    NX,NY=5,8; LG,HT_=1.75,1.75*im.size[1]/im.size[0]*1.0; print('IMG',im.size[:]); HT_=min(HT_,2.6); G={}
    for i in range(NX+1):
        for j in range(NY+1): G[i,j]=(min(1,max(0,(i+(U(-.32,.32) if 0<i<NX else 0))/NX)),min(1,max(0,(j+(U(-.32,.32) if 0<j<NY else 0))/NY)))
    P_=[]
    for i in range(NX):
        for j in range(NY):
            a,b_,c,d=G[i,j],G[i+1,j],G[i+1,j+1],G[i,j+1]; P_+= [[a,b_,c],[a,c,d]] if R()<.45 else [[a,b_,c,d]]
    rap=(HT_/LG)/(im.size[1]/im.size[0])
    for p in P_:
        s0=.52+1.05*R(); g1,g2=U(-.25,.25),U(-.25,.25); cx=sum(q[0] for q in p)/len(p); cy=sum(q[1] for q in p)/len(p); V=[]
        for u,v in p: z=Vector(((u-.5)*LG,0,1.55+(v-.5)*HT_)); V.append(CA+(z-CA)*(s0+g1*(u-cx)+g2*(v-cy)))
        me=maille('p',V,[tuple(range(len(p)))],[m,dos]); uv=me.uv_layers.new()
        for l_,q in zip(me.loops,[p[l.vertex_index] for l in me.loops]): uv.data[l_.index].uv=(q[0],.5+(q[1]-.5)*rap)
        o=pose(me); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.012; d.offset=1; d.material_offset=1; d.material_offset_rim=1
        ce=sum(V,Vector())/len(V)
        for h in sorted(V,key=lambda v:-v.z)[:1]: h=h+(ce-h)*.04; v_,f_=tube([h,Vector((h.x,h.y,6))],[.0011,.0011],fil,5); pose(maille('fi',v_,f_,fil))
    lampe('AREA',(2.6,-1.2,5.4),260,(1,.95,.88),2.2,(0,.6,1)); lampe('AREA',(-2.5,-3,4),60,(.8,.9,1),2,(0,.5,1))
    if C=='ana': vise(CA,(0,0,1.55),36*3.4/2.02)
    else: vise((2.75,-2.25,1.9),(-.1,.15,1.5),36*3.4/3.0)
    expo=.0
else:
    ciel('#a9c4e4',.55); ter=mat('ter','#b79468','#cfb084',.35,.95,.5,.05); che=mat('ch','#d9c39c','#e6d5b3',.8,.95,.3,.03); FW,FH=64,112; Z=12; M_=np.load('/tmp/claude-0/s/895820969657/scratchpad/id/m.npy')
    vi=mat('vi','#5b3fa8','#8a6fd6',3,.8,obj=1,transl=.25); ve=mat('ve','#5d7150','#7d8f66',3,.8,obj=1,transl=.2); co_=mat('coup','#b8a468','#d0bd82',3,.9,obj=1)
    def tuf(coupe):
        V=[];F=[];I=[]
        for _ in range(10 if coupe else 34):
            a=U(0,2*pi); e=U(.1,1); D=Vector((cos(a)*e,sin(a)*e,1.1)).normalized(); l=.12 if coupe else U(.38,.5); p=Vector((cos(a)*.08*R(),sin(a)*.08*R(),0)); feuille(V,F,p,D,l*.75,.03); I.append(0)
            if not coupe: feuille(V,F,p+D*l*.55,D+vec()*.2,l*.62,.045); I.append(1)
        return maille('t',V,F,[co_] if coupe else [ve,vi],I)
    A=[];B=[]
    for i in range(int(FW/.62)):
        for j in range(int(FH/.27)):
            x,y=i*.62+U(-.05,.05),j*.27+U(-.06,.06); (A if M_[min(FH*Z-1,int((FH-y)*Z)) if y>0 else -1,min(FW*Z-1,max(0,int(x*Z)))]>127 else B).append((x-FW/2,y-FH/2,.0))
    print(len(A),len(B))
    for pts,cp in((A,0),(B,1)):
        for g in range(4):
            me=bpy.data.meshes.new('pt'); me.from_pydata(pts[g::4],[],[]); o=pose(me); o.instance_type='VERTS'; t=pose(tuf(cp)); t.parent=o; t.rotation_euler=(0,0,g*1.5); t.scale=(1,1,1.05+.1*g)
    bloc(0,0,-.5,400,400,1,ter,.001); bloc(-FW/2-3,0,.005,3.2,300,.02,che,.001)
    ol=[olivier(k) for k in (3,9)] if 0 else []
    ver=mat('vr','#46562f','#6d7d49',2.5,.9,obj=1)
    for k in range(34):   # arbres du bord : boules de feuilles
        V=[];F=[]; h=U(2.2,3.4)
        for _ in range(1500): v=vec()*(R()**.35)*h*.62; v.z=v.z*.8+h*.8; feuille(V,F,v,vec(),.36,.12)
        x,y=(-FW/2-8-9*R(),-62+k*4+U(-1,1)) if k<30 else (FW/2+6,-40+(k-30)*24); pose(maille('ar',V,F,ver),x,y)
    lampe('SUN',(0,0,50),4.6,(1,.82,.6),.012,(38,30,10)); a=radians(24); vise((3,-46,96),(0,-1.5,0),36*106/67)
    expo=-.1
print('SCENE',round(time.process_time(),1))
r.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SP; c.use_denoising=True; c.max_bounces=5; c.adaptive_threshold=.03; r.threads_mode='FIXED'; r.threads=2; c.caustics_reflective=c.caustics_refractive=False
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=expo; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGB'; r.filepath=OU; bpy.ops.render.render(write_still=True)
