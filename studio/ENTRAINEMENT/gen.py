"""Entraînement graphiste : 8 commerces imaginaires, une idée tirée du métier par support. python3 gen.py"""
import math,random
K=96/25.4
def m(v): return f"{v*K:.2f}"
def ecrire(n,css,corps,w=None,h=None,safe=5,bg='#fff'):
    if w: tete=f'<link rel="stylesheet" href="print-base.css"><link rel="stylesheet" href="fonts.css"><style>:root{{--w:{w}mm;--h:{h}mm;--bleed:3mm;--safe:{safe}mm;--bg:{bg}}}'
    else: tete='<link rel="stylesheet" href="fonts.css"><style>*{box-sizing:border-box;margin:0;padding:0}html,body{width:1080px;height:1350px;overflow:hidden}'
    open(n+'.html','w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{n}</title>{tete}.abs,.a{{position:absolute}}{css}</style></head><body><div class="page" style="position:relative;width:100%;height:100%;overflow:hidden">{corps}</div></body></html>')
def svg(w,h,s): return f'<svg class="a" style="left:0;top:0;width:{w}mm;height:{h}mm" viewBox="0 0 {w} {h}">{s}</svg>'
def psvg(w,h,s): return f'<svg class="a" style="left:0;top:0;width:{w}mm;height:{h}mm" viewBox="0 0 {m(w)} {m(h)}">{s}</svg>'
def t(x,y,s,pt,fill,fam,w,anchor='start',ls=0,extra=''):
    return f'<text x="{m(x)}" y="{m(y)}" font-family="{fam}" font-weight="{w}" font-size="{pt*96/72:.2f}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}em" {extra}>{s}</text>'

# 1 ─ PIZZERIA · flyer A5 · la pizza est le soleil qui se couche derrière le Ventoux
def pizzeria():
    nuit,creme='#0f3a40','#fff1d6'
    anneaux=''.join(f'<circle cx="46" cy="112" r="{r}" fill="{c}"/>' for r,c in [(128,'#14474d'),(108,'#1b5659'),(90,'#2a6a66'),(76,'#4a8272')])
    feuille=lambda x,y,s,a:f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M0 0C2-4 8-5 12-1C8 3 3 3 0 0Z" fill="#6fae5a"/><path d="M0 0C-2-4 -8-5 -12-1C-8 3 -3 3 0 0Z" fill="#8cc46f"/></g>'
    oiseaux=feuille(126,84,.62,-8)+feuille(138,75,.42,10)+feuille(119,69,.34,-14)
    mont='<path d="M0 150L22 143L44 131L66 118L80 111.5L87 109.5L94 111L112 121L132 133L154 141V216H0Z" fill="#0a2a30"/><path d="M58 123L66 118L80 111.5L87 109.5L94 111L106 117.8L99 118.6L95 116.6L90 120L85 117L79 121.6L73 119Z" fill="#fff1d6"/><path d="M86.4 109.8V103.2H87.6V109.8Z" fill="#fff1d6"/><rect x="85.7" y="105.8" width="2.6" height="4" fill="#fff1d6"/>'
    champs='<path d="M0 160C40 150 90 158 154 149V216H0Z" fill="#c9341d"/>'
    ecrire('01-pizzeria-flyer','''
    .p{left:0;top:46mm;width:110.4mm}
    h1{left:12mm;top:12.5mm;width:132mm;font:400 34pt/1.02 caprasimo;color:#fff1d6;letter-spacing:-.01em}
    h1 span{color:#ffc04a}
    .n{left:12mm;top:163.5mm;font:400 27pt/1 caprasimo;color:#fff1d6}
    .s{left:12mm;top:176mm;font:700 11pt/1.35 figtree;color:#fff1d6}
    .h{right:12mm;top:165.4mm;text-align:right;font:700 11pt/1.35 figtree;color:#fff1d6}
    .t{left:12mm;top:187.6mm;font:700 25pt/1 figtree;color:#ffd27a;font-variant-numeric:tabular-nums}
    .c{right:12mm;top:189.6mm;font:700 11pt/1.2 figtree;color:#fff1d6;text-align:right}
    .l{left:12mm;right:12mm;top:203.2mm;font:500 6.6pt/1 figtree;color:#fff1d6;display:flex;justify-content:space-between}
    ''',svg(154,216,f'<rect width="154" height="216" fill="{nuit}"/>{anneaux}{oiseaux}')+'<img class="a p" src="img/pizza.webp" alt="">'+svg(154,216,mont+champs)+
    '''<h1 class="a">Le soleil se couche,<br><span>la pizza se lève.</span></h1><div class="a n">Da Nino</div><div class="a s">Pizzeria au feu de bois</div>
    <div class="a h">Du mardi au dimanche<br>dès 18 h 30</div><div class="a t">04 65 71 20 84</div><div class="a c">Sur place<br>et à emporter</div>
    <div class="a l"><span>Exemple · commerce imaginaire</span><span>Ne pas jeter sur la voie publique</span></div>''',148,210,6,nuit)

