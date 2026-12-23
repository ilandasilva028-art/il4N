"""Dessine les 6 exemples du site (commerces imaginaires). python3 dessiner.py puis node capturer.js"""
import math,random,os
random.seed(4)
FN=[('Capra','caprasimo-latin-400',400),('Shrik','shrikhand-latin-400',400),('Chango','chango-latin-400',400),('Big','big-shoulders-display-latin-900',900),('Big','big-shoulders-display-latin-700',700),('Brico','bricolage-grotesque-latin-800',800),('Brico','bricolage-grotesque-latin-600',600),('Famil','familjen-grotesk-latin-400',400),('Famil','familjen-grotesk-latin-700',700),('Barlow','barlow-latin-600',600)]
css=''.join(f"@font-face{{font-family:{a};src:url(fonts/{b}-normal.woff2);font-weight:{c}}}" for a,b,c in FN)
css+='''*{box-sizing:border-box;margin:0;padding:0}body{background:#888}
.sc{position:relative;overflow:hidden;width:1000px;height:1250px;margin-bottom:40px}.sc>*{position:absolute}
.pap{box-shadow:0 2px 3px #0003,0 14px 22px #0000002e,0 44px 70px #0000003d;overflow:hidden}
.pap>*{position:absolute}
.grain{inset:0;width:100%;height:100%;mix-blend-mode:multiply;opacity:.32;pointer-events:none}
.lum{inset:0;background:linear-gradient(125deg,#ffffff3d,#fff0 42%,#00000026);pointer-events:none}
.ombre{filter:blur(13px);opacity:.2;mix-blend-mode:multiply;pointer-events:none}
.fam{font-family:Famil}.b{font-weight:700}
'''
GR='<svg class="grain"><filter id="g{0}"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="3" seed="{0}"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  .9 0 0 0 -.28"/></filter><rect width="100%" height="100%" filter="url(#g{0})"/></svg>'
fin=lambda n:GR.format(n)+'<div class="lum"></div>'
def feuilles(w,h,rot,x,y,c='#000'):
    s=''
    for k in range(9):
        t=k/8;px=60+t*620;py=330-math.sin(t*2.2)*170
        for sg in(-1,1):s+=f'<path transform="translate({px:.0f} {py:.0f}) rotate({sg*52-18})" d="M0 0c34-34 104-38 150-6-46 30-114 34-150 6z"/>'
    return f'<svg class="ombre" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)" width="{w}" height="{h}" viewBox="0 0 900 600" fill="{c}"><path d="M40 350C240 120 480 130 760 230" stroke="{c}" stroke-width="10" fill="none"/>{s}</svg>'
# ---------- dessins
def sardine(x,y,w,rot=0,c1='#2c5d8f',c2='#cfe3ea',tr='#12304f'):
    k=w/420
    ec=''.join(f'<path d="M{110+i*34} {44-(i%2)*4}q15 14 0 30" />' for i in range(6))
    pt=''.join(f'<circle cx="{120+i*33}" cy="{31+abs(i-2)*1.6:.1f}" r="4.500" fill="{tr}"/>'.replace('.500','.5') for i in range(6))
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({k:.3f})"><path d="M0 58C46 8 220-6 338 48L416 8c-14 30-16 62 4 98L336 70C230 116 60 112 0 58z" fill="{c2}"/><path d="M0 58C46 8 220-6 338 48l78-40c-7 15-11 32-10 48L330 58C230 46 110 44 0 58z" fill="{c1}"/>{pt}<g fill="none" stroke="{tr}" stroke-width="4" stroke-linecap="round" opacity=".55" transform="translate(0 18)">{ec}</g><path d="M82 27c18 20 18 46 2 68" fill="none" stroke="{tr}" stroke-width="5" stroke-linecap="round"/><circle cx="44" cy="50" r="12" fill="#fff"/><circle cx="45" cy="50" r="6.500" fill="{tr}"/><path d="M4 62q16 8 30 6" stroke="{tr}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M190 14l28-20 26 24zM200 104l22 18 18-22z" fill="{c1}"/></g>'''.replace('6.500','6.5')
def citron(x,y,r):
    q=''.join(f'<path transform="rotate({i*45})" d="M0-{r*.1:.1f}L{r*.27:.1f}-{r*.7:.1f}Q0-{r*.86:.1f}-{r*.27:.1f}-{r*.7:.1f}z" fill="#fff3a8"/>' for i in range(8))
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="#f2b61c"/><circle r="{r*.88:.1f}" fill="#fffbe0"/><circle r="{r*.8:.1f}" fill="#ffd83d"/>{q}</g>'
def tomate(x,y,r):
    return f'<g transform="translate({x} {y})"><circle r="{r}" fill="#e1402a"/><path d="M-{r*.6:.0f}-{r*.35:.0f}q{r*.2:.0f}-{r*.35:.0f} {r*.5:.0f}-{r*.4:.0f}" stroke="#ff8d72" stroke-width="{r*.12:.1f}" stroke-linecap="round" fill="none"/>'+''.join(f'<path transform="rotate({i*72})" d="M0 0q{r*.18:.1f}-{r*.35:.1f} 0-{r*.62:.1f}q-{r*.18:.1f} {r*.27:.1f} 0 {r*.62:.1f}z" fill="#2f6b43"/>' for i in range(5))+'</g>'
