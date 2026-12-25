# Visuels promo des 3 kits IL4N. Prix et contenus = site en ligne (EN-LIGNE-16-12), rien d'autre.
import pathlib
ICI = pathlib.Path(__file__).resolve().parent
F = '../../../../../MODELES-RESEAUX/fonts'
NUIT, ENCRE, PAPIER, BLANC, OR = '#111018', '#17131d', '#f4f0e8', '#fffdf8', '#d6a96a'
FACES = ''.join(f"@font-face{{font-family:'{n}';src:url('{F}/{f}');font-weight:{w};font-style:{s}}}" for n,f,w,s in [
 ('Inter','Inter-500.ttf',500,'normal'),('Inter','Inter-700.ttf',700,'normal'),('Inter','Inter-900.ttf',900,'normal'),('Gelasio','Gelasio-Italic-400.ttf',400,'italic')])
PIED = '@il4n_studio · il4nstudio.netlify.app'

def img(n, x, y, w, r=0, z=1, rond=8, ombre=True):
    o = 'box-shadow:0 26px 44px rgba(0,0,0,.45),0 6px 12px rgba(0,0,0,.3);' if ombre else ''
    return f'<img src="../objets/{n}.png" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z};border-radius:{rond}px;{o}">'
def tel(x, y, w, r=0, z=1):
    return img('telephone', x, y, w, r, z, rond=round(w*58/420))

def page(nom, fond, encre, accent, corps, story=False):
    etroit = nom.startswith(('story_5','story_6'))
    H = 1920 if story else 1350
    dy = 190 if story else 0
    zones = '.sc,.bs{position:absolute;left:0;top:0;width:1080px;height:1350px}' + ('.sc{transform-origin:540px 400px;transform:translateY(40px) scale(1.07)}.bs{transform:translateY(80px)}' if story else '')
    halo = {NUIT:'radial-gradient(1100px 800px at 78% 40%,#2e2535 0%,#111018 62%)', PAPIER:'radial-gradient(1100px 850px at 50% 42%,#fffdf8 0%,#f4f0e8 46%,#e9e1d2 100%)', ENCRE:'radial-gradient(1100px 800px at 22% 44%,#3a2a33 0%,#17131d 64%)'}[fond]
    css = (FACES + zones + '*{box-sizing:border-box;margin:0;padding:0}' + f'html,body{{width:1080px;height:{H}px;overflow:hidden}}body{{background:{halo};color:{encre};font-family:Inter;position:relative}}'
      + f'.scene{{position:absolute;left:0;top:{dy}px;width:1080px;height:1350px}}.a{{position:absolute}}.cadre{{position:absolute;left:30px;right:30px;top:30px;bottom:30px;border:2px solid {accent};border-radius:26px;opacity:.55}}'
      + '.s{font-family:Gelasio;font-style:italic;font-weight:400;letter-spacing:-.01em}.t{font-weight:900;letter-spacing:-.045em;white-space:nowrap}'
      + f'.cta{{position:absolute;left:72px;right:72px;height:100px;border-radius:52px;background:{accent};display:flex;align-items:center;justify-content:space-between;padding:0 30px 0 46px;font:900 38px Inter;letter-spacing:-.02em;color:{NUIT if accent==OR else BLANC};box-shadow:0 16px 30px rgba(0,0,0,.25)}}'
      + f'.cta i{{width:64px;height:64px;border-radius:50%;background:{NUIT if accent==OR else BLANC};color:{OR if accent==OR else ENCRE};display:flex;align-items:center;justify-content:center;font:700 34px Inter;font-style:normal}}'
      + '.pied{position:absolute;left:0;right:0;text-align:center;font:700 25px Inter;opacity:.82}'
      + '.ex{position:absolute;font:700 24px Inter;letter-spacing:.05em;padding:9px 18px;border-radius:30px;z-index:20;white-space:nowrap}')
    if etroit: css += '.sc{transform:translateY(40px)}'
    cadre = '' if story else '<div class="cadre"></div>'
    html = f'<!doctype html><html lang="fr"><meta charset="utf-8"><style>{css}</style><body>{cadre}<div class="scene">{corps}</div></body></html>'
    d = ICI/'pages'; d.mkdir(exist_ok=True); (d/f'{nom}.html').write_text(html, encoding='utf-8')

