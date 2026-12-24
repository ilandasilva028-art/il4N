# Donne le timbre d'Ilan à une prise jouée (docs/voix_acteur.py) : garde le rythme et l'intonation, change la voix.
# Uniquement pour les vidéos d'Ilan. usage : /home/user/tts-env/bin/python docs/voix_timbre.py REFERENCE.wav prise1.wav prise2.wav… (écrit prise1_ilan.wav…)
import sys, glob, os, torch, soundfile as sf
from chatterbox.vc import ChatterboxVC
from chatterbox.models.s3gen import S3Gen
torch.set_num_threads(4)
pt = glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--ResembleAI--chatterbox/snapshots/*/s3gen.pt"))[0]
s3 = S3Gen(); s3.load_state_dict(torch.load(pt, map_location="cpu", weights_only=True), strict=False); s3.eval()
vc = ChatterboxVC(s3, "cpu"); vc.set_target_voice(sys.argv[1])
for p in sys.argv[2:]:
    w = vc.generate(p); sf.write(p[:-4] + "_ilan.wav", w.squeeze(0).numpy(), vc.sr); print(p, round(w.shape[-1] / vc.sr, 2), flush=True)
