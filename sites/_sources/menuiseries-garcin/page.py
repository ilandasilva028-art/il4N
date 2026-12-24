"""Maquette Menuiseries Garcin. python3 page.py <dossier de sortie>"""
import base64, json, os, sys
ICI = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, ICI)
from maison import scene, charte, ORDRE, CADRES, PINS, P, R, E, T, G
SORTIE = sys.argv[1]
MAQUETTE = True
lire = lambda f: open(ICI + f, encoding='utf8').read()
b64 = lambda f: base64.b64encode(open(ICI + f, 'rb').read()).decode()

# textes et chiffres : menuiseries-garcin.fr, relevés le 24/12/2026
PROD = {
    'volets': ('Volets', 'Volets battants et roulants', 'Battants ou roulants : manuels, électriques, à télécommande ou solaires.', ['Alu, bois, PVC', 'Jusqu’à 0,39 m².K/W en plus', '70 couleurs standards'], 'Ouvrir', 'Fermer'),
    'fenetre': ('Fenêtres', 'Fenêtres et portes-fenêtres', 'Plus de lumière, sans négliger la sécurité ni l’isolation.', ['Alu, bois, PVC, hybride', 'Uw jusqu’à 1,2 W/m².K', '35 couleurs, 250 sur demande'], 'Ouvrir', 'Fermer'),
    'porte': ('Porte d’entrée', 'Portes d’entrée', 'Serrure à code, badge ou smartphone, vitrage décor, grille découpée au laser.', ['Alu, acier, bois, PVC, hybride', 'Ud jusqu’à 0,67 W/m².K'], 'Ouvrir', 'Fermer'),
    'baie': ('Baie coulissante', 'Baies coulissantes', 'Toujours plus isolantes, plus élégantes, avec plus de surface vitrée.', ['Alu, bois, PVC, hybride', 'Uw jusqu’à 1,2 W/m².K'], 'Ouvrir', 'Fermer'),
    'garage': ('Porte de garage', 'Portes de garage', 'Isolante, motorisable en Somfy ou Sommer, avec vitrage si vous voulez.', ['Alu, bois, PVC', 'Jusqu’à 0,51 W/m².K', '27 couleurs, 180 sur demande'], 'Ouvrir', 'Fermer'),
    'portail': ('Portail', 'Portails et clôtures', 'Motorisation Somfy ou DEA : télécommande, digicode ou smartphone.', ['Alu, bois, PVC', 'Découpes laser', '27 couleurs, 180 sur demande'], 'Ouvrir', 'Fermer'),
    'pergola': ('Pergola', 'Pergolas et carports', 'Toiture bioclimatique, éclairage LED, stores motorisés, panneaux coulissants.', ['Carport en alu ou bois', '250 couleurs sur demande'], 'Ouvrir les lames', 'Fermer les lames'),
    'veranda': ('Véranda', 'Vérandas', 'Une pièce de plus, été comme hiver. Toit plat ou en pente, puits de lumière en option.', ['Toiture jusqu’à 135 mm', '250 couleurs sur demande'], 'Ouvrir', 'Fermer'),
    'store': ('Store', 'Stores intérieurs et extérieurs', 'Banne, vertical, de toiture, vénitien, californien, plissé, jour et nuit…', ['Motorisable', 'Capteur de vent', 'Éclairage LED'], 'Dérouler', 'Enrouler'),
    'moustiquaire': ('Moustiquaire', 'Moustiquaires', 'Enroulable, latérale, battante ou à cadre fixe, pour chaque ouverture.', ['Aluminium', 'Toile en fibre de verre'], 'Dérouler', 'Enrouler')}
RALS = [('', 'Bleu Garcin, ou la vôtre', '00a1e4'), ('7016', 'gris anthracite', '383e42'), ('9005', 'noir foncé', '0e0e10'), ('7022', 'gris terre d’ombre', '4c4a44'), ('7012', 'gris basalte', '575d5e'), ('7037', 'gris poussière', '7a7b7a'), ('9006', 'aluminium blanc', 'a1a1a0'), ('7035', 'gris clair', 'cbd0cc'), ('9010', 'blanc pur', 'f4f1e8'), ('1015', 'ivoire clair', 'e6d2b5'), ('8007', 'brun fauve', '70452a'),
        ('8014', 'brun sépia', '4a3526'), ('8019', 'brun gris', '3d3635'), ('3004', 'rouge pourpre', '6b1c23'), ('3000', 'rouge feu', 'a72920'), ('6021', 'vert pâle', '8a9977'), ('6005', 'vert mousse', '0f4336'), ('5023', 'bleu distant', '42698c'), ('5010', 'bleu gentiane', '004f7c'), ('5003', 'bleu saphir', '2a3756')]
