# Cinémagraphe : seule l'eau déjà présente sur la photo se met à couler (la personne et le lieu ne changent pas).
import numpy as np, cv2, sys
d=sys.argv[1]; im=cv2.imread(d+'/photo.jpg').astype(np.float32)
X,Y,W,H=640,730,500,350; N=120; COLS=12
yy,xx=np.mgrid[0:1080,0:1800].astype(np.float32)
def box(x0,x1,y0,y1,f): 
    s=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
    return s(xx,x0,x0+f)*s(-xx,-x1,-x1+f)*s(yy,y0,y0+f*1.6)*s(-yy,-y1,-y1+f)
fall=cv2.GaussianBlur(box(742,1034,775,990,30),(0,0),6)
pool=cv2.GaussianBlur(box(650,1130,940,1079,45),(0,0),14)
cells=[]
for i in range(N):
    acc=np.zeros((H,W,3),np.float32)
    for ph in (0,.5):
        p=(i/N*2+ph)%1; w=1-abs(2*p-1)                       # deux phases fondues : boucle parfaite
        sy=yy-fall*(p-.5)*62
        a=2*np.pi*i/N
        sx=xx+pool*3.2*np.sin(yy/13-2*a)+fall*1.6*np.sin(yy/21-a*2+xx/40)
        sy=sy+pool*2.4*np.sin(xx/24+a+yy/17)
        acc+=w*cv2.remap(im,sx[Y:Y+H,X:X+W],sy[Y:Y+H,X:X+W],cv2.INTER_CUBIC)
    cells.append(np.clip(acc,0,255).astype(np.uint8))
R=N//COLS; atlas=np.vstack([np.hstack(cells[r*COLS:(r+1)*COLS]) for r in range(R)])
cv2.imwrite(d+'/eau.jpg',atlas,[1,93]); print(atlas.shape)
# logo : taches de couleur seules (sans le trait), pour les faire arriver avant le dessin
L=cv2.imread(d+'/logo.png',-1); a=L[...,3]; lum=L[...,:3].mean(2)
ln=((lum<150)&(a>20)).astype(np.uint8); ln=cv2.dilate(ln,np.ones((9,9)))
sat=L[...,:3].max(2).astype(int)-L[...,:3].min(2)
m=((a>200)&(ln==0)&(sat>5)).astype(np.uint8)*255
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(31,31))); m=cv2.medianBlur(m,9)
rgb=cv2.inpaint(L[...,:3],((ln>0)|(a<200)).astype(np.uint8)*255,5,cv2.INPAINT_TELEA)
cv2.imwrite(d+'/taches.png',np.dstack([rgb,cv2.GaussianBlur(m,(0,0),1)]))
