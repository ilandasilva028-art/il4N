import torch,time,soundfile as sf,json
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(4)
T=' '.join(p['texte'] for p in json.load(open('narration.json')))
m=Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign",device_map="cpu",dtype=torch.bfloat16)
V={'cine':"Native French male narrator, about 45, deep warm resonant chest voice, cinematic storytelling, close to the microphone. Restrained emotion, tension that builds slowly, meaningful pauses between sentences, the last words almost whispered. Metropolitan French accent.",
'conteur':"Native French male storyteller, about 28, natural and lively like a popular short video narrator, warm slightly raspy voice, dynamic intonation, sincere emotion, clear diction, energetic start then more fragile at the end. Metropolitan French accent.",
'femme':"Native French female narrator, about 35, soft low slightly husky voice, intimate documentary narration, moving and sincere, gentle pauses. Metropolitan French accent."}
for k,s in [('cine',1),('conteur',1),('femme',1),('cine',2),('conteur',2)]:
    t=time.time();torch.manual_seed(s);w,sr=m.generate_voice_design(text=T,language='French',instruct=V[k],max_new_tokens=300);sf.write(f'qwen-{k}-{s}.wav',w[0],sr);print(k,s,round(len(w[0])/sr,1),'s en',round(time.time()-t),flush=True)
