from commun import *
W,H=1620,2025;yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W;v=yy/H
p=lire('phare.jpg')[:,::-1];r=1.12;p=cv2.resize(p,None,fx=r,fy=r,interpolation=cv2.INTER_AREA);ph,pw=p.shape[:2]
# centre de la lentille (image miroir)
lx,ly=int(pw*(1-.597)),int(ph*.378);CX,CY=int(W*.52),int(H*.665);X,Y=lx-CX,CY-ly
im=np.zeros((H,W,3),np.float32)+c('#05070d');a=max(0,X);n=min(ph,H-Y);w=min(W,pw-a);im[Y:Y+n,:w]=p[:n,a:a+w]*np.array([1.12,1.0,.92],np.float32)
haut=rampe(v,Y/H+.0,Y/H+.12);im=im*haut[...,None]+c('#05070d')*(1-haut[...,None])
R=np.hypot(xx-CX,yy-CY)
fu=lire('fumee.jpg',W,H,0,0,1);fu=np.maximum(fu,fu[:,::-1]*.8);fu=np.clip((fu.mean(2)-.06)*1.25,0,1)
an=np.arctan2(yy-CY,xx-CX);axe=np.deg2rad(-97);da=np.abs(np.angle(np.exp(1j*(an-axe))));cone=1-rampe(da,.44,.70)
faisceau=cone*(R/W+.10)**-.55*.95*rampe(R,60,260)
im=ecran(im,(faisceau*(.30+.95*fu))[...,None]*c('#bcd8ff'))
im=ecran(im,(G(cone,60)*fu*.35)[...,None]*c('#7fb0ff'))
T=texte(W,H,[('ON Y VOIT',.07*W,.205*H,.86*W),('ENCORE',.07*W,.385*H,.655*W),('CLAIR ?',.07*W,.565*H,.62*W)],'fonts/anton-400.ttf')
E=T*(.35+.65*G(cone,70))
im=mix(im,np.zeros_like(im)+c('#05070d'),np.clip(G(T,16)*1.1,0,1)*.62*(1-T))
im=ecran(im,(G(T,70)*.34)[...,None]*c('#ffd84a'))
grain=.86+.14*np.clip(bruit(W,H,5,3),-1,1)
col=c('#ffe257')*(1-rampe(v,.05,.5)[...,None])+c('#fffbe6')*rampe(v,.05,.5)[...,None]
im=mix(im,col*(.80+.20*grain[...,None]),np.clip(T*1.0,0,1))
im=mix(im,np.zeros_like(im)+c('#dfeaff'),np.clip(fu*1.5-.75,0,1)*.5*T*rampe(v,.2,.5))                 # fumée devant les lettres
# lentille allumée, halo, traînée
im=ecran(im,(np.exp(-(R/95)**2)*1.6+np.exp(-R/150)*.95+np.exp(-R/520)*.30)[...,None]*c('#fff6da'))
im=ecran(im,(np.exp(-np.abs(yy-CY)/7)*np.exp(-np.abs(xx-CX)/520)*.9)[...,None]*c('#bcd8ff'))
for k in range(8):
    t=k*np.pi/4+.2;d=np.abs((xx-CX)*np.sin(t)-(yy-CY)*np.cos(t));im=ecran(im,(np.exp(-d/3.2)*np.exp(-R/(230 if k%2 else 150))*.55)[...,None]*c('#fff6da'))
im*=(1-.93*rampe(v,.76,.86))[...,None]
sauve('img/garage.jpg',im,W,H)