def logo(clair, x=72, y=64, h=54):
    f = 'il4n_logo_blanc.svg' if clair else 'il4n_logo_noir.svg'
    return f'<img src="../../../LOGO/{f}" alt="il4n" style="position:absolute;left:{x}px;top:{y}px;height:{h}px">'
def tete(clair, rang, accent):
    return logo(clair) + f'<div class="a" style="right:72px;top:74px;font:700 26px Inter;letter-spacing:.18em;color:{accent}">{rang}</div>'
def liste(items, accent, x, y, w, ligne=47):
    return f'<div class="a" style="z-index:15;left:{x}px;top:{y}px;width:{w}px">' + ''.join(
      f'<div style="display:flex;align-items:center;gap:16px;font:700 30px Inter;letter-spacing:-.015em;height:{ligne}px;white-space:nowrap"><svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="{accent}" stroke-width="4" style="flex:none"><path d="M3 14l6 6L23 6"/></svg>{t}</div>' for t in items) + '</div>'
def bas(cta='Écrivez-moi en message privé'):
    return f'<div class="cta" style="top:1148px"><span>{cta}</span><i>↗</i></div><div class="pied" style="top:1274px">{PIED}</div>'
def exemple(x, y, fond, encre, texte='EXEMPLE · COMMERCE IMAGINAIRE'):
    return f'<div class="ex" style="left:{x}px;top:{y}px;background:{fond};color:{encre}">{texte}</div>'

def bloc_prix(prix, sous, accent, y=905, taille=152):
    return f'<div class="a" style="z-index:15;left:72px;top:{y}px;width:360px"><div class="t" style="font-size:{taille}px;line-height:1;color:{accent}">{prix}</div><div style="font:700 25px Inter;margin-top:14px;opacity:.85;line-height:1.35">{sous}</div></div>'

# 1 · Pack Lancement 360°
def lancement(rang):
    c = tete(True, rang, OR)
    c += '<div class="a t" style="left:72px;top:148px;font-size:108px;line-height:1">Pack Lancement</div>'
    c += f'<div class="a s" style="left:76px;top:282px;font-size:48px;color:{OR};white-space:nowrap">flyer, visuels, story et bannière</div>'
    m = img('banniere',84,390,610,-3,1) + img('flyer_recto',84,540,204,-6,4) + img('flyer_verso',340,514,226,3,3)
    m += img('post2',734,384,206,7,2) + img('post1',568,520,225,-2,5) + img('story',808,532,180,5,6,rond=20)
    b = exemple(72,852,OR,NUIT)
    b += bloc_prix('97 €','le pack complet<br>Vous validez avant de payer.',OR,y=912,taille=140)
    b += liste(['1 Flyer Pro recto-verso','3 visuels réseaux sociaux','1 story','1 bannière'],OR,486,924,530)
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas()}</div>'
# 2 · Pack Artisan
def artisan(rang):
    A = '#8a5a26'
    c = tete(False, rang, A)
    c += '<div class="a t" style="left:72px;top:148px;font-size:128px;line-height:1">Pack Artisan</div>'
    c += f'<div class="a s" style="left:76px;top:290px;font-size:46px;color:{A};white-space:nowrap">logo, cartes de visite et plaquette</div>'
    m = img('logo',80,450,280,-3,1) + img('cdv_verso',372,424,290,2,2,rond=12) + img('cdv_recto',372,630,290,-2,3,rond=12) + img('plaquette',690,400,300,2,4)
    b = exemple(72,852,ENCRE,BLANC)
    b += bloc_prix('129 €','Impression non comprise.<br>Vous validez avant de payer.',A,y=912,taille=136)
    b += liste(['Votre logo','Vos cartes de visite','Votre plaquette','Fichiers prêts à imprimer'],A,486,924,530)
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas()}</div>'
# 3 · 5 visuels réseaux
def social(rang):
    c = tete(True, rang, OR)
    c += '<div class="a t" style="left:72px;top:148px;font-size:100px;line-height:1">5 visuels réseaux</div>'
    c += f'<div class="a s" style="left:76px;top:268px;font-size:46px;color:{OR};white-space:nowrap">cinq visuels, un seul style</div>'
    m = img('t1',86,452,240,-9,1) + img('t4',176,560,226,-3,2) + img('t5',754,438,230,8,1) + img('s_cafe',792,544,206,5,3,rond=22) + img('t6',666,704,150,-5,4)
    m += tel(398,356,234,0,5)
    b = exemple(72,852,OR,NUIT)
    b += bloc_prix('59 €','les 5 visuels<br>Vous validez avant de payer.',OR,y=912,taille=140)
    b += liste(['Posts ou stories','Un seul style','1 visuel seul : 15 €','Fichiers prêts à poster'],OR,486,924,530)
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas()}</div>'

