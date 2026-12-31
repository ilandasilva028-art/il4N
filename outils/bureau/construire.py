"""Assemble la page du bureau : index.html + fiches.json + texte des skills. Usage : python3 outils/bureau/construire.py <sortie.html> [--internet]"""
import json,sys,pathlib,re,base64,subprocess
ici=pathlib.Path(__file__).parent;racine=ici.parent.parent
fiches=json.loads((ici/"fiches.json").read_text())
sans=lambda t:re.sub(r"^---.*?---\n","",t,count=1,flags=re.S).strip()
textes={"s-"+d.name[5:]:(d/"SKILL.md").read_text().strip() for d in sorted((racine/".claude/skills").glob("il4n-*"))}
textes["juge"]=sans((racine/".claude/agents/juge.md").read_text())
js=lambda o:json.dumps(o,ensure_ascii=False).replace("</","<\\/")
# qui a changé quoi : les 5 dernières modifications de chaque fichier .md, lues dans git
def historique(chemin):
    l=subprocess.run(["git","log","-5","--format=%cI|%s","--",str(chemin)],cwd=racine,capture_output=True,text=True).stdout
    return [x.split("|",1) for x in l.splitlines()]
passe={k:historique(racine/".claude"/(f"skills/il4n-{k[2:]}/SKILL.md" if k!="juge" else "agents/juge.md")) for k in textes}
# version Internet : le dernier suivi connu et la voix sont dans la page, elle s'ouvre même sans réseau
depart={}
if "--internet" in sys.argv:
    depart=json.loads((ici/"direct.json").read_text());v=racine/".prive/bureau/voix.json"
    if v.exists():depart["voix"]=json.loads(v.read_text())
page=(ici/"index.html").read_text().replace("/*FICHES*/{}",js(fiches)).replace("/*TEXTES*/{}",js(textes)).replace("/*HISTORIQUE*/{}",js(passe)).replace("/*DEPART*/{}",js(depart))
# le même ciel et le même logo que le site
site=racine/"site-luxe";logo=re.search(r'<symbol id="il4n"[^>]*>(.*?)</symbol>',(site/"index.html").read_text(),re.S)[1]
page=page.replace("/*NUIT*/","data:image/webp;base64,"+base64.b64encode((site/"nuit.webp").read_bytes()).decode()).replace("/*LOGO*/",logo)
ids=set(textes);manque=[k for k in ids if k not in fiches]
if manque:sys.exit("Fiche manquante : "+", ".join(manque))
if "--internet" in sys.argv:
    # page publique : aucun nom de client
    for motif,mot in ((r"sites/menuiseries-garcin","site d'un menuisier"),(r"(?i)luzo( head spa)?","un head spa"),(r"(?i)sassa( nails)?( 84)?","une onglerie"),(r"(?i)pellegrino|garcin","un artisan"),(r"(?i)pizza angelo","une pizzeria"),(r"(?i)bil.?s hair","un coiffeur"),(r"\bLa Fabrique\b","un salon")):page=re.sub(motif,mot,page)
    page=page.replace("https://il4nstudio.netlify.app","https://il4n.fr")
    page=page.replace("<script>\n","<script>"+(ici/"internet.js").read_text()+"</script>\n<script>\n",1)
    cache='<style>[data-v="appels"],[data-v="mails"],[data-v="groupes"],[data-v="posts"],[data-v="dms"],[data-v="travail"]{display:none}</style><meta name="robots" content="noindex,nofollow">'
    page=page.replace("</head>",cache+"</head>",1) if "</head>" in page else page.replace("<style>",cache+"<style>",1)
pathlib.Path(sys.argv[1]).write_text(page);print(len(page),"signes,",len(fiches),"fiches,",len(textes),"textes")
