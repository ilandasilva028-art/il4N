# Série « crayon » : décors 3D de commerces IMAGINAIRES. usage: scenes.py PLAN W H SPP SORTIE [geo.json]
# PLAN: galette|fleur (fond transparent) ; van_avant|van_apres|pack ; boul_avant|boul_apres ; tel_avant|tel_apres
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'base3d.py')).read())
import numpy as np
AP=PLAN.endswith('apres'); EXPO=.42; TRANSP=False
def smooth(o): 
    for p in o.data.polygons: p.use_smooth=True
def maille(n,V,F,m,cols=None):
    me=bpy.data.meshes.new(n); me.from_pydata([tuple(v) for v in V],[],F); me.update(); o=bpy.data.objects.new(n,me); col.objects.link(o); me.materials.append(m); smooth(o)
    if cols is not None:
        a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.c_[cols,np.ones(len(cols))].ravel())
    return o
def vcol(m):
    t=m.node_tree; n=t.nodes.new('ShaderNodeVertexColor'); n.layer_name='Col'; b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED')
    for l in list(b.inputs['Base Color'].links): t.links.remove(l)
    t.links.new(n.outputs[0],b.inputs['Base Color']); return m
def galette(R=.5):
    nr,nt=230,900; r=np.linspace(0,1,nr); th=np.linspace(0,2*np.pi,nt,endpoint=False); rr,tt=np.meshgrid(r,th,indexing='ij'); rng=np.random.default_rng(5)
    from numpy.fft import rfft2,irfft2
    ns=rng.standard_normal((nr,nt)); k=np.exp(-((np.fft.fftfreq(nr)[:,None]*26)**2+(np.fft.rfftfreq(nt)[None]*46)**2)); ns=irfft2(rfft2(ns)*k,(nr,nt)); ns/=ns.std()
    q=np.abs(((tt*22/(2*np.pi)+2.6*rr**1.4)%1)-.5)*2; w=np.clip(rr*22*.045*2.2,.05,1); arc=np.exp(-((1-q)/(.10+.02/np.maximum(rr,.08)))**2)*np.clip((rr-.07)/.05,0,1)*np.clip((.86-rr)/.04,0,1)
    bord=np.exp(-((rr-.885)/.016)**2); fest=1+.022*np.abs(np.sin(tt*21))*np.clip((rr-.8)/.2,0,1); dome=.105*np.sqrt(np.clip(1-(rr/.90)**4,0,1))+.045*np.sqrt(np.clip(1-((rr-.93)/.075)**2,0,1))*(rr>.86)
    feu=.0035*np.sin(rr*170+ns)*np.clip((rr-.9)/.05,0,1); z=R*2*(dome*.62-.017*arc-.012*bord+.0016*ns+feu*.5); z[0]=z[0].mean(); X=rr*fest*R*np.cos(tt); Y=rr*fest*R*np.sin(tt)
    V=np.c_[X.ravel(),Y.ravel(),z.ravel()]; F=[(i*nt+j,(i+1)*nt+j,(i+1)*nt+(j+1)%nt,i*nt+(j+1)%nt) for i in range(nr-1) for j in range(nt)]
    c1,c2,c3=[np.array(lin(h)[:3]) for h in('#F3C468','#CF7A22','#7E3A10')]; b=np.clip(.52+.20*ns*.6-.75*arc-.5*bord+.35*(rr>.9)*np.abs(np.sin(tt*21)),0,1)[...,None]; cc=np.where(b<.5,c1+(c2-c1)*b*2,c2+(c3-c2)*(b*2-1)*.75)
    return maille('gal',V,F,vcol(mat('ga','#D98A2B',.34,0,.25,(60,60,60),0,0,.55)),cc.reshape(-1,3))