def couverture():
    c = tete(True, 'MES PACKS', OR)
    c += '<div class="a t" style="left:72px;top:172px;font-size:86px;line-height:1.08">Mes packs.<br>Mes prix.</div>'
    c += f'<div class="a s" style="left:76px;top:400px;font-size:74px;color:{OR};white-space:nowrap">Tout affiché.</div>'
    c += img('post1',582,156,224,-6,2) + img('flyer_recto',814,178,198,7,1) + img('cdv_recto',540,456,270,-5,4,rond=10) + tel(850,440,130,6,6)
    c += exemple(72,650,OR,NUIT,'EXEMPLES · COMMERCES IMAGINAIRES')
    y = 724
    for n, d, p in [('Pack Lancement','flyer, 3 visuels, story, bannière','97 €'),('Pack Artisan','logo, cartes de visite, plaquette','129 €'),('5 visuels réseaux','posts ou stories','59 €')]:
        c += f'<div class="a" style="left:72px;top:{y}px;width:936px;height:118px;border:2px solid rgba(214,169,106,.45);border-radius:22px;background:rgba(255,253,248,.05);display:flex;align-items:center;justify-content:space-between;padding:0 34px;white-space:nowrap"><div><div style="font:900 40px Inter;letter-spacing:-.03em">{n}</div><div style="font:500 26px Inter;margin-top:8px;opacity:.85">{d}</div></div><div class="t" style="font-size:{46 if p=="Sur devis" else 62}px;color:{OR}">{p}</div></div>'
        y += 136
    return c + bas('Glissez pour les découvrir')
def fin():
    c = tete(True, 'À VOUS DE CHOISIR', OR)
    c += '<div class="a t" style="left:72px;top:178px;font-size:124px;line-height:1">Quel pack</div>'
    c += f'<div class="a s" style="left:76px;top:316px;font-size:108px;color:{OR};white-space:nowrap">pour vous ?</div>'
    y = 494
    for q, n, p in [('Une ouverture, un événement ?','Pack Lancement','97 €'),('Logo, cartes et plaquette ?','Pack Artisan','129 €'),('De quoi publier ?','5 visuels réseaux','59 €')]:
        c += f'<div class="a" style="left:72px;top:{y}px;width:936px;height:172px;border-radius:26px;background:{PAPIER};color:{ENCRE};padding:30px 36px;white-space:nowrap;box-shadow:0 18px 34px rgba(0,0,0,.35)"><div style="font:500 31px Inter">{q}</div><div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:16px"><span style="font:900 46px Inter;letter-spacing:-.03em">{n}</span><span style="font:900 {40 if p=="Sur devis" else 52}px Inter;color:#8a5a26">{p}</span></div></div>'
        y += 194
    c += '<div class="a s" style="left:72px;right:72px;top:1088px;text-align:center;font-size:34px">Vous validez avant de payer.</div>'
    return c + bas()