def herbe(x,y,s,rot,c='#3f7d4e'):
    l=''.join(f'<path transform="translate(0 {-i*22}) rotate({a})" d="M0 0c12-14 34-16 46-4-14 14-32 16-46 4z"/>' for i in range(7) for a in(-28,208))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{c}"><path d="M0 16V-150" stroke="{c}" stroke-width="5"/>{l}</g>'
def assiette(r=300):
    bord=''.join(f'<path transform="rotate({i*15})" d="M0-{r*.93:.0f}q{r*.07:.0f} {r*.06:.0f} 0 {r*.13:.0f}q-{r*.07:.0f}-{r*.07:.0f} 0-{r*.13:.0f}z" fill="#2c5d8f"/>' for i in range(24))
    return f'''<circle r="{r}" cx="6" cy="16" fill="#0003"/><circle r="{r}" fill="#fffaf0"/>{bord}<circle r="{r*.74:.0f}" fill="none" stroke="#2c5d8f" stroke-width="5"/><circle r="{r*.7:.0f}" fill="#f6eedd"/>{sardine(-r*.62,-r*.36,r*1.2,-9)}{sardine(-r*.64,-r*.04,r*1.25,-3)}{sardine(-r*.56,r*.26,r*1.13,6)}{citron(r*.36,-r*.44,r*.17)}{citron(-r*.3,r*.55,r*.14)}{tomate(r*.46,r*.42,r*.1)}{tomate(r*.27,r*.55,r*.085)}{herbe(-r*.42,-r*.36,r/420,72)}'''
