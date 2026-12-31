#!/usr/bin/env python3
"""À chaque message d'Ilan : rappelle d'allumer « Le bureau il4n » avant de travailler. N'écrit rien, n'envoie rien."""
import time
ms = int(time.time() * 1000)
print(f"""[Bureau il4n] Si ce message vient d'Ilan, premier geste : allumer le bureau (artefact 8bf61006-8014-4d5b-84e7-697f4190ce5e, outil db_write).
direct/maintenant (lire sa version avant) : {{"demande":"<résumé court, sans nom de client>","etat":"au travail","maj":{ms},"etapes":[{{"n":["<agent>","s-<skill>"],"t":"<ce qui se fait>","ok":false,"d":{ms}}}]}}
À chaque étape : mettre à jour maj et etapes. À la fin : ok true, f, puis "etat":"repos". Détail : agents/chef-d-orchestre.md.""")
