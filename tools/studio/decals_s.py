# Schriften, Plakate, gemalte Horizonte und Graffiti des Filmstudios (alles eigene Entwürfe)
src=open('/home/claude/flug/decals_f.py').read(); exec(src[:src.index("# --- Flugzeug")])
def schr(n,s,w,h,c,seed,fo=A,rand=None,loss=.2,bg=None,sub=None,k=.78):
    im,d=neu(w,h,bg or T0); y=h*.5 if not sub else h*.42; F_=fit(s,fo,int(h*(k if not sub else .62)),w-50); rand and txt(d,(w/2+5,y+6),s,F_,(0,0,0,150)); txt(d,(w/2,y+2),s,F_,c,6 if rand else 0,rand or K); sub and txt(d,(w/2,h*.84),sub,fit(sub,B,int(h*.17),w-60),c); out(n,im,seed,loss); return im
def stern(d,x,y,r,c,n=5,k=.42,a0=-90): d.polygon([(x+(r if i%2==0 else r*k)*math.cos(math.radians(a0+180*i/n)),y+(r if i%2==0 else r*k)*math.sin(math.radians(a0+180*i/n))) for i in range(2*n)],fill=c)
def mops(d,x,y,s,hut=False,c=(214,170,104,255)):
    e=lambda a,b,u,v,f,**k:d.ellipse((x+(a-u)*s,y+(b-v)*s,x+(a+u)*s,y+(b+v)*s),fill=f,**k); DK_=(40,28,24,255)
    for q in(-1,1): d.polygon([(x+q*.62*s,y-.72*s),(x+q*1.02*s,y-.30*s),(x+q*.80*s,y+.02*s),(x+q*.40*s,y-.42*s)],fill=DK_)
    e(0,0,.86,.82,c); e(0,.30,.52,.42,DK_); [e(q*.38,-.10,.24,.24,DK_) for q in(-1,1)]; [e(q*.38,-.10,.17,.18,(250,248,240,255)) for q in(-1,1)]; [e(q*.34,-.08,.10,.11,(20,14,12,255)) for q in(-1,1)]; [e(q*.31,-.13,.035,.035,W) for q in(-1,1)]; e(0,.14,.14,.10,(14,10,10,255)); d.arc((x-.30*s,y+.16*s,x+.0*s,y+.46*s),20,160,fill=(190,140,100,255),width=max(3,int(.05*s))); d.arc((x-.0*s,y+.16*s,x+.30*s,y+.46*s),20,160,fill=(190,140,100,255),width=max(3,int(.05*s))); [d.arc((x-.3*s,y-(.62-q*.13)*s,x+.3*s,y-(.30-q*.13)*s),200,340,fill=(150,108,64,255),width=max(3,int(.045*s))) for q in(0,1)]
    if hut: e(0,-.62,1.12,.18,(92,52,26,255)); d.rounded_rectangle((x-.52*s,y-1.28*s,x+.52*s,y-.60*s),int(.2*s),fill=(110,64,32,255)); d.rectangle((x-.54*s,y-.80*s,x+.54*s,y-.68*s),fill=(200,50,30,255))
# Schriftzug, Hallennummern, Turm
im,d=neu(1536,352,(20,14,34,255)); [stern(d,x,96,58,Y) for x in(96,1440)]; txt(d,(768,130),'NEBELGLANZ',fit('NEBELGLANZ',A,236,1180),(255,236,190,255),5,(220,60,40,255)); txt(d,(768,302),'F I L M S T U D I O S   ·   W O   A L L E S   E C H T   A U S S I E H T',f(B,46),Y); [d.ellipse((14+i*37.7-7,y-7,14+i*37.7+7,y+7),fill=(255,230,150,255)) for i in range(41) for y in(12,339)]; out('logo',im,3,.03)
im,d=neu(1536,220); txt(d,(768,112),'NEBELGLANZ',fit('NEBELGLANZ',A,206,1500),(255,236,190,255),4,K); out('tor',im,4,.08)
for n,s,c in(('h1','1',(28,60,90,255)),('h2','2',(150,30,22,255))): im,d=neu(512,768); d.rounded_rectangle((16,16,495,751),60,outline=c,width=26); txt(d,(256,404),s,f(A,640),c); out(n,im,5,.35)
im,d=neu(1024,1024); d.ellipse((20,20,1003,1003),fill=(150,28,22,255)); d.ellipse((20,20,1003,1003),outline=(255,236,190,255),width=26); [d.ellipse((512+350*math.cos(a)-92,512+350*math.sin(a)-92,512+350*math.cos(a)+92,512+350*math.sin(a)+92),fill=(255,236,190,255)) for a in np.radians(np.arange(18,378,72))]; d.ellipse((250,250,774,774),fill=(255,236,190,255)); mops(d,512,530,235); out('turmlogo',im,6,.18)
# Western
for n,s,sub,w,h,c,r_ in(('saloon','SALOON','ZUM LETZTEN NOLLIE',1024,300,(250,214,120,255),(70,14,8,255)),('sheriff','SHERIFF','KEIN GRINDEN NACH 12 UHR MITTAGS',1024,280,(70,30,16,255),None),('laden','KAUFLADEN','BOHNEN · ROLLEN · DYNAMIT',1024,280,(250,226,170,255),(10,30,40,255)),('hotel','HOTEL','ZUR FALLTÜR · ZIMMER FREI',1024,280,(110,30,20,255),None),('scheune','HEU & HALFPIPE',None,1024,190,(250,240,214,255),(60,10,6,255)),('staubloch','STAUBLOCH',None,1024,200,(40,24,14,255),None)):
    schr(n,s,w,h,c,10+len(n),A,r_,.28,None,sub)
