"""Site de commande Les Gourmandises Pellegrino.
Pour changer un gâteau ou un prix : modifier GATEAUX puis relancer ce fichier.
GATEAUX : (dessin, nom affiché, prix en euros ou None, unité, peut voyager par la poste)"""
import base64, os, sys
ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from dessins import SYMBOLES, presentoir, village, P, E, T
SORTIE = sys.argv[1]
MAQUETTE = True

GATEAUX = [
    ('sable', 'Sablé à la confiture', None, '', 1), ('navette', 'Navette', None, '', 1),
    ('croquant', 'Croquant aux amandes', None, '', 1), ('cookie', 'Cookie au chocolat', None, '', 1),
    ('cupcake', 'Cupcake framboise', None, '', 0), ('citron', 'Cake au citron', None, '', 1),
    ('choco', 'Gâteau au chocolat', None, '', 0), ('tarte', 'Tarte aux fraises', None, '', 0)]
MARCHES = [(2, 'Mardi', 'Vaison-la-Romaine', 'vaison'), (2, 'Mardi soir', 'Velleron', 'velleron'), (3, 'Mercredi', 'Saint-Rémy-de-Provence', 'remy'), (4, 'Jeudi', 'Nyons', 'nyons'),
           (5, 'Vendredi soir', 'Velleron', 'velleron'), (6, 'Samedi', 'Uzès', 'uzes'), (0, 'Dimanche', "L'Isle-sur-la-Sorgue", 'isle')]

lire = lambda f: open(os.path.join(ICI, f), encoding='utf8').read()
b64 = lambda f: base64.b64encode(open(os.path.join(ICI, 'polices', f), 'rb').read()).decode()
POL = ''.join(f"@font-face{{font-family:{n};src:url(data:font/woff2;base64,{b64(f)}) format('woff2');font-weight:{w};font-display:swap}}" for n, f, w in (('Vibes', 'vibes.woff2', 400), ('Rozha', 'rozha.woff2', 400), ('Hanken', 'h500.woff2', '400 500'), ('Hanken', 'h700.woff2', '600 700')))
fouet = lire('fouet.svg').replace('#e9e9e9', '#fffaf0')
_f = fouet.split('>', 1)[1].replace('</svg>', '')
_i = _f.index('<path d="M34.436')
fouet = f'<svg aria-hidden="true" viewBox="8 0 23 18.400"><g transform="translate(7.500)">{_f[:_i]}</g><g transform="translate(-7.500)">{_f[_i:]}</g></svg>'


def gateau(k, nom, prix, unite, env):
    p = (f'{prix:.2f}'.replace('.', ',') + ' €' + (f' {unite}' if unite else '')) if prix is not None else 'prix à compléter'
    return f'''<li class="g" data-id="{k}" data-nom="{nom}" data-prix="{'' if prix is None else prix}" data-envoi="{env}"><svg class="p" viewBox="0 0 280 203" aria-hidden="true">{presentoir(k)}</svg><div class="pla"></div><div class="tag"><b>{nom}</b><small>{p}</small><div class="qt"><button type="button" class="moins" aria-label="Retirer : {nom}">−</button><output></output><button type="button" class="plus" aria-label="Ajouter : {nom}"><i>Ajouter</i><u>+</u></button></div></div></li>'''


def auvent():
    bandes = ('#1a1412', '#fffaf0', '#c98a63', '#fffaf0')
    p = ''.join(P(f'M{i * 46} 0h46v26a23 23 0 0 1-46 0Z', c) + P(f'M{i * 46} 0h46v7h-46Z', '#000', opacity='.18') for i, c in enumerate(bandes))
    return f'<svg class="auvent" aria-hidden="true"><defs><pattern id="au" width="184" height="50" patternUnits="userSpaceOnUse">{p}</pattern></defs><rect width="100%" height="50" fill="url(#au)"/></svg>'


