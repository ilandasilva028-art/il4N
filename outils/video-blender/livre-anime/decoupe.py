import cv2,numpy as np
for n,o in(('2393','clem'),('1269879','poire'),('1834639','pomme')):
    a=cv2.imread(f'ph/{n}.jpg'); s=900/max(a.shape[:2]); a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]
    hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); m=((hsv[...,1]>70)|(hsv[...,2]<95)).astype(np.uint8)
    m=m if o!='pomme' else ((hsv[...,1]>105)|((hsv[...,2]<120)&(hsv[...,1]>40))).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3)))
    c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); k=np.zeros((h,w),np.uint8); cv2.drawContours(k,[c],-1,255,-1); k=cv2.erode(k,np.ones((3,3))); k=cv2.GaussianBlur(k,(3,3),0)
    x,y,ww,hh=cv2.boundingRect(c); cv2.imwrite(f't/{o}.png',np.dstack([a,k])[y:y+hh,x:x+ww]); print(o,ww,hh)
a=cv2.imread('ph/1834639.jpg'); a=cv2.resize(a,(900,900),interpolation=cv2.INTER_AREA); h,w=900,900
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); s=((hsv[...,1]>90)).astype(np.uint8); ys,xs=np.where(s); print(xs.min(),xs.max(),ys.min(),ys.max())
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8); m[(hsv[...,1]<22)&(hsv[...,2]>200)]=cv2.GC_BGD; m[s>0]=cv2.GC_PR_FGD; m[(hsv[...,1]>150)]=cv2.GC_FGD
cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8)
c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(c,key=cv2.contourArea); k=np.zeros((h,w),np.uint8); cv2.drawContours(k,[c],-1,255,-1); k=cv2.medianBlur(k,7); k=cv2.erode(k,np.ones((3,3))); k=cv2.GaussianBlur(k,(3,3),0); x,y,ww,hh=cv2.boundingRect(c); cv2.imwrite('t/pomme.png',np.dstack([a,k])[y:y+hh,x:x+ww])