CHANT = [('pergola', 'Pergola à lames'), ('portail', 'Portail et portillon'), ('store', 'Store banne'), ('porte', 'Porte d’entrée')]
AVIS = json.loads(lire('avis.json'))  # hors du dépôt public, comme img/

donnees = {k: dict(c=PROD[k][0], n=PROD[k][1], p=PROD[k][2], s=PROD[k][3], o=PROD[k][4], f=PROD[k][5], x=PINS[k][0], v=' '.join(map(str, CADRES[k]))) for k in ORDRE}
POL = ''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64('polices/' + f)}) format('woff2');font-weight:{w};font-display:swap}}" for n, f, w in (('Large', 'large.woff2', 800), ('Archivo', 'archivo.woff2', '400 700')))


def camion():
    roue = lambda x: E(x, 118, 17, 17, '#0b1016') + G(E(x, 118, 9, 9, '#dbe6ee') + T(f'M{x - 8} 118h16M{x} 110v16', '#0b1016', 2), c='rou')
    s = P('M20 114V44q0-8 8-8h150q10 0 16 9l20 31 22 8q8 3 8 11v19Z', '#fff') + P('M20 88h226v10H20Z', '#0b1016') + P('M170 46h8q5 0 8 5l15 25h-31Z', '#294252') + P('M176 50l12 24h-8l-8-18Z', '#fff', opacity='.3') + R(238, 92, 8, 8, '#ffd84d') + R(164, 44, 2, 70, '#0b101622')
    s += T('M30 34V24h132v10M30 24l8-6h132l-8 6M60 24v10M96 24v10M130 24v10', '#0b1016', 3)
    s += P('M34 74V60l13-9 8 5 8-5 14 9h-7l-7-4-7 5v13h-5V61l-7 4-7-4v13Z', '#0b1016') + R(48, 66, 5, 8, '#00a1e4') + '<text x="82" y="74" font-family="Large" font-weight="800" font-size="14" fill="#0b1016">GARCIN</text>'
    return G(s + roue(66) + roue(200), c='cam')


def village():
    """leur logo, maison après maison"""
    s = ''
    for i, x in enumerate((24, 392, 760, 1128)):
        h = P('M12 158V74L82 22L110 43L138 22L208 74V158Z', '#fff') + R(38, 92, 34, 66, 'var(--r)') + E(65, 126, 2, 2, '#fff')
        h += R(132, 84, 46, 46, 'var(--r)') + ''.join(R(137 + a * 20, 89 + b * 20, 16, 16, '#d3effb') for a in (0, 1) for b in (0, 1))
        h += P('M12 158V76L82 25L109 45M96 158V75L138 25L214 80', 'none', stroke='#0b1016', stroke_width=14)
        s += G(h, f'translate({x} 0)') + P(f'M{x + 290} 60q20 46 14 98h-28q-6-52 14-98Z', '#0b5f86')
    return s


rue = '<svg class="rue" viewBox="0 0 1440 190" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + village() + R(0, 158, 1440, 32, '#0b1016') + ''.join(R(i * 90 + 10, 177, 46, 4, '#fff') for i in range(16)) + G(charte(camion()), 'translate(0 40)') + '</svg>'

