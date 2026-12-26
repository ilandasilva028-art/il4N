import sys,torch,soundfile as sf,librosa,numpy as np
from transformers import AutoModelForCTC,Wav2Vec2Processor
n='Cnam-LMSSC/wav2vec2-french-phonemizer'; pr=Wav2Vec2Processor.from_pretrained(n,local_files_only=True); m=AutoModelForCTC.from_pretrained(n,local_files_only=True).eval(); torch.set_num_threads(2)
for a in sys.argv[1:]:
    f,*c=a.split('@'); y,_=librosa.load(f,sr=16000)
    if c: b,e=map(float,c[0].split('-')); y=y[int(b*16000):int(e*16000)]
    with torch.no_grad(): i=m(pr(y,sampling_rate=16000,return_tensors='pt').input_values).logits.argmax(-1)
    print(a.split('/')[-1],pr.batch_decode(i)[0])