def fleur(x,y,z,s,cs,seed=1,ry=0,rz=0,ouv=1.0):
    g=np.random.default_rng(seed); root=bpy.data.objects.new('fl',None); col.objects.link(root); root.location=(x,y,z); root.rotation_euler=(ry,0,rz); m=vcol(mat('pet%d%f'%(seed,x),cs[0],.6)); m.node_tree.nodes; a,b=[np.array(lin(h)[:3]) for h in cs]; k=0
    for L,(n,t,ln) in enumerate([(7,1.38,1.0),(8,1.12,.95),(9,.86,.88),(9,.60,.80),(8,.38,.70),(7,.20,.58),(5,.07,.46)]):
        for i in range(n):
            nu,nv=11,12; u,v=np.meshgrid(np.linspace(-1,1,nu),np.linspace(0,1,nv)); wd=.52*np.sin(np.pi*np.clip(v*.74+.08,0,1))**.7*ln; ph=g.random()*6
            px=u*wd; ruf=.018*np.sin(u*6+ph)*v**3; py=-.20*(u*wd/.46)**2+ruf-.24*np.sin(v*np.pi*.8)*.8; pz=v*ln+.016*np.cos(u*7+ph)*v**4-.34*ln*np.abs(u)**2.6*v**2
            tl=(t+g.normal(0,.07))*ouv; ang=2*np.pi*(i+.5*(L%2))/n+g.normal(0,.10); yy=py*np.cos(tl)+pz*np.sin(tl); zz=-py*np.sin(tl)+pz*np.cos(tl); ca,sa=np.cos(ang),np.sin(ang)
            V=np.c_[(px*ca-yy*sa).ravel(),(px*sa+yy*ca).ravel(),zz.ravel()]*s; F=[(p*nu+q,p*nu+q+1,(p+1)*nu+q+1,(p+1)*nu+q) for p in range(nv-1) for q in range(nu-1)]
            mix=np.clip(v**1.9+g.normal(0,.06),0,1)[...,None]; o=maille('p',V,F,m,(a+(b-a)*mix).reshape(-1,3)); o.parent=root; d=o.modifiers.new('s','SUBSURF'); d.levels=1; d.render_levels=1
    return root
def feuille(x,y,z,L,rz,ry,m):
    u,v=np.meshgrid(np.linspace(-1,1,7),np.linspace(0,1,12)); w=.22*np.sin(np.pi*v**.8)*L; X=u*w; Y=v*L; Z=.10*np.abs(u)*L*np.sin(np.pi*v)-.16*L*v**2+.12*L*v; o=maille('fe',np.c_[X.ravel(),Y.ravel(),Z.ravel()],[(p*7+q,p*7+q+1,(p+1)*7+q+1,(p+1)*7+q) for p in range(11) for q in range(6)],m); o.location=(x,y,z); o.rotation_euler=(ry,0,rz); return o
bg.inputs[0].default_value=(.6,.7,.95,1)
if PLAN=='galette':
    galette(); TRANSP=True; bg.inputs[1].default_value=.35; area((-1.6,1.7,1.5),(0,0,0),.7,70,(1,.88,.72)); area((1.8,-1.2,1.8),(0,0,0),1.5,16,(.85,.9,1)); vise((0,-.001,6),(0,0,0),1.12); EXPO=.3
elif PLAN in('eclosion','feuille'):   # la fleur s'ouvre, image par image ; ou une feuille seule
    TRANSP=True; bg.inputs[1].default_value=.5; area((-1.5,-1.2,2.2),(0,0,.2),.8,55,(1,.93,.86)); area((1.6,1,1.2),(0,0,.2),1.2,20,(1,.75,.8)); vise((.0,-1.3,3.2),(0,-.02,.12),1.28); EXPO=.2
    if PLAN=='feuille': feuille(0,-.55,0,1.1,0,.05,mat('fv','#3F7048',.5,0,.2,(40,40,40),0,.25))
