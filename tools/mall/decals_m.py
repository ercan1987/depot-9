# Leuchtkästen, Bildschirme, Plakate und Aufdrucke der Mall (alles eigene Entwürfe)
src=open('/home/claude/park/decals_p.py').read(); exec(src[:src.index("schild('s_park'")])
S_=ImageFilter; W_,K_=(255,250,240,255),(18,14,26,255); PI_,CY_,YE,VI_,GR,OR=(255,62,150,255),(40,220,235,255),(255,206,62,255),(130,70,240,255),(70,230,120,255),(255,130,40,255); BLA=(26,60,170,255); RED=(214,26,34,255)
rnd=np.random.default_rng(9)
def glow(im,r=14,k=.9): b=im.filter(ImageFilter.GaussianBlur(r)); a=np.asarray(im).astype(float)[...,:3]+np.asarray(b).astype(float)[...,:3]*k; return Image.fromarray(a.clip(0,255).astype(np.uint8))
def kasten(n,s,w,h,bg,fg,font=A,sub=None,icon=None,line=None,kurs=False):
    """Beleuchteter Schildkasten"""
    y=np.linspace(0,1,h)[:,None,None]; b0=np.array(bg[:3],float); im=np.repeat(b0*(1.08-.30*np.abs(y-.45)*2),w,1); im=Image.fromarray(im.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); sz=int(h*(.66 if not sub else .52)); x0=h*.95 if icon else h*.3
    if line: [d.rectangle((0,int(h*q),w,int(h*q)+max(3,h//28)),fill=line) for q in(.08,.88)]
    while f(font,sz).getlength(s)>w-x0-h*.3: sz-=2
    cx=(x0+w-h*.3)/2; cy=h*.5 if not sub else h*.40; t=Image.new('RGBA',(w,h),(0,0,0,0)); e=ImageDraw.Draw(t); txt(e,(cx+h*.03,cy+h*.03),s,f(font,sz),(0,0,0,120)); txt(e,(cx,cy),s,f(font,sz),fg)
    if sub: txt(e,(cx,h*.80),sub,f(B,int(h*.19)),fg)
    if icon: icon(e,h*.52,h*.5,h*.34)
    if kurs: t=t.transform((w,h),Image.AFFINE,(1,.22,-h*.11,0,1,0),Image.BICUBIC)
    im.alpha_composite(t); im=glow(im,h//14,.25); a=np.asarray(im).astype(float)*(.86+.16*noise(h,w,3,4,len(s)))[...,None]; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'decal/{n}.png')
el=lambda d,x,y,r,c,**k:d.ellipse((x-r,y-r,x+r,y+r),fill=c,**k)
def i_korb(d,x,y,r): d.polygon([(x-r,y-r*.5),(x+r,y-r*.5),(x+r*.7,y+r*.5),(x-r*.7,y+r*.5)],fill=W_); el(d,x-r*.45,y+r*.8,r*.2,W_); el(d,x+r*.45,y+r*.8,r*.2,W_)
def i_ball(d,x,y,r): el(d,x,y,r,W_); el(d,x,y,r*.62,RED); el(d,x,y,r*.3,W_)
def i_note(d,x,y,r): el(d,x-r*.4,y+r*.6,r*.36,W_); d.rectangle((x-r*.14,y-r*.9,x+r*.06,y+r*.6),fill=W_); d.polygon([(x-r*.1,y-r*.9),(x+r*.8,y-r*.5),(x+r*.8,y-r*.1),(x-r*.1,y-r*.5)],fill=W_)
def i_fisch(d,x,y,r): d.ellipse((x-r*.8,y-r*.5,x+r*.6,y+r*.5),fill=OR); d.polygon([(x+r*.4,y),(x+r,y-r*.6),(x+r,y+r*.6)],fill=OR); el(d,x-r*.45,y-r*.1,r*.13,K_)
def i_stern(d,x,y,r): d.polygon([(x+r*(1 if j%2==0 else .42)*math.sin(j*math.pi/5),y-r*(1 if j%2==0 else .42)*math.cos(j*math.pi/5)) for j in range(10)],fill=YE)
def i_schere(d,x,y,r): [d.line((x-r*.7*g,y-r,x+r*.4*g,y+r*.4),fill=W_,width=int(r*.22)) for g in(-1,1)]; [d.ellipse((x+g*r*.5-r*.32,y+r*.35,x+g*r*.5+r*.32,y+r*.99),outline=W_,width=int(r*.18)) for g in(-1,1)]
kasten('s_markt','SPARFUCHS',1024,82,RED,W_,icon=i_korb); kasten('s_tele','TELE-TRONIK 2000',1024,84,K_,CY_,B,line=PI_,kurs=True); kasten('s_spielzeug','Zappelkiste',1024,94,PI_,YE,M,icon=i_stern); kasten('s_aqua','AQUA & ZOO',1024,94,(10,86,150,255),W_,icon=i_fisch); kasten('s_moebel','MÖBEL MÜDE',1024,84,(236,120,30,255),W_); kasten('s_spielhalle','PIXELPALAST',1024,82,K_,PI_,A,line=CY_,kurs=True); kasten('s_platten','VINYL VULKAN',1024,94,(58,24,110,255),YE,icon=i_note); kasten('s_bau','HAMMERHART',1024,94,YE,K_,sub=None)
kasten('s_sport','SPORT-STUDIO 88',1024,84,BLA,W_,line=RED,kurs=True); kasten('s_friseur','HAIR FORCE ONE' if False else 'SALON DAUERWELLE',1024,94,(250,120,170,255),W_,M,icon=i_schere); kasten('s_kinder','KINDERLAND',1024,78,YE,RED,M,icon=i_stern); kasten('s_bowling','BOWLING',1024,84,(20,16,60,255),CY_,A,line=PI_,icon=i_ball); kasten('s_mode','MODEHAUS CHIC',1024,84,(245,236,226,255),(196,40,96,255),B,kurs=True); kasten('s_fitness','MUSKELKATER',1024,84,K_,GR,A,line=GR)
kasten('s_kino','LICHTSPIELE MIRAMAR',1024,74,(150,10,20,255),YE,A,line=YE); kasten('s_jetzt','HEUTE: MONDFAHRT DER WALE',1024,102,(250,240,214,255),K_,B); kasten('s_casino','GLÜCKSRITTER',1024,72,(110,8,20,255),YE,A,line=YE); kasten('s_minigolf','SCHWARZLICHT-GOLF',1024,62,(26,8,60,255),GR,A,line=PI_); kasten('s_pizza','PIZZA PANIK',1024,96,RED,W_,M); kasten('s_burger','BURGER BUDE 7',1024,96,YE,RED,A); kasten('s_eis','EISZEIT',1024,96,(250,130,180,255),W_,M); kasten('s_asia','WOK & ROLL',1024,96,(10,120,130,255),YE,A)
# --- Bildschirme
def crt(im,n,v=.45):
    a=np.asarray(im.convert('RGB')).astype(float); h,w=a.shape[:2]; a*=(1-.18*(np.arange(h)%4<2))[:,None,None]; Y,X=np.mgrid[-1:1:h*1j,-1:1:w*1j]; a*=np.clip(1.08-v*(X**4+Y**4)*.7,0,1)[...,None]; b=cv2.GaussianBlur(a,(0,0),w/60); Image.fromarray((a+.35*b).clip(0,255).astype(np.uint8)).save(f'decal/{n}.png')
def leer(w,h,c): return Image.new('RGBA',(w,h),c)
w,h=256,144
im=leer(w,h,(0,0,0,255)); d=ImageDraw.Draw(im); [d.rectangle((i*w//7,0,(i+1)*w//7,int(h*.7)),fill=c) for i,c in enumerate([(200,200,200),(200,200,0),(0,200,200),(0,200,0),(200,0,200),(200,0,0),(0,0,200)])]; [d.rectangle((i*w//6,int(h*.7),(i+1)*w//6,h),fill=(i*42,)*3) for i in range(6)]; txt(d,(w/2,h*.85),'SENDESCHLUSS',f(A,22),W_); crt(im,'tv1')
n_=(rnd.random((h//2,w//2))**2*200).astype(np.uint8); crt(Image.fromarray(cv2.resize(n_,(w,h),interpolation=cv2.INTER_NEAREST)),'tv2')
im=leer(w,h,(20,10,60,255)); d=ImageDraw.Draw(im); el(d,w/2,h*.52,40,(255,120,60)); [d.rectangle((0,int(h*.52)+k*7,w,int(h*.52)+k*7+k),fill=(20,10,60)) for k in range(1,6)]; d.rectangle((0,int(h*.78),w,h),fill=(30,6,70)); [d.line((w/2,h*.78,w/2+k*40,h),fill=PI_,width=1) for k in range(-6,7)]; [d.line((0,h*.78+q,w,h*.78+q),fill=PI_) for q in(0,3,8,16,27)]; crt(im,'tv3')
im=leer(w,h,(8,60,120,255)); d=ImageDraw.Draw(im); [d.rectangle((14,20+i*20,14+rnd.integers(80,220),30+i*20),fill=(255,240,120) if i%3==0 else (230,240,255)) for i in range(6)]; txt(d,(200,16),'TEXT 100',f(B,15),GR); crt(im,'tv4')
def pix(w,h,s,fn): im=Image.new('RGB',(w,h),(4,4,14)); d=ImageDraw.Draw(im); fn(d); return im.resize((w*s,h*s),Image.NEAREST)
def g1(d): [d.rectangle((8+i*9,8+j*8,13+i*9,12+j*8),fill=[(255,70,150),(60,230,240),(250,210,70)][j%3]) for i in range(6) for j in range(4)]; d.rectangle((28,66,36,69),fill=(90,255,120)); d.line((32,48,32,60),fill=(255,255,255)); d.rectangle((10,56,18,60),fill=(90,255,120)); d.rectangle((44,56,52,60),fill=(90,255,120))
def g2(d): d.rectangle((0,30,64,80),fill=(20,70,30)); d.polygon([(28,30),(36,30),(60,80),(4,80)],fill=(70,70,80)); [d.rectangle((31,34+k*k*3,33,36+k*k*4),fill=(240,240,120)) for k in range(4)]; d.rectangle((26,62,38,70),fill=(230,30,40)); d.rectangle((0,0,64,30),fill=(90,40,140)); d.ellipse((40,8,54,22),fill=(255,180,90))
def g3(d): [d.rectangle((x*8,y*8,x*8+6,y*8+6),fill=c) for x,y,c in [(0,9,(255,80,80)),(1,9,(255,80,80)),(2,9,(80,160,255)),(3,9,(80,160,255)),(4,9,(250,220,60)),(6,9,(90,240,110)),(7,9,(90,240,110)),(0,8,(255,80,80)),(1,8,(90,240,110)),(2,8,(80,160,255)),(6,8,(200,90,255)),(7,8,(200,90,255)),(7,7,(200,90,255)),(3,3,(255,150,40)),(4,3,(255,150,40)),(3,4,(255,150,40)),(4,4,(255,150,40))]]
def g4(d): d.rectangle((0,0,64,80),fill=(30,90,180)); [d.rectangle((0,18+k*18,46 if k%2 else 64,21+k*18),fill=(210,90,40)) if k%2 else d.rectangle((18,18+k*18,64,21+k*18),fill=(210,90,40)) for k in range(4)]; d.rectangle((30,48,35,53),fill=(255,230,120)); d.rectangle((52,12,58,17),fill=(120,60,30)); d.ellipse((20,28,26,34),fill=(180,120,60))
for i,g in enumerate((g1,g2,g3,g4),1): crt(pix(64,80,4,g),f'spiel{i}')
for i,(s,b,c) in enumerate((('ASTRO-ANGST',(60,20,130,255),YE),('TURBO TOM',(200,30,40,255),CY_)),1): im=leer(256,80,b); d=ImageDraw.Draw(im); txt(d,(130,43),s,f(A,44),(0,0,0,255)); txt(d,(128,40),s,f(A,44),c); glow(im,6,.4).save(f'decal/kopf{i}.png')
# Aquarium
w,h=768,320; Y=np.linspace(0,1,h)[:,None]; a=np.dstack([np.ones((h,w))*v for v in(0,0,0)]); a[...,0]=8+26*(1-Y); a[...,1]=80+110*(1-Y); a[...,2]=150+90*(1-Y); a*=(.72+.5*noise(h,w,6,4,3)**2)[...,None]; im=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); pol=lambda *q,c:d.polygon(q,fill=c)
d.polygon([(0,h),(0,h-30)]+[(x,h-34-14*math.sin(x*.02)-8*math.sin(x*.07)) for x in range(0,w+1,16)]+[(w,h)],fill=(196,170,110,255))
for k in range(26):
    x=rnd.uniform(0,w); L_=rnd.uniform(60,190); c=[(30,130,70,255),(120,40,110,255),(200,80,60,255)][k%3]; p=[(x+10*math.sin(t*5+k)*t,h-24-L_*t) for t in np.linspace(0,1,12)]; d.line(p,fill=c,width=int(rnd.uniform(4,10)))
for k in range(22):
    x,y,s,g=rnd.uniform(30,w-30),rnd.uniform(30,h-90),rnd.uniform(9,24),rnd.choice([-1,1]); c=[OR,YE,PI_,(230,240,255,255),(90,120,255,255)][k%5]; d.ellipse((x-s,y-s*.55,x+s,y+s*.55),fill=c); pol((x-g*s*.8,y),(x-g*s*1.6,y-s*.6),(x-g*s*1.6,y+s*.6),c=c); el(d,x+g*s*.55,y-s*.1,s*.13,K_); d.line((x+g*s*.1,y-s*.5,x+g*s*.1,y+s*.5),fill=(255,255,255,200),width=int(max(2,s*.16)))
for k in range(60): x,y,s=rnd.uniform(0,w),rnd.uniform(0,h),rnd.uniform(2,6); d.ellipse((x-s,y-s,x+s,y+s),outline=(200,240,255,220),width=1)
im.convert('RGB').save('decal/aqua.png')
# Kühlregal, Waren, Kleidung, Plattencover
def flasche(d,x,y,w,h,c): d.rounded_rectangle((x,y+h*.34,x+w,y+h),w*.2,fill=c); d.rectangle((x+w*.32,y,x+w*.68,y+h*.4),fill=c); d.rectangle((x,y+h*.52,x+w,y+h*.8),fill=(240,236,220)); d.rectangle((x+w*.3,y,x+w*.7,y+h*.08),fill=(230,230,230))
im=Image.new('RGB',(640,360),(214,232,240)); d=ImageDraw.Draw(im)
for j in range(4):
    x=6
    while x<628: c=tuple(int(v) for v in rnd.choice([(190,30,40),(30,120,60),(240,170,30),(40,70,180),(230,230,236),(120,60,30)])); w_=int(rnd.uniform(15,30)); n_=rnd.integers(2,5); [flasche(d,x+k*(w_+2),j*90+14,w_,68,c) for k in range(n_)]; x+=n_*(w_+2)+6
    d.rectangle((0,j*90+82,640,j*90+89),fill=(120,130,140))
[d.rectangle((x-3,0,x+3,360),fill=(60,66,74)) for x in(0,213,427,640)]; im.save('decal/kuehl.png')
for n,sd in(('waren1',3),('waren2',4)):
    r=np.random.default_rng(sd); im=Image.new('RGBA',(1024,320),(70,72,76,255)); d=ImageDraw.Draw(im)
    for j in range(3):
        x=4; yb=(j+1)*106-8
        while x<1016:
            c=tuple(int(v*255) for v in __import__('colorsys').hsv_to_rgb(r.random(),r.uniform(.5,.9),r.uniform(.5,.95))); w_=int(r.uniform(16,44)); h_=int(r.uniform(46,88)); k=r.integers(2,6)
            for q in range(k):
                if x+w_>1020: break
                if sd==3: d.rectangle((x,yb-h_,x+w_,yb),fill=c); d.ellipse((x,yb-h_-4,x+w_,yb-h_+4),fill=(200,200,205)); d.rectangle((x,yb-h_*.7,x+w_,yb-h_*.35),fill=(240,235,220))
                else: d.rectangle((x,yb-h_,x+w_,yb),fill=c); d.rectangle((x+3,yb-h_*.8,x+w_-3,yb-h_*.5),fill=(250,240,200)); el(d,x+w_/2,yb-h_*.25,w_*.2,(255,255,255))
                x+=w_+2
            x+=5
        d.rectangle((0,yb,1024,yb+8),fill=(196,198,200)); [d.rectangle((q*85+20,yb+1,q*85+52,yb+7),fill=(255,230,60)) for q in range(12)]
    out(n,im,sd,.08)
im=Image.new('RGBA',(1024,256),(0,0,0,0)); d=ImageDraw.Draw(im); x=4; r=np.random.default_rng(8)
while x<1000:
    c=tuple(int(v*255) for v in __import__('colorsys').hsv_to_rgb(r.choice([.92,.52,.12,.62,.75,.0,.4]),r.uniform(.45,.9),r.uniform(.45,.95))); w_=r.uniform(20,40); L_=r.uniform(150,246); d.polygon([(x+w_*.3,2),(x+w_*.7,2),(x+w_,26),(x+w_*1.06,L_),(x-w_*.06,L_),(x,26)],fill=c+(255,)); [d.line((x+w_*q,30,x+w_*q,L_),fill=tuple(int(v*.7) for v in c)+(255,),width=2) for q in(.3,.62)]; x+=w_*.72
out('kleider',im,41,.05)
im=Image.new('RGBA',(512,128),(20,16,20,255)); d=ImageDraw.Draw(im); [d.rectangle((q*4,8+abs((q*37)%7),q*4+3,120),fill=tuple(int(v) for v in rnd.integers(40,250,3))) for q in range(128)]; out('cover',im,43,.05)
# Bauklotz-Buchstaben und Zahlen, Pfeile
for i,(s,c) in enumerate((('A',YE),('B',W_),('C',K_),('7',W_),('X',RED)),1): im=leer(256,256,(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((10,10,245,245),24,outline=c,width=14); txt(d,(128,128),s,f(A,170),c); out(f'b{i}',im,50+i,.12)
im=leer(256,256,(0,0,0,0)); d=ImageDraw.Draw(im); [d.polygon([(128,40+k*70),(188,100+k*70),(160,100+k*70),(128,72+k*70),(96,100+k*70),(68,100+k*70)],fill=(40,30,30,255)) for k in range(3)]; out('pfeile',im,57,.1)
# Bowlingwand
w,h=1536,400; im=leer(w,h,(24,8,60,255)); d=ImageDraw.Draw(im); [d.line((w/2,h*1.1,w/2+math.cos(t)*w,h*1.1-math.sin(t)*w),fill=(90,20,130,255),width=26) for t in np.linspace(0,math.pi,17)]
for x in(180,w-180): [d.ellipse((x+dx-34,h*.52,x+dx+34,h*.92),fill=W_) or d.ellipse((x+dx-20,h*.26,x+dx+20,h*.5),fill=W_) or d.rectangle((x+dx-13,h*.40,x+dx+13,h*.62),fill=W_) or d.rectangle((x+dx-14,h*.49,x+dx+14,h*.515),fill=RED) for dx in(-64,64,0)]
el(d,w/2+300,h*.62,92,PI_); [el(d,w/2+300+x,h*.62+y,11,K_) for x,y in((-24,-34),(4,-44),(-6,-10))]; txt(d,(w/2-60,h*.46),'STRIKE!',f(A,230),(0,0,0,160)); txt(d,(w/2-68,h*.44),'STRIKE!',f(A,230),YE,5,RED); glow(im,16,.4).convert('RGB').resize((1152,300)).save('decal/bowl.png')
# Leinwand: eigener Fantasiefilm „Mondfahrt der Wale“
w,h=1152,420; Y,X=np.mgrid[0:1:h*1j,0:1:w*1j]; a=np.dstack([20+40*Y,20+50*Y,60+110*Y]); s=rnd.random((h,w))>.9985; a[s]=230; im=Image.fromarray(a.clip(0,255).astype(np.uint8)).convert('RGBA'); d=ImageDraw.Draw(im); el(d,w*.70,h*.46,150,(238,232,206,255)); [el(d,w*.70+x,h*.46+y,r,(214,206,180,255)) for x,y,r in((-60,-40,28),(40,30,38),(70,-60,18),(-30,70,22),(-90,30,14))]
def wal(x,y,s,c): d.ellipse((x-s,y-s*.34,x+s*.8,y+s*.34),fill=c); d.polygon([(x+s*.55,y),(x+s*1.35,y-s*.36),(x+s*1.12,y-s*.02),(x+s*1.4,y+s*.22)],fill=c); d.chord((x-s*.98,y-s*.24,x+s*.3,y+s*.35),20,160,fill=(170,190,215,255)); d.polygon([(x-s*.2,y+s*.2),(x-s*.45,y+s*.62),(x+s*.12,y+s*.28)],fill=c); el(d,x-s*.62,y-s*.02,s*.035,W_)
wal(w*.40,h*.46,190,(44,66,110,255)); wal(w*.15,h*.72,90,(36,52,92,255)); wal(w*.60,h*.80,60,(30,42,80,255)); d.rectangle((0,0,w,26),fill=K_); d.rectangle((0,h-26,w,h),fill=K_); glow(im,18,.35).save('decal/film.png')
# Plakate
def plakat(n,bg,t1,t2,fn): im=leer(384,540,bg); d=ImageDraw.Draw(im); fn(d); txt(d,(192,430),t1,f(A,56 if len(t1)<11 else 44),W_,3,K_); txt(d,(192,492),t2,f(B,26),YE); d.rectangle((0,0,383,539),outline=YE,width=8); im.convert('RGB').save(f'decal/{n}.png')
plakat('plakat1',(20,30,80,255),'MONDFAHRT','DER WALE',lambda d:(el(d,200,180,120,(238,232,206,255)),d.ellipse((60,200,300,300),fill=(44,66,110,255)),d.polygon([(280,250),(370,200),(350,250),(372,290)],fill=(44,66,110,255))))
plakat('plakat2',(130,14,30,255),'ROLLMOPS 3','DER FISCH KEHRT ZURÜCK',lambda d:(d.ellipse((70,90,310,330),fill=(180,190,200,255)),d.ellipse((130,150,250,270),fill=(130,14,30,255)),el(d,270,160,16,K_),d.line((60,210,330,210),fill=(230,190,120,255),width=10)))
plakat('plakat3',(24,90,90,255),'KETCHUP','EINE LIEBE OHNE POMMES',lambda d:(d.rounded_rectangle((130,140,254,370),30,fill=RED),d.polygon([(150,140),(234,140),(204,60),(180,60)],fill=RED),el(d,192,250,44,W_)))
# Speisetafeln
for n,bg,ti,L_ in(('pizza',(70,8,10,255),'PIZZA PANIK',('MARGHERITA  4,20','SALAMI-SALTO  5,50','VIERFACHER KÄSE  6,10')),('burger',(90,50,6,255),'BUDE 7',('DOPPELDECKER  5,80','KICKFLIP-MENÜ  7,20','POMMES XXL  2,90')),('eis',(110,30,70,255),'EISZEIT',('KUGEL  0,60','NEONBECHER  3,40','KALTER KRIEGER  4,10')),('asia',(6,50,56,255),'WOK & ROLL',('NUDEL-NOLLIE  5,90','FRÜHLINGSROLLE  1,80','REIS-REVERT  4,70'))):
    im=leer(896,200,bg); d=ImageDraw.Draw(im); txt(d,(150,56),ti,f(M,46),YE); [txt(d,(330,44+i*56),s,f(B,38),W_,anchor='lm') for i,s in enumerate(L_)]; [el(d,150+x,140,26,c) for x,c in((-60,RED),(0,YE),(60,GR))]; txt(d,(780,100),'%d'%rnd.integers(11,99),f(A,120),PI_); glow(im,8,.3).save(f'decal/menu_{n}.png')
# Werbetafeln auf dem Dach
im=leer(1152,416,(255,70,140,255)); d=ImageDraw.Draw(im); [d.polygon([(576,208),(576+900*math.cos(t),208+900*math.sin(t)),(576+900*math.cos(t+.13),208+900*math.sin(t+.13))],fill=(255,120,170,255)) for t in np.arange(0,6.28,.26)]; d.rounded_rectangle((90,60,300,356),24,fill=W_); d.rectangle((90,150,300,280),fill=(30,170,190,255)); d.rectangle((180,10,200,90),fill=RED); txt(d,(195,215),'SLUSH',f(A,64),YE); txt(d,(716,150),'BRAIN',f(A,170),W_,6,K_); txt(d,(716,300),'FREEZE',f(A,170),YE,6,K_); im.convert('RGB').save('decal/werb1.png')
im=leer(1152,416,(14,18,60,255)); d=ImageDraw.Draw(im); [d.line((0,416-k*22,1152,300-k*40),fill=(40,60,160,255),width=6) for k in range(12)]; txt(d,(576,130),'MIRAMAR',f(A,190),PI_,5,W_); txt(d,(576,290),'EINKAUFEN BIS DER ARZT SKATET',f(B,68),CY_); txt(d,(576,364),'6 EBENEN · 14 LÄDEN · 0 KUNDEN',f(B,40),YE); im.convert('RGB').save('decal/werb2.png')
# Bodenlogo, Etagenschilder, Garage
im=leer(1024,1024,(0,0,0,0)); d=ImageDraw.Draw(im); el(d,512,512,500,(24,90,96,255)); el(d,512,512,452,(236,226,206,255)); el(d,512,512,424,(206,60,96,255)); [d.rectangle((90,560+k*46,934,560+k*46+12+k*5),fill=(236,226,206,255)) for k in range(6)]; m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).ellipse((88,88,936,936),fill=255); d.rectangle((60,400,964,590),fill=(24,90,96,255)); txt(d,(512,494),'MIRAMAR',f(A,190),(236,226,206,255)); [d.pieslice((512-150,240-150+30,512+150,240+150+30),180+i*30,180+i*30+16,fill=(250,196,70,255)) for i in range(6)]; q=np.asarray(im).copy(); mm=np.zeros((1024,1024),np.uint8); cv2.circle(mm,(512,512),500,255,-1,cv2.LINE_AA); q[...,3]=np.minimum(q[...,3],mm); out('logo',Image.fromarray(q),61,.22)
for i,(s,c) in enumerate((('U','p'),('E','c'),('1','y'),('2','g'),('T','o'),('D','v'))): cc=dict(p=PI_,c=CY_,y=YE,g=GR,o=OR,v=VI_)[c]; im=leer(256,256,cc); d=ImageDraw.Draw(im); txt(d,(128,122),s,f(A,200),W_ if c in 'pov' else K_); d.rectangle((0,0,255,255),outline=W_,width=8); im.convert('RGB').save(f'decal/etage{i}.png')
im=leer(256,512,(0,0,0,0)); d=ImageDraw.Draw(im); d.polygon([(128,20),(220,170),(160,170),(160,490),(96,490),(96,170),(36,170)],fill=(236,232,220,255)); out('pfeil_b',im,71,.45)
im=leer(512,256,(0,0,0,0)); d=ImageDraw.Draw(im); d.rectangle((6,6,505,249),fill=(240,196,40,255),outline=K_,width=10); txt(d,(256,86),'EINKAUFSWAGEN',f(A,68),K_); txt(d,(256,176),'MITFAHREN ERLAUBT',f(B,50),RED); out('s_wagen',im,73,.2)
im=leer(1024,128,(0,0,0,0)); d=ImageDraw.Draw(im); [d.rectangle((i*64,(j%2)*64+(0 if i%2 else 0),i*64+63,(j%2)*64+63),fill=(244,240,230,255) if (i+j)%2 else K_) for i in range(16) for j in range(2)]; out('ziel',im,75,.2)
L_='s_markt s_tele s_spielzeug s_aqua s_moebel s_spielhalle s_platten s_bau s_sport s_friseur s_kinder s_bowling s_mode s_fitness s_kino s_jetzt s_casino s_minigolf s_pizza s_burger s_eis s_asia'.split(); G=[np.asarray(Image.open(f'decal/{n}.png').convert('RGB').resize((460,40)))[...,::-1] for n in L_]; T1=np.vstack([np.hstack(G[i:i+4]+[np.zeros_like(G[0])]*(4-len(G[i:i+4]))) for i in range(0,len(G),4)])
def z(n): im=Image.open(f'decal/{n}.png').convert('RGBA'); b=Image.new('RGBA',im.size,(120,120,120,255)); b.alpha_composite(im); return np.asarray(b.convert('RGB').resize((230,160)))[...,::-1]
M_='tv1 tv2 tv3 tv4 spiel1 spiel2 spiel3 spiel4 kopf1 kopf2 aqua kuehl waren1 waren2 kleider cover b1 pfeile bowl film plakat1 plakat2 plakat3 menu_pizza menu_burger menu_eis menu_asia werb1 werb2 logo etage0 s_wagen'.split(); G=[z(n) for n in M_]; cv2.imwrite('/tmp/g.jpg',np.vstack([T1]+[np.hstack(G[i:i+8]) for i in range(0,32,8)]))
# --- Wandbilder
def welt1():   # Schwarzlicht-Weltraum
    w,h=1536,320; im=leer(w,h,(6,3,22,255)); d=ImageDraw.Draw(im); r=np.random.default_rng(5)
    for _ in range(170): x,y,s=r.uniform(0,w),r.uniform(0,h),r.uniform(1,3); el(d,x,y,s,[CY_,PI_,YE,GR][r.integers(4)])
    for x,y,s,c,c2 in((210,170,95,PI_,VI_),(560,110,52,CY_,BLA),(860,190,120,OR,PI_),(1230,130,70,GR,CY_)):
        el(d,x,y,s,c); [d.chord((x-s,y-s,x+s,y+s),20+k*24,160-k*24,fill=c2) for k in(0,2)]
        [el(d,x+r.uniform(-.6,.6)*s,y-r.uniform(.1,.6)*s,s*r.uniform(.06,.16),c2) for _ in range(5)]
    d.ellipse((860-215,190-34,860+215,190+34),outline=YE,width=9); d.chord((860-120,190-120,860+120,190+120),182,358,fill=OR); d.ellipse((560-90,95,560+90,125),outline=PI_,width=5)
    for x,y,c in((400,240,CY_),(1080,80,YE),(1420,230,PI_)): d.polygon([(x,y),(x-120,y+34),(x-126,y+14)],fill=tuple(v//2 for v in c[:3])+(255,)); i_stern(d,x,y,26)
    d.polygon([(1010,280),(1060,200),(1110,280)],fill=CY_); el(d,1060,238,13,K_); d.polygon([(1030,280),(1090,280),(1060,316)],fill=OR); glow(im,14,.5).save('decal/wand1.png')
def welt2():   # Neon-Dschungel
    w,h=1536,320; im=leer(w,h,(4,8,24,255)); d=ImageDraw.Draw(im); r=np.random.default_rng(6); el(d,1100,150,110,PI_); [d.rectangle((980,150+k*17,1220,150+k*17+3+k),fill=(4,8,24)) for k in range(7)]
    for k in range(46):
        x=r.uniform(-20,w+20); c=[GR,CY_,VI_,(20,150,90,255)][k%4]; a0=r.uniform(-.5,.5); L_=r.uniform(120,290); p=[(x+math.sin(a0)*L_*t+18*math.sin(t*4+k)*t,h-L_*t) for t in np.linspace(0,1,14)]; d.line(p,fill=c,width=4)
        for (ax,ay),(bx,by) in zip(p[3:],p[4:]): [d.polygon([(ax,ay),(ax+g*34,ay-20),(ax+g*10,ay-20)],fill=c) for g in(-1,1)]
    for x,y in((300,120),(760,90),(1330,200)): [d.ellipse((x+math.cos(q)*26-15,y+math.sin(q)*26-15,x+math.cos(q)*26+15,y+math.sin(q)*26+15),fill=YE if x>700 else PI_) for q in np.arange(0,6.28,1.05)]; el(d,x,y,14,W_)
    glow(im,14,.5).save('decal/wand2.png')
def welt3():   # Pixelmonster, eigene Figuren
    r=np.random.default_rng(12); im=Image.new('RGB',(192,40),(5,4,18)); d=ImageDraw.Draw(im)
    for k in range(9):
        c=[PI_,CY_,YE,GR][k%4][:3]; x0=8+k*20; g=r.random((9,5))>.42; g[4:6,2:]=True; g[3,3]=False; g[0]=r.random(5)>.7
        for j in range(9):
            for i in range(5):
                if g[j,i]: [d.rectangle((q,10+j*2,q+1,11+j*2),fill=c) for q in(x0+i*2-0,x0+16-i*2)]
    [d.point((int(r.integers(0,192)),int(r.integers(0,40))),fill=(200,200,255)) for _ in range(60)]; d.line((0,37,192,37),fill=VI_[:3]); glow(im.resize((1536,320),Image.NEAREST),14,.6).save('decal/wand3.png')
welt1(); welt2(); welt3()
def streifen(n,cs,seed):
    w,h=2048,320; im=leer(w,h,(0,0,0,0)); d=ImageDraw.Draw(im)
    for k,c in enumerate(cs): y=70+k*38; p=[(-40,y+90),(520,y+90),(640,y+90-0),(820,y-40+0),(2090,y-40)]; q=[(-40,y+60+30),(600+k*26,y+90),(730+k*26,y-40),(2090,y-40)]; d.line(q,fill=c,width=30,joint='curve')
    out(n,im,seed,.16)
streifen('streifen1',[OR,YE,(232,90,60,255),(120,40,60,255)],81); streifen('streifen2',[PI_,CY_,(250,240,225,255),BLA],82)
w,h=2048,320; im=leer(w,h,(0,0,0,0)); d=ImageDraw.Draw(im)
for x,s in((180,60),(620,82),(1010,54),(1420,76),(1830,60)): [el(d,x+dx*s,200-dy*s,s*q,W_) for dx,dy,q in((-1.2,0,.7),(-.4,.45,.95),(.6,.35,.8),(1.3,0,.62))]; d.rectangle((x-1.8*s,200,x+1.8*s,200+s*.68),fill=W_); [el(d,x+g*s*.35,205,s*.09,K_) for g in(-1,1)]; d.arc((x-s*.25,200,x+s*.25,200+s*.36),20,160,fill=K_,width=6)
for x in(400,1230): [d.arc((x-160+k*18,60+k*18,x+160-k*18,380-k*18),180,360,fill=c,width=18) for k,c in enumerate((RED,OR,YE,GR,CY_,VI_))]
out('wolken',im,83,.10)
im=leer(1536,320,(24,18,34,255)); d=ImageDraw.Draw(im); r=np.random.default_rng(14)
for i in range(15):
    for j in range(3):
        x,y=12+i*102,10+j*103; c1,c2=[tuple(int(v) for v in r.integers(30,250,3)) for _ in range(2)]; d.rectangle((x,y,x+92,y+92),fill=c1); m=r.integers(5)
        if m==0: el(d,x+46,y+46,30,c2); el(d,x+46,y+46,10,c1)
        elif m==1: [d.rectangle((x+k*18,y,x+k*18+9,y+92),fill=c2) for k in range(5)]
        elif m==2: d.polygon([(x+46,y+10),(x+84,y+80),(x+8,y+80)],fill=c2)
        elif m==3: [d.arc((x+k*9,y+k*9,x+92-k*9,y+92-k*9),0,300,fill=c2,width=4) for k in range(5)]
        else: d.rectangle((x+14,y+30,x+78,y+80),fill=c2); el(d,x+46,y+26,16,(240,240,240))
        d.rectangle((x+6,y+4,x+60,y+12),fill=(245,240,230))
out('cover_wand',im,84,.06)
k=np.asarray(Image.open('decal/kuehl.png')).astype(float)*.42; Image.fromarray(k.astype(np.uint8)).save('decal/kuehl.png')
G=[np.asarray(Image.open(f'decal/{n}.png').convert('RGBA')) for n in 'wand1 wand2 wand3 streifen1 streifen2 wolken cover_wand'.split()]; G=[cv2.resize((g[...,:3]*(g[...,3:]/255.)+110*(1-g[...,3:]/255.)).astype(np.uint8)[...,::-1],(1000,170)) for g in G]+[np.zeros((170,1000,3),np.uint8)]; cv2.imwrite('/tmp/g.jpg',np.vstack([np.hstack(G[i:i+2]) for i in(0,2,4,6)]))

for n,q in(('aqua',.55),('waren1',.8),('waren2',.8)):
    a=np.asarray(Image.open(f'decal/{n}.png')).astype(float); a[...,:3]*=q; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'decal/{n}.png')
