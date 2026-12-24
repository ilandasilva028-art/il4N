import torch,sys,time,soundfile as sf,json
torch.set_num_threads(4)
from voxcpm import VoxCPM
m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu');sr=m.tts_model.sample_rate
T=' '.join(p['texte'] for p in json.load(open('narration.json')))
V={'cine':'A French man in his forties, deep warm chest voice, cinematic movie trailer narrator, intense, dramatic pauses, close microphone',
'conteur':'A young French man, natural expressive storyteller, emotional, captivating, slight tension in the voice, studio quality',
'femme':'A French woman in her thirties, soft husky intimate voice, moving documentary narrator, emotional, close microphone'}
for k,s in [('cine',1),('conteur',1),('femme',1),('cine',2),('conteur',2)]:
    t=time.time();torch.manual_seed(s);w=m.generate(text=f'({V[k]}){T}',cfg_value=2.0,inference_timesteps=10);sf.write(f'vox-{k}-{s}.wav',w,sr);print(k,s,round(len(w)/sr,1),'s en',round(time.time()-t),flush=True)