elif PLAN=='fleur':
    fleur(0,0,0,.5,('#C2264F','#F7A6B8'),3); TRANSP=True; bg.inputs[1].default_value=.5; area((-1.5,-1.2,2.2),(0,0,.2),.8,55,(1,.93,.86)); area((1.6,1,1.2),(0,0,.2),1.2,20,(1,.75,.8)); vise((.0,-1.3,3.2),(0,-.02,.12),1.28); EXPO=.2
elif PLAN.startswith('van'):
    blanc=mat('bl','#E4E3DE',.32,0,.03,(6,6,6),0,.04,.6); gris=mat('gr','#3A3C40',.6,0,.2,(20,20,20)); noir=mat('n','#0D0E10',.55); caou=mat('ca','#17181A',.85,0,.4,(30,30,30)); chrome=mat('ch','#C9CCD2',.2,1); joint=mat('jo','#191A1C',.8)
    rouge=mat('ro','#C01010',.15,0,0,(1,1,1),.5,0,1); orange=mat('or','#E88312',.2,0,0,(1,1,1),.25,0,1); clair=mat('cl','#E8E8E4',.15,0,0,(1,1,1),.2,0,1)
    asph=mat('as','#4B4C52',.62,0,.9,(26,26,26),0,.3); box(0,4,-.02,26,30,.04,asph,0)
    for y in(-1.2,2.2,5.6): box(-2.0,y,.004,.13,1.9,.006,mat('li%f'%y,'#DEDCD4',.7,0,.3,(20,20,20),0,.12),0)
    sol=[o for o in bpy.data.objects if o.type=='MESH']; c=box(0,2.2,1.38,2.0,4.4,2.02,blanc,.13); c.modifiers['b'].segments=8
    for x in(-.965,.965): pass
    # portes : joints, charnières, poignée
    box(0,-.012,1.44,.012,.03,1.66,joint,0); box(0,-.012,2.285,1.76,.03,.012,joint,.0); box(0,-.012,.60,1.76,.03,.012,joint,0)
    for x in(-.885,.885): box(x,-.012,1.44,.012,.03,1.70,joint,0)
    for x in(-.90,.90):
        for z in(.92,1.42,2.02): cyl(x,-.022,z,.018,.10,blanc)
    box(.085,-.040,1.17,.15,.035,.055,gris,.012); box(0,-.05,2.345,.34,.03,.035,rouge,.008)
    for s in(-1,1): box(s*.945,-.02,1.23,.09,.07,.20,rouge,.02); box(s*.945,-.02,1.045,.09,.07,.15,orange,.02); box(s*.945,-.02,.90,.09,.07,.12,clair,.02)
    box(0,-.05,.45,2.02,.22,.20,gris,.05); box(0,-.165,.455,.54,.012,.115,clair,.006); box(0,-.13,.33,1.5,.10,.05,noir,.02)
    for s in(-1,1): cyl(s*.80,.55,.34,.34,.24,caou,(0,math.pi/2,0)); cyl(s*.80,3.6,.34,.34,.24,caou,(0,math.pi/2,0)); box(s*.8,.30,.30,.24,.02,.26,noir,.01)
    if AP:
        for i,(cx,n) in enumerate(((-.4425,'porte_g'),(.4425,'porte_d'))): plan(n,(cx,-.0035,1.4425),.873,1.67,mat(n,'#ffffff',.32,0,0,(1,1,1),0,0,.5,n+'.png'))
        cyl(.085,-.03,1.17,.001,.001,noir)
    auto=[o for o in bpy.data.objects if o.type=='MESH' and o not in sol]
    # rue au loin : immeubles et feu
    for i,(x,y,w_,h_,cc) in enumerate([(-4.6,9,3.6,7,'#C98F62'),(-3.9,15,3.4,9,'#B9A184'),(4.4,8,3.2,7.5,'#D8B583'),(4.2,14,3.4,10,'#A7755A'),(0,26,9,8,'#C7A98B')]):
        mm=mat('im%d'%i,cc,.9,0,.5,(2,2,2),0,.12); box(x,y,h_/2,w_,5,h_,mm,0)
        for a_ in range(3):
            for b_ in range(min(5,int((h_-2.4)/1.6)+1)): box(x-w_*.3+a_*w_*.3,y-2.52,1.7+b_*1.6,.55,.06,.95,mat('fe%d%d%d'%(i,a_,b_),random.choice(['#FFC77A','#3E4A5A','#4D5B6C','#FFD9A0']),.3,0,0,(1,1,1),random.choice([0,0,2.4])),0)
    for x in(-3.1,3.1): box(x,6,.07,1.2,26,.14,mat('tr%f'%x,'#8D8A84',.85,0,.6,(6,6,6),0,.15),.01)
    cyl(1.62,3.2,1.9,.045,3.8,noir); box(1.62,3.05,3.35,.26,.22,.72,noir,.03)
    for k,(cc,e) in enumerate((('#FF1408',0 if AP or PLAN=='van_rue' else 2.6),('#6B4A10',0),('#08C957',2.6 if AP else 0))): ball(1.62,2.95,3.58-k*.225,.082,mat('fx%d'%k,cc if e else '#1c1c1c',.4,0,0,(1,1,1),e))
    if PLAN=='van_rue':
        for o in auto: o.hide_render=True
    elif 'seul' in PLAN:      # camion détouré, avec son ombre au sol
        TRANSP=True
        for o in bpy.data.objects:
            if o.type=='MESH' and o not in auto: o.visible_camera=False
        sol[0].visible_camera=True; sol[0].is_shadow_catcher=True
    bg.inputs[0].default_value=(.50,.60,.95,1); bg.inputs[1].default_value=.75
    area((-3.4,-4.5,4.6),(0,0,1.4),1.4,330,(1,.80,.60)); area((3.5,-4,2.6),(0,0,1.2),2.4,95,(.78,.86,1)); area((0,9,8),(0,16,1),5,900,(1,.72,.5))
    vise((-.02,-7.2,1.55),(0,0,1.62),2.52,1.6); EXPO=.45
