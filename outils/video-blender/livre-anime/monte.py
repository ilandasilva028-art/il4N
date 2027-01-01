import json,sys,os,subprocess,math,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; T=json.load(open('temps.json')); D=json.load(open('duree.json')); r=json.load(open('reperes.json'))
F=ImageFont.truetype('f/bold.ttf',92); F2=ImageFont.truetype('f/bold.ttf',32)
GR=[];i=0
for g in ['Vous payez','encore votre','site mille','euros ?','Moi,','je vous','propose ça.','Votre boutique,','vos produits,','vos prix.','Un bouton','pour vous','appeler.','Votre site','vitrine,','deux cent','quatre-vingt-dix','euros.','Je vous fais','un exemple','gratuit.','Écrivez-moi','en privé.']:
    w=g.split(' '); mots=[x for x in w if x!='?']; GR.append((w,[T[i+min(k,len(mots)-1)][1] for k in range(len(w))])); i+=len(mots)
assert i==len(T),(i,len(T))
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
    o=base(t); d=ImageDraw.Draw(o); g=GR[0]
    for x in GR[1:]:
        if t>=x[1][0]-.05: g=x
    act=max([n for n,q in enumerate(g[1]) if t>=q-.03] or [0]); cx=490; w=d.textlength(' '.join(g[0]),font=F); d.rounded_rectangle((cx-w/2-30,196,cx+w/2+30,312),16,fill=(17,16,24)); x=cx-w/2
    for n,mo in enumerate(g[0]): d.text((x,252),mo,font=F,anchor='lm',fill=(255,210,94) if n==act else (255,255,255)); x+=d.textlength(mo+' ',font=F)
    s='exemple, commerce imaginaire  ·  voix générée par IA'; d.text((cx,170),s,font=F2,anchor='mm',fill=(255,255,255),stroke_width=4,stroke_fill=(17,16,24))
    if t>T[-3][1]-.1:
        u=ez((t-T[-3][1]+.1)/.25); y=int(1408+60*(1-u)); s='Écrivez-moi en privé'; w=d.textlength(s,font=F)*.72; F3=ImageFont.truetype('f/bold.ttf',66); d.rounded_rectangle((cx+50-w/2-46,y-66,cx+50+w/2+46,y+66),66,fill=(255,210,94)); d.text((cx+50,y-2),s,font=F3,anchor='mm',fill=(17,16,24))
    return o
if __name__=='__main__':
    if len(sys.argv)>2: o=[im(float(k)).resize((324,576)) for k in sys.argv[2].split(',')]; p=Image.new('RGB',(324*len(o),576)); [p.paste(q,(324*n,0)) for n,q in enumerate(o)]; p.save(sys.argv[1]); sys.exit()
    q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-i','mix.wav','-vf','fps=60','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for k in range(int(D*30)): q.stdin.write(im(k/30).tobytes())
    q.stdin.close(); q.wait()
