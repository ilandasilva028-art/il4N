"""Assemble la page du bureau : index.html + fiches.json + texte des skills. Usage : python3 outils/bureau/construire.py <sortie.html> [--internet]"""
import json,sys,pathlib,re
ici=pathlib.Path(__file__).parent;racine=ici.parent.parent
fiches=json.loads((ici/"fiches.json").read_text())
sans=lambda t:re.sub(r"^---.*?---\n","",t,count=1,flags=re.S).strip()
textes={"s-"+d.name[5:]:(d/"SKILL.md").read_text().strip() for d in sorted((racine/".claude/skills").glob("il4n-*"))}
textes["juge"]=sans((racine/".claude/agents/juge.md").read_text())
js=lambda o:json.dumps(o,ensure_ascii=False).replace("</","<\\/")
page=(ici/"index.html").read_text().replace("/*FICHES*/{}",js(fiches)).replace("/*TEXTES*/{}",js(textes))
ids=set(textes);manque=[k for k in ids if k not in fiches]
if manque:sys.exit("Fiche manquante : "+", ".join(manque))
if "--internet" in sys.argv:
    page=page.replace("<script>\n","<script>"+(ici/"internet.js").read_text()+"</script>\n<script>\n",1)
    cache='<style>[data-v="posts"],[data-v="dms"],[data-v="travail"]{display:none}</style><meta name="robots" content="noindex,nofollow">'
    page=page.replace("</head>",cache+"</head>",1) if "</head>" in page else page.replace("<style>",cache+"<style>",1)
pathlib.Path(sys.argv[1]).write_text(page);print(len(page),"signes,",len(fiches),"fiches,",len(textes),"textes")
