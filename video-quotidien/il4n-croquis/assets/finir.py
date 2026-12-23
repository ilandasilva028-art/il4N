# bande noire au-dessus de la corniche (plafond coplanaire du 1er rendu) -> mur ; conversion en jpg
import cv2, numpy as np, sys, os
G=sys.argv[1]; A=os.path.dirname(os.path.abspath(__file__))
for n,o in (('avant','avant'),('apres','apres'),('affiche','plan_affiche'),('menu','plan_menu'),('table','table'),('tablevide','tablevide')):
    p=f'{G}/f_{n}.png'
    if not os.path.exists(p): print('manque',n); continue
    i=cv2.imread(p)
    if n in('avant','apres'):
        z=i[560:650].max(2).mean(1); d=np.where(z<45)[0]; print(n,d.min()+560,d.max()+560) if len(d) else print(n,'rien')
        if len(d): a,b=d.min()+557,d.max()+563; h=b-a; f=i[a-h:a][::-1].astype(float)*np.linspace(1,.72,h)[:,None,None]; i[a:b]=f
    cv2.imwrite(f'{A}/{o}.jpg',i,[1,93])