nom = lambda c, n: f'RAL {c} {n}' if c else n
tel = '<a class="tel" href="tel:+33413950217">04 13 95 02 17</a>'
html = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Menuiseries Garcin · fenêtres, portes, volets, portails et pergolas à Avignon</title>
<meta name="description" content="Menuiseries Garcin, à Avignon-Montfavet : fenêtres, portes, volets, portails, pergolas, vérandas et stores sur mesure, de l’idée à la pose. Showroom, Qualibat RGE, garantie décennale.">
<meta name="robots" content="noindex"><meta name="theme-color" content="#00a1e4">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23fff'/%3E%3Cpath d='M4 25V15L14 7l5 4 4-3 6 5h-5l-5 4v8h-5v-9l-5 4v5z' fill='%230b1016'/%3E%3Cpath d='M11 19h3v6h-3z' fill='%2300a1e4'/%3E%3C/svg%3E">
<style>{POL}{lire('page.css')}{lire('maison.css')}</style></head><body>
<a class="saut" href="#puces">Aller aux menuiseries</a>
{'<p class="maq">Maquette proposée par IL4N Studio. Textes, avis et photos repris du site actuel, à valider.</p>' if MAQUETTE else ''}
<main>
<section class="scene" id="maison">
<header class="tete"><div class="w"><img src="data:image/webp;base64,{b64('img/logo.webp')}" width="236" height="154" alt="Menuiseries Garcin">{tel}<a class="bt" href="#projet">Mon projet (<span class="nb">0</span>)</a></div></header>
<div class="accr"><h1>Chez vous comme pour chez nous</h1><p class="aide">Touchez la maison : tout ce qu’on pose s’ouvre et se ferme.</p></div>
<div class="pan">{scene()}</div>
<div class="fiche" aria-live="polite"><h2 id="f-t">Sur mesure, de l’idée à la pose</h2><p id="f-p">Faites bouger une fenêtre, le portail, le store. Changez la couleur. Ajoutez ce qu’il vous faut : votre demande de devis se remplit seule.</p><ul id="f-u"><li>Plus de 15 ans d’expérience</li><li>Qualibat RGE</li><li>Garantie décennale</li></ul><div class="a" hidden><button type="button" class="bt b" id="f-a">Ajouter à mon projet</button><button type="button" class="bt s" id="f-o">Ouvrir</button></div></div>
</section>
<div class="band"><div class="w"><div class="puces" id="puces" role="group" aria-label="Les menuiseries">{''.join(f'<button type="button" data-k="{k}" aria-pressed="false">{PROD[k][0]}</button>' for k in ORDRE)}</div>
<fieldset class="ral"><legend>Votre couleur</legend>{''.join(f'<label style="--c:#{h}" title="{nom(c, n)}"><input type="radio" name="ral" value="{nom(c, n) if c else 'à choisir ensemble'}" data-n="{nom(c, n)}" data-c="#{h}" aria-label="{nom(c, n)}"{" checked" if i == 0 else ""}></label>' for i, (c, n, h) in enumerate(RALS))}<output>Bleu Garcin, ou la vôtre</output><button type="button" class="jn" aria-pressed="false">Voir de nuit</button></fieldset></div></div>
<p class="vh" role="status" id="dit"></p>
<section class="proj" id="projet"><form class="w" id="devis" name="devis" method="POST" data-netlify="true" netlify-honeypot="site-web"{' data-maquette' if MAQUETTE else ''}>
<input type="hidden" name="form-name" value="devis"><input type="hidden" name="subject" value="Nouvelle demande de devis"><p hidden><label>Ne pas remplir<input name="site-web" tabindex="-1" autocomplete="off"></label></p>
<div><h2>Votre projet</h2><ul class="lst"><li class="rien">Décrivez votre projet dans le formulaire, ou appelez-nous.</li></ul><p class="cou" hidden><i></i><span>Couleur souhaitée : <b id="cc"></b></span></p></div>
<div><h2>Votre devis</h2><div class="ch"><label>Nom<input id="nom" name="nom" required autocomplete="name" data-l="votre nom"></label><label>Téléphone<input id="tel" name="telephone" type="tel" required autocomplete="tel" pattern="[0-9+ .\\-]{{10,17}}" data-l="votre téléphone"></label>
<label>Ville du chantier<input id="ville" name="ville" required autocomplete="address-level2" data-l="la ville"></label><fieldset class="ty"><legend>Logement</legend><label><input type="radio" name="logement" value="Rénovation" checked>Rénovation</label><label><input type="radio" name="logement" value="Neuf">Neuf</label></fieldset>
<label class="l sansjs">Éléments souhaités<input name="projet" id="f-l"></label><input type="hidden" name="couleur" id="f-c">
<label class="l">Précisions (dimensions, matière, délai…)<textarea id="msg" name="message"></textarea></label>
<p class="l err" role="alert"></p><button class="bt l" id="go" type="submit">Demander mon devis</button><p class="l pt">Vos coordonnées servent seulement à répondre à cette demande. <a href="mentions.html">Mentions et données</a></p></div>
<div class="ok" id="fini" tabindex="-1" hidden><h3></h3><p></p><div class="r"><a class="bt" id="ml" href="#">Envoyer par e-mail</a><button type="button" class="bt" id="modif">Modifier</button></div></div></div>
</form></section>
<section class="chan"><div class="w"><div class="t"><h2>Ouvrez les volets, ce sont nos chantiers</h2></div>
<div class="fens">{''.join(f'<figure class="fen"><button type="button" class="c" aria-label="Volets : {t}"><img src="data:image/webp;base64,{b64(f"img/{k}.webp")}" width="440" height="550" loading="lazy" decoding="async" alt="{t} posé par Menuiseries Garcin"><span class="v g"></span><span class="v dr"></span></button><figcaption>{t}</figcaption></figure>' for k, t in CHANT)}</div>
<div class="avis">{''.join(f'<blockquote><p>« {q} »</p><footer>{a}</footer></blockquote>' for q, a in AVIS)}</div></div></section>
<section class="show" id="showroom"><div class="w"><div><h2>Venez les manœuvrer au showroom</h2><a class="big" href="tel:+33413950217">04 13 95 02 17</a><address>721 avenue des Aulnes, 84140 Avignon-Montfavet<br>Du lundi au vendredi, 8h à 12h et 14h à 18h</address><p class="et"></p><a class="bt" href="https://www.google.com/maps/search/?api=1&amp;query=Menuiseries+Garcin+721+avenue+des+Aulnes+84140+Avignon">Voir le plan</a></div>
<ol class="pas"><li><b>On vient chez vous</b>Mesures, conseils et étude personnalisée de votre projet.</li><li><b>Vous venez au showroom</b>Vous voyez les menuiseries et vous les manœuvrez avant de choisir.</li><li><b>On pose</b>Nos chantiers sont contrôlés par Qualibat lors des audits, et couverts par la garantie décennale.</li><li><b>Et les aides ?</b>La qualification Qualibat RGE et des menuiseries éligibles peuvent ouvrir droit aux aides à la rénovation : ANAH, MaPrimeRénov’, CEE, prêt à taux zéro. Conditions sur <a href="https://france-renov.gouv.fr">france-renov.gouv.fr</a>.</li></ol></div>{rue}</section>
</main>
<footer><div class="w"><span>SARL Menuiseries Garcin</span><a href="mailto:menuiseriesgarcin@gmail.com">menuiseriesgarcin@gmail.com</a><a href="mentions.html">Mentions légales et données</a><span>Site : <a href="https://il4nstudio.netlify.app">IL4N Studio</a></span></div></footer>
<script type="application/json" id="donnees">{json.dumps(donnees, ensure_ascii=False)}</script>
<script>{lire('page.js')}</script></body></html>'''
os.makedirs(SORTIE, exist_ok=True)
open(SORTIE + '/index.html', 'w', encoding='utf8').write(html)
ment = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Mentions légales · Menuiseries Garcin</title><style>{POL}body{{margin:0;background:#00a1e4;color:#0b1016;font:450 17px/1.6 Archivo,sans-serif}}main{{background:#fff;max-width:740px;margin:28px auto;padding:34px clamp(20px,5vw,48px);border-radius:10px}}h1{{font:800 34px/1.1 Large,sans-serif;margin:14px 0}}h2{{font:800 19px/1.2 Large,sans-serif;margin:26px 0 4px}}p{{margin:6px 0}}a{{color:#006c9b}}mark{{background:#d3effb}}@media(max-width:760px){{main{{margin:0;border-radius:0}}}}</style></head><body><main><a href="./">Retour à la maison</a><h1>Mentions légales</h1><p>Projet à valider par Menuiseries Garcin avant toute mise en ligne.</p>
<h2>Éditeur</h2><p>Menuiseries Garcin, SARL au capital de 8 000 €, SIRET 841 601 677 00013. Siège : 197 chemin Traversier de Rodolphe, 84310 Morières-lès-Avignon. Téléphone : 04 13 95 02 17. E-mail : menuiseriesgarcin@gmail.com. Responsable de la publication : Jean-Luc Garcin, gérant. RCS et numéro de TVA : <mark>à compléter</mark>.</p>
<h2>Assurance et qualification</h2><p>Garantie décennale : assureur, coordonnées et zone couverte <mark>à compléter</mark>. Certificat Qualibat RGE : numéro et validité <mark>à compléter</mark>. Médiateur de la consommation : <mark>à compléter</mark>.</p>
<h2>Hébergeur</h2><p>Netlify, Inc., 101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis (<mark>à vérifier avant la mise en ligne</mark>).</p>
<h2>Vos données</h2><p>Le nom, le téléphone, la ville et le message servent seulement à répondre à votre demande de devis. Ils sont transmis à Menuiseries Garcin par le service de formulaires de Netlify. Durée de conservation : <mark>à compléter</mark>. Pour les consulter, les corriger ou les supprimer, écrivez à menuiseriesgarcin@gmail.com. Vous pouvez aussi saisir la CNIL (cnil.fr). Votre projet en cours est gardé dans votre navigateur, sans cookie ni mesure d’audience.</p>
<h2>Couleurs et illustrations</h2><p>Les couleurs à l’écran sont indicatives : le choix se fait sur nuancier. Photos : Menuiseries Garcin. Illustrations : IL4N Studio.</p></main></body></html>'''
open(SORTIE + '/mentions.html', 'w', encoding='utf8').write(ment)
print(len(html) // 1024, 'Ko', len(ment) // 1024, 'Ko')