# ---------- 1. le site de Pampille
def site():
    ard='<div style="position:absolute;right:54px;bottom:-74px;width:360px;background:#ffc93c;padding:26px 30px;transform:rotate(3deg);color:#3b160d;box-shadow:0 12px 24px #0003"><div style="font:400 31px Capra">Aujourd’hui</div><div class="fam" style="font-size:21px;line-height:1.55;margin-top:6px">Soupe au pistou<br>Sardines grillées, fenouil<br>Tarte aux figues</div><div style="font:400 52px/1 Capra;margin-top:10px;color:#d5381f">19 €</div></div>'
    tu=lambda bg,t,p,svg,c:f'<div style="position:relative;flex:1;height:330px;background:{bg};color:{c};padding:26px 28px;overflow:hidden"><b style="font:400 32px/1 Capra">{t}</b><div class="fam b" style="font-size:21px;margin-top:8px">{p}</div><svg style="position:absolute;right:-30px;bottom:-46px" width="330" height="290" viewBox="-165 -145 330 290">{svg}</svg></div>'
    ordi=f'''<div class="pap" style="left:90px;top:96px;width:1500px;height:1190px;border-radius:16px;background:#fff2d8;color:#3b160d"><div style="inset:0 0 auto;height:52px;background:#f8e3bd"></div><div style="left:24px;top:18px;width:16px;height:16px;border-radius:50%;background:#d5381f;box-shadow:28px 0 #ffc93c,56px 0 #3f7d4e"></div><div class="fam" style="left:480px;top:10px;width:540px;height:32px;border-radius:8px;background:#fff2d8;text-align:center;font-size:18px;line-height:32px">Pampille, bistrot de village</div>
<div style="left:54px;top:84px;font:400 42px/1 Capra;color:#d5381f">Pampille</div><div class="fam b" style="right:54px;top:78px;font-size:21px;display:flex;gap:38px;align-items:center"><span>La carte</span><span>Le lieu</span><span>Venir</span><span style="background:#d5381f;color:#fff2d8;padding:13px 24px;border-radius:40px">Réserver</span></div>
<svg style="left:690px;top:130px" width="860" height="760" viewBox="-430 -370 860 760"><path d="M-330-250C-170-400 330-380 400-120 450 90 290 330 20 340-250 350-440 200-420-20-412-120-390-190-330-250z" fill="#ff9d7a"/>{assiette(312)}</svg>
<div style="left:54px;top:212px;font:400 152px/.93 Capra;color:#d5381f;letter-spacing:-.02em">On mange<br>quoi, ce<br>midi ?</div>
<div class="fam" style="left:58px;top:668px;font-size:26px;line-height:1.4;width:520px">Le marché du matin dans l’assiette du midi. Une ardoise courte, qui change chaque jour.</div>
<div class="fam b" style="left:58px;top:782px;font-size:23px;background:#3b160d;color:#fff2d8;padding:18px 32px;border-radius:44px">Réserver une table</div>
<div style="left:0;right:0;top:900px;height:62px;background:#3f7d4e;color:#fff2d8;font:400 28px/62px Capra;white-space:nowrap;padding-left:30px;word-spacing:4px">Du mardi au samedi &nbsp;•&nbsp; Terrasse à l’ombre &nbsp;•&nbsp; Pain maison &nbsp;•&nbsp; Chiens bienvenus &nbsp;•&nbsp; Vins du coin</div>
<div style="left:0;right:0;top:962px;display:flex">{tu('#d5381f','Sardines','grillées, 14 €',sardine(-150,-60,330,-14)+sardine(-140,20,330,-8),'#fff2d8')}{tu('#ffc93c','Citron','posset, 7 €',citron(20,20,118),'#3b160d')}{tu('#2c5d8f','Tomates','du jardin, 11 €',tomate(40,30,80)+tomate(-60,70,56),'#fff2d8')}</div></div>'''
    tel=f'''<div class="pap" style="left:1490px;top:300px;width:420px;height:860px;border-radius:58px;background:#17100d;border:14px solid #17100d"><div style="inset:0;border-radius:44px;overflow:hidden;background:#fff2d8;color:#3b160d"><div style="position:absolute;left:138px;top:14px;width:116px;height:30px;border-radius:20px;background:#17100d"></div><div style="position:absolute;left:26px;top:66px;font:400 32px/1 Capra;color:#d5381f">Pampille</div><div style="position:absolute;right:26px;top:72px;width:36px;height:22px;border-top:5px solid;border-bottom:5px solid"></div>
<div style="position:absolute;left:26px;top:128px;font:400 63px/.94 Capra;color:#d5381f">On mange quoi, ce midi ?</div><svg style="position:absolute;left:0;top:322px" width="392" height="350" viewBox="-196 -175 392 350"><path d="M-210-90C-60-190 150-160 220-60v230H-210z" fill="#ff9d7a"/>{assiette(150)}</svg><div style="position:absolute;left:0;right:0;bottom:0;height:190px;background:#ffc93c;padding:22px 26px"><div style="font:400 26px Capra">Aujourd’hui, 19 €</div><div class="fam" style="font-size:18px;margin-top:4px">Soupe au pistou, sardines, tarte</div><div class="fam b" style="margin-top:16px;background:#d5381f;color:#fff2d8;text-align:center;border-radius:30px;padding:14px;font-size:20px">Réserver</div></div></div></div>'''
    return f'<section class="sc" id="ex-site" style="width:2000px;height:1250px;background:#ff8f6b"><svg style="inset:0" width="2000" height="1250"><circle cx="1720" cy="220" r="520" fill="#ffb08f"/></svg>{ordi}{tel}{feuilles(1300,860,18,-300,640)}{GR.format(1)}</section>'
