from PIL import Image,ImageDraw,ImageFont
import numpy as np
FW,FH=64,112;Z=12
M=Image.new('L',(FW*Z,FH*Z),255); d=ImageDraw.Draw(M); cx,cy=FW*Z/2,FH*Z*.50; bw,bh=57*Z,17*Z; d.rounded_rectangle((cx-bw/2,cy-bh/2,cx+bw/2,cy+bh/2),bh/2,fill=0)
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',int(9.3*Z)); d.text((cx-20.5*Z,cy),'fleuriste',font=f,fill=255,anchor='lm'); q=5.6*Z; gx,gy=cx+21.3*Z,cy-.6*Z; d.ellipse((gx-3.3*Z,gy-3.3*Z,gx+3.3*Z,gy+3.3*Z),outline=255,width=int(1.35*Z)); d.line((gx+2.4*Z,gy+2.4*Z,gx+5.0*Z,gy+5.0*Z),fill=255,width=int(1.6*Z)); np.save('/tmp/claude-0/s/895820969657/scratchpad/id/m.npy',np.array(M))