# 2 ─ CLUB DE BOXE · affiche A3 · les trois cordes du ring portent les informations
def boxe():
    W,H=303,426
    def corde(y,c,c2,s=3):
        return f'<path d="M0 {y}Q{W/2} {y+s} {W} {y}" stroke="#000" stroke-opacity=".55" stroke-width="10" fill="none" transform="translate(0 2.6)"/><path d="M0 {y}Q{W/2} {y+s} {W} {y}" stroke="{c}" stroke-width="7.4" fill="none"/><path d="M0 {y-1.9}Q{W/2} {y+s-1.9} {W} {y-1.9}" stroke="{c2}" stroke-width="1.1" fill="none"/>'
    ecrire('02-boxe-affiche','''
    h1{left:14mm;top:19mm;width:275mm;font:900 214pt/.8 big-shoulders-display;color:#e4202c;letter-spacing:-.012em;text-align:center;white-space:nowrap}
    .b{left:22mm;top:33mm;width:258mm;max-width:none}
    .o{left:16mm;top:267mm;font:900 86pt/.9 big-shoulders-display;color:#f7f2e8;white-space:nowrap}
    .d{left:16mm;top:319mm;font:900 86pt/.9 big-shoulders-display;color:#ffd23c;white-space:nowrap}
    .q{right:16mm;top:322mm;text-align:right;font:700 25pt/1.12 archivo-narrow;color:#f7f2e8}
    .r{right:16mm;top:271mm;text-align:right;font:700 25pt/1.12 archivo-narrow;color:#f7f2e8}
    .n{left:16mm;top:374mm;font:900 47pt/1 big-shoulders-display;color:#f7f2e8;white-space:nowrap}
    .t{right:16mm;top:374mm;font:900 47pt/1 big-shoulders-display;color:#f7f2e8;white-space:nowrap}
    .l{left:16mm;right:16mm;top:400mm;font:600 11pt/1 archivo-narrow;color:#cfc8ba;display:flex;justify-content:space-between}
    ''',svg(W,H,'<rect width="303" height="426" fill="#0d0d10"/>')+'<h1 class="a">EN GARDE</h1>'+
    '<img class="a b" src="img/boxeur.png" alt="">'+svg(W,H,'<defs><linearGradient id="g" x2="0" y2="1"><stop offset="0" stop-color="#0d0d10" stop-opacity="0"/><stop offset="1" stop-color="#0d0d10"/></linearGradient></defs><rect y="225" width="303" height="50" fill="url(#g)"/><rect y="274.5" width="303" height="152" fill="#0d0d10"/>'+corde(256,'#e4202c','#ff7a7f')+corde(308,'#f4efe4','#ffffff')+corde(360,'#2456d6','#7f9cf5'))+
    '''<div class="a o">1<sup style="font-size:.5em;line-height:0">er</sup> ROUND OFFERT</div><div class="a r">Cours d’essai<br>dès 12 ans</div>
    <div class="a d">SAM. 9 JANVIER</div><div class="a q">de 10 h à 12 h<br>gants prêtés sur place</div>
    <div class="a n">BOXING CLUB DU LAVOIR</div><div class="a t">04 65 71 41 10</div>
    <div class="a l"><span>Exemple · commerce imaginaire</span><span>Ne pas jeter sur la voie publique</span></div>''',297,420,10,'#0d0d10')

