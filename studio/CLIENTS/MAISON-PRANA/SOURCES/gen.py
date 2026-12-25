B='''<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Maison Prana {n}</title><style>
@font-face{{font-family:Josefin;font-weight:400;src:url(fonts/josefin-sans-400.ttf)}}@font-face{{font-family:Josefin;font-weight:600;src:url(fonts/josefin-sans-600.ttf)}}
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:1080px;height:{H}px;overflow:hidden}}
.page{{position:relative;width:1080px;height:{H}px;overflow:hidden;color:#fff3da;text-align:center;font-family:Josefin}}
.page>*{{position:absolute;left:0;width:1080px}}
h1{{top:{t1}px;font-weight:400;font-size:{s1}px;line-height:1;letter-spacing:-.025em;white-space:nowrap}}
.o{{top:{t2}px;font-weight:600;font-size:{s2}px;line-height:1.25}}
.n{{top:{t3}px;font-weight:400;font-size:{s3}px;line-height:1;letter-spacing:-.01em}}
.l{{top:{t4}px;font-weight:600;font-size:{s4}px;line-height:1.3}}
</style></head><body><div class="page"><img src="fond_{n}.jpg" alt="">
<h1>Un même souffle,<br>à deux.</h1><div class="o">Pour le 14 février, offrez un rituel en duo.</div>
<div class="n">Maison Prana · Le Pontet</div><div class="l">Bons cadeaux sur maisonprana.fr</div></div></body></html>'''
open('post.html','w').write(B.format(n='post',H=1350,t1=88,s1=120,t2=348,s2=42,t3=1186,s3=62,t4=1258,s4=36))
open('story.html','w').write(B.format(n='story',H=1920,t1=268,s1=126,t2=542,s2=43,t3=1436,s3=64,t4=1512,s4=39))