elif PLAN=='pack':
    t=mat('t','#1B3FCB',.7,0,.12,(40,40,40),0,.05); box(0,0,-.01,1.4,1.4,.02,t,0); pap=mat('pp','#F3F1EA',.8); laiton=mat('la','#FF5A36',.22,0,0,(1,1,1),0,0,.6); inox=mat('ix','#C7CBD1',.28,1,.12,(50,8,50))
    def f(n,x,y,z,w_,h_,a): box(x,y,z,w_,h_,.0014,pap,.0002,(0,0,math.radians(a))); plan(n,(x,y,z+.0009),w_,h_,mat('m'+n,'#ffffff',.5,tex=n+'.png'),0,0,math.radians(a))
    f('plaquette',-.035,.035,.004,.105,.148,7); f('carte_a',.055,-.035,.008,.085,.055,-11); f('carte_b',.035,-.092,.006,.085,.055,5)
    # tuyau de cuivre, raccord et clé
    k=bpy.data.curves.new('tu','CURVE'); k.dimensions='3D'; k.bevel_depth=.0085; k.bevel_resolution=8; q=k.splines.new('BEZIER'); pts=[(-.20,-.075,.009),(-.105,-.075,.009),(-.075,-.105,.009),(-.075,-.26,.009)]; q.bezier_points.add(3)
    for bp_,p in zip(q.bezier_points,pts): bp_.co=p; bp_.handle_left_type=bp_.handle_right_type='AUTO'
    o=bpy.data.objects.new('tu',k); col.objects.link(o); k.materials.append(laiton)
    bg.inputs[1].default_value=.28; area((-.6,.65,.75),(0,0,0),.2,11,(1,.92,.82)); area((.6,-.3,.8),(0,0,0),.6,2.6,(.85,.9,1)); vise((.004,-.17,.72),(.004,-.004,0),.232)