# ---------- 2. le menu de Pampille
def menu():
    pat=''.join(sardine(-60+(j%2)*150+i*330,30+j*122,290,-6 if j%2 else 5,'#ffc93c','#fff2d8','#8f1f10') for j in range(9) for i in range(3))
    def sec(t,l): return f'<div style="font:400 40px/1 Capra;color:#d5381f;margin:26px 0 8px">{t}</div>'+''.join(f'<div style="display:flex;gap:10px;font-size:25px;line-height:1.28;margin-top:9px"><b>{a}</b><span style="flex:1;border-bottom:3px dotted #3b160d55;margin-bottom:7px"></span><b>{p}</b></div><div style="font-size:19px;opacity:.75">{d}</div>' for a,d,p in l)
    carte=sec('Pour ouvrir',[('Sardines grillées','fenouil cru, citron',14),('Soupe au pistou','comme le dimanche',9)])+sec('Au milieu',[('Daube d’avignon'.replace('d’avignon','de taureau'),'polenta crémeuse',19),('Aubergine confite','brousse, noisettes',16),('Poisson du matin','selon la criée',22)])+sec('Et après',[('Tarte aux figues','crème crue',8),('Citron, encore','posset et sablé',7)])
    dess=''.join(f'<path transform="rotate({i*30})" d="M0-112q12 14 0 34q-12-20 0-34z" fill="#fff2d8"/>' for i in range(12))
    return f'''<section class="sc" id="ex-menu" style="background:#2f6b43">{''.join(f'<div style="left:{i*250}px;top:0;width:125px;height:1250px;background:#3a7b4f"></div>' for i in range(4))}{''.join(f'<div style="top:{i*250}px;left:0;height:125px;width:1000px;background:#fff2d81c"></div>' for i in range(5))}
<div class="pap" style="left:-70px;top:120px;width:560px;height:900px;background:#d5381f;transform:rotate(-7deg)"><svg width="560" height="900">{pat}</svg><div style="left:70px;top:330px;width:420px;height:250px;background:#fff2d8;border-radius:50%;display:grid;place-content:center;text-align:center;color:#d5381f"><div style="font:400 78px/1 Capra">Pampille</div><div class="fam b" style="font-size:22px;margin-top:8px;color:#3b160d">bistrot de village</div></div>{fin(2)}</div>
<div class="pap fam" style="left:392px;top:96px;width:560px;height:1010px;background:#fff6e4;color:#3b160d;transform:rotate(3.5deg);padding:0"><div style="inset:22px;border:4px solid #d5381f"></div><div style="left:62px;right:62px;top:48px">{carte}</div><svg style="left:0;bottom:44px" width="560" height="250" viewBox="0 0 560 250">{sardine(90,70,380,-5)}{citron(452,170,46)}{tomate(112,196,30)}{herbe(330,196,.62,82)}</svg>{fin(3)}</div>
<div class="pap" style="left:84px;top:930px;width:270px;height:270px;border-radius:50%;background:#2c5d8f"><svg width="270" height="270" viewBox="-135 -135 270 270">{dess}{sardine(-84,-22,170,-8,'#ffc93c','#fff2d8','#173c60')}</svg>{fin(4)}</div>{feuilles(1100,740,-22,240,-150)}</section>'''
# ---------- 3. Ondine, coiffure
def meches(w,h,cols,ep,amp,y0=0,dents=0):
    s=''
    for i,c in enumerate(cols):
        x=i*ep+ep/2
        s+=f'<path d="M{x:.0f} {y0}V{y0+90}C{x:.0f} {y0+260} {x+amp:.0f} {y0+250} {x+amp:.0f} {y0+420}S{x-amp*.5:.0f} {y0+610} {x-amp*.45:.0f} {y0+780}S{x+amp*.8:.0f} {y0+960} {x+amp*.8:.0f} {y0+1200}" stroke="{c}" stroke-width="{ep+1.5}" fill="none"/>'
    return s