page('post_1-couverture', NUIT, BLANC, OR, couverture())
page('post_2-lancement', NUIT, BLANC, OR, lancement('1/3'))
page('post_3-artisan', PAPIER, ENCRE, '#8a5a26', artisan('2/3'))
page('post_4-visuels', ENCRE, BLANC, OR, social('3/3'))
page('post_5-choisir', NUIT, BLANC, OR, fin())
page('story_1-lancement', NUIT, BLANC, OR, lancement('OFFRE GROUPÉE'), True)
page('story_2-artisan', PAPIER, ENCRE, '#8a5a26', artisan('OFFRE GROUPÉE'), True)
page('story_3-visuels', ENCRE, BLANC, OR, social('RÉSEAUX SOCIAUX'), True)

def prod(n, x, y, w, r=0, z=1):
    return f'<img src="../produits/{n}.webp" alt="" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);z-index:{z};border-radius:8px;box-shadow:0 26px 44px rgba(0,0,0,.42),0 6px 12px rgba(0,0,0,.28)">'
def mention(x, y, fond, encre, t):
    return exemple(x, y, fond, encre, t)

def dl_canva():
    c = tete(True, 'À TÉLÉCHARGER', OR)
    c += '<div class="a t" style="left:72px;top:148px;font-size:124px;line-height:1">Pack Canva</div>'
    c += f'<div class="a s" style="left:76px;top:284px;font-size:48px;color:{OR};white-space:nowrap">coiffure, beauté et head spa</div>'
    m = prod('pack-post',80,396,296,-4,2) + prod('pack-story',404,396,240,2,3) + prod('pack-affichette',676,396,192,4,1) + prod('pack-carte-cadeau',660,668,348,-3,4)
    b = mention(72,852,OR,NUIT,'APERÇUS DU PACK')
    b += bloc_prix('39 €','paiement unique',OR,y=912,taille=146)
    b += liste(['75 modèles à personnaliser','3 univers de style','Avec Canva gratuit','+ 4 bonus'],OR,486,924,530)
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas("Lien dans la légende")}</div>'

def dl_google():
    A = '#8a5a26'
    c = tete(False, 'À TÉLÉCHARGER', A)
    c += '<div class="a t" style="left:72px;top:148px;font-size:100px;line-height:1">Kit Visibilité Locale</div>'
    c += f'<div class="a s" style="left:76px;top:272px;font-size:54px;color:{A};white-space:nowrap">votre fiche Google au propre</div>'
    m = prod('kit-visibilite-locale',86,392,346,-3,2)
    m += '<div class="a" style="left:506px;top:396px;width:502px">' + ''.join(
      f'<div style="display:flex;gap:18px;align-items:center;height:78px;border-bottom:2px solid #ded3c0;white-space:nowrap"><b style="font:900 34px Inter;color:{A};width:74px;flex:none">{n}</b><span style="font:700 29px Inter;letter-spacing:-.015em">{t}</span></div>'
      for n,t in [('43','pages de guide'),('40','points d’audit (Excel)'),('6','fiches métiers'),('3','affichettes « avis Google »'),('50','idées de posts'),('10','minutes pour démarrer')]) + '</div>'
    b = bloc_prix('24 €','paiement unique',A,y=912,taille=146)
    b += f'<div class="a" style="left:462px;top:938px;width:560px;font:700 29px Inter;line-height:1.45;white-space:nowrap">Pour les commerçants, artisans<br>et indépendants.<br><span style="font:500 24px Inter;opacity:.85">Sans promesse de classement.<br>Non affilié à Google.</span></div>'
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas("Lien dans la légende")}</div>'