elif PLAN.startswith('boul') or PLAN=='gros_apres':
    mur=mat('m','#E9DCC6',.9,0,.7,(3,3,3),0,.10); bx=mat('bx','#8E1F33',.36,0,.12,(30,30,3),0,.12,.35); bx2=mat('b2','#741628',.4,0,.12,(30,30,3),0,.12,.3); laiton=mat('l','#C99A45',.25,1); bois=mat('b','#8A5A32',.5,0,.3,(2,24,24),0,.3); osier=mat('o','#A8743C',.8,0,.8,(60,60,14),0,.3); pain=mat('p','#B8702C',.6,0,.6,(18,18,18),0,.35); pain2=mat('p2','#8F4E1C',.6,0,.7,(18,18,18),0,.4); mi=mat('mi','#D9B98C',.9)
    for x in(-.95,.95): box(x,0,1.3,.13,.13,2.6,bx,.01)
    box(0,-.02,2.75,2.4,.16,1.1,bx,.01); box(0,-.09,2.22,2.4,.14,.05,laiton,.01); box(0,-.03,.30,2.0,.12,.62,bx,.01); box(0,-.07,.62,2.0,.22,.05,bx2,.01)
    g=bpy.data.materials.new('v'); g.use_nodes=True; tt=g.node_tree; tt.nodes.clear(); o=tt.nodes.new('ShaderNodeOutputMaterial'); mx=tt.nodes.new('ShaderNodeMixShader'); fr=tt.nodes.new('ShaderNodeFresnel'); tr=tt.nodes.new('ShaderNodeBsdfTransparent'); gl=tt.nodes.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value=.03; tt.links.new(fr.outputs[0],mx.inputs[0]); tt.links.new(tr.outputs[0],mx.inputs[1]); tt.links.new(gl.outputs[0],mx.inputs[2]); tt.links.new(mx.outputs[0],o.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,.03,1.49),rotation=(math.pi/2,0,0)); q=bpy.context.object; q.scale=(1.8,1.72,1); q.data.materials.append(g)
    box(0,2.2,1.5,4,.1,3.4,mi,0); box(-1.5,1.1,1.5,.1,2.2,3.4,mi,0); box(1.5,1.1,1.5,.1,2.2,3.4,mi,0); box(0,1.1,3.0,3,2.2,.06,mi,0)
    for z in(1.0,1.42,1.84):
        box(0,1.9,z,2.7,.36,.035,bois)
        for i in range(12): 
            x=-1.2+i*.215
            if z>1.8: b_=ball(x,1.9,z+.28,.05,pain,(.95,.8,6.2)); b_=bpy.context.object; b_.rotation_euler=(-.12,random.uniform(-.16,.16),0)
            else: (ball(x+random.uniform(-.02,.02),1.88,z+.075,.11,random.choice((pain,pain2)),(random.uniform(.85,1.05),.8,random.uniform(.55,.72))) if z>1.2 else ball(x,1.88,z+.075,.1,random.choice((pain,pain2)),(1.02,.9,.8)))
    box(0,.42,.66,1.8,.7,.04,bois)
    for x in(-.58,0.02,.60):
        cyl(x,.36,.70,.205,.03,mat('as%f'%x,'#F3EDE0',.3),v=64)
        if x!=9: o=galette(.185); o.location=(x,.36,.718)
    for x in(-.6,.6): cyl(x,.9,2.4,.006,.8,laiton); ball(x,.9,1.98,.07,mat('am%f'%x,'#FFD08A',.5,0,0,(1,1,1),12))
    if AP: plan('rois',(0,.012,1.42),.86,1.216,mat('ro','#ffffff',.5,tex='rois.png'))
    bg.inputs[1].default_value=.5; area((-2.2,-3,3.2),(0,0,1.4),.9,130,(1,.86,.7)); area((2.4,-3,2.4),(0,0,1.4),2,45,(.8,.88,1)); area((0,.8,2.9),(0,1.0,.6),1.0,60,(1,.76,.46)); area((0,-.8,1.2),(0,.35,.72),.5,5,(1,.85,.65))
    vise((-.40,-4.6,1.5),(0,0,1.45),1.74,2.2)
    if PLAN=='gros_apres': vise((-1.5,-2.6,1.55),(.02,.1,1.33),1.02,2.0)
