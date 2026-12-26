"""Essai du moteur MOSS-TTS Local v1.5 (Apache-2.0, 0 €, 48 kHz) avec la voix de référence officielle.
/home/user/vox-env/bin/python moteur/voix-moss.py videos/NN[,videos/MM] [graines…] → <dossier>/.prises/moss-*.wav (lancer seul)"""
import os,sys,json,time,torch,soundfile as sf
torch.set_num_threads(4)
from transformers import AutoModel,AutoProcessor
M='OpenMOSS-Team/MOSS-TTS-Local-Transformer-v1.5';R=os.path.abspath(os.path.join(os.path.dirname(__file__),'../narrateurs/voix-femme-ref.wav'))
p=AutoProcessor.from_pretrained(M,trust_remote_code=True);m=AutoModel.from_pretrained(M,trust_remote_code=True,attn_implementation='sdpa',torch_dtype=torch.bfloat16).eval();print('chargé',flush=True)
for g in [int(a) for a in sys.argv[2:]] or [1]:
    for d in sys.argv[1].split(','):
        T=' [pause 0.5s] '.join(x['texte'] for x in json.load(open(f'{d}/narration.json')));t=time.time();torch.manual_seed(g)
        b=p([[p.build_user_message(text=T,reference=[R],language='French')]],mode='generation')
        with torch.no_grad():o=m.generate(input_ids=b['input_ids'],attention_mask=b['attention_mask'],max_new_tokens=450,do_sample=True,audio_temperature=1.7,audio_top_p=.8,audio_top_k=25,audio_repetition_penalty=1.0)
        a=p.decode(o)[0].audio_codes_list[0].float().cpu();a=a.mean(0) if a.ndim>1 else a;os.makedirs(f'{d}/.prises',exist_ok=True);f=f'{d}/.prises/moss-{g}.wav';sf.write(f,a.numpy(),p.model_config.sampling_rate);print(f,round(len(a)/p.model_config.sampling_rate,1),'s en',round(time.time()-t),flush=True)