# 3 ─ MENUISIER · carte 85×55 · la carte est un vrai réglet : graduations exactes au millimètre
def menuisier():
    J,N,R='#f5c22b','#16130d','#a80f18'
    s=f'<rect width="{m(91)}" height="{m(61)}" fill="{J}"/>'
    for i in range(0,86):
        x=3+i;L=8.2 if i%10==0 else 5.6 if i%5==0 else 3.6
        s+=f'<rect x="{m(x-.09)}" y="0" width="{m(.18)}" height="{m(3+L)}" fill="{N}"/>'
        if i%10==0 and 0<i<85: s+=t(x-.9,12.3,str(i//10),11,R if i//10==5 else N,'saira-condensed',800,'end')
    s+=t(7.2,34.6,'VASSEUR',61,N,'saira-condensed',800,ls=.01)
    s+=t(8.2,43.6,'Menuiserie sur mesure. Vraiment.',14,N,'saira-condensed',600)
    s+=t(8.2,52.8,'Vérifiez&#160;: cette carte fait 8,5 cm.',8,N,'saira-condensed',600)
    s+=t(83,52.8,'Exemple · commerce imaginaire',6.6,N,'saira-condensed',600,'end')
    ecrire('03-menuisier-carte-recto','',psvg(91,61,s),85,55,4,J)
    # verso : veinage de bois calculé (courbes de niveau autour d’un nœud)
    import numpy as np,cv2
    h,w=610,910;yy,xx=np.mgrid[0:h,0:w].astype(np.float32);rs=np.random.RandomState(4)
    n=cv2.GaussianBlur(rs.randn(h,w).astype(np.float32),(0,0),70);n/=n.std()
    f=yy*1.0+n*20
    for cx,cy,A,sx,sy in [(690,215,150,120,46)]: f+=np.where(yy>cy,1,-1)*0+A*np.exp(-((xx-cx)/sx)**2-((yy-cy)/sy)**2)
    v=f'<rect width="{m(91)}" height="{m(61)}" fill="#f5c22b"/>'
    for lv in np.arange(-60,760,15):
        for c in cv2.findContours((f>lv).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0]:
            c=c[:,0,:];
            if len(c)<40: continue
            c=c.astype(float);k=np.ones(9)/9
            xs=np.convolve(np.r_[c[-4:,0],c[:,0],c[:4,0]],k,'valid');ys=np.convolve(np.r_[c[-4:,1],c[:,1],c[:4,1]],k,'valid')
            seg='';up=True
            for a,b in list(zip(xs[::4],ys[::4]))+[(xs[0],ys[0])]:
                if a<6 or a>w-7 or b<6 or b>h-7: up=True;continue
                seg+=('M' if up else 'L')+f'{m(a/10*1.02-.9)} {m(b/10*1.02-.6)}';up=False
            v+=f'<path d="{seg}" fill="none" stroke="#d39a10" stroke-width="{m(.32)}" stroke-linejoin="round"/>'
    d='M0 0H%s'%m(57)   # assemblage à queues d’aronde entre les deux bois
    for k in range(-1,5):
        y=k*13+3.4; d+=f'V{m(y)}L{m(66)} {m(y-1.7)}V{m(y+8.2)}L{m(57)} {m(y+6.5)}' if y>0 else f'V{m(max(0,y+6.5))}'
    d+=f'V{m(61)}H0Z'
    v+=f'<path d="{d}" fill="#000" fill-opacity=".22" transform="translate({m(.5)} {m(.5)})"/><path d="{d}" fill="#123b30"/>'
    v+=t(8,16.4,'Paul Vasseur',21,'#f5c22b','saira-condensed',800)
    v+=t(8,22.4,'Cuisines, escaliers, bibliothèques',9,'#f4ecd8','saira-condensed',500)
    v+=t(8,46.8,'06 39 98 14 72',13,'#f4ecd8','saira-condensed',800,extra='style="font-variant-numeric:tabular-nums"')
    v+=t(8,52,'atelier@vasseur.exemple',9,'#f4ecd8','saira-condensed',500)
    ecrire('03-menuisier-carte-verso','',psvg(91,61,v),85,55,4,'#123b30')

# 4 ─ TOILETTAGE · post 4:5 · la tête du chien fait la blague, la mousse fait le métier
def toilettage():
    random.seed(7);b=''
    B=[]
    for i in range(70):
        a=random.uniform(math.pi*1.02,math.pi*1.98);r=random.uniform(0,1)**.6
        x=562+math.cos(a)*215*r+random.uniform(-10,10);y=655+math.sin(a)*128*r+abs(x-562)*.16;B.append((y,x,random.uniform(24,58)*(1.15-.45*r)))
    for i in range(12): B.append((random.uniform(640,700)+0,562+random.uniform(-190,190),random.uniform(20,34)))
    B.sort()
    for y,x,r in B: b+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#m)"/><circle cx="{x-r*.34:.0f}" cy="{y-r*.36:.0f}" r="{r*.17:.0f}" fill="#fff"/>'
    for x,y,r in [(150,640,34),(222,560,20),(905,600,42),(980,520,22),(860,520,14),(96,740,16)]:
        b+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".16" stroke="#fff" stroke-opacity=".85" stroke-width="3"/><path d="M{x-r*.55} {y-r*.2}A{r*.6} {r*.6} 0 0 1 {x-r*.1} {y-r*.6}" stroke="#fff" stroke-width="5" stroke-linecap="round" fill="none"/>'
    ecrire('04-toilettage-post','''body{background:#007cf0}
    .f{left:-10px;top:0;width:1100px}
    h1{left:64px;top:62px;width:960px;font:400 108px/1.04 chango;color:#fff;letter-spacing:-.02em;white-space:nowrap}
    .p{left:0;right:0;bottom:0;height:236px;background:#ffdf3d}
    .n{left:64px;bottom:112px;font:900 58px/1 nunito;color:#0b2b66}
    .s{left:64px;bottom:58px;font:700 34px/1 nunito;color:#0b2b66}
    .t{right:64px;bottom:84px;font:900 46px/1 nunito;color:#fff;background:#0b2b66;padding:24px 34px;border-radius:99px;font-variant-numeric:tabular-nums}
    .l{left:64px;bottom:18px;font:700 24px/1 nunito;color:#0b2b66}''',
    '<img class="a f" src="img/chien.jpg" alt="">'+f'<svg class="a" style="left:0;top:0" width="1080" height="1350" viewBox="0 0 1080 1350"><defs><radialGradient id="m" cx=".38" cy=".32" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".6" stop-color="#f2f9ff"/><stop offset="1" stop-color="#b5d6f7"/></radialGradient></defs>{b}</svg>'+
    '''<h1 class="a">Bon.<br>D’accord<br>pour le bain.</h1><div class="a p"></div><div class="a n">Au Poil Net</div><div class="a s">Toilettage chiens et chats</div><div class="a t">06 39 98 52 07</div><div class="a l">Exemple · commerce imaginaire</div>''')

# 5 ─ PISCINISTE · DL · recto : le mot plonge ; verso : les étapes se lisent comme une échelle de profondeur
def piscine():
    ecrire('05-piscine-dl-recto','''
    .f{left:-20mm;top:0;width:145mm;max-width:none}
    .w{left:0;width:105mm;text-align:center;font:800 65pt/1 syne;letter-spacing:-.045em;color:#fff;white-space:nowrap}
    .haut{top:0;height:163mm;overflow:hidden}.haut div,.bas div{position:absolute;left:0;width:105mm;top:143.6mm}
    .bas{top:163mm;height:22mm;overflow:hidden;}.bas div{top:-19.4mm;color:#dff6ff;filter:url(#onde);opacity:.8}
    h1{left:9mm;top:12mm;width:90mm;font:800 16.5pt/1.16 syne;color:#07364a;letter-spacing:-.02em}
    .n{left:9mm;bottom:21mm;font:800 17pt/1 syne;color:#fff}.s{left:9mm;bottom:13.4mm;font:600 9.5pt/1.3 manrope;color:#fff}
    .l{left:9mm;bottom:8.4mm;font:600 6.6pt/1 manrope;color:#fff}''',
    '''<svg width="0" height="0" class="a"><filter id="onde" x="-10%" width="120%" y="-10%" height="130%"><feTurbulence type="turbulence" baseFrequency=".004 .055" numOctaves="2" seed="5"/><feDisplacementMap in="SourceGraphic" scale="26" xChannelSelector="R" yChannelSelector="G"/></filter></svg>
    <img class="a f" src="img/piscine.jpg" alt=""><div class="a" style="left:0;right:0;bottom:0;height:62mm;background:linear-gradient(#06344a00,#06344ae0 62%)"></div><h1 class="a">Il manque un bruit<br>dans votre jardin.</h1>
    <div class="a haut" style="left:0;width:105mm"><div class="w">plouf</div></div><div class="a bas" style="left:0;width:105mm" aria-hidden="true"><div class="w">plouf</div></div>
    <div class="a n">Bleu Garrigue</div><div class="a s">Construction et rénovation de piscines</div><div class="a l">Exemple · commerce imaginaire</div>''',99,210,5,'#0f5f7d')
    cols=['#9fe0ea','#5cc3d8','#2a9dbd','#13739a','#0b4d72'];s='<rect width="105" height="216" fill="#f3fbfb"/>'
    y=[52,83,114,145,176];
    for i,c in enumerate(cols):
        yy=y[i];s+=f'<path d="M0 {yy}'+''.join(f'q{105/12:.3f} {-2.2 if k%2==0 else 2.2} {105/6:.3f} 0' for k in range(6))+f'V216H0Z" fill="{c}"/>'
    for i in range(0,33):
        yy=52+i*4.9;s+=f'<rect x="{105-3-(9 if i%5==0 else 5)}" y="{yy:.2f}" width="{(12 if i%5==0 else 8)}" height=".45" fill="{"#07364a" if yy<112 else "#fff"}"/>' if yy<213 else ''
    E=[('0,40 m','On vient voir','Le terrain, l’accès, le soleil.','#07364a'),('0,80 m','On dessine','Un plan et un devis détaillé.','#07364a'),('1,20 m','On creuse','Terrassement et structure.','#06283a'),('1,60 m','On remplit','Mise en eau et réglages.','#fff'),('2,00 m','Vous plongez','On revient au printemps.','#fff')]
    o='<h1 class="a">Du terrain<br>au premier plongeon.</h1><div class="a tel">04 65 71 66 30</div>'
    for i,(p,a,b,c) in enumerate(E): o+=f'<div class="a e" style="top:{y[i]+7.2}mm;color:{c}"><b>{p}</b><div><i>{a}</i><span>{b}</span></div></div>'
    o+='<div class="a l">Ne pas jeter sur la voie publique</div>'
    ecrire('05-piscine-dl-verso','''h1{left:9mm;top:12mm;font:800 14.4pt/1.18 syne;color:#07364a;letter-spacing:-.02em;white-space:nowrap}
    .tel{left:9mm;top:32mm;font:800 16pt/1 syne;color:#0b6c91;font-variant-numeric:tabular-nums}
    .e{left:9mm;display:flex;gap:4mm;align-items:baseline}.e b{font:800 10pt/1 syne;width:18mm;white-space:nowrap}.e i{display:block;font:800 14pt/1.1 syne;font-style:normal}.e span{display:block;font:600 9pt/1.3 manrope;margin-top:.9mm}
    .l{left:9mm;bottom:8.4mm;font:600 6.6pt/1 manrope;color:#fff}''',svg(105,216,s)+o,99,210,5,'#0b4d72')

# 6 ─ ONGLERIE · carte de fidélité · « Dix sur Dix » : dix visites = les dix ongles, à vernir au tampon
def ongles():
    R,P='#d1123f','#ffd6dc'
    r=f'<rect width="{m(91)}" height="{m(61)}" fill="{P}"/>'
    # laque qui coule
    d=[(0,33),(9,27),(18,40),(27,31),(37,46),(46,30),(56,36),(65,27),(74,43),(83,30),(91,34)]
    path=f'M0 0H{m(91)}V{m(30)}'
    xs=[(83.5,9,34.5),(70,9,45),(55,8,33),(41,8,50.5),(26,9,37),(11,9,43),(-1,6,33)]
    px=91
    for x,wd,y in xs:
        path+=f'V{m(28)}' if px==91 else ''
        path+=f'C{m(px)} {m(25)} {m(x+wd)} {m(25)} {m(x+wd)} {m(30)}V{m(y-wd/2)}A{m(wd/2)} {m(wd/2)} 0 0 1 {m(x)} {m(y-wd/2)}V{m(30)}';px=x
    path+='V0Z';r+=f'<path d="{path}" fill="{R}"/>'
    for x,wd,y in xs[:-1]: r+=f'<path d="M{m(x+1.7)} {m(29.5)}V{m(y-wd/2-.6)}" stroke="#ff7d98" stroke-width="{m(.9)}" stroke-linecap="round" fill="none"/>'
    r+=t(8,20.4,'Dix sur Dix',38,'#fff','outfit',700,ls=-.035)
    r+=t(83,52.6,'bar à ongles',12,'#8d0b2a','outfit',700,'end')
    ecrire('06-ongles-fidelite-recto','',psvg(91,61,r),85,55,4,P)
    v=f'<rect width="{m(91)}" height="{m(61)}" fill="{P}"/>'
    def ongle(cx,base,w,h,rot,n,plein=False):
        q=f'M{-w/2} 0C{-w/2} {h*.16} {w/2} {h*.16} {w/2} 0V{-h*.62}C{w/2} {-h*1.02} {-w/2} {-h*1.02} {-w/2} {-h*.62}Z'
        c=(R,'#fff') if plein else ('#fff','#c23a5b')
        return f'<g transform="translate({m(cx)} {m(base)}) rotate({rot})"><g transform="scale({K:.4f})"><path d="{q}" fill="{c[0]}" stroke="{R}" stroke-width=".32"/>'+(f'<path d="M{-w*.33} {-h*.22}V{-h*.62}" stroke="#ff7d98" stroke-width=".9" stroke-linecap="round"/>' if plein else '')+'</g>'+t(0,-h*.36+1.5,str(n),11.5,c[1],'outfit',700,'middle')+'</g>'
    main=[(4,9.2,12.6,-10),(1,10,13.8,-5),(0,10.4,14.4,0),(1.2,10,13.8,5),(5,11.4,13.6,16)]
    X=[14,28.5,43.5,58.5,74.5]
    for i,(dy,w,h,a) in enumerate(main): v+=ongle(X[i],28.4+dy,w,h,a,i+1)
    for i,(dy,w,h,a) in enumerate(reversed(main)): v+=ongle(91-X[4-i],45+dy,w,h,-a,i+6,i==4)
    v+=t(8,11.2,'Un passage, un ongle verni.',8.4,'#8d0b2a','outfit',700)
    v+=t(83,11.2,'La 10<tspan font-size="8.8" dy="-2.6">e</tspan><tspan dy="2.6"> pose est offerte.</tspan>',8.4,'#b00d33','outfit',700,'end')
    v+=t(28,53.4,'06 39 98 77 10',9.5,'#8d0b2a','outfit',700)+t(83,53.4,'Exemple · commerce imaginaire',6.6,'#8d0b2a','outfit',500,'end')
    ecrire('06-ongles-fidelite-verso','',psvg(91,61,v),85,55,4,P)

# 7 ─ GARAGE · post 4:5 · le message s’écrit dans le faisceau du phare
def garage():
    ecrire('07-garage-post','''body{background:#0a0a0f}
    .f{left:-330px;top:320px;width:1560px}
    h1{left:60px;top:78px;font:800 176px/.88 saira-condensed;color:#14120a;letter-spacing:-.01em;text-transform:uppercase}
    .o{left:60px;bottom:196px;font:800 62px/1.02 saira-condensed;color:#fff}.o b{color:#ffe36b;font-weight:800}
    .n{left:60px;bottom:84px;font:800 50px/1 saira-condensed;color:#fff}.t{right:60px;bottom:84px;font:800 50px/1 saira-condensed;color:#ffe36b;font-variant-numeric:tabular-nums}
    .r{left:60px;right:60px;bottom:158px;height:4px;background:#ffe36b}
    .l{left:60px;bottom:36px;font:600 24px/1 saira-condensed;color:#c9c9d2}''',
    '''<img class="a f" src="img/phare.jpg" alt=""><svg class="a" style="left:0;top:0" width="1080" height="1350"><defs>
    <linearGradient id="h" x2="0" y2="1"><stop offset="0" stop-color="#0a0a0f"/><stop offset="1" stop-color="#0a0a0f" stop-opacity="0"/></linearGradient>
    <linearGradient id="b" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#0a0a0f"/><stop offset=".55" stop-color="#0a0a0f"/><stop offset="1" stop-color="#0a0a0f" stop-opacity="0"/></linearGradient>
    <linearGradient id="c" gradientUnits="userSpaceOnUse" x1="640" y1="760" x2="300" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff3b0"/><stop offset="1" stop-color="#ffe04d"/></linearGradient>
    <radialGradient id="k"><stop offset="0" stop-color="#fff"/><stop offset=".25" stop-color="#fff6c8" stop-opacity=".95"/><stop offset="1" stop-color="#ffe36b" stop-opacity="0"/></radialGradient></defs>
    <rect y="315" width="1080" height="190" fill="url(#h)"/><rect y="900" width="1080" height="450" fill="url(#b)"/>
    <path d="M0 0H1010L655 735L575 790L0 640Z" fill="url(#c)"/><circle cx="618" cy="752" r="210" fill="url(#k)"/></svg>
    <h1 class="a">On y voit<br>encore<br>clair&#160;?</h1>
    <div class="a o"><b>Contrôle des phares offert</b><br>jusqu’au 31 janvier, sans rendez-vous</div><div class="a r"></div>
    <div class="a n">Garage du Vieux Pont</div><div class="a t">04 65 71 33 08</div><div class="a l">Exemple · commerce imaginaire</div>''')

# 8 ─ BISTROT · menu A4 · la carte est un terrain de pétanque, le cochonnet montre le plat maison
def bistrot():
    random.seed(3);W,H=216,303
    s=f'<defs><radialGradient id="b" cx=".36" cy=".3" r=".78"><stop offset="0" stop-color="#fff"/><stop offset=".22" stop-color="#d7dde0"/><stop offset=".62" stop-color="#8b959b"/><stop offset="1" stop-color="#3a4449"/></radialGradient><radialGradient id="c" cx=".36" cy=".3" r=".75"><stop offset="0" stop-color="#ff9a7a"/><stop offset=".4" stop-color="#e2351d"/><stop offset="1" stop-color="#9c1c0c"/></radialGradient></defs><rect width="{W}" height="{H}" fill="#eac78a"/>'
    for _ in range(1500):
        c=random.choice(['#d9b06c','#f5dcae','#cfa35d','#f8e6c3']);s+=f'<circle cx="{random.uniform(0,W):.1f}" cy="{random.uniform(0,H):.1f}" r="{random.uniform(.15,.6):.2f}" fill="{c}"/>'
    def boule(x,y,r,a,n=3):
        g=f'<ellipse cx="{x+r*.38}" cy="{y+r*.8}" rx="{r*1.05}" ry="{r*.42}" fill="#8a5f22" fill-opacity=".42"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#b)"/><g transform="translate({x} {y}) rotate({a})" fill="none" stroke="#2f383c" stroke-width="{r*.022:.2f}" stroke-opacity=".75">'
        for k in range(n):
            o=(k-(n-1)/2)*r*.2;hw=math.sqrt(r*r-o*o);g+=f'<path d="M{-hw:.2f} {o:.2f}A{hw:.2f} {hw*.34:.2f} 0 0 0 {hw:.2f} {o:.2f}"/>'
        return g+'</g>'
    s+=boule(190,34,33,-24)+boule(8,290,25,18)+boule(207,288,19,40,2)
    coch=lambda x,y,r:f'<ellipse cx="{x+r*.4}" cy="{y+r*.85}" rx="{r}" ry="{r*.4}" fill="#8a5f22" fill-opacity=".5"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#c)"/>'
    s+=coch(146,60,4.8)
    s+='<path d="M151 57.4L159.2 50.6" stroke="#23180a" stroke-width=".5" stroke-dasharray="1.4 1.1"/>'
    L=[('Pour commencer',[('Tapenade et croûtons','olives noires, câpres, anchois','6,50'),('Tian de légumes tiède','courgette, aubergine, tomate','8'),('Œuf mimosa','mayonnaise montée à la main','6')]),
       ('Pour tenir la partie',[('Daube de bœuf','mijotée au vin rouge, pâtes fraîches','17,50'),('Aïoli','cabillaud, légumes vapeur, œuf','18'),('Gnocchis au pistou','parmesan, pignons','14,50')]),
       ('Pour la revanche',[('Tarte au citron','meringue brûlée','7'),('Fromage de chèvre','miel, thym','6,50')])]
    o='<h1 class="a">Tu tires<br>ou tu manges ?</h1><div class="a st">Café du Cochonnet · midi et soir, du mercredi au dimanche</div>';pos=[(16,86),(112,86),(16,184)]
    for i,(ti,pl) in enumerate(L):
        o+=f'<section class="a" style="left:{pos[i][0]}mm;top:{pos[i][1]}mm"><h2>{ti}</h2>'+''.join(f'<div class="pl{" k" if a=="Daube de bœuf" else ""}"><b>{a}</b> <em>{p}&#160;€</em><span>{d}</span></div>' for a,d,p in pl)+'</section>'
    o+='''<div class="a bo"><h2>Au comptoir</h2><div class="g"><p>Pastis, 2 cl <em>3&#160;€</em></p><p>Rosé de pays, 12 cl <em>4&#160;€</em></p><p>Bière pression, 25 cl <em>3,80&#160;€</em></p><p>Sirop à l’eau, 25 cl <em>2,50&#160;€</em></p><p>Café <em>1,80&#160;€</em></p><p>Eau gazeuse, 50 cl <em>3,50&#160;€</em></p></div></div>
    <div class="a lg">Le cochonnet montre le plat de la maison. Prix nets, service compris. Bœuf&#160;: origine France.<br>Liste des allergènes disponible sur demande. L’abus d’alcool est dangereux pour la santé.<br>Exemple · commerce imaginaire</div>'''
    ecrire('08-bistrot-menu','''
    h1{left:14mm;top:15mm;font:400 42pt/1.02 bowlby-one;color:#23180a;letter-spacing:-.01em}
    .st{left:14.4mm;top:63mm;font:700 13pt/1 zilla-slab;color:#8f1c0b}
    section{width:90mm}h2{font:400 18.5pt/1.05 bowlby-one;color:#8f1c0b;margin-bottom:6mm;white-space:nowrap}.k::before{content:'';position:absolute;left:-7.6mm;top:1.6mm;width:5mm;height:5mm;border-radius:50%;background:radial-gradient(circle at 36% 30%,#ff9a7a,#e2351d 42%,#9c1c0c)}
    .pl{position:relative;font:500 14pt/1.28 zilla-slab;color:#23180a;margin-bottom:6.4mm}.pl b{font:700 18pt/1.2 zilla-slab}.pl em,.g em{font:700 15pt/1.15 zilla-slab;color:#8f1c0b;margin-left:1.6mm}.pl span{display:block}
    .bo{left:112mm;top:184mm;width:92mm}.g p{margin-bottom:3.6mm;font:500 15pt/1.2 zilla-slab;color:#23180a}
    .lg{left:42mm;top:276mm;width:138mm;font:500 8pt/1.35 zilla-slab;color:#23180a}''',svg(W,H,s)+o,210,297,8,'#eac78a')
for f in (pizzeria,boxe,menuisier,toilettage,piscine,ongles,garage,bistrot): f()
