# Grafik für Ober- und Unterseite des Snowboards (Yeti-Gesicht, Berge, Schriftzug)
import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont
W,H=256,1024; A=lambda s:ImageFont.truetype('/home/claude/work/fonts/Anton.ttf',s)
def berg(d,y,c,sd,a):
    r=np.random.default_rng(sd); P=[(0,H)]+[(x,y+a*r.uniform(-1,1)) for x in range(0,W+1,28)]+[(W,H)]; d.polygon(P,fill=c)
def dreh(im,t,f,c,y,w=90): q=Image.new('RGBA',(900,200),(0,0,0,0)); e=ImageDraw.Draw(q); e.text((450,100),t,font=f,fill=c,anchor='mm'); q=q.rotate(w,expand=True); im.paste(q,(W//2-q.width//2,y-q.height//2),q)
im=Image.new('RGB',(W,H),(20,42,86)); d=ImageDraw.Draw(im)
for y in range(H): k=y/H; d.line((0,y,W,y),fill=(int(18+90*k),int(40+110*k),int(92+110*k)))
r=np.random.default_rng(2); [d.ellipse((x-2,y-2,x+2,y+2),fill=(230,240,255)) for x,y in zip(r.integers(0,W,70),r.integers(0,H,70))]; d.ellipse((150,120,210,180),fill=(250,246,220))
berg(d,560,(92,140,190),1,46); berg(d,690,(160,196,226),2,40); berg(d,830,(236,243,250),3,26); dreh(im,'FROSTNASE',A(150),(236,70,40),400)
# Yeti-Gesicht am Tail
d.ellipse((58,848,198,1000),fill=(245,248,252)); d.ellipse((78,880,178,980),fill=(96,132,168)); [d.ellipse((x-15,896,x+15,926),fill=(255,255,255)) or d.ellipse((x-6,904,x+6,918),fill=(10,14,20)) for x in(108,148)]; d.ellipse((112,922,144,948),fill=(222,50,40)); d.arc((100,930,156,968),20,160,fill=(10,14,20),width=5)
im.save('out/brett_o.png')
im=Image.new('RGB',(W,H),(238,86,28)); d=ImageDraw.Draw(im)
for i in range(-8,24): d.polygon([(0,i*90),(W,i*90-150),(W,i*90-110),(0,i*90+40)],fill=(250,170,40) if i%2 else (206,48,24))
d.rectangle((0,250,W,770),fill=(18,26,44)); dreh(im,'YETI',A(180),(250,250,250),510); im.transpose(0).save('out/brett_u.png')
cv2.imwrite('s.jpg',np.hstack([cv2.imread('out/brett_o.png'),cv2.imread('out/brett_u.png')]))
