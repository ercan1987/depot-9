from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np, math, random
F='fonts/'; rng=np.random.default_rng(4); random.seed(4)
def noise(w,h,s): 
    a=np.zeros((h,w)); 
    for o in range(4):
        k=max(2,int(s/2**o)); g=rng.random((h//k+2,w//k+2)); im=Image.fromarray((g*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); a+=np.asarray(im)/255/2**o
    return (a-a.min())/(a.max()-a.min())
def wear(im,amt,fine=6):
    w,h=im.size; n=noise(w,h,60)*.6+noise(w,h,fine)*.4; m=np.clip((n-amt)*7,0,1); a=np.asarray(im).copy(); a[...,3]=(a[...,3]*m).astype(np.uint8); return Image.fromarray(a)
def font(n,s): return ImageFont.truetype(F+n,s)
def text(txt,f,col,size,pad=20,rot=0):
    d=ImageDraw.Draw(Image.new('L',(9,9))); b=d.textbbox((0,0),txt,font=f); im=Image.new('RGBA',(b[2]-b[0]+2*pad,b[3]-b[1]+2*pad)); ImageDraw.Draw(im).text((pad-b[0],pad-b[1]),txt,font=f,fill=col); return im.resize(size,Image.LANCZOS)
def grow(m,r): return m.filter(ImageFilter.MaxFilter(r*2+1))
def spray(txt,size,fill1,fill2,line,glow,fn='Marker.ttf',skew=.12):
    w,h=size; f=font(fn,int(h*.9)); d=ImageDraw.Draw(Image.new('L',(9,9))); b=d.textbbox((0,0),txt,font=f); tw,th=b[2]-b[0],b[3]-b[1]
    m=Image.new('L',(tw+160,th+160)); ImageDraw.Draw(m).text((80-b[0],80-b[1]),txt,font=f,fill=255); m=m.resize((int(w*.94),int(h*.86)),Image.LANCZOS)
    c=Image.new('L',size); c.paste(m,(int(w*.03),int(h*.05))); c=c.transform(size,Image.AFFINE,(1,skew,-skew*h/2,0,1,0),Image.BICUBIC)
    c=grow(c,3); o1=grow(c,7); o2=grow(o1,6).filter(ImageFilter.GaussianBlur(3)); sh=ImageChops.offset(o1,9,11)
    out=np.zeros((h,w,4)); 
    def comp(col,a):
        a=a[...,None]; col=np.asarray(col,float); out[...,:3]=out[...,:3]*(1-a)+col*a; out[...,3]=1-(1-out[...,3])*(1-a[...,0])
    A=lambda i:np.asarray(i)/255.
    comp(glow,A(o2)*.9); comp((18,16,18),A(sh)*.85); comp(line,A(o1))
    t=np.linspace(0,1,h)[:,None,None]; g=np.asarray(fill1)*(1-t)+np.asarray(fill2)*t; g=np.broadcast_to(g,(h,w,3)); ca=A(c)[...,None]; out[...,:3]=out[...,:3]*(1-ca)+g*ca
    hi=ImageChops.subtract(c,ImageChops.offset(c,-3,5)); comp((255,255,255),A(hi)*.55)
    im=Image.fromarray(np.dstack([out[...,:3],out[...,3]*255]).clip(0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    for _ in range(16): # Läufer
        x=random.randint(int(w*.06),int(w*.94)); col=np.asarray(o1)[:,x]; ys=np.nonzero(col>128)[0]
        if len(ys): y=ys.max(); l=random.randint(8,int(h*.13)); d.line([x,y-3,x,min(h-2,y+l)],fill=tuple(line)+(230,),width=random.choice([2,3]))
    return im
S={}
S['depot']=wear(text('DEPOT 9',font('Anton.ttf',400),(222,214,192,255),(1024,318)),.27)
S['neun']=wear(text('9',font('Anton.ttf',500),(214,206,186,255),(360,256)),.3)
S['graf1']=spray('KURBEL',(768,338),(255,196,40),(235,70,40),(28,22,60),(240,236,225))
S['graf2']=spray('ROLL ON',(768,248),(120,235,220),(20,110,170),(20,18,24),(250,250,245))
S['graf3']=spray('SCHICHTENDE',(1024,420),(250,250,250),(180,190,205),(30,30,34),(225,60,50))
S['graf4']=spray('ACHSE',(640,282),(245,120,170),(150,40,140),(24,18,30),(245,240,235))
S['graf5']=spray('KEINE BREMSE',(1024,282),(180,245,90),(20,140,90),(16,26,22),(245,245,235))
h=Image.new('RGBA',(64,1024)); d=ImageDraw.Draw(h)
for k in range(-2,26): d.polygon([(0,k*44),(64,k*44-64),(64,k*44-42),(0,k*44+22)],fill=(222,172,32,255))
S['haz']=wear(h,.34)
a=Image.new('RGBA',(512,288)); d=ImageDraw.Draw(a); d.polygon([(20,100),(300,100),(300,20),(495,144),(300,268),(300,188),(20,188)],fill=(225,220,205,255)); S['pfeil']=wear(a,.26)
o=np.zeros((256,256,4),np.uint8); y,x=np.mgrid[-1:1:256j,-1:1:256j]; n=noise(256,256,70); r=np.sqrt(x*x+y*y)+.55*(n-.5); al=np.clip((.72-r)*3,0,1)**.8*(.55+.45*noise(256,256,30)); o[...,:3]=(16,13,11); o[...,3]=al*205; S['oel']=Image.fromarray(o)
S['zahl']=wear(text('TOR 1',font('Anton.ttf',300),(222,172,32,255),(512,490)).rotate(0),.38)
# Zahl auf dem Boden: vom Hallenzentrum aus lesbar -> um 90° gedreht
S['zahl']=S['zahl'].rotate(-90,expand=True).resize((512,490))
S['graf6']=spray('UNTERGRUND',(1024,320),(120,200,255),(60,60,190),(14,14,34),(240,240,250))
S['keller']=wear(text('KELLER  -1',font('Anton.ttf',300),(214,206,186,255),(1024,250)),.3)
def ratte():
    w,h=768,370; m=Image.new('L',(w,h)); d=ImageDraw.Draw(m)
    d.ellipse((190,120,560,320),fill=255); d.ellipse((480,110,680,270),fill=255); d.polygon([(640,150),(752,214),(640,250)],fill=255); d.ellipse((500,40,590,140),fill=255); d.ellipse((585,56,655,140),fill=255)
    for x in(270,350,450,520): d.ellipse((x,290,x+74,338),fill=255)
    d.line([(205,240),(120,250),(70,200),(90,120),(40,60)],fill=255,width=20,joint='curve')
    o=grow(m,9); g=grow(o,6).filter(ImageFilter.GaussianBlur(3)); out=Image.new('RGBA',(w,h)); 
    for col,a in(((240,236,220),g),((20,18,26),o),((150,96,200),m)): out.paste(col+(255,),(0,0),a)
    d=ImageDraw.Draw(out); d.ellipse((600,150,628,180),fill=(255,230,60,255)); d.ellipse((610,158,622,172),fill=(20,18,26,255)); d.ellipse((738,204,758,224),fill=(240,90,120,255)); d.ellipse((520,62,572,118),fill=(240,140,170,255)); d.arc((610,190,700,240),20,120,fill=(20,18,26,255),width=5); d.polygon([(655,238),(664,262),(674,238)],fill=(250,250,240,255))
    for k in range(3): d.line([(690,206+k*10),(764,190+k*22)],fill=(20,18,26,255),width=3)
    d.rounded_rectangle((230,150,470,268),20,fill=(255,140,30,255),outline=(20,18,26,255),width=6); d.text((262,150),'BÖ 9',font=font('Anton.ttf',84),fill=(20,18,26,255)); return out
S['ratte']=ratte(); S['pfeilk']=S['pfeil'].copy()
for k,v in S.items(): v.save(f'decal/{k}.png')
W=Image.new('RGB',(1500,900),(120,80,60)); X=Y=0
for k,v in S.items():
    t=v.copy(); t.thumbnail((480,210)); 
    if X+t.width>1500: X=0;Y+=215
    W.paste(t,(X,Y),t); X+=t.width+10
W.save('decal/_sheet.jpg')
