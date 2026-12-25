B='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Brume Provençale {n}</title><style>
@font-face{{font-family:Gloock;src:url(fonts/gloock-400.ttf)}}@font-face{{font-family:Figtree;font-weight:500;src:url(fonts/figtree-500.ttf)}}@font-face{{font-family:Figtree;font-weight:700;src:url(fonts/figtree-700.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{H}px;overflow:hidden}}
.page{{position:relative;width:1080px;height:{H}px;overflow:hidden;color:#3d0f2e;text-align:center}}
.page>*{{position:absolute;left:0;width:1080px}}
h1{{top:{t1}px;font:400 {s1}px/1 Gloock;letter-spacing:-.02em;white-space:nowrap}}
.o{{top:{t2}px;font:700 {s2}px/1.25 Figtree}}
.n{{top:{t3}px;font:400 {s3}px/1 Gloock;letter-spacing:-.005em}}
.l{{top:{t4}px;font:500 {s4}px/1.3 Figtree}}
.r{{top:{t5}px;font:700 {s4}px/1.3 Figtree}}</style></head><body><div class="page"><img src="fond_{n}.jpg" alt="">
<h1>Offrez-lui la brume.</h1><div class="o">Pour le 14 février, la carte cadeau head spa.</div>
<div class="n">Brume Provençale</div><div class="l">Coiffure &amp; Head Spa · Morières-lès-Avignon</div><div class="r">Réservation sur Planity</div></div></body></html>'''
open('post.html','w').write(B.format(n='post',H=1350,t1=84,s1=116,t2=228,s2=42,t3=1152,s3=62,t4=1226,s4=33,t5=1272))
open('story.html','w').write(B.format(n='story',H=1920,t1=290,s1=112,t2=432,s2=43,t3=1440,s3=66,t4=1522,s4=36,t5=1571))
