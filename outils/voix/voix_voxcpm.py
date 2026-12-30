# voix_voxcpm.py LISTE sortie [graine] [pas] [cfg] : VoxCPM2 (OpenBMB, Apache-2.0, 48 kHz). LISTE : « nom|consigne|référence.wav ou vide|texte ».
# /home/user/vox-env/bin/python outils/voix/voix_voxcpm.py LISTE dossier/nom …   Les fichiers sortent en nom_ligne.wav. La consigne décrit la voix, elle n'est pas lue.
import sys, time, torch, soundfile as sf
torch.set_num_threads(4); import voxcpm.model.voxcpm2 as v2; v2.pick_runtime_dtype = lambda d, t: 'float32'; from voxcpm import VoxCPM   # float32 : bien plus rapide sur ce processeur
a = sys.argv; t = time.time(); m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu'); print('chargé', round(time.time() - t), 's', flush=True)
for i, l in enumerate(x.rstrip('\n').split('|') for x in open(a[1]) if x.strip()):
    n, c, r, x = l; torch.manual_seed((int(a[3]) if len(a) > 3 else 1) + i); t = time.time()
    y = m.generate(text=(f'({c})' if c else '') + x, reference_wav_path=r or None, inference_timesteps=int(a[4]) if len(a) > 4 else 10, cfg_value=float(a[5]) if len(a) > 5 else 2.0)
    s = m.tts_model.sample_rate; sf.write(f'{a[2]}_{n}.wav', y, s); print(n, round(len(y) / s, 1), 's de voix en', round(time.time() - t), 's', s, 'Hz', flush=True)
print('FINI')