def ondine():
    C=['#ff6b4a','#ffb8c9','#d8284f','#ffd9a8','#ff6b4a','#f48ba6','#d8284f','#ffb8c9','#ff9a5c','#ffd9a8','#d8284f','#ff6b4a','#ffb8c9','#ff9a5c']
    peigne=lambda w,n:f'<path d="M0 0h{w}a14 14 0 0 1 14 14v62H-14V14A14 14 0 0 1 0 0z" fill="#fff0e2"/>'+''.join(f'<rect x="{-14+i*(w+28-9)/n:.1f}" y="70" width="9" height="150" rx="4.5" fill="#fff0e2"/>' for i in range(n+1))+f'<text x="{w/2}" y="51" text-anchor="middle" font-family="Famil" font-weight="700" font-size="25" fill="#4a0d2c">Coupe, couleur, coiffage</text>'
    fl=f'''<div class="pap" style="left:120px;top:76px;width:640px;height:906px;background:#4a0d2c;transform:rotate(-4deg)"><svg width="640" height="906"><g transform="translate(108 262)">{meches(420,800,C,30,120)}</g><g transform="translate(118 224)">{peigne(404,14)}</g></svg><div style="left:0;right:0;top:34px;text-align:center;font:400 160px/1 Shrik;color:#ffb8c9">Ondine</div><div class="fam b" style="left:340px;bottom:auto;top:640px;display:none;font-size:23px;line-height:1.3;color:#4a0d2c;background:#fff0e2;padding:14px 20px">Sur rendez-vous<br>04 65 71 23 45</div>{fin(5)}</div>'''
    mac=f'<div class="pap" style="overflow:visible;left:652px;top:470px;width:246px;height:246px;box-shadow:none;transform:rotate(12deg)"><svg width="246" height="246" viewBox="-123 -123 246 246"><path d="M{" L".join(f"{math.cos(i*math.pi/16)*(121 if i%2 else 104):.0f} {math.sin(i*math.pi/16)*(121 if i%2 else 104):.0f}" for i in range(32))}z" fill="#ffc42e"/></svg><div style="inset:0;display:grid;place-content:center;text-align:center;color:#4a0d2c"><div class="fam b" style="font-size:21px">1re visite</div><div style="font:400 50px/1.1 Shrik">−20 %</div></div></div>'
    ro=''.join(f'<g transform="translate({64+(i%5)*96} {214+(i//5)*92})"><circle r="37" fill="{"#d8284f" if i<4 else "none"}" stroke="#d8284f" stroke-width="4" {"" if i<4 else "stroke-dasharray=\"7 7\""}/>'+(f'<path d="M-17-12h34v8h-34zM-15-4v20M-7-4v20M1-4v20M9-4v20M15-4v20" stroke="#fff0e2" stroke-width="4" fill="#fff0e2"/>' if i<4 else(f'<text y="9" text-anchor="middle" font-family="Shrik" font-size="25" fill="#d8284f">{i+1 if i<9 else "♥"}</text>'))+'</g>' for i in range(10))
    ca=f'<div class="pap" style="left:392px;top:826px;width:520px;height:352px;border-radius:14px;background:#fff0e2;transform:rotate(5deg)"><div style="left:32px;top:22px;font:400 62px/1 Shrik;color:#d8284f">Ondine</div><div class="fam b" style="left:34px;top:100px;font-size:21px;color:#4a0d2c">Dix coupes, un soin offert.</div><svg width="520" height="352">{ro}</svg>{fin(6)}</div>'
    dos=f'<div class="pap" style="left:52px;top:912px;width:470px;height:300px;border-radius:14px;background:#d8284f;transform:rotate(-13deg)"><svg width="470" height="300"><g transform="translate(20 -330)">{meches(420,800,C[::-1],32,110)}</g></svg>{fin(7)}</div>'
    return f'<section class="sc" id="ex-coiffure" style="background:#f7b5c4"><svg width="1000" height="1250"><circle cx="930" cy="150" r="330" fill="#ffc9d5"/></svg>{fl}{mac}{dos}{ca}{feuilles(1000,680,150,420,-60)}</section>'