im,d=neu(1024,200,(196,150,92,255)); d.rectangle((8,8,1015,191),outline=(60,34,18,255),width=10); txt(d,(512,102),'STAUBLOCH HBF',fit('STAUBLOCH HBF',A,150,950),(60,34,18,255)); out('bahnhof',im,17,.1)
im,d=neu(512,640,(222,196,146,255)); txt(d,(256,62),'GESUCHT',f(A,96),(70,40,20,255)); d.rectangle((70,126,442,470),fill=(196,166,112,255),outline=(70,40,20,255),width=6); mops(d,256,330,140,True); txt(d,(256,520),'MOPS CASSIDY',fit('MOPS CASSIDY',A,70,450),(70,40,20,255)); txt(d,(256,592),'500 LECKERLI',fit('500 LECKERLI',A,64,430),(150,30,20,255)); out('wanted',im,18,.2)
im,d=neu(512,640); d.rectangle((26,26,486,614),fill=(236,226,196,255)); d.rectangle((56,56,456,584),fill=(255,190,96,255)); [d.rectangle((250,56,262,584),fill=(236,226,196,255)),d.rectangle((56,312,456,326),fill=(236,226,196,255))]; d.polygon([(56,56),(190,56),(56,300)],fill=(196,60,40,255)); d.polygon([(456,56),(322,56),(456,300)],fill=(196,60,40,255)); im.save('decal/fenster_w.png')
im,d=neu(768,768); d.ellipse((20,20,747,747),fill=(96,102,110,255),outline=(50,54,60,255),width=24); d.ellipse((120,120,647,647),fill=(130,138,148,255),outline=(60,64,72,255),width=14); [d.ellipse((384+300*math.cos(a)-24,384+300*math.sin(a)-24,384+300*math.cos(a)+24,384+300*math.sin(a)+24),fill=(190,196,204,255)) for a in np.radians(range(0,360,30))]; [d.line((384-200*math.cos(a),384-200*math.sin(a),384+200*math.cos(a),384+200*math.sin(a)),fill=(208,170,70,255),width=30) for a in np.radians((20,80,140))]; d.ellipse((310,310,458,458),fill=(208,170,70,255)); out('tresor',im,19,.05)
# Gemalte Horizonte
def verl(w,h,st): y=np.linspace(0,1,h); a=np.stack([np.interp(y,[s[0] for s in st],[s[1][k] for s in st]) for k in range(3)],1); return np.repeat(a[:,None],w,1)
w,h=1536,512; a=verl(w,h,[(0,(70,150,196)),(.42,(176,216,220)),(.60,(244,226,190)),(.605,(52,132,150)),(1,(18,70,96))]); n1=noise(h,w,5,6,31); n2=noise(h,w,3,6,32); y=np.linspace(0,1,h)[:,None]; wo=np.clip((n1*.6+n2*.4-.52)/.12,0,1)*np.clip((.56-y)/.1,0,1); a=a*(1-wo[...,None]*.9)+np.array([252,246,236])*wo[...,None]*.9; we=(np.sin((y*h)**1.02*.55+noise(h,w,14,4,33)*16)>.82)*(y>.615)*np.clip((y-.6)*3+.2,0,1); a=a*(1-.5*we[...,None])+np.array([226,240,240])*.5*we[...,None]; a*=(.88+.2*noise(h,w,40,3,34))[...,None]; im=Image.fromarray(np.dstack([a.clip(0,255),np.full((h,w),255)]).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im); d.polygon([(1080,308),(1128,262),(1180,250),(1226,284),(1290,296),(1330,308)],fill=(70,96,96,255)); d.polygon([(300,300),(340,322),(420,322),(452,300)],fill=(92,52,30,255)); [d.line((x,300,x,220),fill=(70,40,24,255),width=5) for x in(340,376,412)]; [d.polygon([(x-22,232),(x+22,232),(x+28,286),(x-28,286)],fill=(236,226,200,255)) for x in(340,376,412)]; [d.line((x,0,x,h),fill=(120,150,160,255),width=2) for x in(384,768,1152)]; im.save('decal/horizont.png')
w,h=1536,460; a=verl(w,h,[(0,(16,12,34)),(.5,(70,26,56)),(.85,(190,70,40)),(1,(240,130,50))]); n1=noise(h,w,5,6,41); a=a*(.7+.6*n1[...,None]); im=Image.fromarray(np.dstack([a.clip(0,255),np.full((h,w),255)]).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im); r=np.random.default_rng(4)
for q,(k,c) in enumerate(((1.0,(60,22,44)),(.75,(30,12,30)),(.5,(12,8,18)))):
    x=-20
    while x<w:
        b=int(r.integers(40,110)); H_=int(h*(.30+.42*r.random())*k)+30; d.rectangle((x,h-H_,x+b,h),fill=(*c,255)); r.random()<.3 and d.line((x+b/2,h-H_,x+b/2,h-H_-40),fill=(*c,255),width=4)
        for u in range(x+8,x+b-8,14):
            for v in range(h-H_+10,h,20): r.random()<.22 and d.rectangle((u,v,u+6,v+9),fill=(255,int(170+r.integers(0,50)),90,255))
        x+=b+int(r.integers(2,20))
