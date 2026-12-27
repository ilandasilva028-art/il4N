# « Se lit de loin » (27/12) : un restaurant sur la Lune. Le papier scotché disparaît quand on recule ; l'affiche, elle, se lit et les vaisseaux s'arrêtent.
# /home/user/blender-env/bin/python docs/blender_reveillon.py film SORTIE L H ECHANTILLONS 0,40|0-360 TEMPS.json   (textures : docs/blender_reveillon_textures.cjs)
import sys,os,json
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blender_flyer.py')).read().split("if PLAN=='accroche'")[0].replace("scratchpad/bl/'","scratchpad/bl/r/'"); exec(_s)
import bmesh
K=json.load(open(a[7])); NB=int(K['duree']*30)+2; T=K['T']; Hh=SOL
# terrain plat sous le restaurant
co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); w_=np.clip(1.6-np.hypot(np.clip(abs(co[:,0])-3.6,0,None),np.clip(abs(co[:,1]+18-2.4)-2.2,0,None))/1.8,0,1); w_=w_*w_*(3-2*w_); co[:,2]=co[:,2]*(1-w_)+(Hh+.02*np.sin(co[:,0]*9)*np.cos(co[:,1]*7))*w_; me.vertices.foreach_set('co',co.ravel()); me.update()
def lum(n,c,f): M=bpy.data.materials.new(n); M.use_nodes=True; b=next(k for k in M.node_tree.nodes if k.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=f; return M
def boite(n,sx,sy,sz,l,M,b=.02):
    m=bpy.data.meshes.new(n); q=bmesh.new(); bmesh.ops.create_cube(q,size=1); bmesh.ops.scale(q,vec=(sx,sy,sz),verts=q.verts)
    if b: bmesh.ops.bevel(q,geom=q.edges[:],offset=b,segments=2,affect='EDGES')
    q.to_mesh(m); q.free(); m.materials.append(M); o=bpy.data.objects.new(n,m); o.location=l; S.collection.objects.link(o); return o
def image(n,img,w,h,l,em,uv=(0,0,1,1),ep=0):
    """panneau imprimé qui s'éclaire un peu lui-même ; ep = épaisseur du cadre"""
    M,b=mat(n,(1,1,1),0,.6); N=M.node_tree; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+img,check_existing=True); N.links.new(t.outputs[0],b.inputs['Base Color']); N.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    m=bpy.data.meshes.new(n); m.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); u=m.uv_layers.new(); [setattr(u.data[i],'uv',q) for i,q in enumerate([(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])])]; m.materials.append(M); o=bpy.data.objects.new(n,m); o.location=l; S.collection.objects.link(o); return o,b
# --- le restaurant
mur,_=mat('mur',(.022,.026,.034),.1,.42); lai,_=mat('laiton',(.85,.55,.22),1,.24); cre,_=mat('creme',(.75,.7,.6),0,.5); FY=2.0; TOIT=4.35
boite('corps',6.4,2.4,TOIT-Hh,(0,FY+1.2,(TOIT+Hh)/2),mur,.05); boite('corniche',6.8,2.8,.2,(0,FY+1.1,TOIT+.02),mur,.05); boite('filet',6.84,.06,.05,(0,FY-.32,TOIT-.03),lai,.01); boite('socle',6.5,2.6,.4,(0,FY+1.15,Hh+.15),mur,.03)
VZ,VW,VH=1.72,4.1,2.5; vit,vb=image('salle','salle.png',VW,VH,(0,FY-.012,VZ),1.5,(.02,.03,.98,.97))
for x_ in(-VW/2,-VW/2+1.02,VW/2-1.02,VW/2): boite('m',.07,.09,VH+.07,(x_,FY-.03,VZ),lai,.012)
for z_ in(VZ-VH/2,VZ+VH/2): boite('m',VW+.07,.09,.07,(0,FY-.03,z_),lai,.012)
for x_ in(-2.62,2.62):
    for z0,h_ in((.55,1.1),(2.15,1.7)): boite('pan',.78,.05,h_,(x_,FY-.01,z0+.2),mur,.02)
ens=txt('RESTAURANT',3.42,.62,lai,.05,FY-.08)
for x_ in(-2.62,2.62):
    boite('ap',.1,.2,.36,(x_,FY-.12,3.35),lai,.02); bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(x_,FY-.25,3.62)); bpy.context.object.data.materials.append(lum('ap',(1,.72,.38),14)); bpy.ops.object.shade_smooth()
