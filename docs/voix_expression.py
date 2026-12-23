# Élargit l'intonation (autour de la médiane) sans changer le timbre : expr.py in.wav out.wav facteur montée_demi-tons
import sys,numpy as np,parselmouth as pm
from parselmouth.praat import call
i,o,k,up=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4])
s=pm.Sound(i); m=call(s,"To Manipulation",0.01,70,300); pt=call(m,"Extract pitch tier"); n=call(pt,"Get number of points")
T=[call(pt,"Get time from index",j+1) for j in range(n)]; F=[call(pt,"Get value at index",j+1) for j in range(n)]
med=np.median(F); st=12*np.log2(np.array(F)/med); st=np.clip(st*k,-7,8)+up
q=float(sys.argv[5]) if len(sys.argv)>5 else 0   # montée de question sur les 0,35 dernières s voisées
Te=max(T); st=st+np.array([q*max(0,1-(Te-t)/0.35) for t in T])
call(pt,"Remove points between",0,s.duration)
for t,v in zip(T,st): call(pt,"Add point",t,float(med*2**(v/12)))
call([pt,m],"Replace pitch tier"); call(m,"Get resynthesis (overlap-add)").save(o,"WAV")
