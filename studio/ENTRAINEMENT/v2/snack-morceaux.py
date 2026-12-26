"""09 · détoure les ingrédients qui volent (frites, jalapeños, oignons, cornichons) -> img/m/*.png (RGBA)"""
from commun import *
os.makedirs('img/m',exist_ok=True)
def garde(n,im,al,x0,y0,x1,y1,plus=True):
    al=al[y0:y1,x0:x1].copy();im=im[y0:y1,x0:x1]
    if plus:   # seul le plus gros morceau
        q,l,s,_=cv2.connectedComponentsWithStats((al>.4).astype(np.uint8));k=1+np.argmax(s[1:,4]);al*=cv2.dilate((l==k).astype(np.uint8),np.ones((5,5)))
    ys,xs=np.where(al>.05);a,b,c_,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    # les bords prennent la couleur de l'intérieur (pas de liseré du fond d'origine)
    dur=cv2.erode((al>.9).astype(np.uint8),np.ones((3,3)),iterations=2).astype(np.float32);w=G(dur,4)+1e-4;ext=G(im*dur[...,None],4)/w[...,None]
    im=mix(im,ext,(1-dur)*(w>.02))
    cv2.imwrite(f'img/m/{n}.png',(np.clip(np.dstack([im,al]),0,1)*255).astype(np.uint8)[a:b,c_:d])
f=lire('frites.jpg');sat=f.max(2)-f.min(2);al=rampe(G(sat,1.5),.11,.24);k=3000/644
def poly(P): 
    m=np.zeros(f.shape[:2],np.uint8);cv2.fillPoly(m,[(np.array(P)*k).astype(np.int32)],1);return m.astype(np.float32)
Q=[lambda v:v*k]
def plein(a,t=.4,r=1.2):
    q=np.zeros(a.shape,np.uint8);cs,_=cv2.findContours(cv2.morphologyEx((a>t).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((9,9))),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(q,[max(cs,key=cv2.contourArea)],-1,1,-1);q=cv2.morphologyEx(q,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)));return G(q.astype(np.float32),r)
F={'frite1':[(340,112),(364,112),(394,170),(456,282),(438,294),(385,190)],
   'frite2':[(387,146),(406,146),(440,205),(512,274),(500,290),(440,250),(396,185)],
   'frite3':[(170,440),(200,440),(345,500),(345,515),(290,512),(170,455)],
   'frite4':[(455,522),(527,398),(550,404),(480,518),(466,536)],
   'frite5':[(510,494),(540,415),(566,420),(532,500)],
   'frite6':[(142,98),(163,102),(184,152),(209,214),(203,234),(184,212)],
   'frite7':[(206,222),(222,216),(338,358),(336,378),(318,372),(228,268)]}
for n,P in F.items(): garde(n,np.clip((f-.5)*1.45+.5+(f-G(f,14))*1.6,0,1)*np.array([.80,.93,1.02],np.float32),plein(al*poly(P)),0,0,3000,3000)
j=lire('jalapenos.jpg');al=rampe(G(j[...,1],1.2),.20,.36);j=j.copy();j[...,2]=np.minimum(j[...,2],j[...,1]*1.22+.02);j[...,1]*=1.03
for i,(x0,y0,x1,y1) in enumerate([(340,30,610,268),(20,230,280,475),(285,515,525,765),(555,775,790,1000),(875,655,1110,900),(1010,250,1250,497)],1): garde(f'jala{i}',j,al,2*x0,2*y0,2*x1,min(1999,2*y1))
o=lire('oignons.jpg');k=2000/644;Yo,Xo=np.mgrid[0:o.shape[0],0:o.shape[1]].astype(np.float32)
def el(cx,cy,a,b,t): t=np.deg2rad(t);u=(Xo-cx)*np.cos(t)+(Yo-cy)*np.sin(t);v=-(Xo-cx)*np.sin(t)+(Yo-cy)*np.cos(t);return np.sqrt((u/a)**2+(v/b)**2)
s=G(o.max(2)-o.min(2),2)
for n,cx,cy,a,b in [('oignon1',1163,190,124,138),('oignon2',775,384,127,138),('oignon3',1204,448,138,126)]:
    r=el((cx-644)*k,cy*k,a*k,b*k,0);m=rampe(s,.08,.20);m=((m>-1)&(r<.985)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)));q=np.zeros_like(m);cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(q,[max(cs,key=cv2.contourArea)],-1,1,-1)
    x0,x1,y0,y1=[int(max(v,0)) for v in ((cx-644-a*1.1)*k,(cx-644+a*1.1)*k,(cy-b*1.1)*k,(cy+b*1.1)*k)]
    A_=G(q.astype(np.float32),1.5);garde(n,o,A_,x0,y0,x1,y1)
    garde(n+'r',o,A_*rampe(r,.70,.72),x0,y0,x1,y1)
p=lire('concombre.jpg');k=853/644;s=G(p.max(2)-p.min(2),1)
al=np.zeros(p.shape[:2],np.float32);cx=(2194-1610)*k
def E(dy): z=np.zeros(p.shape[:2],np.uint8);cv2.ellipse(z,(int(cx),int((527+dy)*k)),(int(130*k),int(57*k)),5,0,360,1,-1);return z
al=G(((E(0)+E(13)+E(26)+E(36))>0).astype(np.float32)*(cv2.morphologyEx((p.min(2)<.78).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((61,61)))),1.2)
y=p@np.array([.11,.59,.30],np.float32);p2=mix(p,(y[...,None]**1.1)*np.array([.30,.92,.86],np.float32),.62*np.ones_like(y)) # vert olive du cornichon
garde('corni',p2,al,560,590,980,853)
# planche
fs=sorted(os.listdir('img/m'));pl=np.full((900,1800,3),(30,40,90),np.float32)/255
for i,n in enumerate(fs):
    q=cv2.imread('img/m/'+n,-1).astype(np.float32)/255;r=210/max(q.shape[:2]);q=cv2.resize(q,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);y0,x0=(i//7)*225+5,(i%7)*250+5;h,w=q.shape[:2]
    pl[y0:y0+h,x0:x0+w]=mix(pl[y0:y0+h,x0:x0+w],q[...,:3],q[...,3])
cv2.imwrite('/tmp/v2/m.jpg',(pl*255).astype(np.uint8));print(fs)
