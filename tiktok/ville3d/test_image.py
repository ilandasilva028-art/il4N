import sys,os,time,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
A=sys.argv[1:];neuf();R=random.Random(2);t0=time.time()
ciel((.035,.04,.16),(.9,.32,.16),.75)
boite((0,10,-.1),(60,70,.2),'#4b4658',bis=0)
for i in range(-7,8):
    for j in range(-6,22):
        if R.random()<.8:boite((i*.95+(j%2)*.45,j*.8,R.uniform(.0,.035)),(.86,.7,.08),R.choice(['#6d6678','#5e586b','#7a7284','#544e62']),bis=.04)
maison((-5.6,3,0),4.4,4,5,'#d9c3a0','#8c3b32',38,graine=1);maison((5.7,3.4,0),4.4,4,5.2,'#b9c4c9','#2f5d6e',-38,graine=2)
maison((-6.6,9.5,0),5,5,7.4,'#cda98a','#5b3a6b',28,graine=3);maison((6.8,10,0),5,5,7.4,'#dcc9a4','#7d4a2b',-28,graine=5)
maison((-4.4,17,0),5,4,7.6,'#b7a6b8','#34476b',8,graine=6);maison((4.8,18,0),5,4,8,'#c9b08c','#8c3b32',-8,graine=7)
monstre((.1,7.4,0),cap=-3,ech=1.5)
h=heros((0,-.9,0),cap=16,bras=(-12,16),jambes=(12,-12),regard=-8,baisse=-4)     # face à nous : il n'a pas peur du monstre
heros((-2.0,1.5,0),cap=22,humeur='peur',haut='#3f7d58',bas='#4a3a2c',chev='#c9893a',peau='#f0c39c',echarpe=None,bras=(110,125),jambes=(28,-24),regard=8)
heros((2.05,1.9,0),cap=-20,humeur='peur',haut='#5a6fb0',bas='#30303c',chev='#17131d',peau='#8a5638',echarpe=None,bras=(40,130),jambes=(-26,30),regard=-6)
for x,y in((-3.1,.3),(3.2,.7)):
    boite((x,y,1.3),(.14,.14,2.6),'#2b2530');boite((x,y,2.75),(.36,.36,.46),'#ffc46b',emi=14);boite((x,y,3.02),(.5,.5,.1),'#2b2530');lampe('POINT',(x,y-.35,2.7),(1,.62,.28),160,.2)
F='/home/user/il4N/tiktok/moteur/fonts/Inter-900.ttf';F=F if os.path.exists(F) else None
c=camera((.5,-7.3,1.15),(.05,3,3.35),27,(0,-1.2,1.9),5)
lampe('SUN',(-9,16,8),(1,.55,.32),2.6,vers=(0,0,0));lampe('AREA',(3.5,-6.5,5),(.72,.78,1),520,4,(0,0,1.5));lampe('POINT',(.1,4.0,7),(1,.75,.2),420,.6);lampe('AREA',(0,1.6,4.6),(1,.55,.25),160,1.5,(0,-.9,1.8))
for _ in range(70):boite((R.uniform(-22,22),38,R.uniform(13,36)),(R.uniform(.05,.13),)*3,'#fff2d0',bis=0,emi=6)
print('scène %.1f s'%(time.time()-t0));t0=time.time();rendu(A[0],int(A[1]) if len(A)>1 else 540,int(A[2]) if len(A)>2 else 48);print('rendu %.1f s'%(time.time()-t0))