def boite():
    oiseau = '<g transform="translate(306 -34) scale(-.9 .9)"><g class="moi">' + P('M4 26l16-6q4-14 18-14 12 0 13 11l8 3-8 3q-2 17-20 17-12 0-15-10Z', '#a9774f') + P('M22 36q14 4 26-14 0 18-17 18-6 0-9-4Z', '#f6ead6') + P('M14 24q14-8 24 2-6 12-20 8Z', '#6b4430') + E(43, 15, 2.2, 2.2, '#1a1412') + P('M51 17l8 3-8 3Z', '#e8b21f') + '</g>' + T('M28 39v7M35 39v7', '#c98a63', 2) + '</g>'
    coul = '#c98a63'
    s = '<svg class="bx" viewBox="0 -36 340 250" aria-hidden="true">'
    s += '<g class="couv">' + P('M34 8h272q7 0 7 7v103H27V15q0-7 7-7Z', '#fffaf0') + P('M40 18h260v90H40Z', 'none', stroke=coul, stroke_width=2) + '<text x="170" y="52" text-anchor="middle" font-family="Vibes" font-size="27" fill="#8a5638">Les Gourmandises</text>' + oiseau + '</g>'
    s += P('M20 116h300v40H20Z', '#7d5138') + '<g id="r0"></g><g id="r1"></g>'
    s += P('M12 146h316l-9 56q-1 6-7 6H28q-6 0-7-6Z', '#eec2a0') + P('M12 146h316l-2 11H14Z', '#fffaf0') + P('M12 146h-6l8-24 8 0Z', '#dba883') + P('M328 146h6l-8-24-8 0Z', '#dba883')
    s += ''.join(T(f'M{34 + i * 15} 172l-2 24', '#dba883', 3) for i in range(19)) + '<text id="surplus" x="312" y="138" text-anchor="end" font-family="Rozha" font-size="25" fill="#fffaf0" stroke="#1a1412" stroke-width="5" paint-order="stroke"></text>'
    s += '<g class="ferme">' + P('M10 100q0-10 10-10h300q10 0 10 10v52H10Z', '#c98a63') + P('M10 142h320v10H10Z', '#8a5638') + P('M20 90h300q10 0 10 10v4H10v-4q0-10 10-10Z', '#dba27c') + '</g>'
    s += '<g class="rub">' + P('M158 90h24v118h-24Z', '#b3254a') + P('M170 90q-54-52-66-20-4 24 66 20ZM170 90q54-52 66-20 4 24-66 20Z', '#b3254a') + P('M164 84q-40-30-48-12 0 12 48 12ZM176 84q40-30 48-12 0 12-48 12Z', '#7d1531') + P('M170 88l-34 34 6-22ZM170 88l34 34-6-22Z', '#8f1a36') + E(170, 88, 11, 9, '#cf3a60') + '</g>'
    s += E(170, 178, 22, 21, '#1a1412') + E(170, 178, 18, 17, 'none', stroke=coul, stroke_width=2) + '<svg x="156" y="163" width="28" height="29" viewBox="0 0 20 20.6">' + lire('cupcake.svg').split('>', 1)[1] + '</svg>'
    return s


def guirlande():
    d, n = '', ''
    for i in range(6):
        x = i * 150
        d += f'M{x} 4q75 34 150 0'
        n += ''.join(f'<g class="lum">{E(x + a, y + 7, 5.5, 7, "#ffe19a")}{P(f"M{x + a - 3} {y - 1}h6v4h-6Z", "#5a2c1a")}</g>' for a, y in ((38, 17), (75, 21), (112, 17)))
    return T(d, '#5a2c1a', 2) + n


colis = '<svg viewBox="0 0 220 170" preserveAspectRatio="xMidYMax slice" aria-hidden="true">' + P('M0 0h220v170H0Z', '#f3b6a4') + P('M0 138h220v32H0Z', '#8c5a4a') + T('M20 154h30M90 154h30M160 154h30', '#f6ead6', 4) + P('M20 40q8-14 22-6 14-12 24 4 14 0 12 10H14q-2-8 6-8ZM150 26q8-12 20-4 14-6 18 8 10 2 8 8h-52q0-10 6-12Z', '#fffaf0', opacity='.8') + '<g class="env">' + P('M44 66h84v66H44Z', '#fffaf0') + P('M128 82h24l20 24v26h-44Z', '#c98a63') + P('M136 88h14l13 16h-27Z', '#cfe6e2') + P('M44 112h84v7H44Z', '#c98a63') + '<use href="#cookie" x="66" y="68" width="40" height="40"/>' + E(66, 134, 13, 13, '#1a1412') + E(66, 134, 5, 5, '#f6ead6') + E(150, 134, 13, 13, '#1a1412') + E(150, 134, 5, 5, '#f6ead6') + T('M8 92h26M16 106h18', '#fffaf0', 4) + '</g></svg>'
etoile = '<svg viewBox="0 0 20 20" style="position:static;opacity:1;transform:none;width:74%;transition:none" aria-hidden="true"><path fill="#1a1412" d="M10 1l2.700 6.100 6.500.6-4.900 4.400 1.500 6.500L10 15.200l-5.800 3.400 1.500-6.500L.8 7.700l6.500-.6Z"/></svg>'
cup = '<svg viewBox="-4 -8 128 128" aria-hidden="true"><use href="#cupcake"/></svg>'

