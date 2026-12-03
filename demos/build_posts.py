SITES=[('bistrot','Restaurant','Le Petit Bistrot','#b5472f'),('coiffeur','Salon de coiffure','Atelier Ondine','#d6a96a'),('macon','Artisan du bâtiment','Maçonnerie Marin','#e07b1f')]
for key,metier,nom,ac in SITES:
    html=f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Pf;font-weight:600;src:url(Playfair-600.woff2)}}
@font-face{{font-family:Inter;font-weight:600;src:url(Inter-SemiBold.ttf)}}@font-face{{font-family:Inter;font-weight:800;src:url(Inter-ExtraBold.ttf)}}
*{{box-sizing:border-box;margin:0}}
body{{width:1080px;height:1350px;background:#111018;color:#f4f0e8;font-family:Inter,sans-serif;position:relative;overflow:hidden}}
.glow{{position:absolute;width:900px;height:900px;border-radius:50%;background:{ac};opacity:.18;filter:blur(120px);right:-250px;top:120px}}
.tag{{position:absolute;left:70px;top:64px;font:800 22px Inter;letter-spacing:.2em;text-transform:uppercase;color:#d6a96a}}
h1{{position:absolute;left:70px;top:110px;right:70px;font:600 82px/1.05 Pf,Georgia,serif}}
h1 em{{color:#d6a96a;font-style:italic;font-weight:400}}
.sub{{position:absolute;left:70px;top:330px;font:600 30px Inter;opacity:.8}}
.browser{{position:absolute;left:70px;top:420px;width:760px;border-radius:18px;background:#fff;box-shadow:0 30px 80px #000a;overflow:hidden}}
.bar{{height:44px;background:#e9e6e0;display:flex;align-items:center;gap:8px;padding:0 16px}}.bar i{{width:12px;height:12px;border-radius:50%;background:#bbb}}
.browser img{{display:block;width:100%}}
.phone{{position:absolute;right:62px;top:520px;width:290px;border-radius:44px;background:#0b0b0e;padding:12px;box-shadow:0 30px 80px #000c}}
.phone img{{display:block;width:100%;border-radius:34px}}
.ex{{position:absolute;left:70px;top:1010px;font:800 20px Inter;letter-spacing:.14em;text-transform:uppercase;background:#ffffff18;border:1px solid #ffffff44;padding:10px 18px;border-radius:50px}}
.name{{position:absolute;left:70px;top:1070px;font:600 44px Pf,Georgia,serif}}
.name small{{display:block;font:600 24px Inter;opacity:.7;margin-top:6px}}
.cta{{position:absolute;left:70px;right:70px;bottom:64px;display:flex;justify-content:space-between;align-items:center;background:linear-gradient(180deg,#f0c99a,#c99458);color:#17131d;border-radius:24px;padding:26px 36px}}
.cta b{{font:800 34px Inter}}.cta span{{font:600 24px Inter}}
</style><body><div class="glow"></div>
<div class="tag">Exemple de site · {metier}</div>
<h1>Votre site, <em>comme ça ?</em></h1>
<div class="sub">Sur ordinateur et sur téléphone, prêt à recevoir des clients.</div>
<div class="browser"><div class="bar"><i></i><i></i><i></i></div><img src="{key}/desktop.png"></div>
<div class="phone"><img src="{key}/mobile.png"></div>
<div class="ex">Exemple · commerce imaginaire</div>
<div class="name">{nom}<small>Maquette réalisée par il4n Studio</small></div>
<div class="cta"><b>Votre site dès 261 €</b><span>il4n Studio · Sarrians</span></div>
</body>'''
    open(f'post-{key}.html','w',encoding='utf-8').write(html)
