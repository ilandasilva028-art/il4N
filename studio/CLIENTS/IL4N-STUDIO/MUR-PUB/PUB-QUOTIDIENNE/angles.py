#!/usr/bin/env python3
"""Pub quotidienne Page Blanche : 14 angles x 4 réseaux (Instagram, Facebook, X, Threads) sur 30 jours.
Usage : python3 angles.py [--lien https://adresse-de-la-page]   (sans --lien : « [lien] » à remplacer)
Écrit : brief.json (visuels), CALENDRIER-30-JOURS.md, calendrier.csv. Vérifie les longueurs (X 280, Threads 500).
Tout vient des décisions d'Ilan (prix, 12 mois, post quotidien, aperçu avant paiement). Rien d'inventé."""
import json, csv, sys
lien = sys.argv[sys.argv.index('--lien')+1] if '--lien' in sys.argv else '[lien]'
TAGS_IG = '#Sarrians #CommerceLocal #Vaucluse #il4nStudio'
# visuel = brief moteur ; hook A / hook B (reprise semaines 3-4) ; detail ; question (Threads)
ANGLES = [
 dict(n='annonce', v=dict(modele='choc', sur_titre='La Page Blanche', titre='Votre logo *ici*', texte='Un clic sur votre logo ouvre votre site ou votre Instagram.', cta='Dès 10 € par an · lien en bio'),
  a='La Page Blanche : votre logo, un clic vers votre site ou votre Instagram.', b='Et si votre logo avait sa case sur une page web locale ?', d='Une page découpée en cases pour les commerces de Sarrians et des environs. À partir de 10 € par an.', q='Quel commerce de Sarrians verrait-on bien en premier ?'),
 dict(n='cases', v=dict(modele='choc', sur_titre='La Page Blanche', titre='41 cases, *4* tailles', texte='Bandeau, Grand, Moyen, Petit. Laquelle serait la vôtre ?', cta='Lien en bio'),
  a='41 cases, 4 tailles : Bandeau, Grand, Moyen, Petit.', b='Petit, Moyen, Grand ou Bandeau : quelle taille pour votre logo ?', d='Chaque case porte un logo, et un clic l’ouvre vers le site ou l’Instagram du commerce.', q='Vous prendriez quelle taille ?'),
 dict(n='bandeau', v=dict(modele='offre', offre='190 €', offre_sous='par an', titre='Le *Bandeau*', conditions='La plus grande case, en haut de la page. Un seul annonceur.', cta='Lien en bio'),
  a='Le Bandeau : la plus grande case, en haut de la page.', b='Une seule place tout en haut de la page : le Bandeau.', d='190 € par an, soit 15,83 € par mois. Un seul annonceur.', q='Qui prendrait la place du haut ?'),
 dict(n='creer', v=dict(modele='choc', sur_titre='Pas de logo ?', titre='Je le *crée*', texte='il4n Studio, graphiste à Sarrians. Sur devis.', cta='Message en privé'),
  a='Pas encore de logo ? Je le crée.', b='Votre commerce n’a pas de logo ? C’est mon métier.', d='Je suis Ilan, graphiste à Sarrians. Logo, flyers, menus, visuels réseaux : sur devis, en message privé.', q='Vous avez déjà un logo ou il est à refaire ?'),
 dict(n='petit', v=dict(modele='offre', offre='10 €', offre_sous='par an', titre='Le *Petit*', conditions='Moins d’1 € par mois pour votre logo sur la page.', cta='Lien en bio'),
  a='Le Petit : 10 € par an.', b='10 € par an pour votre logo sur la page : c’est le Petit.', d='Soit moins d’1 € par mois, avec un clic vers votre site ou votre Instagram.', q='Ça vaut combien pour vous, une case visible un an ?'),
 dict(n='question', v=dict(modele='choc', sur_titre='Commerçants de Sarrians', titre='Où mettriez-vous *votre* logo ?', texte='Répondez en commentaire.', cta=''),
  a='Commerçants de Sarrians : où mettriez-vous votre logo sur la page ?', b='Haut, milieu, bas de la page : où serait votre logo ?', d='Répondez en commentaire, je vous montre ensuite votre logo dans la case.', q='Haut, milieu ou bas ?'),
 dict(n='marche', v=dict(modele='liste', titre='Comment ça *marche*', items=[dict(nom='1. Vous choisissez', detail='Une case libre sur la page'), dict(nom='2. Vous validez', detail='Je prépare l’aperçu de votre logo'), dict(nom='3. Vous payez', detail='Seulement après votre accord')], note='12 mois d’affichage · prix nets, TVA non applicable'),
  a='Comment ça marche : 1. Vous choisissez une case. 2. Vous validez l’aperçu. 3. Vous payez.', b='Trois étapes : choisir, valider l’aperçu, payer après accord.', d='12 mois d’affichage. Prix nets, TVA non applicable.', q='Une étape vous semble floue ?'),
 dict(n='moyen', v=dict(modele='offre', offre='40 €', offre_sous='par an', titre='Le *Moyen*', conditions='Soit 3,33 € par mois. 8 cases disponibles à l’origine.', cta='Lien en bio'),
  a='Le Moyen : 40 € par an.', b='Une case Moyen, c’est 40 € par an.', d='Soit 3,33 € par mois. Le bon équilibre entre prix et visibilité.', q='Petit, Moyen ou Grand pour vous ?'),
 dict(n='grand', v=dict(modele='offre', offre='100 €', offre_sous='par an', titre='Le *Grand*', conditions='Soit 8,33 € par mois. Seulement 2 Grands sur la page.', cta='Lien en bio'),
  a='Le Grand : 100 € par an, 2 cases seulement.', b='Deux Grands sur la page : 100 € par an chacun.', d='Soit 8,33 € par mois pour une grande case avec votre logo.', q='Vous vous verriez en Grand ?'),
 dict(n='apercu', v=dict(modele='choc', sur_titre='Zéro risque', titre='D’abord *voir*', texte='Vous ne payez qu’après avoir validé l’aperçu de votre logo.', cta='Lien en bio'),
  a='Vous validez l’aperçu de votre logo, puis vous payez.', b='Aucun paiement avant d’avoir vu votre logo dans sa case.', d='Je prépare l’aperçu, vous donnez votre accord, et seulement ensuite vous payez.', q='Qu’est-ce qui vous freine d’habitude dans ce genre de démarche ?'),
 dict(n='douze', v=dict(modele='info', icone='calendrier', sur_titre='Un seul paiement par an', titre='12 mois d’*affichage*', texte='Pas d’abonnement caché. Prix de lancement garanti à votre premier renouvellement.'),
  a='12 mois d’affichage, un seul paiement par an.', b='Un an, un paiement, pas d’abonnement caché.', d='Prix de lancement garanti à votre premier renouvellement. Prix nets, TVA non applicable.', q='Vous préférez payer à l’année ou au mois ?'),
 dict(n='clic', v=dict(modele='choc', sur_titre='La Page Blanche', titre='Un clic, *chez vous*', texte='Votre logo ouvre votre site ou votre Instagram.', cta='Lien en bio'),
  a='Un clic sur votre logo, et le client est chez vous.', b='Votre logo devient un lien vers votre site ou votre Instagram.', d='La Page Blanche, pour les commerces de Sarrians et des environs.', q='Vous renverriez vers votre site ou votre Instagram ?'),
 dict(n='honnete', v=dict(modele='choc', sur_titre='Promis, sans blabla', titre='Zéro *promesse* en l’air', texte='Pas de nombre de visites promis. Un post chaque jour, votre logo visible 12 mois.', cta='Lien en bio'),
  a='Je ne promets pas de nombre de visites. Je promets un post chaque jour et votre logo visible 12 mois.', b='Ce que je promets : une publication quotidienne et votre logo en ligne 12 mois.', d='C’est une page de visibilité locale, pas une promesse de chiffre d’affaires. Je préfère vous le dire.', q='Qu’attendez-vous d’une publicité locale ?'),
 dict(n='pour_qui', v=dict(modele='choc', sur_titre='La Page Blanche', titre='Commerces de *Sarrians*', texte='Restauration, beauté, artisans, boutiques : votre logo a sa place.', cta='Lien en bio'),
  a='Restauration, beauté, artisans, boutiques : votre logo a sa place.', b='Une page pour les commerces de Sarrians et des environs.', d='Chaque case est réservée à un seul annonceur, pendant 12 mois.', q='Quel commerce de votre quartier mérite sa case ?'),
]
def ig(x,hook): return f"{hook}\n\n{x['d']}\n\n👉 Lien en bio\n\n{TAGS_IG}"
def fb(x,hook): return f"{hook}\n\n{x['d']}\n\n👉 La page : {lien}\nOu écrivez-moi en message privé."
def tx(x,hook):
    t=f"{hook} {x['d']} {lien} #Sarrians"; return t