im.save('decal/skyline.png')
im,d=neu(512,512); a=np.zeros((512,512,4)); Y_,X_=np.mgrid[0:512,0:512]; X_=(X_-255.5)/240; Y_=(Y_-255.5)/240; rr=np.hypot(X_,Y_); n=noise(512,512,3,6,51); l=np.clip(.25+.85*(-X_*.6-Y_*.5+np.sqrt(np.clip(1-rr**2,0,1))*.62),.03,1.2); c=np.where((n>.52)[...,None],np.array([70,120,60]),np.array([28,84,160])); c=np.where((noise(512,512,4,6,52)>.58)[...,None],np.array([236,240,246]),c); a[...,:3]=c*l[...,None]; a[...,3]=np.clip((1-rr)*60,0,1)*255; Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA').save('decal/erde.png')
# Filmplakate
def plakat(n,t1,t2,c1,c2,seed,art):
    im,d=neu(640,900,c1)
    if art==0: d.rectangle((0,470,640,900),fill=(20,16,30,255)); [d.rectangle((i*64,470-(i*53)%150,i*64+54,620),fill=(14,10,22,255)) for i in range(10)]; e=lambda x,y,u,v,q:d.ellipse((x-u,y-v,x+u,y+v),fill=q); e(320,390,230,170,(60,130,50,255)); [e(320+s*130,220,74,74,(60,130,50,255)) for s in(-1,1)]; [e(320+s*130,214,52,52,(250,220,60,255)) for s in(-1,1)]; [e(320+s*130,214,12,42,K) for s in(-1,1)]; d.chord((130,310,510,520),0,180,fill=(150,24,40,255)); d.polygon([(280,440),(360,440),(380,640),(260,640)],fill=(230,90,110,255))
    if art==1: d.ellipse((170,150,470,450),fill=(255,190,60,255)); d.rectangle((0,470,640,900),fill=c2); [d.polygon([(x,470),(x+q*.2,330),(x+q*.8,330),(x+q,470)],fill=(120,50,30,255)) for x,q in((-30,200),(440,240))]; mops(d,320,400,130,True)
    if art==2: [d.ellipse((x-2,y-2,x+2,y+2),fill=W) for x,y in np.random.default_rng(8).integers(0,640,(90,2))]; d.ellipse((60,430,580,950),fill=(150,150,156,255)); d.ellipse((400,70,560,230),fill=(60,120,200,255)); d.polygon([(280,400),(320,240),(360,400)],fill=(230,230,236,255)); d.rectangle((290,400,350,440),fill=R); d.polygon([(296,440),(344,440),(320,500)],fill=Y)
    if art==3: d.rectangle((0,0,640,900),fill=c1); d.rounded_rectangle((90,250,550,330),40,fill=(120,70,36,255)); [d.ellipse((x-34,330,x+34,398),fill=(240,236,220,255)) for x in(170,470)]; [d.line((320,240,320+300*math.cos(a),240+300*math.sin(a)),fill=(250,220,120,255),width=8) for a in np.radians(range(190,351,20))]
    y=650
    for s,h_,c in((t1,130,W),(t2,50,Y)): txt(d,(320,y+h_/2),s,fit(s,A,h_,590),c,4,K); y+=h_+26
    d.rectangle((6,6,633,893),outline=(240,230,200,255),width=12); out(n,im,seed,.05)
