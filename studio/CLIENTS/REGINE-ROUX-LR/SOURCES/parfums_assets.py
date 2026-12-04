# Décors « parfums » : fond sombre doré, plinthe crème, reflets des flacons
from PIL import Image
import numpy as np, glob, os
D='ORIGINAUX/parfums'
for f in glob.glob(D+'/detoure_*.png'):
    im=Image.open(f).convert('RGBA'); w,h=im.size
    # liseré blanc : on rogne 2 px du contour (fond sombre)
    from PIL import ImageFilter
    al=im.getchannel('A').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(0.8)); im.putalpha(al)
    rh=int(h*0.30); gap=2
    out=Image.new('RGBA',(w,h+gap+rh),(0,0,0,0)); out.paste(im,(0,0))
    fl=im.transpose(Image.FLIP_TOP_BOTTOM).crop((0,0,w,rh))
    a=np.asarray(fl).astype(float); fade=np.linspace(0.30,0,rh)[:,None]
    a[...,3]*=fade; out.alpha_composite(Image.fromarray(a.astype('uint8')),(0,h+gap))
    out.save(f.replace('detoure_','reflet_'))
open('fond_elixir.svg','w').write('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 154 216" preserveAspectRatio="none">
<defs><radialGradient id="g" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="#4a3523"/><stop offset=".45" stop-color="#2a1d13"/><stop offset="1" stop-color="#110b07"/></radialGradient>
<linearGradient id="r" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e7cf8a" stop-opacity=".16"/><stop offset="1" stop-color="#e7cf8a" stop-opacity="0"/></linearGradient></defs>
<rect width="154" height="216" fill="url(#g)"/>
<path d="M95,0 L125,0 L60,140 L38,140Z" fill="url(#r)"/><path d="M130,0 L146,0 L92,130 L80,130Z" fill="url(#r)"/>
</svg>''')
# plinthe : dessus elliptique crème + liseré or
open('plinthe.svg','w').write('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 154 100" preserveAspectRatio="none">
<defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7efe1"/><stop offset=".35" stop-color="#efe3cc"/><stop offset="1" stop-color="#e3d2b1"/></linearGradient>
<linearGradient id="o" x1="0" x2="1"><stop offset="0" stop-color="#9c7a2e"/><stop offset=".5" stop-color="#e7cf8a"/><stop offset="1" stop-color="#9c7a2e"/></linearGradient></defs>
<path d="M0,14 Q77,-2 154,14 L154,100 L0,100Z" fill="url(#p)"/>
<path d="M0,14 Q77,-2 154,14" fill="none" stroke="url(#o)" stroke-width=".7"/>
</svg>''')
# flocon doré (recoloration du flocon blanc)
s=open('flocon_blanc.svg').read()
import re
open('flocon_or.svg','w').write(re.sub(r'#(?:fff|ffffff|FFFFFF|f6f9f4)\b','#c9a24a',s))
print(open('flocon_or.svg').read()[-120:])
