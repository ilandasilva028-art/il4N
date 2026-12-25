# python3 gen.py : visuels coupés au format fini + pages HTML de la série promo
from PIL import Image,ImageFilter,ImageEnhance
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)));R='../../../../../ENTRAINEMENT/v2/rendus/'
def coupe(src,n,w,h,larg):   # retire les 3 mm de fond perdu ; w=0 : post
    p=R+src
    if not os.path.exists(p): return   # rendus lourds non versionnés : bash ../v2/faire.sh
    i=Image.open(p).convert('RGB')
    if w: k=i.width/w;i=i.crop((round(3*k),round(3*k),round((w-3)*k),round((h-3)*k)))
    i.resize((larg,round(larg*i.height/i.width)),Image.LANCZOS).save(f'img/{n}.jpg',quality=90)
    a=i.resize((108,135)).filter(ImageFilter.GaussianBlur(16));a=ImageEnhance.Color(a).enhance(1.35);ImageEnhance.Brightness(a).enhance(.5).resize((1080,1350),Image.BICUBIC).save(f'img/fond-{n}.jpg',quality=92)
if os.path.isdir(R):
    for a in [('apercu-01-pizzeria-v2.jpg','pizza',0,0,1000),('apercu-02-boxe-v2.jpg','boxe',0,0,1000),('03-menuisier-recto-v2.png','menuisier',91,61,1000),('03-menuisier-verso-v2.png','menuisier2',91,61,1000),('04-toilettage-v2.png','toilettage',0,0,1000),('05-piscine-recto-v2.png','piscine',105,216,700),('05-piscine-verso-v2.png','piscine2',105,216,700),('06-ongles-recto-v2.png','ongles',91,61,1000),('06-ongles-verso-v2.png','ongles2',91,61,1000),('07-garage-v2.png','garage',0,0,1000),('08-bistrot-v2.png','bistrot',216,303,1000)]: coupe(*a)
CSS='''@font-face{font-family:I;font-weight:900;src:url(fonts/Inter-900.ttf)}@font-face{font-family:I;font-weight:600;src:url(fonts/Inter-600.ttf)}@font-face{font-family:Ge;src:url(fonts/Gelasio-Italic-400.ttf)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:%dpx;overflow:hidden}.page{position:relative;width:1080px;height:%dpx;overflow:hidden;background:#111018;color:#fffdf8;font:600 30px/1.3 I}.page>*{position:absolute}
.fond{inset:0;width:100%%;height:100%%}.o{border-radius:3px;box-shadow:0 3px 5px #0007,0 22px 34px #0008,0 60px 90px #0009}.logo{width:112px}h1{font:900 100px/.98 I;letter-spacing:-.045em}h2{font:900 62px/1.02 I;letter-spacing:-.035em;white-space:nowrap}.or{color:#d6a96a}.g{font-family:Ge;font-weight:400;letter-spacing:-.02em}.x{font-size:24px;line-height:1.2;color:#d8d3cb}'''
def ecrire(n,corps,h=1350,css=''): open(n+'.html','w').write(f'<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{n}</title><style>{CSS%(h,h)}{css}</style></head><body><div class="page">{corps}</div></body></html>')
def o(n,x,y,w,r=0): return f'<img class="o" src="img/{n}.jpg" alt="" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)">'
EX='Exemples · commerces imaginaires'
mur=lambda dy=0:''.join([o('boxe',-60,-150+dy,370,-7),o('toilettage',345,-95+dy,360,-7),o('bistrot',740,-190+dy,370,-7),
 o('piscine',-70,420+dy,235,-7),o('menuisier',205,415+dy,470,-7),o('pizza',725,365+dy,370,-7),o('ongles',235,735+dy,465,-7)])
