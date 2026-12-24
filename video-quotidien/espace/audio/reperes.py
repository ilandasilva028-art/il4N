# ajoute à voix.js l'heure des mots importants (à lancer après docs/voix_montage.py et Whisper)
import json
w=[(x.lower().strip(" ,.!?-'’"),a) for x,a,b in json.load(open('espace/audio/vo.wav.words.json'))]
g=lambda k,n=0:[a for x,a in w if x.startswith(k)][n]
K=[round(g('flyer')-.1,2),g('pas'),g('même',1),g('partout')]; print(K)
open('espace/voix.js','a').write('export const K = '+json.dumps(K)+'; // « un flyer », « pas », « même style », « partout »\n')
