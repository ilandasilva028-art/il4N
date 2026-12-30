"""Assemble la page du bureau : index.html + fiches.json + texte des skills. Usage : python3 outils/bureau/construire.py <sortie.html>"""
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
pathlib.Path(sys.argv[1]).write_text(page);print(len(page),"signes,",len(fiches),"fiches,",len(textes),"textes")