ecrire('01-couverture',mur(75)+'<div style="inset:0;background:linear-gradient(#11101800 44%,#111018 72%)"></div><h1 style="left:70px;top:900px">8 métiers.<br><span class="or">8 idées.</span></h1><div style="left:74px;top:1118px;font-size:38px;line-height:1.3">Un visuel doit ressembler à un métier,<br>pas à un modèle tout fait.</div>'+f'<img class="logo" src="img/logo.svg" alt="il4n." style="left:74px;top:1262px"><div class="x" style="right:70px;top:1275px">{EX}</div>')
S=[('02-pizzeria','pizza','Pizzeria · flyer A5','Le titre sort du four.',[('pizza',206,56,668,-2)]),
('03-boxe','boxe','Club de boxe · affiche A3','Le titre prend le coup.',[('boxe',206,56,668,2)]),
('04-menuisier','menuisier','Menuisier · carte de visite','Le nom est gravé dans le bois.',[('menuisier2',270,540,760,4),('menuisier',50,80,800,-4)]),
('05-toilettage','toilettage','Toilettage · post réseaux','Tout est dit dans le regard.',[('toilettage',150,60,780,-2)]),
('06-piscine','piscine','Pisciniste · flyer long','On l’entend avant de la voir.',[('piscine2',592,84,430,4),('piscine',84,54,460,-3)]),
('07-ongles','ongles','Bar à ongles · carte de fidélité','Dix visites, dix ongles.',[('ongles2',270,540,760,4),('ongles',50,80,800,-4)]),
('08-garage','garage','Garage · post réseaux','Le message sort du phare.',[('garage',150,60,780,2)]),
('09-bistrot','bistrot','Bistrot · menu A4','La carte se joue sur le terrain.',[('bistrot',206,56,668,-2)])]
for k,(n,f,m,t,ob) in enumerate(S):
    ecrire(n,f'<img class="fond" src="img/fond-{f}.jpg" alt=""><div style="inset:0;background:linear-gradient(#11101800 55%,#111018 84%)"></div>'+''.join(o(*a) for a in ob)+f'<div style="left:70px;top:1072px;font-size:32px;color:#e6bd82">{m}</div><h2 style="left:68px;top:1122px">{t}</h2><img class="logo" src="img/logo.svg" alt="il4n." style="left:74px;top:1262px"><div class="x" style="right:70px;top:1275px">Exemple · commerce imaginaire</div>')
fin='<h1 style="left:70px;top:{0}px">Et le vôtre,<br><span class="or">on l’imagine<br>comment ?</span></h1><div style="left:74px;top:{1}px;font-size:38px;line-height:1.35">Flyers, menus, cartes, posts, sites.<br>Graphiste à Sarrians (84).</div>'
ecrire('10-contact',''.join([o('garage',590,-150,420,8),o('piscine',300,-330,300,8),o('ongles2',-160,60,440,8)])+'<div style="inset:0;background:linear-gradient(#11101833 0,#111018 38%)"></div>'+fin.format(440,790)+'<div style="left:70px;right:70px;top:960px;background:#d6a96a;color:#17131d;font-weight:900;font-size:46px;letter-spacing:-.02em;line-height:1;padding:40px 44px">il4nstudio.netlify.app</div><div style="left:74px;top:1130px;font-size:34px">@il4n_studio · 06 10 55 71 25</div><img class="logo" src="img/logo.svg" alt="il4n." style="left:74px;top:1250px;width:150px"><div class="g" style="right:70px;top:1256px;font-size:40px;line-height:1.2">Faites bonne impression.</div>')
ecrire('story',mur(230).replace('-7deg','-7deg')+o('garage',735,1010,370,-7)+'<div style="inset:0;background:linear-gradient(#111018 0,#11101800 14%,#11101800 48%,#111018 66%)"></div>'+'<h1 style="left:70px;top:1150px">8 métiers.<br><span class="or">8 idées.</span></h1><div style="left:74px;top:1364px;font-size:38px;line-height:1.3">Et le vôtre, on l’imagine comment ?</div>'+f'<img class="logo" src="img/logo.svg" alt="il4n." style="left:74px;top:1462px;width:140px"><div style="left:250px;top:1470px;font-size:36px;color:#e6bd82">il4nstudio.netlify.app</div><div class="x" style="left:74px;top:1536px">{EX}</div>',1920)