# ---------- 4. Rocher, bâtiment
def rocher():
    logo=lambda c,c2:f'<path d="M0 60L70 0l70 60v80H0z" fill="{c}"/><path d="M24 140V84l30-26 34 30 18-16 10 9v59z" fill="{c2}"/>'
    pl='';
    for i in range(0,30):pl+=f'<path d="M{i*24} 0V900M0 {i*36}H700" stroke="#ffffff12" stroke-width="1.5"/>'
    plan='<g fill="none" stroke="#a9c4ee" stroke-width="6"><path d="M70 470V200h230M360 200h170v110M530 370v220H300M240 590H70v-60"/><path d="M300 200v150H190M130 350H70M300 420v170M300 460h230" stroke-width="4"/><path d="M300 200a60 60 0 0 1 60 60v-60M530 310a60 60 0 0 0-60 60h60M240 590a60 60 0 0 1 60-60v60" stroke-width="2.500"/></g><g stroke="#a9c4ee" stroke-width="2.500" fill="none"><path d="M70 160h460M70 150v20M530 150v20M30 200v390M20 200h20M20 590h20"/></g><g font-family="Barlow" font-weight="600" font-size="19" fill="#a9c4ee"><text x="278" y="150">9,20 m</text><text transform="translate(22 420) rotate(-90)">7,80 m</text><text x="110" y="285">Cuisine</text><text x="380" y="400">Séjour</text><text x="130" y="480">Entrée</text><text x="370" y="535">Chambre</text></g>'.replace('2.500','2.5')
    br=''.join(f'<rect x="{-40+(j%2)*46+i*92}" y="{j*42}" width="86" height="36" fill="{random.choice(["#ff7a1a","#ff7a1a","#f26508","#ff9142"])}"/>' for j in range(7) for i in range(9))
    pq=f'''<div class="pap" style="left:96px;top:70px;width:620px;height:877px;background:#13284f;transform:rotate(-3deg)"><svg width="620" height="877">{pl}<g transform="translate(14 150) scale(.98)">{plan}</g><g transform="translate(0 640)">{br}</g></svg><div style="left:36px;top:34px;font:900 128px/.82 Big;color:#fff;text-transform:uppercase">On monte.<br><span style="color:#ff7a1a">On rénove.</span></div><div style="display:none;background:#fff;color:#13284f;padding:18px 34px 20px 28px;font:900 50px/1 Big;text-transform:uppercase">Rocher Bâtiment</div>{fin(8)}</div>'''
    pile=''.join(f'<div class="pap" style="left:{448+i*3}px;top:{700-i*7}px;width:500px;height:324px;background:{"#ff7a1a" if i==5 else "#f4efe6"};transform:rotate(7deg);{"" if i==5 else "box-shadow:0 2px 3px #0004"}">'+(f'<svg style="left:40px;top:52px" width="170" height="170" viewBox="0 0 140 140">{logo("#13284f","#ff7a1a")}</svg><div style="left:218px;top:62px;font:900 74px/.9 Big;color:#13284f;text-transform:uppercase">Rocher<br><span style="color:#fff">Bâtiment</span></div><div style="left:0;right:0;bottom:0;height:42px;background:repeating-linear-gradient(-55deg,#13284f 0 26px,#ff7a1a 26px 52px)"></div>{fin(9)}' if i==5 else '')+'</div>' for i in range(6))
    do=f'<div class="pap" style="left:70px;top:884px;width:500px;height:324px;background:#fff;color:#13284f;transform:rotate(-8deg)"><div style="left:0;top:0;bottom:0;width:26px;background:#ff7a1a"></div><div style="left:62px;top:36px;font:900 66px/1 Big;text-transform:uppercase">Marc Rocher</div><div style="left:64px;top:108px;font:600 24px/1 Barlow;color:#d9550a">Maçonnerie, rénovation, extension</div><div style="left:64px;top:166px;font:600 27px/1.55 Barlow">06 39 98 12 34<br>Carpentras et alentours<br>Devis sur place</div><svg style="right:30px;bottom:28px" width="84" height="84" viewBox="0 0 140 140">{logo("#13284f","#fff")}</svg>{fin(10)}</div>'
    return f'<section class="sc" id="ex-batiment" style="background:linear-gradient(150deg,#d4d1cb,#b9b5ad)">{GR.format(31)}{pq}{pile}{do}</section>'
