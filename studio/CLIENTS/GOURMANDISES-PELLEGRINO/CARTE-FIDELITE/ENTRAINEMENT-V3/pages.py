FF=''.join(f"@font-face{{font-family:Inter;src:url(fonts/Inter-{w}.ttf);font-weight:{w}}}" for w in(500,600,700,800))+"@font-face{font-family:Script;src:url(fonts/GreatVibes-Regular.ttf)}"
def page(n,img,css,corps):
    open(n+'.html','w').write(f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Pellegrino {n}</title><link rel="stylesheet" href="print-base.css"><style>{FF}
:root{{--w:85mm;--h:55mm;--bleed:3mm;--safe:4mm;--bg:#1a1412}}
.fond{{position:absolute;left:0;top:0;width:91mm;height:61mm;max-width:none;display:block}}
.t{{position:absolute;white-space:nowrap;font-family:Inter;line-height:1;color:#fdf1e2}}.s{{font-family:Script}}.c{{color:#e6a67a}}
{css}</style></head><body><div class="page"><img class="fond" src="img/{img}.jpg" alt="">{corps}</div></body></html>""")
def t(x,y,mm,txt,cls='',st=''):            # x,y = haut-gauche en mm depuis le fond perdu
    return f'<div class="t {cls}" style="left:{x}mm;top:{y}mm;font-size:{mm}mm;{st}">{txt}</div>'
MA=[('MAR','Vaison-la-Romaine'),('','soir : Velleron'),('MER','Saint-Rémy-de-Provence')]
MB=[('JEU','Nyons'),('VEN','soir : Velleron'),('SAM','Uzès'),('DIM','L’Isle-sur-la-Sorgue')]
def planning(x1,x2,y,pas,f=2.45):
    o=''
    for x,l,y0 in((x1,MA,y),(x2,MB,y)):
        for i,(j,v) in enumerate(l):
            if j:o+=t(x,y0+i*pas,f,j,'c','font-weight:800;letter-spacing:.04em')
            o+=t(x+7.2,y0+i*pas,f,v,'','font-weight:600')
    return o
MAIL='lesgourmandisespellegrino@gmail.com';IG='@lesgourmandisespellegrino'
ctr='left:0;width:91mm;text-align:center;'
page('creme-recto','creme-recto','',t(0,45.6,4.3,'06 73 61 57 65','',ctr+'font-weight:800;letter-spacing:.03em')+t(0,51.2,2.5,MAIL,'c',ctr+'font-weight:600'))
COL=[3+4+6.9+i*(85-8-13.8)/4 for i in range(5)];LIG=[19.2,32.7]
nums=''.join(t(COL[i%5]-5,LIG[i//5]-2.4,4.8,str(i+1),'',"width:10mm;text-align:center;font-weight:800;color:#97552f") for i in range(9))
page('creme-verso','creme-verso','',t(7.4,6.9,5,'Carte de fidélité','s c')+t(46.5,8.3,2.35,IG,'','font-weight:600;left:auto;right:7.4mm')+nums+planning(7.4,48.5,41.9,3.175))
ico=open('../SOURCES/icone_fouet_spatule.svg').read()
page('tablette-recto','tablette-recto','.i{position:absolute;left:23mm;top:9.2mm}.i svg{display:block}','<div class=i>'+ico+'</div>'+t(0,18.0,6.6,'Les Gourmandises','s','width:59.6mm;margin-left:0;text-align:center')+t(0,24.4,13.4,'Pellegrino','s c','width:59.6mm;margin-left:0;text-align:center')
 +t(0,42.6,4.0,'06 73 61 57 65','','width:59.6mm;margin-left:0;text-align:center;font-weight:800;letter-spacing:.02em')+t(0,48.6,2.35,MAIL,'c','width:59.6mm;margin-left:0;text-align:center;font-weight:600'))
cx=[12.6,29.6,46.6,63.6,79.6];cy=[9.9,25.8]
nums=''.join(t([7.2,22.3,39.3,56.3,73.3][i%5],[13.0,28.5][i//5],3.1,str(i+1),'',"font-weight:800;color:#97552f") for i in range(9))
page('tablette-verso','tablette-verso','',nums+t(7.4,36.1,5,'Carte de fidélité','s c')+t(0,37.7,2.35,IG,'','font-weight:600;left:auto;right:7.4mm')+planning(7.4,48.5,42.2,3.175,2.4))

# présentations (tampons simulés, uniquement sur la mise en scène)
cup=open('../SOURCES/icone_cupcake.svg').read()
import re
cup=cup.replace('fill="none" stroke="#e9e9e9" stroke-width="0.887"','fill="#5b2a1a" stroke="#5b2a1a" stroke-width="0.887"',1).replace('fill="#d89a73" stroke="#e9e9e9"','fill="#5b2a1a" stroke="#5b2a1a"').replace('stroke="#e9e9e9" stroke-width="0.555"','stroke="#fff6ea" stroke-width="0.7"').replace('stroke="#ffffff"','stroke="#fff6ea"')
def pres(n,titre,fond,pts,taille):
    st=''.join(f'<i style="left:{x-taille/2-3}mm;top:{y-taille/2-3}mm;width:{taille}mm;height:{taille}mm;transform:rotate({a}deg)">{cup}</i>' for x,y,a in pts)
    open(f'pres-{n}.html','w').write(f"""<!doctype html><html lang="fr"><meta charset="utf-8"><title>{titre}</title><style>{FF}
html,body{{margin:0}}body{{width:1200px;height:1180px;background:{fond};position:relative;overflow:hidden;font-family:Inter}}
.k{{position:absolute;width:85mm;height:55mm;border-radius:3mm;overflow:hidden;zoom:2.25;box-shadow:0 .4mm .8mm rgba(40,15,5,.5),0 4mm 8mm rgba(40,15,5,.45)}}
.k img{{position:absolute;left:-3mm;top:-3mm;width:91mm}}i{{position:absolute;opacity:.9;}}i svg{{width:100%;height:100%;display:block}}
p{{position:absolute;left:48px;bottom:34px;margin:0;font-weight:600;font-size:21px;color:#2a1710}}</style>
<div class="k" style="left:6mm;top:10mm;transform:rotate(-6deg)"><img src="rendus/{n}-recto.png"></div>
<div class="k" style="left:47mm;top:71mm;transform:rotate(4deg)"><img src="rendus/{n}-verso.png">{st}</div><p>{titre}<br>Maquette · à valider</p></html>""")
pres('creme','A · Écrit à la poche','radial-gradient(circle at 25% 15%,#f6d9c0,#d79d77 75%)',[(COL[0],LIG[0],-8),(COL[1],LIG[0],6),(COL[2],LIG[0],-3)],8.4)
pres('tablette','B · La tablette','radial-gradient(circle at 25% 15%,#fbeedd,#dfb18e 78%)',[(cx[0],cy[0],-8),(cx[1],cy[0],6),(cx[2],cy[0],-3)],9.6)
