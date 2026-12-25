from commun import *
import sys
def faire(nom,W,H,cx,cy,T,fx,fy,fl,zones):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);v=yy/H
    F=lire('fleurs.jpg');e=fl*3600/T;F=cv2.resize(F,None,fx=1/e,fy=1/e,interpolation=cv2.INTER_AREA);f=cv2.remap(F,xx-cx+fx*F.shape[1],yy-cy+fy*F.shape[0],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    haut,bas=c('#ffe9dc'),c('#ffd0d2');k=rampe(v,0,1)[...,None];teinte=haut*(1-k)+bas*k
    net=np.clip(f,0,1);lu=net.mean(2,keepdims=True);sat=net.max(2)-net.min(2);fond=np.clip((lu[...,0]-.62)*3.2,0,1)*np.clip(1.15-sat*4,0,1);flou=1-np.clip(np.abs(cv2.Laplacian(G(lu[...,0],1.5),cv2.CV_32F,ksize=5)),0,1)
    net=net*(1-.10*k)*(np.array([.96,.97,1.],np.float32));net=mix(net,net*teinte*1.03,G(fond,3)*.92);net=np.clip((net-.03)*1.08,0,1)
    b=lire('buee.jpg',W,H,.485,.0 if H>1500 else .30,.515).mean(2);loc=G(b,38);t=(b-loc)/(np.sqrt(G((b-loc)**2,38))+.03);t=np.clip(t,-2.4,2.6)
    gx,gy=cv2.Sobel(G(t,1.2),cv2.CV_32F,1,0),cv2.Sobel(G(t,1.2),cv2.CV_32F,0,1)
    fl_=G(net,34);mp=cv2.remap(fl_,xx+gx*13,yy+gy*13,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    calme=np.ones((H,W),np.float32)
    for (y0,y1) in zones: calme*=1-.72*np.exp(-np.clip(np.maximum(y0-yy,yy-y1),0,None)**2/(2*38**2))
    br=mp*.47+(c('#efb1a4')*(1-k)+c('#dd8fa6')*k)*.53;br=br*(1+(t*.112*calme)[...,None])+np.clip(t-1.1,0,2)[...,None]*.10*calme[...,None]
    # coeur : distance signée, bord rongé par les gouttes
    a=np.linspace(0,2*np.pi,500);P=np.c_[cx+16*np.sin(a)**3/34*T,cy-(13*np.cos(a)-5*np.cos(2*a)-2*np.cos(3*a)-np.cos(4*a))/34*T]
    M=np.zeros((H,W),np.uint8);cv2.fillPoly(M,[P.astype(np.int32)],255);rs=np.random.RandomState(8)
    for x,L in [(-.21,.16),(.03,.075),(.19,.11)]:
        X=int(cx+x*T);y0=np.where(M[:,X])[0].max()-10;y1=int(y0+L*T)
        for y in range(y0,y1,2): q=(y-y0)/(y1-y0);cv2.circle(M,(int(X+np.sin(y/37+x*9)*3),y),int(T*(.0115-.004*q)+T*.02*max(0,1-q*6)),255,-1)
        cv2.circle(M,(int(X+np.sin(y1/37+x*9)*3),y1),int(T*.0145),255,-1)
    D=cv2.distanceTransform((M>0).astype(np.uint8),2,5)-cv2.distanceTransform((M==0).astype(np.uint8),2,5)
    ts=G(t,1.6);m=np.clip((D+ts*5.5+bruit(W,H,55,4)*2.5)/3+.5,0,1)
    # traces de doigts : fines gouttes restées dans le coeur
    tr=np.sin((xx*.55+yy*.84)/(T*.030)+bruit(W,H,140,5)*1.1);reste=np.clip((t-1.45)*2,0,1)*rampe(tr,.45,.95)*(D>6)*.55
    omb=np.clip(1-np.abs(D+5)/13,0,1)*(1-m);br*=(1-.20*omb)[...,None]
    im=mix(br,net,m);im=im*(1-.0*m)[...,None];dedans=np.clip(1-D/26,0,1)*m;im*=(1-.16*dedans)[...,None]
    im=im*(1-reste*.35)[...,None]+reste[...,None]*.42
    im*=(1-.16*np.clip(np.hypot((xx/W-.5)/.75,(v-.5)/.75)-.45,0,1))[...,None]
    sauve(nom,im,W,H)
O=''
faire(O+'fond_post.jpg',1080,1350,540,715,850,.555,.50,.66,[(80,320),(1165,1290)])
faire(O+'fond_story.jpg',1080,1920,540,975,930,.555,.50,.66,[(270,560),(1440,1590)])