def th(x,hook): return f"{hook}\n\n{x['d']}\n\n{x['q']}\n\nLien : {lien}"
def longueur_x(t): return len(t) - len(lien) + 23 if lien!='[lien]' else len(t) - 6 + 23
rows=[]
for jour in range(1,31):
    x=ANGLES[(jour-1)%14]; hook=x['a'] if jour<=14 else x['b']
    rows.append(dict(jour=jour, angle=x['n'], visuel=f"VISUELS/{(jour-1)%14+1:02d}", instagram=ig(x,hook), facebook=fb(x,hook), x=tx(x,hook), threads=th(x,hook)))
bad=[(r['jour'],'X',longueur_x(r['x'])) for r in rows if longueur_x(r['x'])>280]+[(r['jour'],'Threads',len(r['threads'])) for r in rows if len(r['threads'])>500]
if bad: print('TROP LONG :',bad); sys.exit(1)
brief=dict(client='IL4N STUDIO', source="Décisions d'Ilan du 20/12/2026 (prix, 12 mois, post quotidien, aperçu avant paiement) et page PAGE-BLANCHE-WEB/index.html", fictif=False, activite='Graphiste', theme='nuit', logo='../../LOGO/il4n_logo_blanc.png', contact=dict(insta='@il4n_Studio'), formats=['post','story','carre'], posts=[x['v'] for x in ANGLES], ville='Sarrians', hashtags=['#Sarrians','#CommerceLocal','#Vaucluse','#il4nStudio'])
json.dump(brief,open('brief.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
with open('calendrier.csv','w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys()),delimiter=';');w.writeheader();w.writerows(rows)
md=["# Pub quotidienne · Page Blanche · 30 jours\n",f"Lien utilisé : `{lien}` (relancer `python3 angles.py --lien https://…` une fois la page en ligne).\n",
"Visuels : `VISUELS/NN_*` (post 4:5 → Instagram et Threads · carré → Facebook et X · story 9:16 → Instagram/Facebook). Rien n'est publié sans l'accord d'Ilan.\n",
"Règle : si un chiffre variable est cité (cases libres, annonceurs), il vient du compteur de la page le jour même. Les textes ci-dessous n'en citent aucun.\n"]
for r in rows:
    md.append(f"\n## Jour {r['jour']} · {r['angle']} · visuel {r['visuel'][-2:]}\n**Instagram**\n```\n{r['instagram']}\n```\n**Facebook**\n```\n{r['facebook']}\n```\n**X** ({longueur_x(r['x'])}/280)\n```\n{r['x']}\n```\n**Threads** ({len(r['threads'])}/500)\n```\n{r['threads']}\n```")
open('CALENDRIER-30-JOURS.md','w',encoding='utf-8').write('\n'.join(md)+'\n')
print('OK :',len(rows),'jours, X max',max(longueur_x(r['x']) for r in rows),'/280, Threads max',max(len(r['threads']) for r in rows),'/500')