plakat('film1','QUAKOR','ER HATTE NUR EIN BISSCHEN HUNGER',(120,40,60,255),K,61,0); plakat('film2','STAUBLOCH','VIER ROLLEN. EIN GESETZ.',(220,110,50,255),(180,90,40,255),62,1); plakat('film3','MONDSÜCHTIG','LEICHTER ALS GEDACHT',(12,12,34,255),K,63,2); plakat('film4','DAS BRETT','JETZT AUCH IN LANGWEILIG',(30,90,100,255),K,64,3)
# Hinweise und Boden
def wegw(n,s,ar=None,bg=Y,fg=K,w=1024,h=150,seed=20):
    im,d=neu(w,h,bg); x=30
    if ar is not None: d.rounded_rectangle((18,16,h-2,h-16),14,fill=fg); pf(d,18+(h-20)/2,h/2,h*.30,ar,bg); x=h+24
    d.text((x,h/2+2),s,font=fit(s,A,int(h*.72),w-x-30),fill=fg,anchor='lm'); out(n,im,seed,.05)
wegw('w_ruhe','RUHE BITTE!  WIR DREHEN',None,(190,24,18,255),W,seed=21); wegw('w_fundus','FUNDUS',270,seed=22); wegw('w_mond','HALLE 1 · MOND',45,(28,60,90,255),W,seed=23); wegw('w_monster','HALLE 2 · MONSTER',45,(150,30,22,255),W,seed=24); wegw('w_schwer','ACHTUNG: SCHWERKRAFT REDUZIERT',None,(20,24,40,255),(150,220,255,255),seed=25); wegw('w_archiv','FILMARCHIV',0,seed=26)
im,d=neu(1024,1024); [d.rectangle((i*128,0,i*128+64,1024),fill=Y) for i in range(8)]; out('streifen',im,65,.6) if False else None
im,d=neu(1024,64); d.rectangle((0,8,640,56),fill=W); out('mitte',im,66,.55)
im,d=neu(256,512); d.polygon([(128,10),(246,190),(170,190),(170,500),(86,500),(86,190),(10,190)],fill=Y); out('pfeil',im,72,.55)
im,d=neu(1024,300); txt(d,(512,150),'STUNT',f(A,280),W); out('stunt',im,73,.6)
for n,s in(('p_regie','REGIE'),('p_diva','DIVA'),('p_mops','MOPS')): im,d=neu(512,256); d.rectangle((6,6,505,249),outline=W,width=12); txt(d,(256,130),s,fit(s,A,170,440),W); out(n,im,74,.5)
im,d=neu(512,512); d.line((70,70,442,442),fill=R,width=70); d.line((442,70,70,442),fill=R,width=70); out('kreuz',im,75,.5)
im,d=neu(1024,256); [d.polygon([(i*128,0),(i*128+64,0),(i*128+128,128),(i*128+64,128)],fill=W if i%2 else (20,20,24,255)) for i in range(8)]; d.rectangle((0,128,1024,256),fill=(20,20,24,255)); txt(d,(512,196),'NEBELGLANZ · SZENE 37 · KLAPPE 312',fit('NEBELGLANZ · SZENE 37 · KLAPPE 312',A,84,980),W); out('klappe',im,76,.05)
def graf(n,s,c1,c2,seed,w=1024,h=440):
    im,d=neu(w,h); fo=fit(s,M,300,w-110); txt(d,(w/2+14,h/2+18),s,fo,(10,10,16,235),26,(10,10,16,235)); txt(d,(w/2,h/2),s,fo,c1,16,W); g=np.asarray(im).astype(float).copy(); m=(np.abs(g[...,:3]-np.array(c1[:3])).sum(2)<60)&(g[...,3]>200); y=np.linspace(0,1,h)[:,None,None]; g[...,:3]=np.where(m[...,None],np.array(c1[:3])*(1-y)+np.array(c2[:3])*y,g[...,:3]); out(n,Image.fromarray(g.astype(np.uint8)),seed,.3)
graf('g1','ACTION',(255,120,60,255),(200,20,90,255),81); graf('g2','UND... CUT!',(60,220,240,255),(40,60,200,255),82); graf('g3','STUNT-DOUBLE',(140,240,90,255),(10,130,120,255),83); graf('g4','NOCH MAL!',(255,214,60,255),(240,80,40,255),84)
import glob; S=[]
for p in sorted(glob.glob('decal/*.png')): a=cv2.imread(p,-1); k=min(220/a.shape[1],150/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.full((156,226,3),110,np.uint8); m=a[...,3:]/255.; b[:a.shape[0],:a.shape[1]]=(b[:a.shape[0],:a.shape[1]]*(1-m)+a[...,:3]*m).astype(np.uint8); S.append(b)
S+=[S[0]*0]*((-len(S))%8); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+8]) for i in range(0,len(S),8)]))