# ---------- 5. Le Bal des Vendanges
def bal():
    P=['#ff4f7b','#8f5bff','#ffc42e','#ff7a3d','#5fd0c5','#c94bd8']
    def grain(x,y,r,i):
        c=P[i%6];d='#1f0c45';k=i%5
        if k==0:m=''.join(f'<circle r="{r*t:.0f}" fill="none" stroke="{d}" stroke-width="{r*.07:.1f}"/>' for t in(.82,.62,.42))+f'<circle r="{r*.16:.0f}" fill="{d}"/>'
        elif k==1:m=f'<g fill="{d}"><circle cx="-{r*.32:.0f}" cy="-{r*.15:.0f}" r="{r*.12:.0f}"/><circle cx="{r*.32:.0f}" cy="-{r*.15:.0f}" r="{r*.12:.0f}"/></g><path d="M-{r*.45:.0f} {r*.18:.0f}a{r*.47:.0f} {r*.47:.0f} 0 0 0 {r*.9:.0f} 0z" fill="{d}"/><path d="M-{r*.2:.0f} {r*.56:.0f}a{r*.24:.0f} {r*.2:.0f} 0 0 1 {r*.4:.0f} 0z" fill="#ff4f7b"/>'
        elif k==2:m=''.join(f'<path transform="rotate({a})" d="M0 0L{r*.2:.0f}-{r*1.02:.0f}H-{r*.2:.0f}z" fill="{d}"/>' for a in range(0,360,45))
        elif k==3:m=''.join(f'<rect x="-{r}" y="{-r+j*r*.44:.0f}" width="{2*r}" height="{r*.2:.0f}" fill="{d}"/>' for j in range(1,5))
        else:m=''.join(f'<circle cx="{math.cos(a)*r*.55:.0f}" cy="{math.sin(a)*r*.55:.0f}" r="{r*.17:.0f}" fill="#fff"/>' for a in[j*1.047 for j in range(6)])+f'<circle r="{r*.17:.0f}" fill="#fff"/>'
        return f'<g transform="translate({x:.0f} {y:.0f}) rotate({random.randint(-22,22)})"><clipPath id="c{i}"><circle r="{r}"/></clipPath><g clip-path="url(#c{i})"><circle r="{r}" fill="{c}"/>{m}</g></g>'
    g='';i=0
    for row,n in enumerate((5,4,5,4,3,2,1)):
        for k in range(n):g+=grain(390+(k-(n-1)/2)*118,440+row*89,56,i*7%30+(row*n+k)%5 if False else i);i+=1
    ray=''.join(f'<path transform="rotate({a} 390 640)" d="M390 640L300-560h180z" fill="#2d1361"/>' for a in range(0,360,24))
    feu='<g transform="translate(390 372)"><path d="M0 20C-6-30 10-60 36-86" stroke="#7a4a2a" stroke-width="16" stroke-linecap="round" fill="none"/><path d="M-10 4c-40-14-60-60-130-52 10 24-10 34-30 40 26 12 20 34 10 56 40-10 50 6 66 26 14-34 50-40 84-70z" fill="#3fae6a"/><path d="M20 2c50-30 70-70 140-58-14 22 2 34 22 44-28 8-26 30-18 54-38-14-54 0-72 18-10-32-40-34-72-58z" fill="#2f8f58"/></g>'
    pierres=''
    y=0
    while y<1250:
        h=random.randint(84,124);x=-random.randint(0,120)
        while x<1000:
            w=random.randint(110,230);pierres+=f'<rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="22" fill="{random.choice(["#e2c79f","#d9bb90","#ead3b0","#cfb086","#e6cda6"])}"/>';x+=w
        y+=h
    sc=lambda x,y,r:f'<div style="left:{x}px;top:{y}px;width:150px;height:46px;background:#fff8dcb8;transform:rotate({r}deg);box-shadow:0 2px 5px #0003"></div>'
    af=f'''<div class="pap" style="left:110px;top:66px;width:780px;height:1103px;background:#1f0c45;transform:rotate(-1.200deg)"><svg width="780" height="1103">{ray}{g}{feu}</svg><div style="left:0;right:0;top:36px;text-align:center;color:#ffc42e;font:400 92px/.98 Chango">Bal des<br>Vendanges</div><div style="left:36px;bottom:38px;color:#fff;font:700 33px/1.18 Famil">Samedi<br>18 sept.<br>20 h</div><div style="right:36px;bottom:38px;color:#fff;font:700 27px/1.25 Famil;text-align:right">Place du village<br>Orchestre et grillades<br>Entrée libre</div>{fin(11)}</div>'''.replace('1.200','1.2')
    return f'<section class="sc" id="ex-evenement" style="background:#b8976a"><svg width="1000" height="1250">{pierres}</svg>{GR.format(12)}{af}{sc(60,60,-38)}{sc(800,44,36)}{sc(66,1128,34)}{sc(800,1110,-36)}{feuilles(1200,800,8,-260,-220)}</section>'
