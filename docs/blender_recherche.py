# « Un client vous cherche » (janvier 2027) : un téléphone géant posé dans l'espace. La lumière (le client) part de la recherche, passe devant la fiche éteinte et file chez le concurrent.
# /home/user/blender-env/bin/python docs/blender_recherche.py film SORTIE L H ECHANTILLONS 0,40|0-360 TEMPS.json   (textures : docs/blender_recherche_textures.cjs)
import sys,os,json
_s=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'blender_flyer.py')).read().split("if PLAN=='accroche'")[0].replace("scratchpad/bl/'","scratchpad/bl/g/'"); exec(_s)
import bmesh
K=json.load(open(a[7])); NB=int(K['duree']*30)+2; T=K['T']; ZC=4.15
pl.location=(-11,58,3); so.location=(-64,80,32); so.rotation_euler=(Vector(pl.location)-Vector(so.location)).to_track_quat('-Z','Y').to_euler()
q3=lambda u:1-(1-min(1,max(0,u)))**3
rebond=lambda e,k=9,w=16:0 if e<=0 else 1-math.exp(-k*e)*math.cos(w*e)
def lum(n,c,f):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=next(k for k in M.node_tree.nodes if k.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=f; return M,b
def objet(n,m,l,par=None): o=bpy.data.objects.new(n,m); S.collection.objects.link(o); o.location=l; o.parent=par; return o
def vide(n,l,par=None): return objet(n,None,l,par)
def dalle(n,w,h,d,r,M,l,par=None,b=.025,seg=10):
    """plaque aux coins ronds ; sa face avant est à y = l.y, elle s'enfonce de d"""
    m=bpy.data.meshes.new(n); q=bmesh.new(); V=[]
    for cx,cz,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for i in range(seg+1): t=math.radians(a0+90*i/seg); V.append(q.verts.new((cx+r*math.cos(t),0,cz+r*math.sin(t))))
    f=q.faces.new(V); q.normal_update()
    if f.normal.y>0: f.normal_flip()
    e=bmesh.ops.extrude_face_region(q,geom=[f]); bmesh.ops.translate(q,vec=(0,d,0),verts=[v for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(q,faces=q.faces[:])
    if b: bmesh.ops.bevel(q,geom=[k for k in q.edges if abs(k.verts[0].co.y-k.verts[1].co.y)<1e-6],offset=b,segments=2,affect='EDGES')
    q.to_mesh(m); q.free(); m.materials.append(M); [setattr(p,'use_smooth',len(p.vertices)<5) for p in m.polygons]; return objet(n,m,l,par)
def panneau(n,img,w,h,l,par,em,rond=False):
    M,b=mat(n,(1,1,1),0,.45); N=M.node_tree; t=N.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+img,check_existing=True); N.links.new(t.outputs[0],b.inputs['Base Color']); N.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=em
    P=[(w/2*math.cos(TAU*i/64),0,h/2*math.sin(TAU*i/64)) for i in range(64)] if rond else [(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)]
    m=bpy.data.meshes.new(n); m.from_pydata(P,[],[tuple(range(len(P)))]); u=m.uv_layers.new(); [setattr(u.data[i],'uv',(p[0]/w+.5,p[2]/h+.5)) for i,p in enumerate(P)]; m.materials.append(M); return objet(n,m,l,par),b
TAU=2*math.pi
def mot(s,taille,M,l,par,prof=.02,al='CENTER'):
    o=txt(s,0,taille,M,prof); o.data.align_x=al; o.data.bevel_depth=.004; o.data.offset=-.0045; o.data.bevel_resolution=2; o.data.space_character=1.07; o.location=l; o.parent=par; return o
# --- matières
tit,_=mat('titane',(.16,.16,.17),1,.26); ecr,eb=mat('ecran',(.010,.011,.016),0,.16); nuitM,_=mat('fiche',(.030,.032,.042),.1,.38); creux,_=mat('creux',(.004,.004,.006),0,.8); ivo,ib=mat('ivoire2',(.86,.82,.74),0,.35); ib.inputs['Emission Color'].default_value=(.95,.9,.8,1); ib.inputs['Emission Strength'].default_value=.28; enc,_=mat('encre',(.012,.013,.02),0,.4); gri,gb=mat('gris',(.36,.37,.41),.2,.45); orL,ob=mat('orL',(.83,.5,.2),1,.22); ob.inputs['Emission Color'].default_value=(1,.62,.25,1); ob.inputs['Emission Strength'].default_value=.12
# --- le téléphone
TEL=vide('tel',(0,0,ZC)); PW,PH=3.3,6.7
dalle('chassis',PW,PH,.42,.46,tit,(0,0,0),TEL,.06); dalle('ecran',PW-.2,PH-.2,.05,.38,ecr,(0,-.015,0),TEL,.01); dalle('filet',PW+.03,PH+.03,.05,.47,orL,(0,.18,0),TEL,.015)
dalle('ilot',.8,.16,.03,.079,creux,(0,-.03,2.98),TEL,.005)
# --- la recherche
RE=vide('re',(0,-.03,2.22),TEL); dalle('capsule',2.86,.68,.2,.335,ivo,(0,-.2,0),RE,.04); dalle('capL',2.95,.77,.1,.38,orL,(0,-.1,0),RE,.03)
def loupe(par,k,ep):
    r=vide('loupe',(0,0,0),par); bpy.ops.mesh.primitive_torus_add(major_radius=k,minor_radius=ep,major_segments=64,minor_segments=16,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(or_); o.parent=r; bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_cylinder_add(radius=ep*1.25,depth=k*1.25,vertices=32,location=(k*1.16,0,-k*1.16),rotation=(0,-math.pi/4,0)); o=bpy.context.object; o.data.materials.append(or_); o.parent=r; bpy.ops.object.shade_smooth(); return r
PL=loupe(RE,.13,.03); PL.location=(-1.09,-.24,.02); GL=loupe(None,.95,.085)
vm,vb_=mat('verre',(1,1,1),0,.02); vb_.inputs['Transmission Weight'].default_value=1; vb_.inputs['IOR'].default_value=1.35; bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.93); VE=bpy.context.object; VE.scale=(1,.2,1); VE.data.materials.append(vm); bpy.ops.object.shade_smooth(); VE.parent=GL
MOTS_=[]; NOM='votre nom'; cx=0
prov=mot(NOM,.42,enc,(0,0,0),None,al='LEFT'); 
def larg(s): prov.data.body=s; bpy.context.view_layer.update(); return prov.dimensions.x
X0=-.78
for i,c_ in enumerate(NOM):
    if c_==' ': continue
    MOTS_.append((i,mot(c_,.42,enc,(X0+larg(NOM[:i+1])-larg(c_),-.215,-.13),RE,.03,'LEFT')))
FIN=[X0+larg(NOM[:i+1])+.12 if NOM[i]!=' ' else X0+larg(NOM[:i])+.2 for i in range(len(NOM))]; bpy.data.objects.remove(prov); curs=dalle('curseur',.035,.4,.03,.012,orL,(X0,-.235,0),RE,.004)
# --- les deux fiches
FW,FH=2.9,2.06; ZA,ZB=.62,-1.72; TU=.8
def fiche(n,titre,z,clair):
    r=vide(n,(0,-.03,z),TEL); dalle(n+'d',FW,FH,.13,.2,nuitM,(0,-.13,0),r,.03); M,b=lum(n+'l',(1,.6,.24),0); b.inputs['Base Color'].default_value=(.1,.08,.06,1); dalle(n+'c',FW+.09,FH+.09,.07,.24,M,(0,-.07,0),r,.02)
    m,mb=lum(n+'t',(.93,.88,.78),.5); mb.inputs['Metallic'].default_value=0; t=mot(titre,.25,m,(-FW/2+.2,-.145,.55),r,.015,'LEFT'); G=[]
    for i,x_ in enumerate((-.94,0,.94)):
        dalle(n+'x',TU+.05,TU+.05,.05,.1,creux,(x_,-.137,-.38),r,.01); G.append(x_)
    return r,b,mb,G
FA,la,ta,GX=fiche('a','Votre commerce',ZA,0); FB,lb_,tb,_g=fiche('b','Concurrent',ZB,1)
def tuile(n,img,par,x_,em,am):
    r=vide(n,(x_,-.16,-.38),par); d,b=panneau(n+'p',img,TU-.03,TU-.03,(0,-.056,0),r,em); dalle(n+'e',TU,TU,.09,.07,nuitM if 'non' in img else ivo,(0,-.05,0),r,.012); L=[]
    if 'horaires' in img:
        for lg,ep in((.10,.022),(.15,.016)): h=dalle(n+'h',ep,lg,.012,.006,gri if 'non' in img else enc,(0,-.075,0),r,.002); [setattr(v.co,'z',v.co.z+lg*.42) for v in h.data.vertices]; h.location=(0,-.075,.085); L.append(h)
    return r,b,L
NOMS=('site','photos','horaires'); TB=[tuile('b'+n,n+'_oui.png',FB,x_,.45,1) for n,x_ in zip(NOMS,GX)]; TN=[tuile('n'+n,n+'_non.png',FA,x_,.55,0) for n,x_ in zip(NOMS,GX)]; TO=[tuile('o'+n,n+'_oui.png',FA,x_,.55,1) for n,x_ in zip(NOMS,GX)]
def bouton(par):
    r=vide('bt',(FW/2-.36,-.16,.62),par); bpy.ops.mesh.primitive_cylinder_add(radius=.255,depth=.1,vertices=64,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(orL); o.parent=r; p,b=panneau('ap','appel.png',.49,.49,(0,-.052,0),r,.8,True); A=[]
    for i in range(3):
        M,e=lum('onde',(1,.62,.26),5); bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.02,major_segments=72,minor_segments=8,rotation=(math.pi/2,0,0)); w=bpy.context.object; w.data.materials.append(M); w.parent=r; w.location=(0,-.05,0); A.append((w,e))
    return r,A
BB,OB=bouton(FB); BA,OA=bouton(FA)
# --- la lumière du client et sa traînée
cm,cb=lum('client',(1,.74,.4),26); CO=[]
for i in range(34): bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=.13*(1-i/35)**1.3,location=(0,0,-20)); o=bpy.context.object; o.data.materials.append(cm if i<8 else lum('tr',(1,.6,.25),14*(1-i/34)**1.6)[0]); bpy.ops.object.shade_smooth(); CO.append(o)
cl=bpy.data.lights.new('cl','POINT'); cl.color=(1,.7,.36); cl.shadow_soft_size=.2; clo=objet('cl',cl,(0,0,0))
al_=bpy.data.lights.new('al','AREA'); al_.color=(1,.7,.4); al_.size=3; alo=objet('al',al_,(0,-3.2,ZC+ZA+1.8)); alo.rotation_euler=(Vector((0,0,ZC+ZA))-alo.location).to_track_quat('-Z','Y').to_euler()
# éclats de chute et poussière d'or en suspension
rnd=random.Random(3); mg=bpy.data.meshes.new('gr'); q=bmesh.new(); bmesh.ops.create_icosphere(q,subdivisions=1,radius=1); q.to_mesh(mg); q.free(); mg.materials.append(orL); PO=[(objet('po',mg,(0,0,0)),Vector((rnd.uniform(-4,4),rnd.uniform(-4.5,3),rnd.uniform(.4,8.5))),rnd.uniform(.006,.02),rnd.uniform(0,6)) for _ in range(120)]
EC=[[(objet('ec',mg,(0,0,-9)),Vector((rnd.uniform(-1,1),rnd.uniform(-1.6,-.2),rnd.uniform(-.4,1.4))),rnd.uniform(.012,.035)) for _ in range(22)] for _ in range(4)]
# --- instants
CH=[K['site'],K['photos'],K['horaires']]; RET=[T[4]+.12,T[4]+.36,T[4]+.6]; TAPE=[T[1]-.02+i*(K['pret']-.12-T[1])/len(NOM) for i in range(len(NOM))]; APP=K['appelle']; DEP=T[2]-.32; ARR=T[2]+.12; BIF=K['concurrent']-.02; FINC=T[5]-.18; TOUCHE=T[5]+.22
P_re=Vector((1.1,-.5,ZC+2.22)); P_a=Vector((.45,-.75,ZC+ZA+.2)); P_bt=Vector((FW/2-.36,-.34,ZC+ZB+.62)); P_ba=Vector((FW/2-.36,-.34,ZC+ZA+.62))
def bez(p,c1,c2,q_,u): v=1-u; return p*v**3+c1*3*v*v*u+c2*3*v*u*u+q_*u**3
def client(t):
    if t<DEP: return None
    if t<ARR: return bez(P_re,P_re+Vector((1.6,-1.6,-.1)),P_a+Vector((1.6,-1.5,.6)),P_a,lis((t-DEP)/(ARR-DEP)))
    if t<BIF: u=t-ARR; return P_a+Vector((-.75*lis(u/(BIF-ARR)),-.1*math.sin(6*u),.10*math.sin(9*u)))
    pa=P_a+Vector((-.75,0,0))
    if t<APP: return bez(pa,pa+Vector((-1.9,-1.5,-.2)),P_bt+Vector((-2.4,-1.6,-.1)),P_bt,lis((t-BIF)/(APP-BIF)))
    if t<FINC: return P_bt
    if t<TOUCHE: return bez(P_bt,P_bt+Vector((1.7,-1.6,.3)),P_ba+Vector((1.5,-1.4,-.4)),P_ba,lis((t-FINC)/(TOUCHE-FINC)))
    return P_ba
# caméra : t, distance, x visé, z visé, angle, hauteur
CAM=[(0,9.4,.2,2.28,.62,.35),(T[1]-.3,8.2,.1,2.15,.30,.3),(T[1]+.25,7.3,-.05,2.2,-.24,.15),(K['pret'],7.7,.05,2.15,-.05,-.1),(DEP+.05,8.3,.1,1.95,.12,0),(ARR+.1,9.3,.1,1.0,.34,.2),(BIF+.1,9.7,0,.7,.18,.3),(APP+.05,10.3,.0,-.15,-.34,.4),(T[3]-.3,10.7,.0,-.05,-.42,.3),(T[3]+.12,8.5,.0,1.1,-.12,-.3),(K['horaires']+.35,8.9,.0,.95,.26,-.2),(T[4]+.1,9.6,.0,1.05,.34,.3),(T[4]+.95,8.8,.0,1.12,-.2,.4),(T[5]+.25,9.5,.0,1.0,-.3,.3),(T[5]+1.1,14.2,.0,.25,.2,.2),(K['duree'],13.5,.0,.25,.36,.3)]
def cam_(t):
    i=max(0,min(len(CAM)-2,sum(1 for c in CAM if c[0]<=t)-1)); A,B=CAM[i],CAM[i+1]; u=min(1,max(0,(t-A[0])/(B[0]-A[0]))); P,Q=CAM[max(0,i-1)],CAM[min(len(CAM)-1,i+2)]
    # Hermite monotone : la caméra ne s'arrête jamais net
    r=[]
    for j in range(1,6):
        d=(B[j]-A[j])/(B[0]-A[0]); m0=0 if i==0 else (A[j]-P[j])/(A[0]-P[0]); m1=0 if i+2>=len(CAM) else (Q[j]-B[j])/(Q[0]-B[0]); m0=0 if m0*d<=0 else 2*m0*d/(m0+d); m1=0 if m1*d<=0 else 2*m1*d/(m1+d); h=B[0]-A[0]; r.append((2*u**3-3*u*u+1)*A[j]+(u**3-2*u*u+u)*h*m0+(-2*u**3+3*u*u)*B[j]+(u**3-u*u)*h*m1)
    return r
def visible(o,k,f): o.scale=(max(.0001,k),)*3; o.keyframe_insert('scale',frame=f)
def pose(f):
    t=f/30; d,vx,vz,h,ht=cam_(t); se=sum(ressort(t-q_,am,8,46) for q_,am in((APP,.05),(CH[0],.04),(CH[1],.04),(CH[2],.055),(RET[2]+.22,.03),(TOUCHE,.05)))
    l=(vx+d*math.sin(h),-d*math.cos(h),ZC+vz+ht); vise(f,l,(vx,-.1,ZC+vz+se),.02*math.sin(t*1.3)+.3*se); cam.data.dof.aperture_fstop=.9; cam.data.dof.focus_distance=d-.2
    cle(TEL,f,(0,0,ZC+.05*math.sin(t*1.7)),(.018*math.sin(t*1.25),0,.03*math.sin(t*.9)))
    # grande loupe : traverse l'accroche puis rejoint la barre
    u=t/(T[1]-.12); k=lis((u-.62)/.38); g=.9*math.sin(t*2.6); gl=Vector((.75-.8*lis(t/1.0)+.2*lis((t-.85)/.6),-1.55+.1*math.sin(t*4),ZC+2.1-.18*g)).lerp(Vector((-1.09,-.3,ZC+2.24)),k); cle(GL,f,gl,(.2*g,.25*math.sin(t*2.2)*(1-k),-.45+.5*lis(t/1.2))); visible(GL,(1-k*.86) if u<1 else 0,f); visible(PL,1 if u>=1 else 0,f)
    # la frappe
    n=sum(1 for q_ in TAPE if t>=q_); jo=sum(ressort(t-q_,.028,16,60) for i,q_ in enumerate(TAPE) if NOM[i]!=' '); cle(RE,f,(0,-.03+jo-.12*rebond(t-(K['pret']+.02))*(1-lis((t-T[2])/.3)),2.22)); 
    for i,o in MOTS_: e=t-TAPE[i]; visible(o,min(1.35,rebond(e,14,22)),f)
    cle(curs,f,((X0 if n==0 else FIN[n-1]),-.235,0)); visible(curs,1 if (t*2.4)%1<.6 or T[1]-.1<t<K['pret'] else 0,f)
    # fiches
    vb=lis((t-(APP-.05))/.2)*(1-lis((t-T[4])/.35)); va=lis((t-RET[2]-.1)/.3); som=lis((t-BIF)/.3)*(1-lis((t-T[4])/.3))
    cle(FB,f,(0,-.03-.42*rebond(t-APP+.04,8,13)*(1-lis((t-T[4])/.4))+.0,ZB),(0,0,0)); cle(FA,f,(0,-.03+.0*som-.5*rebond(t-RET[2]-.16,8,13),ZA),(0,0,0))
    lb_.inputs['Emission Strength'].default_value=5.5*vb; la.inputs['Emission Strength'].default_value=6*va; tb.inputs['Emission Strength'].default_value=.35+.6*vb; ta.inputs['Emission Strength'].default_value=.5-.36*som+.55*va; al_.energy=.1+60*(lis((t-T[3]+.2)/.3)*(1-lis((t-T[5]-.6)/.5)))+60*va
    for (r,b,L),c_ in zip(TB,range(3)):
        b.inputs['Emission Strength'].default_value=.16+.5*vb
        for j,h_ in enumerate(L): h_.rotation_euler=(0,(t*.9+1+j*2),0); h_.keyframe_insert('rotation_euler',frame=f)
    # les tuiles éteintes tombent, chacune sur son mot
    for i,(r,b,L) in enumerate(TN):
        e=t-CH[i]; av=ressort(t-CH[i]+.16,.0,9,30); u=max(0,e); s_=(-1,1,1)[i]; p=(GX[i]+s_*.55*u,-.16-.35*lis((e+.12)/.12)-2.1*u,-.38+.9*u-6.2*u*u); cle(r,f,p,(-3.2*u,s_*1.1*u,s_*2.3*u)); visible(r,1 if u<1.05 else 0,f)
        for j,h_ in enumerate(L): h_.rotation_euler=(0,(t-T[3])*(9+16*j) if t>T[3] else .8+j*2.2,0); h_.keyframe_insert('rotation_euler',frame=f)
    # les tuiles allumées arrivent de l'espace et s'emboîtent
    for i,(r,b,L) in enumerate(TO):
        e=(t-RET[i]+.42)/.42; v=q3(e) if e<1 else 1; s_=(-1,.15,1)[i]; c_=t-RET[i]; p=(GX[i]+s_*3.4*(1-v)**1.2,-.16-4.6*(1-v)+(.05*math.exp(-9*c_)*math.cos(30*c_) if c_>0 else 0),-.38+2.3*(1-v)*(1,.7,1)[i]); cle(r,f,p,((1-v)*2.4,(1-v)*s_*1.5,(1-v)*s_*2.6)); visible(r,min(1,e*3) if e>0 else 0,f)
        for j,h_ in enumerate(L): h_.rotation_euler=(0,(math.radians(300),math.radians(0))[j]+(1-v)*(9+j*8),0); h_.keyframe_insert('rotation_euler',frame=f)
    # appels : ondes
    for r,A,t0,t1 in((BB,OB,APP,T[3]-.05),(BA,OA,TOUCHE,99)):
        viB=1 if r is BB else rebond(t-RET[2]-.12); on=t0<=t<t1; tr=.16*math.sin(t*46)*(1 if on and (t-t0)%.72<.42 else 0); r.rotation_euler=(0,tr,0); r.keyframe_insert('rotation_euler',frame=f); visible(r,viB*(1+.22*max(0,ressort(t-t0,1,7,18))),f)
        for i,(w,e_) in enumerate(A): c_=((t-t0-i*.24)%.72)/.72 if on and t-t0>i*.24 else -1; visible(w,(.3+1.0*q3(c_)) if c_>=0 else 0,f); e_.inputs['Emission Strength'].default_value=7*(1-c_)**1.5 if c_>=0 else 0
    # client
    p=client(t); ab=(1-lis((t-APP)/.12)) if APP<=t<FINC-.05 else 1 if t<TOUCHE else 1-lis((t-TOUCHE)/.14)
    for i,o in enumerate(CO): q_=client(t-i*.008); vis_=0 if p is None or q_ is None else ab; cle(o,f,q_ or P_re); visible(o,vis_*(1+.12*math.sin(t*31)*(i==0)),f)
    cl.energy=.01+(150*ab if p else 0); clo.location=(p+Vector((0,-.35,0))) if p else (0,0,-20); clo.keyframe_insert('location',frame=f)
    for o,b0,s_,ph in PO: o.location=b0+Vector((.25*math.sin(t*.5+ph),0,.22*t+.1*math.sin(t+ph))); o.scale=(s_,)*3; o.keyframe_insert('location',frame=f)
    for G,t0,b0 in zip(EC,CH+[RET[2]],[Vector((x_,-.4,ZC+ZA-.38)) for x_ in GX]+[Vector((0,-.4,ZC+ZA-.8))]):
        e=t-t0
        for o,v_,s_ in G: o.location=b0+v_*2.4*max(0,e)+Vector((0,0,-3.2*max(0,e)**2)); o.scale=(s_*max(0,1-e/.7) if 0<=e<.7 else .0001,)*3; o.keyframe_insert('location',frame=f); o.keyframe_insert('scale',frame=f)
L=[int(q) for q in IMAGES.split(',')] if '-' not in IMAGES else list(range(int(IMAGES.split('-')[0]),int(IMAGES.split('-')[1])+1)); S.frame_start,S.frame_end=-1,NB; t0_=time.time()
for f in L:
    n=f'{OUT}_{f:03d}.png'
    if os.path.exists(n): continue
    for q in(f-1,f+1,f): pose(q)
    S.frame_set(f); pose(f); R.filepath=n; bpy.ops.render.render(write_still=True); print('IMAGE',f,round(time.time()-t0_),'s',flush=True)
print('FINI')