aire((0,-4,9),4,520,(1,.93,.85),(0,2,1.5)); aire((-6,-7,3),3,420,(.72,.82,1),(0,2,2))
# --- le papier scotché
PP=Vector((0,FY-.09,1.62)); pa=Feuille(.5,.7,papier('pap','papier.png'),8,160); pa.fige(0); pa.o.location=PP
for v in pa.o.data.vertices: v.co.y-=.012+.02*(v.co.z/.35)**2*(1 if v.co.z<0 else .2)+.006*math.sin(v.co.x*22+v.co.z*9)
sc,sb_=mat('scotch',(.86,.78,.55),0,.25); sb_.inputs['Alpha'].default_value=.62; SC=[]
for x_,r_ in((-.2,.55),(.21,-.5)): o=boite('sc',.17,.004,.055,PP+Vector((x_,-.03,.325)),sc,0); o.rotation_euler[1]=r_; SC.append(o)
# --- l'affiche dans son cadre
AW,AH=2.56,3.62; AZ=Hh+.36+AH/2; AY=1.35
cad=bpy.data.objects.new('cadre',None); S.collection.objects.link(cad)
def enf(o): o.parent=cad; return o
enf(boite('c',AW+.2,.16,AH+.2,(0,.1,0),lai,.03)); aff,ab=image('aff','affiche.png',AW,AH,(0,-.001,0),.3); enf(aff); [enf(boite('pied',.12,.5,.5,(x_,.1,-AH/2-.2),lai,.03)) for x_ in(-.95,.95)]
def zone(n,x0,y0,x1,y1): # morceau d'affiche qui sort du cadre sur le mot
    o,_=image(n,'affiche.png',(x1-x0)/1600*AW,(y1-y0)/2263*AH,((x0+x1)/2/1600*AW-AW/2,-.02,AH/2-(y0+y1)/2/2263*AH),.42,(x0/1600,1-y1/2263,x1/1600,1-y0/2263)); q=boite(n+'e',(x1-x0)/1600*AW+.05,.035,(y1-y0)/2263*AH+.05,(0,.022,0),lai,.01); q.parent=o; o.parent=cad; return o
Z=[zone('menu',90,1765,1510,1882),zone('heure',110,1900,770,2150),zone('prix',830,1900,1490,2150)]
# --- le prix en néon sur le toit
nm=lum('neon',(1,.36,.12),0); nb=next(k for k in nm.node_tree.nodes if k.type=='BSDF_PRINCIPLED'); nb.inputs['Base Color'].default_value=(.02,.012,.012,1); nb.inputs['Emission Color'].default_value=(1,.4,.05,1); nb.inputs['Roughness'].default_value=.7; neo=txt('39 €',4.72,1.95,nm,.05,FY-.1); nc=neo.data; tub=neo.copy(); tub.data=neo.data.copy(); tub.data.extrude=.12; tub.data.bevel_depth=.045; tub.data.materials.clear(); tub.data.materials.append(mur); tub.location.y=FY+.1; S.collection.objects.link(tub)
for x_ in(-1.6,0,1.6): boite('tige',.06,.06,.6,(x_,FY+.1,4.5),lai,.01)
nl=bpy.data.lights.new('nl','AREA'); nl.color=(1,.42,.16); nl.size=2.6; no=bpy.data.objects.new('nl',nl); no.location=(0,FY-1.3,5.4); no.rotation_euler=(Vector((0,-.5,0))-no.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(no)
# --- guirlande : 26 ampoules, éteintes puis allumées
AM=[]; on_=lum('amp',(1,.7,.32),22); off,_=mat('ampe',(.25,.2,.14),.3,.2); mb=bpy.data.meshes.new('am'); q=bmesh.new(); bmesh.ops.create_icosphere(q,subdivisions=2,radius=.062); q.to_mesh(mb); q.free(); mb2=mb.copy(); mb.materials.append(off); mb2.materials.append(on_); PT=[]
for i in range(27):
    u=i/26; s4=(u*3)%1 if i<26 else 1; X_=-3.35+6.7*u; Zg=4.2-.42*4*s4*(1-s4); PT.append((X_,FY-.42,Zg)); o=bpy.data.objects.new('a',mb); o.location=PT[-1]; S.collection.objects.link(o); p2=bpy.data.objects.new('a2',mb2); p2.location=PT[-1]; S.collection.objects.link(p2); AM.append(p2)
cv=bpy.data.curves.new('fil','CURVE'); cv.dimensions='3D'; cv.bevel_depth=.012; sp=cv.splines.new('POLY'); sp.points.add(len(PT)-1); [setattr(sp.points[i],'co',(*p_,1)) for i,p_ in enumerate(PT)]; cv.materials.append(mur); S.collection.objects.link(bpy.data.objects.new('fil',cv))
gl=bpy.data.lights.new('gl','AREA'); gl.color=(1,.7,.36); gl.size=5; gl.shape='RECTANGLE'; gl.size_y=.5; go=bpy.data.objects.new('gl',gl); go.location=(0,FY-1.6,4.4); go.rotation_euler=(Vector((0,-1.5,-.6))-go.location).to_track_quat('-Z','Y').to_euler(); S.collection.objects.link(go)
# --- les vaisseaux
coq,_=mat('coque',(.72,.68,.6),.55,.24); ver,vb2=mat('verriere',(.02,.03,.05),.2,.05); pha=lum('phare',(1,.93,.78),30); feu=lum('feu',(1,.1,.03),18); an=lum('anneau',(1,.62,.25),7)
def vaisseau(i):
    r=bpy.data.objects.new(f'v{i}',None); S.collection.objects.link(r)
    def s_(rad,sc_,l,M):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40,ring_count=20,radius=rad,location=l); o=bpy.context.object; o.scale=sc_; o.data.materials.append(M); bpy.ops.object.shade_smooth(); o.parent=r
    s_(.5,(1.25,.85,.34),(0,0,0),coq); s_(.27,(1.15,.9,.8),(.08,0,.13),ver); bpy.ops.mesh.primitive_torus_add(major_radius=.4,minor_radius=.025,major_segments=48,minor_segments=8,location=(0,0,-.1)); o=bpy.context.object; o.scale=(1.2,.82,1); o.data.materials.append(an); o.parent=r
    for y_ in(-.2,.2): s_(.055,(1,1,1),(.57,y_,.0),pha); s_(.045,(1,1,1),(-.58,y_,.02),feu)
    d=bpy.data.lights.new('sp','SPOT'); d.energy=260; d.spot_size=.7; d.spot_blend=.8; d.color=(1,.9,.72); d.shadow_soft_size=.08; o=bpy.data.objects.new('sp',d); o.location=(.66,0,0); o.rotation_euler=(0,-math.pi/2,0); o.parent=r; S.collection.objects.link(o); return r
