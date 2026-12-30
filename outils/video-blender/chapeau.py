# Le chapeau (31/12) : bpy-env/bin/python chapeau.py SORTIE L H SPP 0,30|0-395
import bpy,bmesh,math,sys,os,time,random
from mathutils import Vector,Matrix,Euler
a=sys.argv; OUT,W,H,SPP,IM=a[1],int(a[2]),int(a[3]),int(a[4]),a[5]; D=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); import addon_utils; addon_utils.enable('cycles'); S=bpy.context.scene; C=S.collection
FG=bpy.data.fonts.load(D+'gloock.ttf'); FT=bpy.data.fonts.load(D+'texte-600n.ttf')
def lin(h): return tuple((lambda v:v/12.92 if v<=.04045 else((v+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))
def mat(n,c,r=.5,m=0,**k):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=next(x for x in M.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*lin(c),1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
    return M,b
def ob(n,me,l=(0,0,0),p=None):
    o=bpy.data.objects.new(n,me); C.objects.link(o); o.location=l; o.parent=p; return o
def boite(n,sx,sy,sz,l,M,b=.02,seg=3,p=None):
    m=bpy.data.meshes.new(n); q=bmesh.new(); bmesh.ops.create_cube(q,size=1); bmesh.ops.scale(q,vec=(sx,sy,sz),verts=q.verts)
    if b: bmesh.ops.bevel(q,geom=q.edges[:],offset=b,segments=seg,affect='EDGES')
    q.to_mesh(m); q.free(); m.materials.append(M); [setattr(f,'use_smooth',True) for f in m.polygons]; return ob(n,m,l,p)
def txt(s,size,M,F,ex=.03,bv=.008,p=None):
    if size<.2: bv=.0035
    c=bpy.data.curves.new(s,'FONT'); c.body=s; c.font=F; c.size=size; c.extrude=ex; c.bevel_depth=bv; c.bevel_resolution=3; c.align_x='CENTER'; c.align_y='CENTER'; c.materials.append(M); return ob(s,c,p=p)
# --- décor : nappe vichy, frigo crème
nap,b=mat('nappe','#d8232a',.85); N=nap.node_tree; L=N.links; tc=N.nodes.new('ShaderNodeTexCoord'); sx=N.nodes.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'],sx.inputs[0]); ps=[]
def math_(op,x,y=None):
    n=N.nodes.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((x,y)):
        if v is None: continue
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: L.new(v,n.inputs[i])
    return n.outputs[0]
for k in(0,1): ps.append(math_('GREATER_THAN',math_('FLOORED_MODULO',math_('MULTIPLY',sx.outputs[k],2.6),1.0),.5))
so=math_('MULTIPLY',math_('ADD',ps[0],ps[1]),.5); rp=N.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color=(*lin('#fbf3e4'),1); rp.color_ramp.elements[1].color=(*lin('#c4161f'),1); L.new(so,rp.inputs[0]); L.new(rp.outputs[0],b.inputs['Base Color'])
w1=N.nodes.new('ShaderNodeTexNoise'); w1.inputs['Scale'].default_value=2.2; w2=N.nodes.new('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=55; L.new(tc.outputs['Object'],w1.inputs['Vector']); L.new(tc.outputs['Object'],w2.inputs['Vector']); bu=N.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=.35; bu.inputs['Distance'].default_value=.06; L.new(math_('ADD',w1.outputs[0],math_('MULTIPLY',w2.outputs[1],.03)),bu.inputs['Height']); L.new(bu.outputs[0],b.inputs['Normal']); b.inputs['Sheen Weight'].default_value=.3
boite('table',9,6.6,.12,(0,-1.75,-.06),nap,.05)
fr,_=mat('frigo','#ffd257',.3,Coat_Weight=.6,Coat_Roughness=.12); ch,_=mat('chrome','#dddddd',.16,1); joint,_=mat('joint','#c08f2c',.8); mur,_=mat('mur','#4f8f86',.8)
FY=1.95; boite('porte',3.7,.5,5.4,(0,FY+.25,2.25),fr,.16,8); boite('haut',3.7,.5,1.6,(0,FY+.25,5.82),fr,.16,8); boite('corps',3.6,1.4,9,(0,FY+1.05,2.5),joint,.05); boite('mur',16,.2,14,(0,FY+1.9,3),mur,0); boite('bas',16,3,.1,(0,3,-3),joint,0)
boite('poignee',.1,.12,1.5,(-1.27,FY-.2,3.2),ch,.045,5); [boite('pt',.1,.2,.12,(-1.27,FY-.08,z),ch,.03) for z in(2.6,3.8)]
# --- la feuille : cône -> secteur plat (développement exact, sans étirement)
AL=math.radians(75); NS,NP=70,120; RL=1.0
me=bpy.data.meshes.new('feuille'); vs=[(0,0,0)]*((NS+1)*(NP+1)); fa=[(i*(NP+1)+j,i*(NP+1)+j+1,(i+1)*(NP+1)+j+1,(i+1)*(NP+1)+j) for i in range(NS) for j in range(NP)]; me.from_pydata(vs,[],fa); u1=me.uv_layers.new(name='plat'); u2=me.uv_layers.new(name='polaire')
SP=[(.012+.988*i/NS,j/NP-.5) for i in range(NS+1) for j in range(NP+1)]
for l in me.loops:
    s,p=SP[l.vertex_index]; u1.data[l.index].uv=(.5+s*math.sin(p*AL)/1.3,1-s*math.cos(p*AL)/1.04); u2.data[l.index].uv=(s,p+.5)
[setattr(f,'use_smooth',True) for f in me.polygons]
fm,b=mat('fm','#ffffff',.6); N=fm.node_tree; L=N.links
def nd(t,**k):
    n=N.nodes.new(t)
    for q,v in k.items(): n.inputs[q.replace('_',' ')].default_value=v
    return n
def ramp(src,stops):
    r=N.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position,e[1].position=stops[0][0],stops[-1][0]; e[0].color,e[1].color=(*lin(stops[0][1]),1),(*lin(stops[-1][1]),1)
    for q,c in stops[1:-1]: x=e.new(q); x.color=(*lin(c),1)
    L.new(src,r.inputs[0]); return r.outputs[0]
def mix(f,x,y):
    m=N.nodes.new('ShaderNodeMix'); m.data_type='RGBA'; L.new(f,m.inputs['Factor']); L.new(x,m.inputs['A']); L.new(y,m.inputs['B']); return m.outputs['Result']
def ramp1(src,x0,x1):
    r=N.nodes.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs['From Min'].default_value=x0; r.inputs['From Max'].default_value=x1; L.new(src,r.inputs[0]); return r.outputs[0]
uv1=nd('ShaderNodeUVMap'); uv1.uv_map='plat'; uv2=nd('ShaderNodeUVMap'); uv2.uv_map='polaire'; sp=nd('ShaderNodeSeparateXYZ'); L.new(uv2.outputs[0],sp.inputs[0])
im=nd('ShaderNodeTexImage'); im.image=bpy.data.images.load(D+'bavard.png'); L.new(uv1.outputs[0],im.inputs[0])
n1=nd('ShaderNodeTexNoise',Scale=7,Detail=6,Distortion=.6); n2=nd('ShaderNodeTexNoise',Scale=26,Detail=8); n3=nd('ShaderNodeTexNoise',Scale=4.2,Detail=3)
for n in(n1,n2,n3): L.new(uv1.outputs[0],n.inputs['Vector'])
from_=ramp(n1.outputs[0],[(.3,'#f2ac22'),(.5,'#ffcb45'),(.62,'#ee8a14'),(.72,'#a8430f')]); sauce=ramp(n2.outputs[0],[(.35,'#b3200f'),(.65,'#e04a1c')]); ch1=mix(ramp1(n3.outputs[0],.56,.64),from_,sauce)
def m2(op,x,y):
    n=N.nodes.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((x,y)):
        if isinstance(v,(int,float)): n.inputs[i].default_value=v
        else: L.new(v,n.inputs[i])
    return n.outputs[0]
bord=m2('ADD',sp.outputs[0],m2('MULTIPLY',m2('SUBTRACT',n1.outputs[0],.5),.12)); croute=ramp(n2.outputs[0],[(.32,'#e39a3c'),(.52,'#c26f22'),(.7,'#74340e')]); piz=mix(ramp1(bord,.855,.885),mix(ramp1(bord,.82,.86),ch1,sauce),croute)
K=nd('ShaderNodeValue'); g=nd('ShaderNodeNewGeometry'); dos=nd('ShaderNodeRGB'); dos.outputs[0].default_value=(*lin('#efe3c6'),1)
# le bavardage fond en fromage depuis la croûte
kk=ramp1(m2('ADD',m2('SUBTRACT',m2('MULTIPLY',K.outputs[0],1.5),m2('SUBTRACT',1,sp.outputs[0])),m2('MULTIPLY',m2('SUBTRACT',n1.outputs[0],.5),.5)),.1,.28)
L.new(mix(g.outputs['Backfacing'],mix(kk,im.outputs[0],piz),mix(kk,dos.outputs[0],croute)),b.inputs['Base Color']); bp=nd('ShaderNodeBump',Distance=.035); L.new(kk,bp.inputs['Strength']); L.new(m2('ADD',n1.outputs[0],m2('MULTIPLY',n2.outputs[0],.35)),bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); ro=nd('ShaderNodeMapRange'); L.new(kk,ro.inputs[0]); ro.inputs['To Min'].default_value=.6; ro.inputs['To Max'].default_value=.33; L.new(ro.outputs[0],b.inputs['Roughness']); me.materials.append(fm)
feu=ob('feuille',me); so_=feu.modifiers.new('e','SOLIDIFY'); so_.offset=-1; so_.thickness=.006
from mathutils import noise
BR=[noise.noise(Vector((s*7*math.cos(p*AL),s*7*math.sin(p*AL),2))) for s,p in SP]
def forme(k,puff,rl=0):
    """k 0 = cône fermé, 1 = plat. Pointe en haut, axe z ; puff = pâte levée"""
    WR=2*math.pi*1.0; wr=WR+(AL-WR)*k; sb=AL/wr; cb=math.sqrt(max(0,1-sb*sb)); vv=me.vertices
    for i,(s,p) in enumerate(SP):
        an=p*wr-math.pi/2; r=s*sb+(.004*(p+.5)*min(1,s*8) if k<.2 else 0); z=-s*cb
        if puff: z+=puff*(.018+.016*BR[i]*min(1,(s-.012)*6)+(.075*math.sqrt(max(0,1-((s-.93)/.075)**2)) if abs(s-.93)<.075 else 0))*(1-(1-min(1,(.5-abs(p))*30+.35))*min(1,(s-.012)*7))*min(1,.3+s*5)
        if rl: z+=rl*.12*math.sin(math.pi*s)*math.cos(p*5)
        vv[i].co=(r*math.cos(an),r*math.sin(an),z)
    me.update(); return cb
# garnitures : olives et basilic, posées sur la part
ol,_=mat('olive','#1c1420',.18,Coat_Weight=.7); ba,_=mat('basilic','#2f8f2f',.42,Subsurface_Weight=.15); to,_=mat('tomate','#d3261a',.22,Coat_Weight=.6)
GA=[]
for s,p,t in((.42,.02,'o'),(.62,-.24,'o'),(.7,.2,'o'),(.74,-.03,'o'),(.56,.1,'b'),(.76,-.3,'b'),(.3,-.05,'t'),(.55,-.1,'t'),(.76,.34,'t')):
    if t=='o': bpy.ops.mesh.primitive_torus_add(major_radius=.05,minor_radius=.024,major_segments=36,minor_segments=14); o=bpy.context.object; o.data.materials.append(ol)
    elif t=='t': bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,segments=32,ring_count=16); o=bpy.context.object; o.data.transform(Matrix.Diagonal((1,1,.6,1))); o.data.materials.append(to)
    else:
        q=bmesh.new(); G=[[q.verts.new(((v/6-.5)*.15*math.sin(math.pi*min(1,.04+u/10*.97))**.7,(u/10-.5)*.24,.035*math.sin(math.pi*u/10)-.10*abs(v/6-.5)*-1*.35)) for v in range(7)] for u in range(11)]; [q.faces.new((G[i][j],G[i][j+1],G[i+1][j+1],G[i+1][j])) for i in range(10) for j in range(6)]; m=bpy.data.meshes.new('b'); q.to_mesh(m); q.free(); o=ob('b',m); m.materials.append(ba); [setattr(f,'use_smooth',True) for f in m.polygons]; o.rotation_euler[2]=s*9
    if t!='b': bpy.ops.object.shade_smooth()
    an=p*AL-math.pi/2; o.parent=feu; o.location=(s*math.cos(an),s*math.sin(an),.045 if t!='b' else .06); GA.append(o)
# --- la carte (le vrai flyer) et ce qu'elle porte
CW,CH=1.5,2.12; car=ob('car',None); cm,b=mat('carte','#ffffff',.42); N=cm.node_tree; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'carte.png'); N.links.new(t.outputs[0],b.inputs['Base Color'])
m=bpy.data.meshes.new('ca'); m.from_pydata([(-CW/2,-CH/2,0),(CW/2,-CH/2,0),(CW/2,CH/2,0),(-CW/2,CH/2,0)],[],[(0,1,2,3)]); u=m.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate([(0,0),(1,0),(1,1),(0,1)])]; m.materials.append(cm); o=ob('carte',m,p=car); mo=o.modifiers.new('e','SOLIDIFY'); mo.thickness=.014; mo.offset=-1
cre,_=mat('creme','#fff0cf',.35,Coat_Weight=.4); jau,_=mat('jaune','#ffc53a',.35,Coat_Weight=.4)
def lettres(s,size,M,F,y,ex,pas=None):
    c=txt(s,size,M,F,ex); bpy.context.view_layer.update(); w=c.dimensions.x; bpy.data.objects.remove(c); X=[]
    for i,ch_ in enumerate(s):
        if ch_==' ': continue
        def larg(q): c=txt(q,size,M,F,ex); c.data.align_x='LEFT'; bpy.context.view_layer.update(); r=c.dimensions.x; bpy.data.objects.remove(c); return r
        x0=larg(s[:i]+'l')-larg('l') if i else 0; o=txt(ch_,size,M,F,ex,p=car); o.data.align_x='LEFT'; o.data.align_y='BOTTOM_BASELINE'; o['x']=-w/2+x0; o['y']=y; o['z']=ex+.008; X.append(o)
    return X
NOM=lettres('LA PART',.36,cre,FG,-.67,.035); NUM=lettres('04 90 •• •• ••',.165,jau,FT,-.89,.016)
# --- aimants
def aim(s,size,c,x,z,r,F=FT):
    M,_=mat('a'+s+c,c,.22,Coat_Weight=.8); o=txt(s,size,M,F,.05,.018 if size>.6 else .008); o['p']=(x,FY-.075,z); o['r']=r; return o
A2=[aim('dès',.52,'#e8570e',-.80,1.17,.08),aim('2',1.12,'#d3161c',-.17,1.2,-.08),aim('1',1.12,'#17399b',.3,1.2,.06),aim('€',1.0,'#12803e',.86,1.2,-.05)]
rg,_=mat('rouge','#d01010',.45); bpy.ops.mesh.primitive_cylinder_add(radius=.12,depth=.08,vertices=64); pin=bpy.context.object; bv=pin.modifiers.new('b','BEVEL'); bv.width=.025; bv.segments=5; pin.data.materials.append(rg); bpy.ops.object.shade_smooth(); pin2=ob('pin2',pin.data); bv=pin2.modifiers.new('b','BEVEL'); bv.width=.025; bv.segments=5
# --- pompon, confettis, serpentin
po,_=mat('pomp','#e02b2b',.9); q=bmesh.new(); rn=random.Random(3)
for i in range(260):
    d=Vector((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized(); w=d.orthogonal().normalized()*.006; h=d*rn.uniform(.075,.095); q.faces.new([q.verts.new(v) for v in(w,-w,h-w,h+w)])
m=bpy.data.meshes.new('po'); q.to_mesh(m); q.free(); m.materials.append(po); pom=ob('pom',m)
CO=[mat('c'+c,c,.5)[0] for c in('#ffc53a','#1f5fd0','#18924a','#ff7fa5','#fff0cf')]; q=bpy.data.meshes.new('cf'); CF=[]
for M in CO: q=bpy.data.meshes.new('cf'); x=bmesh.new(); bmesh.ops.create_circle(x,cap_ends=True,radius=.028,segments=14); x.to_mesh(q); x.free(); q.materials.append(M); CF.append(q)
CN=[]
for i in range(150):
    an,r=rn.uniform(0,6.28),.34+2.4*rn.random()**.8; o=ob('cf',CF[i%5],(r*math.cos(an),r*math.sin(an)*.9-.5,.004+.004*rn.random())); o.rotation_euler=(rn.uniform(-.2,.2),rn.uniform(-.2,.2),0)
    if o.location.y>1.4: o.location.y-=2.4
    CN.append((o,o.location.copy(),rn.uniform(.6,1.8),rn.uniform(-9,9)))
CV=[]
for i in range(90): o=ob('cv',CF[i%5]); an=rn.uniform(0,6.28); v=rn.uniform(.6,2.6); CV.append((o,Vector((v*math.cos(an),v*math.sin(an)*.7,rn.uniform(1.5,4))),rn.uniform(-12,12)))
# --- lumières
def aire(l,s,e,c,v):
    d=bpy.data.lights.new('l','AREA'); d.energy=e; d.size=s; d.color=c; o=ob('l',d,l); o.rotation_euler=(Vector(v)-Vector(l)).to_track_quat('-Z','Y').to_euler()
aire((-4.2,-3.4,5.2),1.6,330,(1,.93,.82),(0,.3,.6)); aire((4.5,-4.5,3.5),4,95,(.82,.9,1),(0,.5,1)); aire((2.6,.9,4.6),.7,70,(1,.86,.66),(0,-.2,.2))
aire((0,-5.5,4.6),2.5,150,(1,.96,.9),(0,2,3)); wo=bpy.data.worlds.new('w'); S.world=wo; wo.use_nodes=True; bg=next(k for k in wo.node_tree.nodes if k.type=='BACKGROUND'); bg.inputs[0].default_value=(.75,.82,.95,1); bg.inputs[1].default_value=.35
cd=bpy.data.cameras.new('c'); cd.lens=50; cd.sensor_fit='VERTICAL'; cd.sensor_height=36; cd.dof.use_dof=True; cam=ob('c',cd); S.camera=cam
R=S.render; R.engine='CYCLES'; cy=S.cycles; cy.device='CPU'; cy.samples=SPP; cy.use_adaptive_sampling=True; cy.adaptive_threshold=.05; cy.use_denoising=True; cy.denoiser='OPENIMAGEDENOISE'; cy.max_bounces=4; cy.diffuse_bounces=2; cy.glossy_bounces=2; cy.caustics_reflective=cy.caustics_refractive=False; R.resolution_x,R.resolution_y=W,H; R.use_persistent_data=True; R.use_motion_blur=True; R.motion_blur_shutter=.4; R.fps=30
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - High Contrast'; S.view_settings.exposure=.62; R.image_settings.file_format='JPEG'; R.image_settings.quality=95
# --- temps (calé sur la voix)
T_STOP,T_SAUT,T_POSE=2.02,3.3,4.16; T_NOM,T_NUM=4.5,5.12; T_VOL,T_CLAC,T_PIN=5.98,6.58,6.86; T_DES,T_21=8.62,9.22; DUR=13.2
li=lambda q:(lambda u:u*u*u*(u*(6*u-15)+10))(min(1,max(0,q)))
def ress(t,am,k=7,w=24): return 0 if t<0 else am*math.exp(-k*t)*math.sin(w*t)
def pop(t,k=11,w=17): return 0 if t<0 else 1-math.exp(-k*t)*math.cos(w*t)
# caméra : temps, cible, distance, azimut, élévation
CAM=[(0,(0,0,.66),2.12,-.10,.09),(1.75,(0,0,.64),1.95,.08,.12),(2.4,(0,-.1,.42),1.12,.03,.10),(3.3,(0,-.1,.36),1.0,-.02,.12),(3.62,(0,.0,1.0),3.2,0,.40),(4.22,(0,.12,.12),5.1,0,1.18),(5.95,(0,.10,.05),4.75,.04,1.24),(6.62,(0,1.4,2.86),5.4,-.05,.02),(8.3,(0,1.7,2.86),5.0,.05,.03),(9.15,(0,1.7,2.42),7.3,.02,.02),(10.4,(0,1.7,2.42),7.1,-.03,.02),(DUR,(0,1.7,2.4),6.8,.03,.03)]
def cam_(t):
    i=max(0,min(len(CAM)-2,sum(1 for c in CAM if c[0]<=t)-1)); A,B=CAM[i],CAM[i+1]; u=min(1,max(0,(t-A[0])/(B[0]-A[0]))); e=li(u) if B[0]-A[0]<1 else u*u*(3-2*u)
    c=Vector(A[1]).lerp(Vector(B[1]),e); return c,math.exp(math.log(A[2])*(1-e)+math.log(B[2])*e),A[3]*(1-e)+B[3]*e,A[4]*(1-e)+B[4]*e
def cle(o,f,l=None,r=None,s=None):
    if l is not None: o.location=l; o.keyframe_insert('location',frame=f)
    if r is not None: o.rotation_euler=r; o.keyframe_insert('rotation_euler',frame=f)
    if s is not None: o.scale=(max(.0001,s),)*3; o.keyframe_insert('scale',frame=f)
OFF=Vector((0,.42,.022)) # centre du haut de la carte
def pose(f):
    t=f/30
    # caméra + secousse aux chocs
    c,d,az,el=cam_(t); se=ress(t-T_POSE,.035,9,60)+ress(t-T_CLAC,.05,9,60)+ress(t-T_21,.03,9,60); p=c+Vector((d*math.sin(az)*math.cos(el),-d*math.cos(az)*math.cos(el),d*math.sin(el)+se)); cle(cam,f,p,(c+Vector((0,0,se))-p).to_track_quat('-Z','Y').to_euler())
    # carte : glisse sous le chapeau, puis part sur le frigo
    g=li((t-3.42)/.46); x=(1-g)*5; v=(t-T_VOL)/(T_CLAC-T_VOL); u=0 if v<0 else 1 if v>1 else v*v*(3-2*v); arc=math.sin(math.pi*u); l=Vector((x,.1,.02)).lerp(Vector((0,FY-.03,2.86)),u)+Vector((0,-.9*arc,.5*arc))
    cle(car,f,l,(math.pi/2*li(v*1.05) if v>0 else 0,0,-.35*(1-g)+.18*arc+ress(t-T_CLAC,.05,5,18)))
    M=Matrix.Translation(car.location)@car.rotation_euler.to_matrix().to_4x4()
    for X,t0 in((NOM,T_NOM),(NUM,T_NUM)):
        for i,o in enumerate(X):
            q=t-t0-i*(.028 if X is NOM else .018); h=max(0,-q)/.12; k=1 if q>0 else 0; cle(o,f,(o['x'],o['y'],o['z']+.9*min(1,h)**1.5+abs(ress(q,.05,9,26))),None,1 if q>-.12 else 0)
    # chapeau / part
    if t<T_SAUT:
        w=7.4*t if t<T_STOP-.25 else 7.4*(T_STOP-.25)+0; w0=7.4*(T_STOP-.25); w=min(7.4*t,w0); tour=math.ceil(w0/(2*math.pi))*2*math.pi; q=(t-(T_STOP-.25)); 
        if q>0: w=w0+(tour-w0)*pop(q,9,10)
        rot=w-tour; pen=.10*math.sin(t*5.2)*(1 if q<0 else math.exp(-6*q)); an=(t-(T_SAUT-.22))/.22; ecr=.07*math.sin(math.pi*max(0,an)); base=Vector((.05*math.sin(t*3)*(1 if q<0 else math.exp(-5*q)),0,.978)); cle(feu,f,base+Vector((0,0,-ecr)),(pen*.6,pen,rot),1)
    else:
        v2=(t-T_SAUT)/(T_POSE-T_SAUT)
        if v2<1:
            z=.978*(1-v2)+.05*v2+3.3*v2*(1-v2); e=li(v2*1.05); y=e*OFF.y*0+(-.52+.1+.42)*e; P=Vector((0,(CH/2-.24-1.0+.1)*e,z)); cle(feu,f,P,(Matrix.Rotation(1.0*math.sin(math.pi*min(1,v2)**.9),3,'X')@Matrix.Rotation(math.pi*li(v2*1.25),3,'Z')).to_euler('XYZ',feu.rotation_euler),1)
        else:
            q=t-T_POSE; A=M@Matrix.Translation((0,CH/2-.24-1.0,.03+abs(ress(q,.06,9,20))))@Matrix.Rotation(math.pi,4,'Z'); cle(feu,f,A.translation,A.to_euler('XYZ',feu.rotation_euler),1)
    for i,o in enumerate(GA): q=t-(3.98+.03*i); o.scale=(max(.0001,pop(q,10,14)),)*3; o.keyframe_insert('scale',frame=f)
    cle(pom,f,(feu.location.x,feu.location.y,feu.location.z+.0) if t<T_SAUT else (0+1.8*(t-T_SAUT),-1.2*(t-T_SAUT),.98+3.2*(t-T_SAUT)-4.9*(t-T_SAUT)**2),(5*max(0,t-T_SAUT),0,0),1 if t<4.3 else 0)
    [cle(o,f,(x,FY-.09-max(0,(tp-t)/.14)*1.4,2.86+CH/2-.1),(math.pi/2,0,0),1 if t>tp-.14 else 0) for o,x,tp in((pin,-.6,T_PIN),(pin2,.6,T_PIN+.16))]
    for i,o in enumerate(A2):
        t0=T_DES if i==0 else T_21+.09*(i-1); q=t-t0; k=max(0,-q)/.13; P=o['p']; cle(o,f,(P[0],P[1]-1.6*min(1,k)-abs(ress(q,.04,9,28)),P[2]),(math.pi/2,-(o['r']+ress(q,.25,6,20)),0),1 if q>-.13 else 0)
    # confettis : soufflés par la carte
    for o,l0,v_,r_ in CN: q=max(0,t-3.5-.05*(2.5-l0.x)); q=min(q,.9); near=abs(l0.x)<1.3; cle(o,f,l0+(Vector((-1.6*v_*q-(1.2 if q>.5 else 0)*0,(.9 if l0.y>.1 else -.9)*v_*q*1.6,1.6*v_*q-2.6*v_*q*q*.7)) if near else Vector()),(r_*q,r_*q*.7,0),1)
    for o,v_,r_ in CV: q=t-T_SAUT; cle(o,f,Vector((0,0,.4))+v_*max(0,q)*.8+Vector((0,0,-2.6*max(0,q)**2)),(r_*q,r_*q*.6,q*3),1 if 0<q and .4+v_.z*q*.8-2.6*q*q>0 else 0)
IL=[int(q) for q in IM.split(',')] if '-' not in IM else None
if IL is None: x,y=IM.split('-'); y,*st=y.split('/'); IL=[0,80,112,170,300]+list(range(int(x),int(y)+1,2))+list(range(int(x)+1,int(y)+1,2))
t0=time.time()
for f in IL:
    n=f'{OUT}_{f:03d}.jpg'
    if os.path.exists(n): continue
    for o in bpy.data.objects:
        if o.animation_data: o.animation_data_clear()
    for g_ in(f-1,f+1,f): pose(g_)
    t=f/30; v2=(t-T_SAUT)/(T_POSE-T_SAUT); k=0 if v2<0 else min(1,li(min(1,v2*1.45))); puf=min(1.0,max(0,(t-3.8)/.35)); forme(k,li(puf)*(1+ress(t-T_POSE,.5,8,22)),max(0,math.sin(math.pi*min(1,max(0,v2))))*.6); K.outputs[0].default_value=li((t-3.72)/.42); so_.thickness=.006+.03*li(puf)
    c,d,az,el=cam_(t); cd.dof.focus_distance=d-(.16 if d<3 else 0); cd.dof.aperture_fstop=5 if d<1.7 else 2.2 if d<3 else 1.2 if d<5.5 else 1.6
    S.frame_set(f); R.filepath=n; bpy.ops.render.render(write_still=True); print('IMAGE',f,round(time.time()-t0,1),flush=True)
