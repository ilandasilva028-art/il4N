import sys,re,json
sys.path.insert(0,'/home/user/il4N/outils/pages-site')
import decor
idx=open('/home/user/il4N/site/index.html',encoding='utf8').read()
m=re.search(r'<g id="il4n".*?</defs>',idx,re.S) ; defs=re.search(r'<svg width="0".*?</svg>',idx,re.S).group(0)
logo=re.search(r'<a class="logo".*?</a>',idx,re.S).group(0); logo=re.search(r'<svg.*</svg>',logo,re.S).group(0)
ic=lambda k:'<svg viewBox="0 0 32 32">'+decor.IC[k]+'</svg>'
night=decor.NUITV
H=f'''<!doctype html><meta charset=utf8><style>
@font-face{{font-family:Archivo;src:url(fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}}
*{{box-sizing:border-box;margin:0}}html,body{{width:1080px;height:1920px;overflow:hidden;background:#111018;font-family:Archivo;color:#111018}}
.sc{{position:absolute;inset:0;overflow:hidden;visibility:hidden}}
.bg{{position:absolute;inset:-300px}}
#A .bg{{background:repeating-conic-gradient(from 0deg at 50% 62%,#674acc 0 9deg,#7759dd 9deg 18deg)}}
#B .bg{{background:repeating-linear-gradient(90deg,#2fc7b6 0 90px,#28b8a8 90px 180px)}}
#C .bg{{background:radial-gradient(circle,#f5b90c 0 17px,#0000 18px) 0 0/72px 72px,radial-gradient(circle,#f5b90c 0 17px,#0000 18px) 36px 36px/72px 72px,#ffd23f}}
#D .bg{{background:#ff7fa5}}#D .perf{{position:absolute;top:-300px;bottom:-300px;width:74px;background:#111018}}#D .perf i{{position:absolute;inset:0;background:linear-gradient(#0000 0 24px,#ff7fa5 24px 66px,#0000 66px) 50% 0/40px 90px repeat-y}}
#E{{background:linear-gradient(#0c0a2a,#241a5c 60%,#3a2580)}}
.pill{{position:absolute;left:72px;top:160px;font-size:31px;font-weight:650;background:#fff;padding:9px 20px 11px;border-radius:40px}}
.t{{position:absolute;left:72px;white-space:nowrap;transform-origin:0 100%}}
.t span{{display:inline-block;background:#111018;color:#fff;font-weight:800;font-stretch:114%;letter-spacing:-.03em;padding:.05em .24em .13em;line-height:1.06}}
.prix{{position:absolute;white-space:nowrap;transform-origin:0 100%;font-weight:850;font-stretch:118%;letter-spacing:-.045em;line-height:1;display:flex;align-items:center;gap:26px;background:#fff;padding:8px 34px 20px 28px;box-shadow:12px 12px 0 #111018}}
.prix small{{font-size:58px;letter-spacing:-.02em;font-weight:700;position:relative;color:#5f5a63}}.prix small s{{position:absolute;left:-6px;right:-6px;top:54%;height:9px;background:#e0314f;transform-origin:0 50%;transform:rotate(-7deg)}}
.prix em{{font-style:normal;font-size:52px;font-weight:750;letter-spacing:-.02em}}
.per{{position:absolute;inset:0;perspective:2300px;perspective-origin:50% 45%}}
.tel{{position:absolute;left:124px;top:566px;width:832px;height:1740px;background:#111018;border-radius:104px;padding:26px;box-shadow:0 70px 90px -20px rgba(17,16,24,.55),inset 0 0 0 5px #3a3748;transform-style:preserve-3d}}
.tel img{{display:block;width:780px;height:1688px;border-radius:80px}}
.mk{{position:absolute;opacity:0}}
#onglet{{position:absolute;visibility:hidden;display:flex;align-items:center;justify-content:center;overflow:hidden}}#onglet div{{display:flex;align-items:center;gap:.36em;font-weight:800;white-space:nowrap}}#onglet svg{{width:1.45em;height:1.45em}}
.ecr{{position:absolute;left:84px;top:330px;width:912px;height:800px;border:20px solid #fff3dc;background:repeating-conic-gradient(from 0deg at 50% 70%,#674acc 0 8deg,#7759dd 8deg 16deg);box-shadow:0 0 170px 30px rgba(140,110,255,.65);text-align:center;overflow:hidden}}
.pied{{position:absolute;top:1130px;width:22px;height:420px;background:#fff3dc}}
.ecr .lo{{position:absolute;left:0;right:0;top:78px}}.ecr .lo svg{{width:470px;height:auto;fill:#fff}}
.ecr .u{{position:absolute;left:0;right:0;top:368px;font-size:63px;font-weight:800;font-stretch:112%;letter-spacing:-.035em;color:#ffd23f}}
.ecr .cta{{position:absolute;left:50%;top:492px;font-size:50px;font-weight:780;background:#d6a96a;color:#111018;border-radius:16px;padding:26px 44px 30px;white-space:nowrap}}
.ecr .off{{position:absolute;left:0;right:0;top:666px;font-size:33px;font-weight:600;color:#fff}}
#E .ventoux{{position:absolute;left:-900px;bottom:180px;width:2880px;height:648px;max-width:none}}#E .sol{{position:absolute;left:0;right:0;bottom:0;height:182px;background:#0f4a34}}
.et{{position:absolute;width:6px;height:6px;border-radius:50%;background:#fff}}
</style>{defs}
<div class=sc id=A><div class=bg></div><div class=pill>Exemple : « Chez Coco », commerce imaginaire</div><div class=t data-y=262 data-s=104 data-k=A1><span>Votre nom,</span></div><div class=t data-y=388 data-s=60 data-k=A2><span>dessiné en 2 secondes ?</span></div><div class=t data-y=262 data-s=104 data-k=A3><span>Regardez,</span></div><div class=t data-y=392 data-s=78 data-k=A4><span>mon nouveau site !</span></div></div>
<div class=sc id=B><div class=bg></div><div class=pill>Mon propre site, filmé en vrai</div><div class=t data-y=226 data-s=104 data-k=B1><span>Votre site</span></div><div class=prix data-k=B2 style="left:128px;top:372px;font-size:140px"><small>290 €<s></s></small>261 €</div></div>
<div class=sc id=C><div class=bg></div><div class=pill>Mon propre site, filmé en vrai</div><div class=t data-y=226 data-s=104 data-k=C1><span>Votre flyer</span></div><div class=prix data-k=C2 style="left:128px;top:372px;font-size:140px"><em>dès</em><small>21 €<s></s></small>16 €</div></div>
<div class=sc id=D><div class=bg></div><div class=perf style="left:0"><i></i></div><div class=perf style="right:0"><i></i></div><div class=pill style="left:104px">Mon propre site, filmé en vrai</div><div class=t style="left:104px" data-y=226 data-s=104 data-k=D1><span>Votre vidéo</span></div><div class=prix data-k=D2 style="left:160px;top:372px;font-size:140px"><em>dès</em>90 €</div></div>
<div class=per id=per><div class=tel id=tel><img id=im><i class=mk id=mk></i></div></div>
<div id=onglet><div></div></div>
<div class=sc id=E style="z-index:5"><div id=st></div><div class=pied style="left:190px"></div><div class=pied style="right:190px"></div>{night}<div class=sol></div><div class=ecr><div class=lo>{logo}</div><div class=u>il4nstudio.netlify.app</div><div class=cta>Écrivez-moi en privé</div><div class=off>Site −10 %, flyers −20 % jusqu’au 31 décembre</div></div></div>
<script>window.IC={json.dumps({k:ic(k) for k in ('site-internet','flyers-menus','video')})}</script><script src=film.js></script>'''
open('film.html','w',encoding='utf8').write(H)
