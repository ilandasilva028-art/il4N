"""Détails de Noël originaux (il4n Studio) : boules, étincelle dorée, bandeau neige, nœud, pictos."""
OR = '#c9a24a'; OR_C = '#e7cf8a'; ROUGE = '#a51f29'; ROUGE_C = '#d2454e'; SAPIN = '#1f4a33'; SAPIN_C = '#3d7a55'
def svg(nom, vb, corps): open(nom, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{corps}</svg>')

def boule(nom, c, c2, motif):
    m = {'bandes': f'<path d="M14,58 Q50,70 86,58" stroke="{OR_C}" stroke-width="5" fill="none"/><path d="M12,74 Q50,86 88,74" stroke="{OR_C}" stroke-width="3" fill="none"/>',
         'points': ''.join(f'<circle cx="{x}" cy="{y}" r="3.2" fill="{OR_C}"/>' for x, y in [(30,52),(50,48),(70,52),(22,72),(40,70),(60,70),(78,72),(32,90),(50,92),(68,90)]),
         'flocon': f'<g stroke="{OR_C}" stroke-width="3" stroke-linecap="round">' + ''.join(f'<path d="M50,70 l{dx},{dy}"/>' for dx, dy in [(0,-16),(0,16),(14,-8),(-14,8),(14,8),(-14,-8)]) + '</g>'}[motif]
    svg(nom, '0 0 100 125', f'''<rect x="40" y="12" width="20" height="14" rx="2" fill="{OR}"/><rect x="40" y="12" width="20" height="4" fill="{OR_C}"/>
<path d="M46,12 Q50,0 54,12" fill="none" stroke="{OR}" stroke-width="2.5"/>
<circle cx="50" cy="72" r="46" fill="{c}"/>{m}
<path d="M24,52 Q30,36 46,30" stroke="{c2}" stroke-width="7" fill="none" stroke-linecap="round"/><circle cx="22" cy="62" r="4" fill="{c2}"/>''')

def etincelle(nom, c=OR):
    svg(nom, '0 0 40 40', f'<path d="M20,0 Q22,18 40,20 Q22,22 20,40 Q18,22 0,20 Q18,18 20,0Z" fill="{c}"/>')

def bandeau(nom):  # bandeau rouge avec crête de neige ondulée (largeur 1000, hauteur 400)
    vague = 'M0,46 C60,20 120,62 190,40 C260,18 320,58 400,36 C470,16 540,60 620,38 C700,18 770,56 850,34 C910,18 960,40 1000,30 L1000,400 L0,400Z'
    rouge = 'M0,70 C60,46 120,86 190,64 C260,42 320,82 400,60 C470,40 540,84 620,62 C700,42 770,80 850,58 C910,42 960,64 1000,54 L1000,400 L0,400Z'
    gouttes = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r*1.5}" fill="#fbfdfa"/>' for x, y, r in [(95,72,7),(300,74,6),(520,76,8),(735,70,6),(930,62,6)])
    svg(nom, '0 0 1000 400" preserveAspectRatio="none', f'<path d="{vague}" fill="#fbfdfa"/><path d="{rouge}" fill="{ROUGE}"/>{gouttes}')

def monticule(nom):
    svg(nom, '0 0 400 60" preserveAspectRatio="none', '<path d="M0,60 C40,20 110,8 200,8 C290,8 360,20 400,60Z" fill="#fbfdfa"/><path d="M60,30 C120,18 280,18 340,30" stroke="#e3ede1" stroke-width="3" fill="none"/>')

def noeud(nom):
    svg(nom, '0 0 120 90', f'''<path d="M60,40 C40,10 8,6 10,30 C12,50 40,48 60,40Z" fill="{ROUGE}"/><path d="M60,40 C80,10 112,6 110,30 C108,50 80,48 60,40Z" fill="{ROUGE}"/>
<path d="M60,40 C44,22 22,18 22,30" stroke="{ROUGE_C}" stroke-width="4" fill="none"/><path d="M60,40 C76,22 98,18 98,30" stroke="{ROUGE_C}" stroke-width="4" fill="none"/>
<path d="M56,44 L36,86 L48,80 L54,90 L60,48Z" fill="{ROUGE}"/><path d="M64,44 L84,86 L72,80 L66,90 L60,48Z" fill="#8c1922"/>
<ellipse cx="60" cy="40" rx="11" ry="10" fill="#8c1922"/><ellipse cx="57" cy="37" rx="4" ry="3" fill="{ROUGE_C}"/>''')

def picto(nom, d):
    svg(nom, '0 0 48 48', f'<g fill="none" stroke="{ROUGE}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{d}</g>')

boule('boule_rouge.svg', ROUGE, ROUGE_C, 'bandes'); boule('boule_verte.svg', SAPIN, SAPIN_C, 'points'); boule('boule_or.svg', OR, OR_C, 'flocon')
etincelle('etincelle_or.svg'); etincelle('etincelle_blanche.svg', '#fbfdfa')
bandeau('bandeau_neige.svg'); monticule('monticule.svg'); noeud('noeud.svg')
picto('picto_elle.svg', '<rect x="15" y="18" width="18" height="24" rx="4"/><rect x="20" y="10" width="8" height="8" rx="1.5"/><path d="M24,6 v4"/><path d="M20,28 h8"/>')  # flacon de parfum
picto('picto_lui.svg', '<rect x="16" y="12" width="16" height="30" rx="3"/><rect x="19" y="6" width="10" height="6" rx="1.5"/><path d="M20,24 h8 M20,29 h8"/>')  # tube / soin homme
picto('picto_set.svg', '<rect x="8" y="20" width="32" height="22" rx="2"/><rect x="6" y="14" width="36" height="7" rx="2"/><path d="M24,14 v28"/><path d="M24,14 C18,4 10,8 14,13 M24,14 C30,4 38,8 34,13"/>')  # cadeau
picto('picto_bienetre.svg', '<path d="M24,42 C24,30 24,22 24,8"/><path d="M24,30 C14,30 8,22 8,14 C18,14 24,20 24,30Z"/><path d="M24,24 C32,24 40,18 40,10 C30,10 24,16 24,24Z"/>')  # feuilles
print('ok')