VA=[vaisseau(i) for i in range(3)]
POS=[Vector((-1.62,-2.5,.35)),Vector((1.72,-2.9,.55)),Vector((1.95,-.9,3.05))]; PAS=[(0.0,1,-1.2,1.5,.62),(.42,-1,.2,2.9,.6),(.86,1,-2.4,.8,.5)]
# --- poussière de l'atterrissage
pm2,_=mat('grain',(.35,.29,.22),.1,.7); rnd=random.Random(5); mg=bpy.data.meshes.new('gr'); q=bmesh.new(); bmesh.ops.create_icosphere(q,subdivisions=1,radius=1); q.to_mesh(mg); q.free(); mg.materials.append(pm2); PO=[]
for i in range(170): o=bpy.data.objects.new('gr',mg); S.collection.objects.link(o); an_=rnd.uniform(3.0,6.4); v_=rnd.uniform(1,4.2); PO.append((o,Vector((rnd.uniform(-1.5,1.5),AY-.2,Hh)),Vector((v_*.8*math.cos(an_),v_*.7*math.sin(an_),rnd.uniform(1.2,4.4))),rnd.uniform(.012,.05)))
# --- temps
q3=lambda u:1-(1-min(1,max(0,u)))**3
CHOC=T[2]+.3; REC=T[1]-.2
CAM=[(0,1.62,1.68,.07),(REC-.12,1.78,1.68,-.05),(REC+.62,17.2,2.55,.12),(T[2]+.0,16.2,2.5,.05),(T[3]-.25,14.8,2.35,-.1),(T[3]+.42,9.7,AZ-.12,.1),(K['heure'],9.3,AZ-.1,-.02),(K['prix']+.45,8.9,AZ-.1,-.1),(T[4]-.12,9.3,AZ,-.08),(T[4]+.5,13.2,3.6,.1),(T[5]+.55,12.5,3.65,-.02),(T[5]+1.3,17.2,1.36,-.1),(K['duree'],16.4,1.4,.08)]
def cam_(t):
    i=max(0,min(len(CAM)-2,sum(1 for c in CAM if c[0]<=t)-1)); A,B=CAM[i],CAM[i+1]; u=min(1,max(0,(t-A[0])/(B[0]-A[0]))); rap=abs(math.log(B[1]/A[1]))>.35; e=u*u*u*(u*(6*u-15)+10) if rap else lis(u)*.5+u*.5
    return math.exp(math.log(A[1])*(1-e)+math.log(B[1])*e),A[2]*(1-e)+B[2]*e,A[3]*(1-e)+B[3]*e
def etat(t):
    d,z_,h=cam_(t); r=t-CHOC; w=ressort(r,.07,7,44); by=FY if t<T[2] else AY; cam.data.dof.aperture_fstop=6 if d<4 else 1.6 if d<9 else .8; cam.data.dof.focus_distance=d
    l=(d*math.sin(h),by-d*math.cos(h),z_+.05*d*.6*(1 if d>4 else .1)); vise(FR_,l,(0,by,z_+w),.012*math.sin(t*2.1))
