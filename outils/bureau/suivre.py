"""Écrit ce que Claude fait dans direct.json (lu par la page Internet du bureau), puis le pousse.
usage : suivre.py travail|repos "Titre de la demande" "agent:Étape finie:ok" "agent,s-skill:Étape en cours"
Jamais de nom de client, de prospect, de téléphone ni de montant : le dépôt est public."""
import json,sys,time,subprocess,pathlib,re
F=pathlib.Path(__file__).parent/"direct.json";D=json.loads(F.read_text())
mode,titre,*et=[a for a in sys.argv[1:] if a!="--local"]
if re.search(r"\d[\d .]{8,}|@|€",titre+" ".join(et)):sys.exit("Donnée privée probable : refusé.")
E=[]
for e in et:
    n,t=e.split(":",1);ok=t.endswith(":ok");E.append({"n":n.split(","),"t":t[:-3] if ok else t,"ok":ok})
T=int(time.time()*1000);vieux=[x for x in D["direct"]["maintenant"]["etapes"]]
for x in E: # depuis quand, et fini à quelle heure
    v=next((o for o in vieux if o["n"][0]==x["n"][0] and (o["t"]==x["t"] or (x["ok"] and not o["ok"]))),{})
    x["d"]=v.get("d",T)
    if x["ok"]:x["f"]=v.get("f",T)
j=time.strftime("%Y-%m-%d");ag=[x["n"][0] for x in E] or ["direction"];pour=ag[-1]
D["direct"]={"maintenant":{"demande":titre,"etat":"au travail" if mode=="travail" else "repos","maj":int(time.time()*1000),"etapes":E}}
i="n-"+re.sub(r"\W+","-",titre.lower())[:40]
if mode=="repos":
    for d in D["demandes"].values():
        if d["etat"]=="En cours":d.update(etat="Faite",avance=100)
D["demandes"][i]={"court":titre,"texte":titre,"pour":pour,"agents":sorted(set(ag)),"etat":"En cours" if mode=="travail" else "Faite","date":j,"avance":round(100*sum(x["ok"] for x in E)/max(1,len(E)))}
D["demandes"]=dict(list(D["demandes"].items())[-12:])
F.write_text(json.dumps(D,ensure_ascii=False,indent=1))
if "--local" not in sys.argv:
    r=pathlib.Path(__file__).parent.parent.parent;b="claude/il4n-studio-direction-yjilkc"
    g=lambda *a:subprocess.run(["git",*a],cwd=r,check=True)
    g("add",str(F));g("commit","-qm","Bureau : suivi du travail en direct\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_019cx1wraLMWwAprTLffv24G",str(F));g("pull","-q","--rebase","--autostash","origin",b);g("push","-q","origin","HEAD:"+b)
