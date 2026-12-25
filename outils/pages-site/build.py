import re,json
R='/home/user/il4N/site/';S='/home/user/il4N/outils/pages-site/'
exec(open(S+'decor.py',encoding='utf8').read())
s=open(R+'index.html',encoding='utf8').read()
m=open(R+'mentions-legales.html',encoding='utf8').read()
defs=re.search(r'<svg width="0" height="0".*?</svg>',s,re.S).group(0)
g=''.join(re.findall(r'<g id="(?:lettres|il4n)".*?</g>',defs,re.S))
print('defs',len(defs),re.findall(r'id="([^"]+)"',defs)[:12],len(g))
promo=re.search(r'<p class="promo".*?</script>',s,re.S).group(0)
foot=re.search(r'<footer>.*?</footer>',s,re.S).group(0).replace('href="#top"','href="/"').replace('il4n. retour en haut','il4n. accueil')
def page(slug,cls,titre,desc,og,fond,corps,service,prix,js,pour,nom,fin='',sol=''):
    U='https://il4nstudio.netlify.app/'
    ld={"@context":"https://schema.org","@graph":[{"@type":"Service","name":service,"url":U+slug,"description":desc,"areaServed":[{"@type":"City","name":v} for v in("Sarrians","Carpentras","Avignon","Orange")]+[{"@type":"AdministrativeArea","name":"Vaucluse"}],"provider":{"@type":"ProfessionalService","name":"il4n Studio","url":U,"telephone":"+33610557125","image":U+"og-image.jpg","address":{"@type":"PostalAddress","addressLocality":"Sarrians","postalCode":"84260","addressCountry":"FR"}},"offers":[{"@type":"Offer","name":n,"price":p,"priceCurrency":"EUR"} for n,p in prix]},{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Accueil","item":U},{"@type":"ListItem","position":2,"name":nom,"item":U+slug}]}]}
    nav='<a href="/#offres">Tous les prix</a><a href="/#realisations">Réalisations</a><a href="/#contact">Contact</a>'
    dev='/?pour=%s#contact'%pour
    corps=corps.replace('@DEVIS','<a class="btn" href="%s">Demander un devis gratuit</a>'%dev).replace('@DEVV','<a class="btn v" href="%s">Demander un devis gratuit</a>'%dev)
    h=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#111018">
<link rel="canonical" href="{U}{slug}">
<link rel="icon" href="favicon.svg" type="image/svg+xml"><link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="il4n Studio">
<meta property="og:title" content="{og}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{U}{slug}"><meta property="og:image" content="{U}og-{pour}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>{fond}
<link rel="stylesheet" href="style.css"><link rel="stylesheet" href="pages.css">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
</head>
<body class="{cls}">
{defs_min}
<a class="evite" href="#contenu">Aller au contenu</a>
{promo}
<header class="barre"><div class="w">
<a class="logo" href="/" aria-label="il4n. accueil"><svg viewBox="60 8 1935 834" aria-hidden="true"><use href="#il4n"/></svg></a>
{portes(slug)}
<nav class="menu" aria-label="Menu">{nav}</nav>
<a class="tel" href="tel:+33610557125">06 10 55 71 25</a>
</div></header>
<main id="contenu">
{corps}
<section class="sec appel">{fin}<div class="w"><h2>On s’y met ?<span>Vous validez, puis vous payez.</span></h2><div class="cote"><a class="btn" href="{dev}">Demander un devis gratuit</a><a class="gros" href="tel:+33610557125">06 10 55 71 25</a></div></div></section>
</main>
{re.sub(r'<svg class="ventoux".*?</svg>',lambda _:sol,foot2,count=1,flags=re.S)}
<nav class="pouce" aria-label="Contact rapide"><a href="{dev}">Demander un devis gratuit</a></nav>
<script src="pages.js"></script><script src="{js}"></script>
</body></html>
'''
    open(R+slug+'.html','w',encoding='utf8').write(h);print(slug,len(h),len(titre),len(desc))
# logo seulement
defs_min=re.search(r'<svg width="0" height="0"[^>]*>',defs).group(0)+'<defs>'+re.search(r'<g id="lettres">.*?</g>',defs,re.S).group(0)+'</defs>'+re.search(r'<symbol id="il4n".*?</symbol>',defs,re.S).group(0)+'</svg>'
liens='<div class="plus"><a href="/site-internet">Site internet</a><a href="/flyers-menus">Flyers et menus</a><a href="/video">Vidéo</a></div>'
foot2=foot if 'class="plus"' in foot else foot.replace('<p>©',liens+'<p>©')
assert 'class="plus"' in foot2
def faq(l,deco='',haut='',t='Avant de commander'):
    l=[(q.replace(' ?','\u00a0?').replace(' €','\u00a0€'),a) for q,a in l]
    return '<section class="sec clair demande">'+haut+'<div class="w faq"><div><h2>'+t+'<i class="pt">.</i></h2>'+deco+'</div><div>'+''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in l)+'</div></div></section>'
Q={re.sub('[\u00a0\u202f]',' ',a):b for a,b in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>',s)}
fr='<link rel="preload" href="fonts/fraunces-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>'
ba='<link rel="preload" href="fonts/barlow-condensed-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>'

# ---------------- SITE
art=open(S+'articles.html',encoding='utf8').read()
site=f'''<section class="ouv"><div class="w">
<div class="mots"><h1><span>Votre site, du grand écran au téléphone.</span></h1>
<p>Création de site internet près de Carpentras, Avignon et Orange : <span class="montant" data-prix="290" data-promo="261">290 €</span></p>@DEVIS</div>
<div class="plateau"><div class="bureau" aria-hidden="true"></div><div class="scene-ap"><svg class="pose pose-l" viewBox="0 0 170 260" aria-hidden="true"><path d="M20 100L150 260H-60z" fill="#fff3b8" opacity=".35"/><path d="M96 244L118 130 62 74" stroke="#5b0c3a" stroke-width="9" fill="none" stroke-linejoin="round"/><circle cx="118" cy="130" r="9" fill="#ffd23f"/><path d="M60 40l34 34-50 40q-24-6-34-34z" fill="#ff5a8c"/><path d="M10 80q10 28 34 34-22 12-34 0t0-34z" fill="#fff3b8"/><path d="M56 244h82q6 0 6 8v8H50v-8q0-8 6-8z" fill="#5b0c3a"/></svg><svg class="pose pose-p" viewBox="0 0 210 260" aria-hidden="true"><g class="feuilles"><path d="M88 176Q20 150 14 74q64 16 74 102zM92 176Q60 90 100 10q42 82-8 166zM96 176q4-90 82-110 0 84-82 110z" fill="#0b5f4c"/><path d="M88 172Q56 128 30 92M95 170Q100 90 100 34M100 170q24-56 62-86" stroke="#17b3a3" stroke-width="4" fill="none"/></g><path d="M40 172h104l-12 88H52z" fill="#ff5a8c"/><path d="M34 160h116v22H34z" fill="#ff8fb0"/><g class="bonbon"><path d="M150 252q-6-8 2-18l22-22q8-8 16 0l18 22q6 10-2 18-28 10-56 0z" fill="#fff"/><path d="M152 240q26 10 40-6M160 228q22 8 26-4M196 214l10 38" stroke="#8a4fd8" stroke-width="7" fill="none"/></g></svg><div class="app" role="img" aria-label="Le site d’une confiserie imaginaire, qui se range tout seul de l’ordinateur au téléphone"><div class="coque"></div><div class="socle"></div>
<div class="pg l"><div class="fd"></div><b class="lg">Rayures</b><div class="nv"><span>Berlingots</span><span>L’atelier</span><span>Nous trouver</span></div><i class="bg"></i><span class="tl">Appeler la boutique</span>
<svg class="ar" viewBox="0 0 520 450" aria-hidden="true"></svg><p class="ti">Rayé à la main, croqué en deux.</p><p class="tx">Le site d’une confiserie imaginaire.</p><span class="bt">Commander une boîte</span>
<div class="pd a"><svg viewBox="0 0 120 120" aria-hidden="true"></svg>Berlingots</div><div class="pd b"><svg viewBox="0 0 120 120" aria-hidden="true"></svg>Sucettes</div><div class="pd c"><svg viewBox="0 0 120 120" aria-hidden="true"></svg>Nougats</div></div></div></div>
<label class="regle"><span class="bouts"><span>Ordinateur</span><span>Téléphone</span></span><input id="taille" type="range" min="0" max="100" step="any" value="0" aria-label="Taille de l’écran"></label></div>
</div></section>

<section class="sec soir-b"><div class="w compris">{BOUT}<div><h2>Ce qui est compris<i class="pt">.</i></h2>
<span class="montant" data-prix="290" data-promo="261">290 €</span>
<ul class="inters">{''.join(f'<li><button type="button" role="switch" aria-checked="true" data-g="{i}"><i></i>{t}</button></li>' for i,t in((1,'À l’image de votre activité'),(2,'Services, horaires, coordonnées'),(3,'Lisible sur téléphone et ordinateur'),(4,'Mis en ligne avec vous')))}</ul>
<p class="opt">En option : hébergement, nom en .fr (si disponible) et mises à jour, <span data-texte-promo="90 € la première année, puis 100 € par an.">100 € par an.</span></p>@DEVIS</div></div></section>

<section class="sec idees clair"><div class="store" aria-hidden="true"></div><div class="w"><div class="tete"><h2>Une idée par métier<i class="pt">.</i></h2><p>Essayez : chaque ouverture se touche. La vôtre sera dessinée à partir de votre enseigne.</p></div>
<div class="rang">{art}</div></div></section>
'''+faq([(q,Q[q]) for q in('Que comprend le site à 290 € ?','À quoi sert l’option à 100 € par an ?','Comment se passe le paiement ?','Que dois-je vous envoyer ?')],'<svg class="deco bonbons" viewBox="0 0 320 170" aria-hidden="true"></svg>')
page('site-internet','p-site','Création de site internet à 290 €, Carpentras | il4n Studio','Votre site internet à 290 €, lisible sur téléphone, dessiné pour votre activité. Près de Carpentras, Avignon et Orange. Vous validez avant de payer.','Votre site, du grand écran au téléphone.',fr,site+'<p class="note-i" role="status" aria-live="polite"></p>','Création de site internet',[('Site internet','290')],'page-site.js','site','Site internet',sol=RUE)

# ---------------- FLYERS
rep='<svg class="repere" viewBox="0 0 470 665" aria-hidden="true"><path d="M25 4v18M4 35h18M445 4v18M448 35h18M25 643v18M4 630h18M445 643v18M448 630h18" stroke="#fff" stroke-width="2.500"/></svg>'
roul='<svg class="roul" viewBox="0 0 480 190" aria-hidden="true"><path d="M240 60v-24" stroke="#d8d3e2" stroke-width="12"/><path d="M16 106V52q0-16 16-16h416q16 0 16 16v54" fill="none" stroke="#d8d3e2" stroke-width="10"/><rect x="28" y="66" width="424" height="78" rx="12" class="encre-r" fill="#ffd400"/><rect x="28" y="74" width="424" height="13" rx="6" fill="#fff" opacity=".55"/><rect x="28" y="122" width="424" height="22" rx="10" fill="#111018" opacity=".18"/><path d="M8 88h20v34H8zM452 88h20v34h-20z" fill="#111018"/></svg>'
fly=f'''<section class="ouv"><div class="w">
<div class="mots"><h1><span>Votre flyer, encre après encre.</span></h1>
<p>Création de flyers et de menus près de Carpentras. Flyer dès <span class="montant" data-prix="21" data-promo="16">21 €</span>, menu à <span class="montant">39 €</span></p>@DEVIS</div>
<div class="plateau">{OUTILS}<div class="presse"><div class="feuil" role="img" aria-label="Flyer d’une fête de village imaginaire">{rep}<svg class="c-y" viewBox="0 0 420 594" aria-hidden="true"></svg><svg class="c-r" viewBox="0 0 420 594" aria-hidden="true"></svg><svg class="c-b" viewBox="0 0 420 594" aria-hidden="true"></svg>{roul}</div></div>
<div class="pots" role="group" aria-label="Les encres"><button type="button" data-k="y" aria-pressed="true" style="--c:#ffd400"><i>{POT}</i>Jaune</button><button type="button" data-k="r" aria-pressed="true" style="--c:#ff3f5e"><i>{POT}</i>Rouge</button><button type="button" data-k="b" aria-pressed="true" style="--c:#1f6fe5"><i>{POT}</i>Bleu</button></div></div>
</div></section>

<section class="sec formules clair"><div class="w"><div class="tete" style="margin-bottom:28px"><h2>Trois formules, trois tables<i class="pt">.</i></h2></div>
<div class="trio" role="group" aria-label="Formule"><button type="button" aria-pressed="true">Start<span class="montant" data-prix="21" data-promo="16">21 €</span></button><button type="button" aria-pressed="false">Pro<span class="montant" data-prix="35" data-promo="28">35 €</span></button><button type="button" aria-pressed="false">Prestige<span class="montant" data-prix="49" data-promo="39">49 €</span></button></div>
<div class="table-f"><svg viewBox="0 0 960 620" role="img"></svg><div><ul class="recu" aria-live="polite"><li>1 proposition, recto</li><li>1 retouche</li><li>Livré en 72 h</li></ul>@DEVV</div></div>
<p class="fiction" style="margin-top:18px">Fichiers prêts à imprimer, impression non comprise.</p></div></section>

<section class="sec menu-s"><div class="w"><div><h2>Votre menu<i class="pt">.</i></h2><span class="montant">39 €</span><p>Carte ou menu du jour, dessiné comme votre salle.</p>
<ul class="aussi"><li>Affiche A3 ou A2 <b>39 €</b></li><li>Carte de visite recto-verso <b>25 €</b></li><li>Visuel pour les réseaux <b>15 €</b></li></ul>@DEVIS</div>
<div class="carte-m">{TABLE}<div class="ouvre" role="img" aria-label="Le menu illustré d’un restaurant imaginaire, Chez Coco"><svg class="droite" viewBox="0 0 300 430" aria-hidden="true" style="z-index:0"></svg><div class="volant"><svg viewBox="0 0 300 430" aria-hidden="true"></svg><svg viewBox="0 0 300 430" aria-hidden="true"></svg></div></div>
<label class="regle"><span class="bouts"><span>Fermé</span><span>Ouvert</span></span><input id="ouverture" type="range" min="0" max="100" step="any" value="0" aria-label="Ouvrir le menu"></label></div></div></section>

<section class="sec sechoir"><div class="w"><div class="tete"><h2>Déjà livrés<i class="pt">.</i></h2><p>De vrais travaux, pour de vrais clients.</p></div>
{LINGE}
<div class="vrais">
<figure>{PINCE}{PINCE}<img src="realisations/flyer-bien-etre.webp" width="1080" height="1350" loading="lazy" alt="Flyer vert d’un après-midi découverte bien-être avec produits à l’aloe vera" style="--a:4/5"><figcaption><b>Flyer d’événement</b>Pour une conseillère LR</figcaption></figure>
<figure>{PINCE}{PINCE}<img src="realisations/depliant-head-spa-recto.webp" width="1400" height="998" loading="lazy" alt="Extérieur du dépliant trois volets de LUZO Head Spa" style="--a:1400/998"><figcaption><b>Dépliant, l’extérieur</b>LUZO Head Spa</figcaption></figure>
<figure>{PINCE}{PINCE}<img src="realisations/depliant-head-spa-verso.webp" width="1400" height="998" loading="lazy" alt="Intérieur du dépliant de LUZO Head Spa : la carte des soins" style="--a:1400/998"><figcaption><b>Dépliant, l’intérieur</b>LUZO Head Spa</figcaption></figure>
</div></div></section>
'''+faq([(q,Q[q]) for q in('Est-ce que vous imprimez les flyers ?','Quels sont les délais ?','Combien de retouches sont comprises ?','Que dois-je vous envoyer ?')],'<svg class="deco" viewBox="0 0 320 190" aria-hidden="true"></svg>',BANDE)
# ordre des svg : couverture, intérieur, page de droite
fly=fly.replace('<svg class="droite" viewBox="0 0 300 430" aria-hidden="true" style="z-index:0"></svg><div class="volant"><svg viewBox="0 0 300 430" aria-hidden="true"></svg><svg viewBox="0 0 300 430" aria-hidden="true"></svg></div>','<svg class="droite" viewBox="0 0 300 430" aria-hidden="true"></svg><div class="volant"><svg viewBox="0 0 300 430" aria-hidden="true"></svg><svg viewBox="0 0 300 430" aria-hidden="true"></svg></div>')
page('flyers-menus','p-fly','Création de flyers et menus, Carpentras | il4n Studio','Flyers dès 21 € et menus à 39 €, dessinés pour votre commerce près de Carpentras. Fichiers prêts à imprimer. Vous validez avant de payer.','Votre flyer, encre après encre.',ba+fr,fly,'Création de flyers et de menus',[('Flyer Start','21'),('Flyer Pro','35'),('Flyer Prestige','49'),('Menu','39')],'page-flyers.js','flyer','Flyers et menus',fin='<svg class="mur" viewBox="0 0 1600 760" preserveAspectRatio="xMidYMid slice" aria-hidden="true"></svg>',sol='<svg class="seau" viewBox="0 0 260 190" aria-hidden="true"><path d="M20 64h150l-16 122H36z" fill="#cfd4d8"/><path d="M20 64h150l-3 22H23z" fill="#a9b2b7"/><ellipse cx="95" cy="64" rx="75" ry="15" fill="#fff6e0"/><path d="M24 70q71 96 142 0" fill="none" stroke="#8d969c" stroke-width="5"/><path d="M112 60L196-30" stroke="#c4843a" stroke-width="13" stroke-linecap="round"/><path d="M84 96q12-8 24 4l0 34q-14 8-24-2z" fill="#fff6e0"/><path d="M196 186q0-26 18-26t18 26z" fill="#1f6fe5"/><path d="M186 186v-40h52v40z" fill="#1f6fe5"/><path d="M186 146h52v10h-52z" fill="#fff"/></svg>')

# ---------------- VIDEO
ond='<span class="ondes" aria-hidden="true">'+'<i></i>'*6+'</span>'
vid=f'''<section class="ouv"><div class="film" aria-hidden="true"><div class="rayons"></div><div class="cam"><div class="monde"></div></div><div class="mot"></div><div class="fin-f"><b>Votre nom ici</b><span>Votre adresse, votre téléphone</span></div></div>
<div class="w"><div class="mots"><h1><span>Votre commerce en vidéo.</span></h1><p>Pour les commerces du Vaucluse. Glissez, le film avance.</p></div>
<div class="sous-t">{ond}<p></p></div>
<div class="banc"><div class="duo-v" role="group" aria-label="Style de la vidéo"><button type="button" aria-pressed="false">Motion design <b>90 €</b></button><button type="button" aria-pressed="true">3D avec voix <b>140 €</b></button></div>
<div class="ligne-t"><button type="button" class="lecture"></button><input id="temps" type="range" min="0" max="1000" step="any" value="0" aria-label="Avancer dans le film"></div>@DEVIS</div></div></section>

<section class="bobines"><div class="w"><h2>À plat ou en 3D<i class="pt">.</i></h2></div>
<article class="plate"><div class="bande" aria-hidden="true"><div class="defile"></div></div><div class="w bas"><div><h3>Motion design</h3><p>Dessins et textes animés, sans voix ni 3D.</p></div><span class="montant">90 €</span></div></article>
<article class="relief"><div class="bande" aria-hidden="true"><div class="defile"></div></div><div class="w bas"><div><h3>3D avec voix</h3><p>Animation 3D et voix off.</p></div><span class="montant">140 €</span></div></article></section>

{STORY}
'''+faq([('Quelle différence entre 90 € et 140 € ?','À 90 €, la vidéo est animée à plat, sans voix ni 3D. À 140 €, l’animation est en 3D et une voix off raconte votre message.'),('Quel délai et combien de retouches ?','C’est précisé dans votre devis, avant de commencer.'),('Comment se passe le paiement ?',Q['Comment se passe le paiement ?']),('Que dois-je vous envoyer ?',Q['Que dois-je vous envoyer ?'])],AMORCE)
page('video','p-vid','Vidéo pour commerce dans le Vaucluse, dès 90 € | il4n Studio','Une vidéo animée pour votre commerce : motion design à 90 €, 3D avec voix à 140 €. Près de Carpentras. Vous validez avant de payer.','Votre commerce en vidéo.',ba+fr,vid,'Création de vidéo pour commerce',[('Vidéo motion design','90'),('Vidéo 3D avec voix','140')],'page-video.js','video','Vidéo',sol=NUITV)
