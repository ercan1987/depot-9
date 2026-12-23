# Schilder, Wandbilder und Fratzen des Parks (eigene Entwürfe)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, cv2, math, os
F='/home/claude/work/fonts/'; f=lambda n,s:ImageFont.truetype(F+n,s); A='Anton.ttf'; M='Marker.ttf'; B='BarlowB.ttf'; rng=np.random.default_rng(5)
def noise(h,w,o0,oc,seed):
    r=np.random.default_rng(seed); a=np.zeros((h,w))
    for o in range(oc): k=o0*2**o; a+=cv2.resize(r.random((max(2,k*h//w)+2,k+2)),(w,h),interpolation=cv2.INTER_CUBIC)/1.7**o
    return (a-a.min())/(a.max()-a.min())
def alt(im,seed,loss=.5):
    a=np.asarray(im).astype(float); h,w=a.shape[:2]; n=noise(h,w,16,6,seed); a[...,:3]*=(.74+.36*noise(h,w,4,4,seed+1))[...,None]; k=np.clip((n-(.80-loss*.2))/.03,0,1); a[...,3]*=1-k; return Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA')
def out(n,im,seed=1,loss=.25): alt(im,seed,loss).save(f'decal/{n}.png')
def txt(d,xy,s,fo,c,o=0,oc=(0,0,0),anchor='mm'): d.text(xy,s,font=fo,fill=c,stroke_width=o,stroke_fill=oc,anchor=anchor)
CR,RO,GE,TU,DU=(236,220,184,255),(184,28,22,255),(240,164,38,255),(24,124,128,255),(28,20,30,255)
def schild(n,s,w,h,bg,fg,seed,fo=A,sz=None,sub=None,birnen=True):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((3,3,w-4,h-4),h//7,fill=bg,outline=CR,width=max(5,h//26)); sz=sz or int(h*.58)
    while f(fo,sz).getlength(s)>w*.84: sz-=2
    y=h*.5 if not sub else h*.42; txt(d,(w/2+4,y+4),s,f(fo,sz),(0,0,0,150)); txt(d,(w/2,y),s,f(fo,sz),fg,3,DU)
    if sub: txt(d,(w/2,h*.80),sub,f(B,int(h*.14)),CR)
    if birnen:
        m=h//13; k=max(6,w//52)
        for i in range(k+1):
            for yy in(m,h-m): x=m+(w-2*m)*i/k; d.ellipse((x-5,yy-5,x+5,yy+5),fill=(255,236,170,255))
    out(n,im,seed)
schild('s_park','FUNKELTAL',1536,320,RO,GE,3,sub='D E R   F R E I Z E I T P A R K   ·   S E I T   1 9 6 8'); schild('s_geist','GEISTERBAHN',1024,240,(40,16,58,255),(150,240,90,255),5); schild('s_auto','AUTOSCOOTER',1024,200,TU,GE,7); schild('s_bahn','DONNERPFEIL',1024,240,(22,44,110,255),GE,79,sub='A C H T E R B A H N')
schild('s_schiess','SCHIESSBUDE',768,170,RO,CR,11); schild('s_lose','LOSE  LOSE  LOSE',768,170,GE,RO,13); schild('s_zucker','ZUCKERWATTE',768,170,(206,84,128,255),CR,15); schild('s_pommes','POMMES & WURST',768,170,TU,CR,17); schild('s_kasse','KASSE',420,150,RO,CR,19); schild('s_rutsche','WASSERTURM',768,200,(20,84,150,255),CR,21,sub='Rutschen auf eigene Gefahr'); schild('s_rad','WUNDERRAD',640,180,GE,RO,23); schild('s_schiff','SEETEUFEL',640,180,DU,GE,25); schild('s_zu','GESCHLOSSEN',512,140,(226,214,190,255),RO,27,birnen=False)
# Messlatte
im=Image.new('RGBA',(256,512),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((4,4,251,507),16,fill=CR,outline=RO,width=9); txt(d,(128,60),'SO GROSS',f(A,40),RO); txt(d,(128,104),'MUSST DU SEIN',f(B,28),DU); d.line((30,170,226,170),fill=RO,width=10); d.polygon([(226,150),(226,190),(196,170)],fill=RO)
d.ellipse((96,186,160,250),fill=GE,outline=DU,width=5); d.rounded_rectangle((86,250,170,380),24,fill=TU,outline=DU,width=5); d.rectangle((96,378,122,452),fill=DU); d.rectangle((134,378,160,452),fill=DU); d.arc((108,204,148,236),20,160,fill=DU,width=5); d.ellipse((110,208,118,216),fill=DU); d.ellipse((138,208,146,216),fill=DU); txt(d,(128,482),'1,40 m',f(A,40),DU); out('messlatte',im,31)
# Teufelsfratze über dem Geisterbahn-Eingang (Maul bleibt offen)
W,H=1400,1000; S=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(S); cx=W/2
def P(a,**k): d.polygon(a,**k)
P([(150,1000),(90,640),(150,330),(330,130),(560,60),(840,60),(1070,130),(1250,330),(1310,640),(1250,1000)],fill=(118,24,30,255),outline=DU)
for s in(-1,1):
    X=lambda x:cx+s*x
    P([(X(330),170),(X(480),30),(X(690),0),(X(610),110),(X(560),300),(X(470),260)],fill=(226,206,160,255),outline=DU); P([(X(500),60),(X(620),30),(X(560),130),(X(500),200)],fill=(180,150,100,255))
    P([(X(70),360),(X(200),230),(X(430),250),(X(520),380),(X(420),480),(X(180),480)],fill=DU); P([(X(110),380),(X(220),290),(X(400),300),(X(460),380),(X(380),445),(X(200),445)],fill=(246,196,40,255)); d.ellipse((X(270)-60,310,X(270)+60,450),fill=(200,40,16,255)); d.ellipse((X(270)-18,320,X(270)+18,440),fill=DU)
    P([(X(60),330),(X(260),170),(X(540),220),(X(560),300),(X(270),245),(X(90),400)],fill=(74,12,20,255),outline=DU)
    d.ellipse((X(75)-34,520,X(75)+34,570),fill=DU)
P([(cx-150,560),(cx,430),(cx+150,560),(cx+90,610),(cx-90,610)],fill=(150,38,38,255),outline=DU); d.ellipse((cx-105,525,cx-45,580),fill=DU); d.ellipse((cx+45,525,cx+105,580),fill=DU)
P([(230,1000),(250,760),(420,660),(980,660),(1150,760),(1170,1000)],fill=(20,8,14,255))
for i in range(9):
    x=290+i*92; l=110 if i in(1,7) else 66; y=700 if 1<i<7 else 730; P([(x,y-30),(x+84,y-30),(x+42,y+l)],fill=(238,226,190,255),outline=DU)
for k in range(6): d.arc((180+k*22,560+k*26,430,900),150,240,fill=(74,12,20,255),width=7); d.arc((W-430,560+k*26,W-180-k*22,900),300,30,fill=(74,12,20,255),width=7)
out('fratze',S.resize((1050,750),Image.LANCZOS),41,.15)
# Gespenster-Schablone, Skelett, Augen (UV-Farbe)
im=Image.new('RGBA',(384,512),(0,0,0,0)); d=ImageDraw.Draw(im); g=(168,255,120,255); d.pieslice((50,30,334,360),180,360,fill=g); d.rectangle((50,190,334,420),fill=g)
for i in range(4): d.pieslice((50+i*71,380,121+i*71,470),0,180,fill=g)
for x in(140,244): d.ellipse((x-26,150,x+26,220),fill=DU)
d.ellipse((160,250,224,330),fill=DU); out('geist',im.filter(ImageFilter.GaussianBlur(1)),43,.5)
im=Image.new('RGBA',(1024,256),(0,0,0,0)); d=ImageDraw.Draw(im)
for k in range(9):
    x,y=70+k*112+rng.integers(-20,20),rng.integers(60,196); r=rng.integers(24,46); c=[(255,60,160,255),(120,255,90,255),(70,200,255,255)][k%3]; P2=[(x-r*1.5,y),(x,y-r),(x+r*1.5,y),(x,y+r)]; d.polygon(P2,fill=c); d.ellipse((x-r*.55,y-r*.55,x+r*.55,y+r*.55),fill=DU)
out('augen',im,45,.2)
# Graffiti (eigene Wörter)
def graf(n,s,c1,c2,seed,w=1024,h=400):
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); fo=f(M,int(h*.56)); x=60
    while sum(fo.getlength(c)*.86 for c in s)>w-170: fo=f(M,fo.size-4)
    for i,c in enumerate(s):
        t=Image.new('RGBA',(h+80,h+80),(0,0,0,0)); q=ImageDraw.Draw(t); txt(q,(h/2+40,h/2+40),c,fo,c1,26,DU); txt(q,(h/2+40,h/2+40),c,fo,c1,12,CR); txt(q,(h/2+36,h/2+32),c,fo,c2); t=t.rotate(rng.integers(-9,9)); X=int(x-(h+80)/2+fo.getlength(c)/2); Y=int(-40+rng.integers(-14,14)); L=Image.new('RGBA',im.size,(0,0,0,0)); L.paste(t,(X,Y)); im.alpha_composite(L); x+=fo.getlength(c)*.86
    out(n,im,seed)
graf('g1','LOOPING',(190,40,120,255),(255,150,60,255),51); graf('g2','RUMMEL',(24,110,150,255),(110,220,210,255),53); graf('g3','FREIFLUG',(90,40,150,255),(220,120,240,255),55); graf('g4','KIRMES KIDS',(30,120,50,255),(190,240,80,255),57); graf('g5','NIE WIEDER MONTAG',(150,30,24,255),(250,190,60,255),59)
# Wandbild: Berge, Sonne, Achterbahn
w,h=2048,512; im=Image.new('RGBA',(w,h),(238,188,112,255)); d=ImageDraw.Draw(im); 
for k in range(24): a=k*math.pi/12; d.polygon([(1024,300),(1024+1400*math.cos(a),300+1400*math.sin(a)),(1024+1400*math.cos(a+.13),300+1400*math.sin(a+.13))],fill=(246,208,140,255))
d.ellipse((884,160,1164,440),fill=(226,90,46,255))
for c,y0,am,fr,ph in(((74,120,130,255),330,60,.006,0),((40,84,100,255),400,46,.010,2),((24,54,70,255),460,30,.017,4)): d.polygon([(0,h)]+[(x,y0-am*math.sin(x*fr+ph)-am*.5*math.sin(x*fr*2.3+ph)) for x in range(0,w+8,8)]+[(w,h)],fill=c)
pts=[(x,250-130*math.sin(x*.007+1)) for x in range(0,w,8)]; d.line(pts,fill=RO,width=12)
for x,y in pts[::8]: d.line((x,y,x,h),fill=(120,24,24,255),width=5)
out('wandbild',im,61,.45)
# Bodenmarken
im=Image.new('RGBA',(512,512),(0,0,0,0)); d=ImageDraw.Draw(im); c=256
for k in range(16): a0=k*22.5; d.pieslice((8,8,504,504),a0,a0+22.5,fill=RO if k%2 else CR)
d.ellipse((130,130,382,382),fill=GE,outline=DU,width=8); P5=[(c+(100 if i%2==0 else 42)*math.sin(i*math.pi/5),c-(100 if i%2==0 else 42)*math.cos(i*math.pi/5)) for i in range(10)]; d.polygon(P5,fill=RO); out('stern',im,71,.6)
im=Image.new('RGBA',(512,256),(0,0,0,0)); d=ImageDraw.Draw(im)
for k in range(3): d.polygon([(40+k*150,30),(110+k*150,30),(200+k*150,128),(110+k*150,226),(40+k*150,226),(130+k*150,128)],fill=GE)
out('winkel',im,73,.55)
import glob
fs=sorted(glob.glob('decal/*.png')); Sx=Image.new('RGB',(5*330,-(-len(fs)//5)*190),(90,90,90))
for i,x in enumerate(fs): q=Image.open(x); q.thumbnail((320,180)); Sx.paste(q,((i%5)*330,(i//5)*190),q)
Sx.save('s.jpg')