# ---------- 6. Céleste, 5 visuels réseaux
def celeste():
    M,R,B,J,K='#16265c','#d9234a','#9fd0ff','#ffe07a','#fff7ea'
    pull=lambda c,d:f'<g><path d="M-70-120q70 34 140 0l74 44 50 210-62 16-30-104V150H-102V46l-30 104-62-16 50-210z" fill="{c}"/><path d="M-70-120q70 34 140 0l-14 22q-56 24-112 0z" fill="{d}"/>'+''.join(f'<path d="M-102 {y}h204" stroke="{d}" stroke-width="13"/>' for y in(0,38,76,114))+f'<path d="M-102 138h204v14h-204z" fill="{d}"/></g>'
    mant=lambda c,d:f'<g><path d="M-60-210h120l72 40 44 270-52 12-30-120 34 300h-256l34-300-30 120-52-12 44-270z" fill="{c}"/><path d="M-60-210L0-70 60-210l40 22L0 30-100-188z" fill="{d}"/><path d="M0 30v262" stroke="{d}" stroke-width="7"/><g fill="{J}"><circle cx="-26" cy="66" r="11"/><circle cx="26" cy="66" r="11"/><circle cx="-26" cy="128" r="11"/><circle cx="26" cy="128" r="11"/></g><path d="M-92 150h52v16h-52zM40 150h52v16H40z" fill="{d}"/></g>'
    jupe=lambda c,d:f'<g><path d="M-62-90H62l70 210q-132 44-264 0z" fill="{c}"/><path d="M-62-90H62v22H-62z" fill="{d}"/>'+''.join(f'<path d="M{x}-66L{x*2.1:.0f} 134" stroke="{d}" stroke-width="6"/>' for x in(-40,-14,14,40))+'</g>'
    sac=lambda c,d:f'<g><path d="M-52-40c0-100 104-100 104 0" fill="none" stroke="{d}" stroke-width="13"/><path d="M-92-40H92l18 140H-110z" fill="{c}"/><path d="M-92-40H92l-22 60H-70z" fill="{d}"/><circle cy="20" r="12" fill="{J}"/></g>'
    W,H=372,465
    def post(i,bg,inner,y,r): return f'<div class="pap" style="left:{42+i*386}px;top:{y}px;width:{W}px;height:{H}px;background:{bg};transform:rotate({r}deg)">{inner}{fin(20+i)}</div>'
    svg=lambda s,x=0,y=0:f'<svg style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{s}</svg>'
    T=lambda t,x,y,s,c,al='left':f'<div style="{"left" if al=="left" else "right"}:{x}px;top:{y}px;font:800 {s}px/.9 Brico;letter-spacing:-.045em;color:{c};text-align:{al}">{t}</div>'
    et=lambda y,n,p,g,bg:f'<div style="left:24px;right:24px;top:{y}px;height:112px;background:{bg};display:flex;align-items:center"><svg width="120" height="112" viewBox="-170 -160 340 320">{g}</svg><div style="font:600 24px/1.1 Brico;color:{M}">{n}<br><b style="font-weight:800;font-size:36px;letter-spacing:-.03em">{p}</b></div></div>'
    p=[post(0,B,svg(f'<circle cx="186" cy="330" r="190" fill="{K}"/><g transform="translate(186 322) scale(.72)">{mant(R,M)}</g>')+T('L’hiver<br>en rouge.',24,24,64,M),56,-1.5),
       post(1,M,T('3 pièces,<br>9 tenues.',24,26,66,J)+svg(f'<g transform="translate(116 262) scale(.5)">{pull(K,R)}</g><g transform="translate(262 284) scale(.62)">{jupe(B,K)}</g><g transform="translate(176 398) scale(.62)">{sac(R,J)}</g>'),128,1.2),
       post(2,J,et(70,'Pull marin','59 €',pull(B,M),K)+et(196,'Jupe plissée','49 €',jupe(R,M),K)+et(322,'Sac du village','75 €',sac(B,M),K)+f'<div style="left:26px;top:22px;font:800 32px/1 Brico;letter-spacing:-.03em;color:{M}">Les prix, tout de suite.</div>',44,-.6),
       post(3,R,svg(f'<circle cx="186" cy="232" r="{150}" fill="{J}"/>')+f'<div style="left:0;right:0;top:160px;text-align:center;font:800 116px/1.3 Brico;letter-spacing:-.07em;color:{R}">−15 %</div>'+T('Ce week-end',24,24,50,K)+f'<div style="left:24px;bottom:26px;font:600 25px/1.15 Brico;color:{K}">Sur la nouvelle<br>collection</div>',132,1.6),
       post(4,K,svg(f'<path d="M0 300h372v165H0z" fill="{B}"/><rect x="70" y="150" width="232" height="315" fill="{R}"/><path d="M58 150h256v52'+''.join('a23.27 23 0 0 1-46.55 0' for _ in range(5))[:0]+f'H58z" fill="{M}"/>'+''.join(f'<path d="M{58+k*51.2:.1f} 200h51.200v14a25.600 25.600 0 0 1-51.200 0z" fill="{J if k%2 else K}"/>'.replace('.200','.2').replace('.600','.6') for k in range(5))+f'<rect x="88" y="262" width="116" height="150" fill="{K}"/><rect x="222" y="262" width="62" height="203" fill="{M}"/><g transform="translate(146 344) scale(.36)">{mant(R,M)}</g><circle cx="274" cy="368" r="6" fill="{J}"/><text x="186" y="186" text-anchor="middle" font-family="Brico" font-weight="800" font-size="34" fill="{K}">Céleste</text>')+T('Dimanche,<br>on ouvre.',24,26,58,M),62,-1.2)]
    return f'<section class="sc" id="ex-boutique" style="width:2000px;height:650px;background:#e9c7cf"><svg width="2000" height="650"><path d="M0 420h2000v230H0z" fill="#dfb4be"/></svg>{"".join(p)}{feuilles(1200,800,-12,900,-240)}</section>'
open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'exemples.html'),'w').write('<!doctype html><meta charset="utf-8"><style>'+css+'</style>'+site()+menu()+ondine()+rocher()+bal()+celeste())
