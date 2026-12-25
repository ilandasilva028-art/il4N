import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
import os;HQ=os.path.join(os.path.dirname(os.path.abspath(__file__)),'photos')+'/'
def lire(n,W=None,H=None,x=0,y=0,l=1):
    """recadre : x,y = coin (0-1), l = largeur prise (0-1), au ratio W/H"""
    im=cv2.imread(n if '/' in n else HQ+n).astype(np.float32)/255
    if W is None: return im
    h,w=im.shape[:2];cw=int(w*l);ch=int(cw*H/W);X=int(x*w);Y=int(min(y*h,h-ch));assert ch<=h and X+cw<=w,(cw,ch,w,h)
    return cv2.resize(im[Y:Y+ch,X:X+cw],(W,H),interpolation=cv2.INTER_AREA if cw>W else cv2.INTER_CUBIC)
c=lambda s:np.array([int(s[i:i+2],16)/255 for i in (5,3,1)],np.float32)
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def bruit(W,H,g,seed=1): 
    n=cv2.resize(np.random.RandomState(seed).randn(max(3,int(H/g)),max(3,int(W/g))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);return n/n.std()
def texte(W,H,lignes,ttf):
    """lignes=[(txt,x,y_base,largeur)] : corps calculé pour la largeur"""
    im=Image.new('L',(W,H));d=ImageDraw.Draw(im)
    for t,x,y,larg in lignes:
        f=ImageFont.truetype(ttf,1000);b=f.getbbox(t,anchor='ls');f=ImageFont.truetype(ttf,int(1000*larg/(b[2]-b[0])));b=f.getbbox(t,anchor='ls');d.text((x-b[0],y),t,255,font=f,anchor='ls')
    return np.asarray(im).astype(np.float32)/255
mix=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
ecran=lambda a,b:1-(1-a)*(1-np.clip(b,0,1))
rampe=lambda v,a,b:np.clip((v-a)/(b-a),0,1)
def sauve(n,im,W,H,seed=9): 
    im=im+np.random.RandomState(seed).randn(H,W,1).astype(np.float32)*.018
    cv2.imwrite(n,(np.clip(im,0,1)*255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
