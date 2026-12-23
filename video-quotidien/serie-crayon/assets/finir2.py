# calques animés : camion détouré (ombre parasite des immeubles retirée), planche d'éclosion. usage: finir2.py DOSSIER
import cv2, numpy as np, sys, os
G=sys.argv[1]; A=os.path.dirname(os.path.abspath(__file__)); cv2.imwrite(A+'/van_rue.jpg',cv2.imread(G+'/g_van_rue.png'),[1,93])
y,x=np.mgrid[0:1920,0:1080].astype(np.float32); m=((x>94)&(x<986)&(y<1540)).astype(np.float32); e=np.clip(1.25-np.hypot((x-540)/600,(y-1590)/150),0,1); m=np.maximum(m,np.where(y>1400,np.clip(e*2,0,1),0))
for n in('avant','apres'):
    i=cv2.imread(f'{G}/g_van_seul_{n}.png',-1).astype(np.float32); i[...,3]*=m; cv2.imwrite(f'{A}/van_seul_{n}.png',i.astype(np.uint8))
f=[cv2.imread(f'{G}/ec/e{k:02d}.png',-1) for k in range(22)]; f+=[np.zeros_like(f[0])]*2; cv2.imwrite(A+'/eclosion.png',np.vstack([np.hstack(f[r*6:r*6+6]) for r in range(4)]))
# bords de l'ombre fondus : le calque du camion est agrandi et réduit à l'écran, son cadre ne doit jamais se voir
x=np.arange(1080); m=np.clip(np.minimum(x-4,1075-x)/88,0,1); m=m*m*(3-2*m)
for v in('avant','apres'):
    p=f'{A}/van_seul_{v}.png'; q=cv2.imread(p,-1).astype(np.float32); y=np.clip((1900-np.arange(q.shape[0]))/150,0,1); q[...,3]*=m[None]*y[:,None]; cv2.imwrite(p,q.astype(np.uint8))
