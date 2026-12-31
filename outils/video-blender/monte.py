# Images Blender 30 i/s -> 1080x1920 60 i/s + sous-titres mot à mot. python monte.py final.mp4 [t1,t2,... = images d'essai]
import sys,json,glob,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; F=ImageFont.truetype('texte-600.ttf',74); F2=ImageFont.truetype('texte-600.ttf',46); T=json.load(open('temps.json'))
G=[(0,[0,1,2],[3,4]),(1,[0],None),(1,[1,2,3,4],None),(2,[0,1],None),(2,[2,3],None),(2,[4,5],None),(3,[0,1,2,3],None),(4,[0,1],None),(4,[2,3,4],None),(4,[5,6],None),(5,[0,1,2,3],None)]
TX={(0,4):'chapeau ?',(1,4):'trop.',(3,3):'garde !',(4,0):'Un',(4,6):'€',(5,0):'Écrivez',(5,3):'privé'}
L=[]
for p,a,b in G: ix=a+(b or []); L.append((p,a,b,T[p][ix[0]][1]-.04,T[p][ix[-1]][2]))
def groupe(t):
    r=None
    for g in L:
        if t>=g[3] or g is L[0]: r=g
    return r
def mot(p,i): return TX.get((p,i),T[p][i][0])
C={}
def bande(p,a,b,act,fin):
    k=(p,a[0],act,fin)
    if k in C: return C[k]
    im=Image.new('RGBA',(W,300),(0,0,0,0)); d=ImageDraw.Draw(im); li=[a]+([b] if b else []); h=len(li)*92+36; larg=[]
    for l in li:
        w=0
        for n,i in enumerate(l): w+=d.textlength(('' if n==0 or mot(p,i).startswith('-') else ' ')+mot(p,i),font=F)
        larg.append(w)
    m=max(larg)+76; cx=W/2-20; d.rounded_rectangle((cx-m/2,0,cx+m/2,h),26,fill=(20,24,58,238)); y=14
    for l,w in zip(li,larg):
        x=cx-w/2
        for n,i in enumerate(l):
            s=('' if n==0 or mot(p,i).startswith('-') else ' ')+mot(p,i); d.text((x,y),s,font=F,fill=(255,203,82) if i==act else (255,247,230)); x+=d.textlength(s,font=F)
        y+=92
    C[k]=im; return im
def dispo(f):
    try: return Image.open(f'img/a_{f:03d}.jpg')
    except FileNotFoundError:
        S=sorted(int(x[-7:-4]) for x in glob.glob('img/a_*.jpg')); return Image.open(f'img/a_{min(S,key=lambda s:abs(s-f)):03d}.jpg')
cache=[None,None]
def image(t):
    f=min(395,int(t*30+1e-6))
    if cache[0]!=f: cache[:]=[f,dispo(f).convert('RGB').resize((W,H),Image.LANCZOS)]
    im=cache[1].copy(); p,a,b,t0,t1=groupe(t); act=None
    for i in a+(b or []):
        if t>=T[p][i][1]-.02: act=i
    if t>t1+.12: act=None
    o=bande(p,tuple(a),b,act,p==5 and t>11.6); s=1 if t0<=.1 else 1+.10*max(0,1-(t-t0)/.12)
    if s>1.001: o=o.resize((int(W*s),int(300*s)),Image.BILINEAR)
    im.paste(o,(int((W-o.width)/2),int(196-(s-1)*110)),o)
    if p==5 and t>11.6:
        d=ImageDraw.Draw(im); w=d.textlength('il4n.fr',font=F2); cx=W/2-6; d.rounded_rectangle((cx-w/2-30,1196,cx+w/2+30,1270),24,fill=(20,24,58)); d.text((cx-w/2,1201),'il4n.fr',font=F2,fill=(255,203,82))
    return im
if __name__=='__main__':
    if len(sys.argv)>2:
        for t in sys.argv[2].split(','): image(float(t)).save(f't/s_{float(t):05.2f}.png')
        sys.exit()
    N=792; q=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','60','-i','-','-i','mix.wav','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[1]],stdin=subprocess.PIPE)
    for i in range(N): q.stdin.write(image(i/60).tobytes())
    q.stdin.close(); q.wait()