villes = ''.join(f'<label>{village(k)}<input type="radio" name="retrait" value="{j} - {v}" data-j="{n}" data-court="{v}"><span>{j}<b>{v}</b><em style="font-style:normal"></em></span></label>' for n, j, v, k in MARCHES)
villes += f'<label>{colis}<input type="radio" name="retrait" value="Envoi chez moi" data-court="Envoi chez vous"><span>Par la poste<b>Envoi chez moi</b>frais à confirmer</span></label>'

html = f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Les Gourmandises Pellegrino · commander ses gâteaux</title>
<meta name="description" content="Choisissez vos gâteaux et vos biscuits, récupérez votre boîte sur un marché : Vaison-la-Romaine, Velleron, Saint-Rémy, Nyons, Uzès, L'Isle-sur-la-Sorgue.">
<meta name="robots" content="noindex"><meta name="theme-color" content="#1a1412">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%231a1412'/%3E%3Cpath d='M8 16h16l-2 10H10z' fill='%23fffaf0'/%3E%3Cpath d='M7 16q-1-6 5-6 1-5 4-5t4 5q6 0 5 6z' fill='%23c98a63'/%3E%3C/svg%3E">
<style>{POL}{lire('page.css')}</style></head><body>
<a class="saut" href="#etal">Aller aux gâteaux</a>
{'<p class="maq">Maquette : gâteaux d’exemple, prix à compléter avec Alex.</p>' if MAQUETTE else ''}
{SYMBOLES}
<header class="ens"><div class="w"><div class="hach"><span id="jour">6 marchés par semaine</span></div><div class="nom">{fouet}<h1>Les Gourmandises Pellegrino</h1></div><div class="hach"><a href="tel:+33673615765">06 73 61 57 65</a></div></div></header>
{auvent()}
<main>
<div class="w etal" id="etal">
<section aria-label="Les gâteaux"><ul class="pl">{''.join(gateau(*g) for g in GATEAUX)}</ul></section>
<div class="cote"><aside class="boite" aria-label="Votre boîte"><div class="in"><h2>Votre boîte</h2><p id="phr">Touchez un gâteau, il file dans la boîte.</p>{boite()}</svg><a class="bt" id="aller" href="#commander">Voir les marchés</a></div></aside><button type="button" class="proch" id="proch" hidden></button></div>
<p class="vh" role="status" id="dit"></p>
</div>
<section class="nuit" id="commander"><form class="w" id="commande" name="commande" method="POST" data-netlify="true" netlify-honeypot="site-web"{' data-maquette' if MAQUETTE else ''}>
<input type="hidden" name="form-name" value="commande"><input type="hidden" name="subject" value="Nouvelle commande de gâteaux"><input type="hidden" name="date" id="f-date"><p hidden><label>Ne pas remplir<input name="site-web" tabindex="-1" autocomplete="off"></label></p>
<h2 id="t-ou">Où récupérer votre boîte ?</h2>
<fieldset class="vil" aria-labelledby="t-ou">{villes}</fieldset>
<div class="cmd"><div><h2>À quel nom ?</h2>
<div class="ch"><label>Nom et prénom<input id="nom" name="nom" required autocomplete="name" data-l="votre nom"></label><label>Téléphone<input id="tel" name="telephone" type="tel" required autocomplete="tel" pattern="[0-9+ .\\-]{{10,17}}" data-l="votre téléphone"></label>
<label class="l">E-mail (facultatif)<input name="email" type="email" autocomplete="email" data-l="votre e-mail"></label>
<label class="l" id="adresse">Adresse d’envoi<input id="adr" name="adresse" autocomplete="street-address" data-l="votre adresse"></label>
<label class="l sansjs">Vos gâteaux et les quantités<textarea name="commande" id="f-cmd"></textarea></label>
<label class="l">Un mot pour Alex (allergie, bougies, dédicace…)<textarea id="msg" name="message"></textarea></label>
<p class="l pt">Vos coordonnées servent seulement à préparer cette commande. <a href="mentions.html">Mentions et données</a></p></div>
<div class="ok" id="fini" tabindex="-1" hidden><div id="bon-bx"></div><h3></h3><p></p><div class="r"><a class="bt" id="sms" href="#">Par SMS</a><a class="bt" id="ml" href="#">Par e-mail</a></div><button type="button" class="bt" id="modif" style="margin-top:14px">Modifier ma commande</button></div></div>
<div class="bon"><h3>Bon de commande</h3><ul id="lignes"><li class="vide">Encore rien.</li></ul><dl><dt>Retrait</dt><dd id="ou">à choisir</dd><dt>Total</dt><dd id="total">0 €</dd></dl><p class="err" id="alerte" role="status" style="color:#a01f41;margin-bottom:10px"></p><p class="err" id="err" role="alert" style="color:#a01f41;margin-bottom:10px"></p><button class="bt" type="submit">Envoyer ma commande</button><p class="pt">Rien à payer ici : Alex confirme d’abord la date et le prix.</p></div></div>
</form></section>
<section class="w bas"><div class="fid" role="img" aria-label="Carte de fidélité : 9 cases et une étoile"><div class="f1">Les Gourmandises Pellegrino<small>Carte de fidélité</small></div><ol>{''.join(f'<li style="--i:{i}">{i}{cup}</li>' for i in range(1, 10))}<li>{etoile}</li></ol></div>
<div class="inf"><h2>Et sur le stand, demandez votre carte de fidélité</h2><div><b>Téléphone</b><a href="tel:+33673615765">06 73 61 57 65</a></div><div><b>Instagram</b><a href="https://www.instagram.com/lesgourmandisespellegrino/">@lesgourmandisespellegrino</a></div><div><b>E-mail</b><a href="mailto:lesgourmandisespellegrino@gmail.com">lesgourmandisespellegrino@gmail.com</a></div><div><b>Allergènes</b>Liste par gâteau : à compléter avec Alex.</div></div></section>
</main>
<footer><div class="w"><span>Les Gourmandises Pellegrino</span><a href="mentions.html">Mentions légales et données</a><span>Site et dessins : <a href="https://il4nstudio.netlify.app">IL4N Studio</a></span></div></footer>
<a class="barre" href="#commander"><span id="bn">0 gâteau</span><b>Commander</b></a>
<script>{lire('page.js')}</script></body></html>'''
os.makedirs(SORTIE, exist_ok=True)
open(os.path.join(SORTIE, 'index.html'), 'w', encoding='utf8').write(html)

_p = POL.split('@font-face')
POL2 = '@font-face' + _p[2] + '@font-face' + _p[3]
ment = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Mentions légales · Les Gourmandises Pellegrino</title><style>{POL2}body{{margin:0;background:#1a1412;color:#1a1412;font:500 17px/1.6 Hanken,sans-serif}}main{{background:#fffaf0;max-width:720px;margin:28px auto;padding:34px clamp(20px,5vw,48px);border-radius:14px}}h1{{font:400 38px/1.1 Rozha,serif;margin:14px 0}}h2{{font:400 23px/1.2 Rozha,serif;margin:26px 0 4px}}p{{margin:6px 0}}a{{color:#8f1a36}}mark{{background:#f4c9b0}}@media(max-width:760px){{main{{margin:0;border-radius:0}}}}</style></head><body><main><a href="./">Retour aux gâteaux</a><h1>Mentions légales</h1><p>Projet à valider avec Alex avant la mise en ligne.</p>
<h2>Éditeur</h2><p>Les Gourmandises Pellegrino, Alex Pellegrino. Statut, adresse et SIRET : <mark>à compléter</mark>. Téléphone : 06 73 61 57 65. E-mail : lesgourmandisespellegrino@gmail.com.</p>
<h2>Hébergeur</h2><p>Netlify, Inc., 101 2nd Street, Suite 575, San Francisco, CA 94105, États-Unis. <mark>À vérifier avant la mise en ligne</mark>.</p>
<h2>Commandes</h2><p>Le site envoie une demande de commande. Aucun paiement n’est pris en ligne. La commande est ferme quand Alex a confirmé la date et le prix. Délai de commande, frais d’envoi, moyens de paiement, annulation et remboursement : <mark>à compléter</mark>. Médiateur de la consommation : <mark>à compléter</mark>.</p>
<h2>Allergènes</h2><p>Liste par gâteau : <mark>à compléter</mark>. En cas d’allergie, appelez avant de commander.</p>
<h2>Vos données</h2><p>Le nom, le téléphone, l’e-mail et l’adresse saisis dans le formulaire servent seulement à préparer et suivre la commande. Ils sont transmis à Alex par le service de formulaires de Netlify. Durée de conservation : <mark>à compléter</mark>. Vous pouvez les consulter, les corriger ou les faire supprimer en écrivant à lesgourmandisespellegrino@gmail.com, et saisir la CNIL (cnil.fr). Votre boîte en cours est gardée dans votre navigateur, sans cookie ni mesure d’audience.</p>
<h2>Création</h2><p>Site et illustrations : IL4N Studio.</p></main></body></html>'''
open(os.path.join(SORTIE, 'mentions.html'), 'w', encoding='utf8').write(ment)
print(len(html) // 1024, 'Ko', len(ment) // 1024, 'Ko')