def img(f):
    global FR_
    for FR_ in(f-1,f,f+1):
        t=FR_/30; etat(t); r=t-CHOC
        # papier : tremble au passage des vaisseaux puis s'envole
        u=max(0,t-(CHOC-.04)); tr=sum(math.exp(-7*abs(t-(T[1]+.35+p_[0]+.28))) for p_ in PAS)*.06; cle(pa.o,FR_,PP+Vector((1.2*u,-5.5*u,2.4*u-1.0*u*u)),(tr*math.sin(t*60)+3.5*u,.035+tr*.5*math.sin(t*47)+2*u,4*u))
        for s_o,x_ in zip(SC,(-.2,.21)): cle(s_o,FR_,PP+Vector((x_+(x_*4)*u,-.03-3*u,.325+1.5*u)))
        # affiche
        k=min(1,max(0,(t-(CHOC-.34))/.34))**2; cle(cad,FR_,(0,AY,AZ+15*(1-k)+(abs(ressort(r,.3,7,12)) if r>0 else 0)),(ressort(r,.07,6,17)-.03*k,0,math.radians(20*(1-k))+ressort(r,.05,5,13)))
        for o,m in zip(Z,('menu','heure','prix')):
            e=t-K[m]+.05; g=0 if e<0 else (1-math.exp(-11*e)*math.cos(15*e)); g*=1-lis((t-(T[4]-.25))/.25); cle(o,FR_,(o.location.x,-.02-.42*g,o.location.z),(.0,0,.0)); o.scale=(1+.07*g,)*3; o.keyframe_insert('scale',frame=FR_)
        # néon : trois hoquets puis plein feu
        e=t-K['trente']+.04; n_=0 if e<0 else 1 if e>.42 or e<.05 or .1<e<.2 or .28<e<.34 else .12; nb.inputs['Emission Strength'].default_value=.0+2.1*n_*(1+.05*math.sin(t*50)); nl.energy=.1+520*n_
        # guirlande
        for i,o in enumerate(AM): e=t-(T[5]-.05)-abs(i-13)*.035; o.scale=(1.05*max(0.0001,min(1.25,1-math.exp(-16*e)*math.cos(20*e))) if e>0 else .0001,)*3; o.keyframe_insert('scale',frame=FR_)
        g=lis((t-T[5]+.05)/.5); gl.energy=.1+420*g; vb.inputs['Emission Strength'].default_value=.95+.9*g
        # vaisseaux : ils filent, puis freinent devant l'affiche
        for i,(o,p_,(dl,sg,y_,z2,du)) in enumerate(zip(VA,POS,PAS)):
            t1=T[1]+.32+dl; u=(t-t1)/du
            if t<T[2]-.05: X_=sg*(-10+20*u); l=(X_ if -.6<u<1.6 else 40,y_,z2+.12*math.sin(X_)); ro=(sg*.18,0,0 if sg>0 else math.pi)
            else:
                sd=-1 if p_.x<0 else 1; e=q3((t-CHOC+.12-.16*i)/.85); b=math.exp(-((t-CHOC-.35-.16*i)/.22)**2); at=math.atan2(AY-p_.y,-p_.x); pose=0
                l=(p_.x+sd*13*(1-e),p_.y-2*(1-e),p_.z+1.0*(1-e)+.06*math.sin(t*2.3+i*2)*(1-pose)-(p_.z-(Hh+.42))*pose*(0 if i==2 else 1)); ro=(0,-.5*b,at if sd<0 else at)
            cle(o,FR_,l,ro)
        for o,l,v_,s_ in PO:
            t_=max(0,r); o.location=l+v_*t_*.8+Vector((0,0,-1.5*t_*t_)); o.scale=(s_ if r>0 and o.location.z>Hh-.1 else .0001,)*3; o.keyframe_insert('location',frame=FR_); o.keyframe_insert('scale',frame=FR_)
    t=f/30; e=t-K['trente']+.04
L=[int(q) for q in IMAGES.split(',')] if '-' not in IMAGES else list(range(int(IMAGES.split('-')[0]),int(IMAGES.split('-')[1])+1)); S.frame_start,S.frame_end=-1,NB; t0=time.time()
for f in L:
    n=f'{OUT}_{f:03d}.png'
    if os.path.exists(n): continue
    neo.hide_render=tub.hide_render=f/30<T[3]+.5; img(f); fx=f/30; S.frame_set(f)
    # réglages sans clé : ceux de l'image courante
    FR_=f; d,_z,_h=cam_(fx); cam.data.dof.aperture_fstop=6 if d<4 else 1.6 if d<9 else .8; cam.data.dof.focus_distance=d
    R.filepath=n; bpy.ops.render.render(write_still=True); print('IMAGE',f,round(time.time()-t0),'s',flush=True)
print('FINI')
