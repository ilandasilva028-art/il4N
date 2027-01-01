import json,sys,os,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1080,1920; T=json.load(open('temps.json')); D=json.load(open('duree.json')); r=json.load(open('reperes.json'))
F=ImageFont.truetype('f/bold.ttf',92); F2=ImageFont.truetype('f/bold.ttf',32)
# sous-titres : (texte montré, mots dits couverts par chaque mot montré, fort)
GR=[];i=0
for g,n,fort in [('Vous payez encore',(1,1,1),0),('votre site',(1,1),0),('1 000 € ?',(2,),1),('Moi, je vous propose',(1,1,1,1),0),('ça.',(1,),1),('Votre boutique,',(1,1),0),('vos produits,',(1,1),0),('vos prix.',(1,1),0),('Un bouton',(1,1),0),('pour vous appeler.',(1,1,1),0),('Votre site vitrine,',(1,1,1),0),('290 €',(4,),1),('Je vous fais',(1,1,1),0),('un exemple',(1,1),0),('gratuit.',(1,),1),('',(1,1,1),0)]:
    w=[g] if fort else g.split(' '); d=[]
    for k in n: d.append(T[i][1]); i+=k
    GR.append((w,d,fort))
assert i==len(T),(i,len(T))
@lru_cache(None)
def mot(txt,px,col):
    f=ImageFont.truetype('f/bold.ttf',px); w=int(f.getlength(txt))+80; h=int(px*1.7); o=Image.new('RGBA',(w,h)); ImageDraw.Draw(o).text((40,h//2),txt,font=f,anchor='lm',fill=(0,0,0,150),stroke_width=int(px*.10),stroke_fill=(0,0,0,150)); o=o.filter(ImageFilter.GaussianBlur(9)); ImageDraw.Draw(o).text((40,h//2),txt,font=f,anchor='lm',fill=col,stroke_width=int(px*.085),stroke_fill=(17,16,24)); return o
def sous(o,t):
    g=GR[0]
    for x in GR[1:]:
        if t>=x[1][0]-.05: g=x
    w,d,fort=g
    if not w[0]: return
    px=150 if fort else 112; L=lambda p:ImageFont.truetype('f/bold.ttf',p).getlength(' '.join(w))
    while L(px)>850: px-=2
    f=ImageFont.truetype('f/bold.ttf',px); act=max([n for n,q in enumerate(d) if t>=q-.03] or [0]); x=540-L(px)/2; q=t-d[0]+.05; z=1+.13*math.exp(-q*16)*math.cos(q*26) if g is not GR[0] else 1
    c=Image.new('RGBA',(W,300)); 
    for n,m in enumerate(w): k=mot(m,px,(255,210,94) if n==act or fort else (255,255,255)); c.alpha_composite(k,(int(x)-40,150-k.height//2)); x+=f.getlength(m+' ')
    if abs(z-1)>.002: r=c.resize((int(W*z),int(300*z)),Image.BICUBIC); c=Image.new('RGBA',(W,300)); ox,oy=int(540*(1-z)),int(150*(1-z)); c.paste(r,(ox,oy)) 
    p=o.convert('RGBA'); p.alpha_composite(c,(0,228-150)); o.paste(p.convert('RGB'))
C=np.float32([[x*W,y*H] for x,y in json.load(open('coins.json'))])
def px(x,y): q=cv2.perspectiveTransform(np.float32([[[x,y]]]),cv2.getPerspectiveTransform(np.float32([[0,0],[1400,0],[1400,3000],[0,3000]]),C))[0,0]; return q
def src(k): return k if k<=232 else 232 if k<283 else min(k,331)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
cache={}
def lit(k):
    if k not in cache: cache.clear(); cache[k]=cv2.resize(cv2.imread(f'img/p_{k:03d}.png'),(W,H),interpolation=cv2.INTER_LANCZOS4)
    return cache[k].copy()
x0,y0=px(60,1380); x1,y1=px(1340,1600); tap=r['tap']
def base(t):
    f=lit(src(int(t*30)))
    if r['pl']+1.0<t<r['deux']-.10:   # bouton pressé : se creuse, puis une onde
        x=t-tap; p=Image.fromarray(f[...,::-1]); d=ImageDraw.Draw(p,'RGBA'); ray=int((y1-y0)*.19)
        if x>-.08:
            e=.06*math.exp(-((x-.02)/.06)**2)-.05*math.exp(-((x-.16)/.07)**2); mx,my,lw,lh=(x0+x1)/2,(y0+y1)/2,(x1-x0)/2*(1-e),(y1-y0)/2*(1-e)
            on=x>.05; col=(255,210,94,255) if on else (31,77,58,255); tx='Ça sonne…' if on else 'Appeler la boutique'
            d.rounded_rectangle((x0-3,y0-3,x1+3,y1+3),ray,fill=(246,239,226,255)); d.rounded_rectangle((mx-lw,my-lh,mx+lw,my+lh),ray,fill=col); d.text((mx,my-1),tx,font=ImageFont.truetype('f/bold.ttf',int((54 if on else 46)*(1-e))),anchor='mm',fill=(17,16,24) if on else (246,239,226))
            for q0 in (.05,.62,1.19):
                q=(x-q0)/.55
                if 0<q<1: g=70*(1-(1-q)**2); d.rounded_rectangle((x0-g,y0-g,x1+g,y1+g),ray+g,outline=(255,210,94,int(235*(1-q))),width=max(3,int(13*(1-q))))
        f=np.array(p)[...,::-1].copy()
        for q0 in (.08,.65,1.22):
            q=x-q0
            if 0<q<.34: an=.8*math.sin(q*75)*math.sin(math.pi*q/.34); f=cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H*.55),an,1.012),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    z=1+.03*ez((t-r['deux']-1.2)/2.6)+.03*ez((t-r['pl']-1.0)/1.6)*(1-ez((t-r['deux']+.1)/.2))
    if z>1.0005: f=cv2.warpAffine(f,np.float32([[z,0,(1-z)*.5*W],[0,z,(1-z)*.52*H]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    u=0*ez((t-r['deux']-.35)/.5)
    if u>.3: f=cv2.warpAffine(f,np.float32([[1,0,0],[0,1,-u]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    return Image.fromarray(f[...,::-1])
def im(t):
    o=base(t); sous(o,t); d=ImageDraw.Draw(o); cx=490
    if t>T[-3][1]-.1:
        u=ez((t-T[-3][1]+.1)/.25); y=int(1408+60*(1-u)); s='Écrivez-moi en privé'; w=d.textlength(s,font=F)*.72; F3=ImageFont.truetype('f/bold.ttf',66); d.rounded_rectangle((cx+50-w/2-46,y-66,cx+50+w/2+46,y+66),66,fill=(255,210,94)); d.text((cx+50,y-2),s,font=F3,anchor='mm',fill=(17,16,24))
    return o
if __name__=='__main__':
    if len(sys.argv)>2: o=[im(float(k)).resize((324,576)) for k in sys.argv[2].split(',')]; p=Image.new('RGB',(324*len(o),576)); [p.paste(q,(324*n,0)) for n,q in enumerate(o)]; p.save(sys.argv[1]); sys.exit()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-vf','fps=60','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(int(D*30)): q.stdin.write(im(k/30).tobytes())
    q.stdin.close(); q.wait()