else:
    bois=mat('b','#3A2A22',.5,0,.35,(1.2,26,26),0,.35,.2); 
    for i in range(9): box(0,-.8+i*.16,-.02,2.4,.157,.04,bois,.003)
    box(0,0,-.07,3,3,.04,bois,0)
    noir=mat('n','#0B0B0D',.25,.4,0,(1,1,1),0,0,.6); box(0,.012,.0052,.0965,.2045,.0104,noir,.0050); plan('ecran',(0,.012,.01062),.0895,.1939,mat('si','#ffffff',.18,0,0,(1,1,1),1.15,0,0,'pivoine_ecran.png' if AP else 'vide.png'),0,0,0)
    if AP:
        ro=('#C2264F','#F7A6B8'); pe=('#E8735A','#FBD3BE'); bl=('#EFC9BE','#FFF6EE'); fv=mat('fv','#2F5A3C',.5,0,.2,(40,40,40),0,.25); fv2=mat('fv2','#5B8456',.5,0,.2,(40,40,40),0,.25)
        for i,(x,y,s,c_,ry,rz) in enumerate([(-.098,.128,.044,ro,.25,.4),(-.112,.045,.034,bl,.1,.9),(.103,.140,.036,pe,.2,2.2),(-.102,-.085,.040,pe,-.15,1.2),(-.055,-.142,.034,bl,-.3,3.1),(.022,-.158,.043,ro,-.3,.2),(.100,-.112,.037,bl,-.2,2.6),(.111,-.035,.028,ro,0,1.5),(-.045,.165,.029,bl,.3,2.9),(.040,.172,.032,ro,.3,4.0),(.112,.062,.026,pe,0,.7)]):
            fleur(x,y,.006,s,c_,10+i,ry,rz)
            for j in range(3): feuille(x,y,.004,s*1.75,random.random()*6.28,random.uniform(-.1,.12),random.choice((fv,fv2)))
        bg.inputs[1].default_value=.35; area((-.6,.6,.8),(0,0,0),.25,13,(1,.88,.76)); area((.6,-.3,.8),(0,0,0),.6,4,(.9,.85,1))
    else: bg.inputs[0].default_value=(.25,.35,.9,1); bg.inputs[1].default_value=.85; area((-.7,.8,.8),(0,0,0),.3,16,(.55,.68,1))
    vise((0,-.10,.76),(0,.004,0),.262)
r=sc.render; r.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True; sc.cycles.max_bounces=6; sc.cycles.transparent_max_bounces=12; r.resolution_x=W; r.resolution_y=H; r.filepath=OUT; r.threads_mode='FIXED'; r.threads=4; r.film_transparent=TRANSP
sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'; sc.view_settings.exposure=EXPO
if len(sys.argv)>6:
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); pj=lambda p:(lambda v:(round(v.x*1080,2),round((1-v.y)*1920,2)))(wv(sc,co,Vector(p)))
    json.dump({k:[pj(p) for p in v] for k,v in GEO.items()},open(sys.argv[6],'w'))
if PLAN=='eclosion':
    N=22
    for i in range(N):
        for o in [o for o in bpy.data.objects if o.type in('MESH','EMPTY')]: bpy.data.objects.remove(o)
        k=i/(N-1); k=k*k*(3-2*k); fleur(0,0,0,.5*(.62+.38*k),('#C2264F','#F7A6B8'),3,ouv=.16+.84*k,rz=-.7*(1-k)); r.filepath=OUT+'%02d.png'%i; bpy.ops.render.render(write_still=True)
else: bpy.ops.render.render(write_still=True)