def dl_guide():
    c = tete(True, 'CADEAU', OR)
    c += '<div class="a t" style="left:72px;top:148px;font-size:100px;line-height:1">Votre fiche Google :</div>'
    c += f'<div class="a s" style="left:76px;top:262px;font-size:64px;color:{OR};white-space:nowrap">les 5 erreurs qui la freinent</div>'
    m = prod('guide-5-erreurs-fiche-google',80,396,340,-4,2)
    m += '<div class="a" style="left:466px;top:398px;width:542px">' + ''.join(
      f'<div style="display:flex;gap:20px;align-items:center;height:92px;margin-bottom:10px;padding:0 22px;border-radius:20px;background:{PAPIER};color:{ENCRE};white-space:nowrap;box-shadow:0 14px 26px rgba(0,0,0,.35)"><b style="font:900 34px Inter;color:#8a5a26;flex:none">{n}</b><span style="font:700 27px Inter;letter-spacing:-.015em;line-height:1.25">{t}</span></div>'
      for n,t in [('01','Catégorie principale<br>trop vague'),('02','Horaires, zone ou lien<br>site/RDV incomplets'),('03','Photos absentes, floues<br>ou vieillottes'),('04','Avis laissés sans réponse<br>ou jamais demandés'),('05','Fiche figée,<br>sans publications')]) + '</div>'
    b = bloc_prix('Gratuit','le guide à télécharger<br>Non affilié à Google.',OR,y=920,taille=116)
    b += liste(['Comment les corriger','Mini-audit sur 10 points','PDF de 8 pages'],OR,530,942,486)
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas("Lien dans la légende")}</div>'

def dl_couverture():
    c = tete(True, 'MES KITS', OR)
    c += '<div class="a t" style="left:72px;top:148px;font-size:112px;line-height:1">À faire</div>'
    c += f'<div class="a s" style="left:76px;top:266px;font-size:96px;color:{OR};white-space:nowrap">vous-même.</div>'
    m = prod('guide-5-erreurs-fiche-google',108,372,190,-3,1) + prod('kit-visibilite-locale',338,372,190,3,2) + prod('pack-post',568,372,216,-2,3) + prod('pack-story',824,372,150,3,4)
    m += mention(72,662,OR,NUIT,'APERÇUS DES PRODUITS')
    y = 724
    b = ''
    for n, d, p in [('Pack Canva Coiffure','75 modèles à personnaliser','39 €'),('Kit Visibilité Locale','votre fiche Google au propre','24 €'),('Les 5 erreurs Google','le guide','Gratuit')]:
        b += f'<div class="a" style="left:72px;top:{y}px;width:936px;height:118px;border:2px solid rgba(214,169,106,.45);border-radius:22px;background:rgba(255,253,248,.05);display:flex;align-items:center;justify-content:space-between;padding:0 34px;white-space:nowrap"><div><div style="font:900 40px Inter;letter-spacing:-.03em">{n}</div><div style="font:500 26px Inter;margin-top:8px;opacity:.85">{d}</div></div><div class="t" style="font-size:58px;color:{OR}">{p}</div></div>'
        y += 136
    return c + f'<div class="sc">{m}</div><div class="bs">{b}{bas("Glissez pour les découvrir")}</div>'

page('dl_1-couverture', NUIT, BLANC, OR, dl_couverture())
page('dl_2-pack-canva', ENCRE, BLANC, OR, dl_canva())
page('dl_3-kit-google', PAPIER, ENCRE, '#8a5a26', dl_google())
page('dl_4-guide-gratuit', NUIT, BLANC, OR, dl_guide())
page('story_4-pack-canva', ENCRE, BLANC, OR, dl_canva(), True)
page('story_5-kit-google', PAPIER, ENCRE, '#8a5a26', dl_google(), True)
page('story_6-guide-gratuit', NUIT, BLANC, OR, dl_guide(), True)
