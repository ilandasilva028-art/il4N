from commun import *
# Deux plumes posées sur l'eau : leurs ondes se rejoignent et dessinent un coeur
def plume(L,ang,courbe,miroir):
    """plume détourée (fond noir), courbée puis tournée ; renvoie couleur+alpha carrés de côté L*1.5"""
    p=lire('plume.jpg');h,w=p.shape[:2];p=p[int(.235*h):int(.765*h),int(.27*w):int(.73*w)]
    if miroir:p=p[:,::-1].copy()
    n=int(L*1.5);yy,xx=np.mgrid[0:n,0:n].astype(np.float32);u,v=xx-n/2,yy-n/2;s,q=np.sin(ang),np.cos(ang);x=u*q+v*s;y=-u*s+v*q
    e=p.shape[0]/L;x=x+courbe*L*((y/L)**2*4-.35);r=cv2.remap(G(p,max(.01,e*.35)),(x*e+p.shape[1]/2).astype(np.float32),(y*e+p.shape[0]/2).astype(np.float32),cv2.INTER_LINEAR,borderValue=(.04,.05,.03))
    a=rampe(r.max(2),.10,.34);return r,a
def faire(nom,W,H,cx,cy,a,soleil,dens):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=yy/H;R=a*2**.5
    # --- coeur : courbe classique, largeur T
    e=2;M=np.zeros((H*e,W*e),np.uint8);T=a*4.7;w=np.linspace(0,2*np.pi,900)
    cv2.fillPoly(M,[(np.c_[cx+16*np.sin(w)**3/34*T,cy-(13*np.cos(w)-5*np.cos(2*w)-2*np.cos(3*w)-np.cos(4*w))/34*T]*e).astype(np.int32)],255)
    q=int(a*.62)|1;M=cv2.morphologyEx(M,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q)))
    D=cv2.distanceTransform(255-M,2,5)-cv2.distanceTransform(M,2,5);D=G(cv2.resize(D,(W,H),interpolation=cv2.INTER_AREA)/e,1.6)
    D=D+bruit(W,H,150,3)*1.6
    # --- hauteur de l'eau
    lam=a*.27;k=2*np.pi/lam
    ouv=1.0
    h=.86*np.cos(k*D)*np.exp(-(D/(lam*.75))**2)
    dehors=np.clip(D,0,None);dedans=np.clip(-D,0,None)
    h+=.55*np.cos(k*D)*np.exp(-dehors/(lam*1.7))*rampe(D,0,lam)*(1-rampe(D,lam*2.4,lam*5.5))
    h+=.40*np.cos(k*1.25*D)*np.exp(-dedans/(lam*1.15))*rampe(-D,0,lam)
    h*=1+.22*bruit(W,H,130,11)
    hh=G(h,1.2)*lam*.055
    calme=np.ones((H,W),np.float32)
    # houle douce, étirée à l'horizontale
    n=cv2.resize(np.random.RandomState(4).randn(int(H/16),int(W/95)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);n2=cv2.resize(np.random.RandomState(6).randn(int(H/6),int(W/34)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    hh+=G(n,3)*.34+G(n2,2)*.045
    gx,gy=cv2.Sobel(hh,cv2.CV_32F,1,0,ksize=3)/8,cv2.Sobel(hh,cv2.CV_32F,0,1,ksize=3)/8
    # --- ciel reflété : couchant derrière le coeur, eau vert profond autour
    nuit,vert,ambre,miel,creme=c('#071d1b'),c('#1f4a40'),c('#c9772c'),c('#f0ab4e'),c('#ffe9bd')
    X=xx+gx*W*1.25;Y=yy+gy*W*1.9
    r=np.hypot((X-cx)/(W*.74),(Y-soleil)/(W*.60))
    def ciel(r):
        o=np.zeros(r.shape+(3,),np.float32)+creme
        for(b,f,t) in((.02,.30,miel),(.26,.58,ambre),(.50,.92,vert),(.80,1.35,nuit)):
            m=rampe(r,b,f);m=m*m*(3-2*m);o=mix(o,np.broadcast_to(t,o.shape),m)
        return o
    im=ciel(r)
    # grain réel de l'eau : photo du soir, seulement sa texture
    t=lire('soir.jpg',W,H,.0,.30,.62 if H>1500 else .85).mean(2);t=t-G(t,60);im*=(1+np.clip(t,-.25,.3)*.75)[...,None]
    # éclats sur les pentes tournées vers le soleil + creux
    pente=-(gy*.9)+gx*np.sign(cx-xx)*.25;sp=rampe(pente,.02,.16)**1.6;prox=np.exp(-(np.hypot((xx-cx)/(W*.62),(yy-soleil)/(W*.72)))**2*.9)
    im=ecran(im,sp[...,None]*c('#ffc873')*(.12+.88*prox)[...,None]*.62);im*=(1-.38*rampe(-pente,.02,.13))[...,None]
    # --- plumes : ombre, halo de contact, puis plume réchauffée
    for s,ang,cb,mi,L,dy,dx in((1,.30,-.16,True,a*2.15,-.10,.30),(-1,-.98,.17,False,a*2.35,.42,.50)):
        p,al=plume(int(L),ang,cb,mi);n=p.shape[0];x0,y0=int(cx+s*a*dx-n/2),int(cy+(dy-.12)*a-n/2)
        sl=np.s_[y0:y0+n,x0:x0+n]
        om=np.zeros((H,W),np.float32);om[sl]=al;om=G(np.roll(om,(int(a*.10),int(-s*a*.03)),(0,1)),a*.055);im*=(1-.60*om)[...,None]
        lum=p.mean(2);lum=rampe(lum,.04,.74)**.75;yy2=np.linspace(0,1,n)[:,None]
        col=c('#7a4a26')*(1-lum[...,None])+c('#fffaf0')*lum[...,None];col=col*(1.10-.16*yy2)[...,None]
        im[sl]=mix(im[sl],col,al*.97)
    # lisibilité et bords
    for(y0,y1,f) in dens: im*=(1-f*np.exp(-np.clip(np.maximum(y0-yy,yy-y1),0,None)**2/(2*90**2)))[...,None]
    im*=(1-.30*np.clip(np.hypot((xx/W-.5)/.72,(v-.5)/.72)-.5,0,1))[...,None]
    sauve(nom,im,W,H)
faire('fond_post.jpg',1080,1350,540,752,128,790,[(60,400,.38),(1175,1300,.35)])
faire('fond_story.jpg',1080,1920,540,965,150,1020,[(240,590,.38),(1440,1600,.35)])
