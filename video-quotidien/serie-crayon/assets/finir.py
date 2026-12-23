# rendus PNG -> jpg + coordonnées des plans (geo.js). usage: finir.py DOSSIER
import cv2, json, sys, os
G=sys.argv[1]; A=os.path.dirname(os.path.abspath(__file__)); g={}
for n in('van_avant','van_apres','pack','boul_avant','boul_apres','gros_apres','tel_avant','tel_apres'):
    cv2.imwrite(f'{A}/{n}.jpg',cv2.imread(f'{G}/g_{n}.png'),[1,93])
    if n in('van_apres','boul_apres','tel_apres'): g.update(json.load(open(f'{G}/g_{n}.json')))
open(A+'/geo.js','w').write('export const G='+json.dumps(g)+';\n')
