"""Génère les pages de site-luxe/ autour de l'accueil. Usage : python3 outils/site_luxe.py [https://domaine]
L'accueil (index.html) reste écrit à la main ; en-tête, pied et logo en sont repris."""
import re,sys,json,pathlib
R=pathlib.Path(__file__).parent.parent/"site-luxe";U=(sys.argv[1] if len(sys.argv)>1 else "https://il4n.fr").rstrip("/");JOUR="2026-12-30"
A=(R/"index.html").read_text();LOGO=re.search(r'<svg width="0".*?</svg>',A,re.S)[0];PIED=re.search(r'<footer><span>©.*?</footer>',A,re.S)[0]
TEL='<a class="tel" href="tel:+33610557125">06 10 55 71 25</a>'
def page(f,titre,desc,corps,pour="",ld=None,index=True,questions=(),classe=""):
    nb=lambda x:re.sub(r' (?=[:;?!€»])','\u00a0',x).replace('« ','«\u00a0');corps=nb(corps);questions=[(nb(q),nb(r)) for q,r in questions]
    url=f"{U}/{f}";g=[]
    if ld:g.append({"@type":"Service","name":ld[0],"description":desc,"url":url,"provider":{"@type":"ProfessionalService","@id":U+"/#studio","name":"il4n Studio","telephone":"+33610557125","url":U+"/"},"areaServed":{"@type":"AdministrativeArea","name":"Vaucluse"},"offers":[{"@type":"Offer","name":n,"price":p,"priceCurrency":"EUR"} for n,p in ld[1]]})
    if index:g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"il4n Studio","item":U+"/"},{"@type":"ListItem","position":2,"name":titre.split(" | ")[0],"item":url}]})
    faq="".join(f"<details><summary>{q}</summary><p>{r}</p></details>\n" for q,r in questions)
    lien="/?pour="+pour+"#contact" if pour else "/#contact"
    fin=f'''<section class="questions"><h2>Avant de commander</h2><div>
{faq}</div></section>
''' if faq else ""
    appel=f'''<section class="appel"><h2>Montrez-moi votre commerce</h2><p>Le devis est gratuit. Vous voyez la création avant de payer.</p><a class="btn" href="{lien}">Demander un devis gratuit</a></section>
''' if pour else ""
    t=f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0b0a11">
{f'<link rel="canonical" href="{url}">' if index else '<meta name="robots" content="noindex">'}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/gloock.woff2" as="font" type="font/woff2" crossorigin>
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR"><meta property="og:site_name" content="il4n Studio"><meta property="og:title" content="{titre.split(" | ")[0]}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url}"><meta property="og:image" content="{U}/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
{'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)+'</script>' if g else ''}
<link rel="stylesheet" href="/style.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body class="sous {classe}">
{LOGO}
<a class="evite" href="#contenu">Aller au contenu</a>
<header class="barre"><a class="logo" href="/" aria-label="il4n Studio, accueil"><svg viewBox="60 8 1935 834" aria-hidden="true"><use href="#il4n"/></svg></a>
<nav aria-label="Menu"><a href="/site-internet">Sites</a><a href="/video">Vidéos</a><a href="/flyers-menus">Flyers et menus</a><a href="/#prix">Prix</a></nav>{TEL}</header>
<main id="contenu">
{corps}
{fin}{appel}</main>
<div class="fond">{PIED}</div>
<script src="/pages.js" defer></script>
</body></html>
'''
    (R/(f+".html")).write_text(t.replace("https://il4n.fr",U))
def tete(h1,p,prix,pour):return f'''<section class="tete"><div><h1>{h1}</h1><p>{p}</p></div><div class="cote"><p class="montant">{prix}</p><a class="btn" href="/?pour={pour}#contact">Demander un devis gratuit</a></div></section>'''
def film(n,texte,son=False,l=600,h=768):return f'''<div class="film"><video src="/films/{n}.mp4" poster="/films/{n}.webp" width="{l}" height="{h}" muted loop playsinline preload="none" aria-label="{texte}"></video><button type="button" class="pause">Lire</button>{'<button type="button" class="son" aria-pressed="false">Mettre le son</button>' if son else ''}</div>'''
PAIE=("Comment se passe le paiement ?","Rien n’est payé sur ce site. Vous validez la création, puis vous recevez une facture à régler par virement.")
ENVOI=("Que dois-je vous envoyer ?","Vos textes (nom, offre, date, prix, contact), votre logo si vous en avez un et vos photos. S’il manque quelque chose, je vous le demande.")

page("site-internet","Création de site internet à Carpentras, 290 € | il4n Studio","Création de site internet pour commerces et artisans près de Carpentras, Avignon et Orange : 290 €. Vous voyez votre site avant de payer. Devis gratuit.",
tete("Création de site internet près de Carpentras","Pour les commerces et les artisans du Vaucluse. Votre client regarde vos horaires, réserve ou demande un devis, depuis son téléphone.","290 €","site")+f'''
<section class="metiers"><div class="choisir"><h2>Trois métiers, trois sites</h2><p>Un restaurant prend des réservations. Un salon donne des rendez-vous. Un artisan reçoit des demandes de devis.</p>
<div class="onglets" role="group" aria-label="Choisir un métier"><button type="button" aria-pressed="true" data-film="restaurant">Restaurant</button><button type="button" aria-pressed="false" data-film="coiffure">Coiffure</button><button type="button" aria-pressed="false" data-film="artisan">Artisan</button></div><p class="mini">Exemples : ces commerces sont imaginaires.</p></div>
{film("restaurant","Exemple de site pour un commerce imaginaire, filmé sur un téléphone")}</section>
<section class="compris"><h2>Compris dans les 290 €</h2><ul><li>Un dessin fait pour votre activité</li><li>Vos services, vos horaires, vos coordonnées</li><li>Lisible sur téléphone et sur ordinateur</li><li>La mise en ligne, faite avec vous</li></ul>
<p class="option"><b>En option, 100 € par an.</b> L’hébergement, votre nom en .fr s’il est libre, et les mises à jour de l’année : horaires, promotions, changements.</p></section>''',
"site",("Création de site internet",[("Site internet","290"),("Hébergement, nom de domaine et mises à jour, par an","100")]),questions=[
("Combien coûte un site pour un commerce ?","290 €, une seule fois. L’hébergement, le nom en .fr et les mises à jour sont en option, à 100 € par an."),
("Comment je vois mon site avant de payer ?","Vous me dites votre commerce et votre ville. Je vous montre un aperçu à votre nom. S’il ne vous plaît pas, vous ne payez rien."),
("Que comprend le site à 290 € ?","La conception de votre site, sa présentation sur mobile et ordinateur et l’accompagnement jusqu’à la mise en ligne. Les pages, les contenus, les fonctions et le délai sont fixés ensemble dans le devis."),
("À quoi sert l’option à 100 € par an ?","Elle comprend l’hébergement, un nom de domaine en .fr disponible et les mises à jour de contenu au fil de l’année. Le devis précise ce qui est compris. Elle s’ajoute aux 290 €."),PAIE,ENVOI])

page("video","Vidéo pour commerce dans le Vaucluse, dès 90 € | il4n Studio","Vidéo verticale pour les réseaux de votre commerce, dans le Vaucluse : motion design 90 €, 3D avec voix 140 €. Vous la voyez avant de payer.",
tete("Vidéo pour les commerces du Vaucluse","Verticale et courte, faite pour Facebook, Instagram et TikTok.","dès 90 €","video")+f'''
<section class="metiers"><div class="choisir"><h2>En 3D, avec une voix</h2><p>Un petit monde construit pour votre commerce, une voix off, vos mots à l’écran.</p><p class="montant">140 €</p><p class="mini">Exemple : commerce imaginaire.</p></div>
{film("espace","Exemple de vidéo en 3D : une boutique imaginaire posée sur une planète",True,540,960)}</section>
<section class="metiers inverse">{film("motion","Exemple de vidéo motion design : trois sites de commerces imaginaires")}<div class="choisir"><h2>En motion design</h2><p>Textes et dessins animés, sans voix ni 3D. Une idée, un message, un numéro à appeler.</p><p class="montant">90 €</p><p class="mini">Exemple : commerces imaginaires.</p></div></section>''',
"video",("Création de vidéo pour commerce",[("Vidéo motion design","90"),("Vidéo 3D avec voix","140")]),questions=[
("Quelle différence entre 90 € et 140 € ?","À 90 €, la vidéo est animée à plat, sans voix ni 3D. À 140 €, l’animation est en 3D et une voix off raconte votre message."),
("Quel délai et combien de retouches ?","C’est précisé dans votre devis, avant de commencer."),PAIE,ENVOI])

I=lambda f,a,l,h,t:f'<figure><img src="/realisations/{f}" alt="{a}" width="{l}" height="{h}" loading="lazy"><figcaption>{t}</figcaption></figure>'
page("flyers-menus","Flyer et menu près de Carpentras, dès 21 € | il4n Studio","Création de flyers, menus, affiches et cartes de visite près de Carpentras. Flyer dès 21 €, menu 39 €. Fichiers prêts à imprimer, devis gratuit.",
tete("Flyers et menus près de Carpentras","Flyers, menus, affiches et cartes de visite. Vous recevez des fichiers prêts à imprimer.","dès 21 €","flyer")+'''
<section class="formules"><h2>Trois formules de flyer</h2><ul>
<li><span>Start</span><b>21 €</b><small>1 proposition, recto. 1 retouche. Livré en 72 h.</small></li>
<li><span>Pro</span><b>35 €</b><small>2 propositions, recto-verso, avec la story Instagram. 3 retouches. Livré en 48 h.</small></li>
<li><span>Prestige</span><b>49 €</b><small>3 propositions, recto-verso, avec la story et l’affiche A3. Retouches jusqu’à validation. Livraison en 24 h possible.</small></li></ul>
<ul class="petit"><li><span>Menu ou menu du jour</span><b>39 €</b></li><li><span>Affiche A3 ou A2</span><b>39 €</b></li><li><span>Carte de visite, recto-verso</span><b>25 €</b></li><li><span>Visuel réseaux</span><b>15 €</b></li></ul>
<p class="note">Impression non comprise. TVA non applicable, art. 293 B du CGI.</p></section>
<section class="livres"><h2>Déjà livrés</h2><div>'''+I("depliant-head-spa-recto.webp","Extérieur du dépliant de LUZO Head Spa : couverture dessinée au trait",1400,998,"Dépliant, LUZO Head Spa")+I("carte-association-recto.webp","Carte d’une association contre le harcèlement scolaire",876,584,"Carte, association contre le harcèlement scolaire")+'''</div></section>''',
"flyer",("Création de flyers et de menus",[("Flyer Start","21"),("Flyer Pro","35"),("Flyer Prestige","49"),("Menu","39"),("Affiche A3 ou A2","39"),("Carte de visite","25"),("Visuel réseaux","15")]),questions=[
("Est-ce que vous imprimez les flyers ?","Je vous livre des fichiers prêts à imprimer, en PDF haute définition avec fond perdu. Vous choisissez l’imprimeur, je vous indique les bons réglages."),
("Quels sont les délais ?","72 h pour le Flyer Start, 48 h pour le Flyer Pro, 24 h possible pour le Flyer Prestige. Pour le reste, le délai est fixé avec vous avant de commencer."),
("Combien de retouches sont comprises ?","1 retouche pour le Flyer Start, 3 pour le Flyer Pro, et jusqu’à validation pour le Flyer Prestige. Pour le reste, c’est précisé dans le devis."),ENVOI])

exec((pathlib.Path(__file__).parent/"site_luxe_legal.py").read_text())
page("404","Page introuvable | il4n Studio","Cette page n’existe pas ou plus.",'<section class="tete"><div><h1>Rien ici, juste des étoiles</h1><p>Cette page n’existe pas, ou plus. Le Ventoux, lui, n’a pas bougé.</p></div><div class="cote"><a class="btn" href="/">Revenir à l’accueil</a></div></section>',index=False,classe="perdu")
P=["","site-internet","video","flyers-menus","mentions-legales","confidentialite","conditions-de-vente"]
(R/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"  <url><loc>{U}/{p}</loc><lastmod>{JOUR}</lastmod></url>\n" for p in P)+"</urlset>\n")
(R/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {U}/sitemap.xml\n")
(R/"_headers").write_text("/*\n  X-Content-Type-Options: nosniff\n  X-Frame-Options: SAMEORIGIN\n  Referrer-Policy: strict-origin-when-cross-origin\n  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/films/*\n  Cache-Control: public, max-age=604800\n/kits/*\n  Cache-Control: public, max-age=604800\n/realisations/*\n  Cache-Control: public, max-age=604800\n")
print("pages :",len(P)-1,"+ 404 ;",U)
