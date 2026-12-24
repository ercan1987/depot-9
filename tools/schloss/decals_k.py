# Bleiglasfenster, Ahnenbilder, Zifferblatt, Wappen, Fahnen, Schilder und Spukiges fürs Schloss (alles eigene Entwürfe)
QU_=open('/home/claude/studio/decals_s.py').read(); exec(QU_[:QU_.index("# Schriftzug, Hall")]); exec(QU_[QU_.index("def wegw("):QU_.index("wegw('w_ruhe'")]); exec(QU_[QU_.index("def graf("):QU_.index("graf('g1'")])
PI,GO_,GA_='pirata.ttf','grenze.ttf','garamond.ttf'; CR=(236,224,196,255); GD=(214,164,66,255); BO=(112,18,28,255); DK=(20,15,17,255); GR=(120,230,90,255)
SS=2
def bogen(w,h,fr=.86):   # Umriss des Spitzbogens in Bildpunkten
    hb=w*fr; R_=(w*w/4+hb*hb)/w; L_=[(w/2-(w/2-(R_-math.sqrt(max(R_*R_-(hb*t)**2,0)))),hb-hb*t) for t in np.linspace(0,1,24)]; return [(0,h)]+L_+[(w-x,y) for x,y in L_[::-1]]+[(w,h)]
def blei(n,art,seed,w=512,h=1084):
    r=np.random.default_rng(seed); W2,H2=w*SS,h*SS; farb=Image.new('RGBA',(W2,H2),(0,0,0,0)); d=ImageDraw.Draw(farb); L_=Image.new('L',(W2,H2),0); l=ImageDraw.Draw(L_)
    PAL=[(200,40,30),(30,90,190),(230,170,40),(40,130,60),(120,40,140),(210,110,30)]; al=150
    if art==1:   # Rauten in Bernstein mit farbigem Rand
        s=96*SS//2
        for j in range(-1,H2//s+2):
            for i in range(-1,W2//s+2):
                for o in(0,1): cx,cy=(i+.5*o)*s,(j+.5*o)*s*1.4; q=[(cx,cy-s*.7),(cx+s*.5,cy),(cx,cy+s*.7),(cx-s*.5,cy)]; c=PAL[r.integers(0,6)] if r.random()<.10 else (0,0,0); d.polygon(q,fill=(*c,al if c!=(0,0,0) else int(r.integers(0,46)))); l.polygon(q,outline=255,width=5*SS)
    if art==2:   # Fledermaus vor Vollmond
        for j in range(12):
            for i in range(5): x,y=i*W2/5,j*H2/12; q=[(x+r.uniform(-14,14)*SS,y+r.uniform(-14,14)*SS),(x+W2/5,y),(x+W2/5,y+H2/12),(x,y+H2/12)]; d.polygon(q,fill=(*((24,50,130) if j<8 else (60,20,90)),int(r.integers(110,190)))); l.line(q+[q[0]],fill=255,width=5*SS)
        cx,cy,R_=W2/2,H2*.42,W2*.36; d.ellipse((cx-R_,cy-R_,cx+R_,cy+R_),fill=(255,230,150,70)); l.ellipse((cx-R_,cy-R_,cx+R_,cy+R_),outline=255,width=8*SS); l.ellipse((cx-R_*.35,cy-R_*.82,cx+R_*.98,cy+R_*.62),outline=255,width=8*SS); d.ellipse((cx-R_*.35,cy-R_*.82,cx+R_*.98,cy+R_*.62),fill=(20,40,110,190)); [l.polygon([(x+(q*SS if k%2==0 else q*.4*SS)*math.cos(math.radians(k*36-90)),y+(q*SS if k%2==0 else q*.4*SS)*math.sin(math.radians(k*36-90))) for k in range(10)],outline=255,width=5*SS) for x,y,q in((W2*.22,H2*.14,34),(W2*.74,H2*.17,26),(W2*.5,H2*.08,22),(W2*.60,H2*.40,30))]
        for a in range(0,360,45): l.line((cx+R_*math.cos(math.radians(a)),cy+R_*math.sin(math.radians(a)),cx+R_*1.9*math.cos(math.radians(a)),cy+R_*1.9*math.sin(math.radians(a))),fill=255,width=5*SS)
    if art==3:   # Rosette über Streifen
        for i in range(4): x=i*W2/4; [(d.rectangle((x,y,x+W2/4,y+H2/9),fill=(*PAL[(i+j)%6],int(r.integers(80,170)))),l.rectangle((x,y,x+W2/4,y+H2/9),outline=255,width=5*SS)) for j in range(9) for y in[j*H2/9]]
        cx,cy=W2/2,H2*.34; [ (d.polygon([(cx,cy),(cx+W2*.42*math.cos(a-.36),cy+W2*.42*math.sin(a-.36)),(cx+W2*.47*math.cos(a),cy+W2*.47*math.sin(a)),(cx+W2*.42*math.cos(a+.36),cy+W2*.42*math.sin(a+.36))],fill=(*PAL[k%3],170)),l.polygon([(cx,cy),(cx+W2*.42*math.cos(a-.36),cy+W2*.42*math.sin(a-.36)),(cx+W2*.47*math.cos(a),cy+W2*.47*math.sin(a)),(cx+W2*.42*math.cos(a+.36),cy+W2*.42*math.sin(a+.36))],outline=255,width=6*SS)) for k,a in enumerate(np.radians(range(0,360,45)))]; l.ellipse((cx-40*SS,cy-40*SS,cx+40*SS,cy+40*SS),fill=255); d.ellipse((cx-30*SS,cy-30*SS,cx+30*SS,cy+30*SS),fill=(250,200,60,200))
    for x in((W2/2,) if art!=2 else ()): l.line((x,0,x,H2),fill=255,width=16*SS)
    for y in(H2*.36,H2*.68): l.line((0,y,W2,y),fill=255,width=10*SS)
    U=[(x*SS,y*SS) for x,y in bogen(w,h)]; M_=Image.new('L',(W2,H2),0); ImageDraw.Draw(M_).polygon(U,fill=255); l.line(U+[U[0]],fill=255,width=26*SS)
    a=np.asarray(farb).astype(float); b=np.asarray(L_)[...,None]/255.; m=np.asarray(M_)[...,None]/255.; q=np.where(b>.5,np.array([16,15,18,255.]),a); q=np.dstack([q[...,:3],q[...,3:]*m]); Image.fromarray(q.clip(0,255).astype(np.uint8),'RGBA').resize((w,h),Image.LANCZOS).save(f'decal/{n}.png')
for i in(1,2,3): blei('blei%d'%i,i,100+i)
# Zifferblatt: 13 Stunden
im,d=neu(1024,1024); d.ellipse((6,6,1017,1017),fill=(232,220,186,255)); d.ellipse((6,6,1017,1017),outline=(70,48,20,255),width=22); d.ellipse((190,190,833,833),outline=(70,48,20,255),width=8)
for i,s in enumerate(['XIII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']):
    a=math.radians(-90+i*360/13); t=Image.new('RGBA',(260,150),(0,0,0,0)); ImageDraw.Draw(t).text((130,75),s,font=f(GA_,112),fill=(40,26,14,255) if i else (150,20,20,255),anchor='mm'); t=t.rotate(-math.degrees(a)-90,expand=True,resample=Image.BICUBIC); im.alpha_composite(t,(int(512+405*math.cos(a)-t.size[0]/2),int(512+405*math.sin(a)-t.size[1]/2)))
for i in range(65): a=math.radians(i*360/65); d.line((512+318*math.cos(a),512+318*math.sin(a),512+(296 if i%5 else 272)*math.cos(a),512+(296 if i%5 else 272)*math.sin(a)),fill=(70,48,20,255),width=5 if i%5 else 11)
d.ellipse((470,470,554,554),fill=(70,48,20,255)); out('uhr',im,5,.10)
# Wappen: Fledermaus über gekreuzten Brettern
def fleder(d,x,y,s,c): d.polygon([(x+a*s,y+b*s) for a,b in((-.95,-.25),(-.62,-.42),(-.34,-.22),(-.14,-.34),(-.10,-.52),(0,-.40),(.10,-.52),(.14,-.34),(.34,-.22),(.62,-.42),(.95,-.25),(.78,.12),(.56,.02),(.36,.24),(.16,.12),(0,.42),(-.16,.12),(-.36,.24),(-.56,.02),(-.78,.12))],fill=c)
def brett(d,x,y,l,a,c):
    u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); p=lambda i,j:tuple(np.array([x,y])+u*i*l+v*j*l); d.line([p(-.5,-.05),p(-.40,0),p(.40,0),p(.5,-.05)],fill=c,width=int(l*.07),joint='curve'); [d.ellipse((*(np.array(p(q,.07))-l*.045),*(np.array(p(q,.07))+l*.045)),fill=CR) for q in(-.28,.28)]
def wappen(n,c0,c1):
    im,d=neu(640,768); S=[(40,40),(600,40),(600,400),(560,560),(460,670),(320,740),(180,670),(80,560),(40,400)]; d.polygon(S,fill=c0); d.polygon([(320,40),(600,40),(600,400),(560,560),(460,670),(320,740)],fill=c1); d.line(S+[S[0]],fill=GD,width=26,joint='curve'); brett(d,320,500,380,.75,GD); brett(d,320,500,380,math.pi-.75,GD); fleder(d,320,240,230,CR); out(n,im,7,.10)
wappen('wappen',BO,DK); wappen('wappen2',(26,52,44,255),DK)
def fahne(n,c0,c1,art):
    im,d=neu(420,1200); d.polygon([(10,0),(410,0),(410,1050),(210,1190),(10,1050)],fill=c0); d.line([(28,0),(28,1040),(210,1168),(392,1040),(392,0)],fill=GD,width=12); fleder(d,210,300,180,GD) if art==0 else brett(d,210,320,330,.9,GD); txt(d,(210,640),'K',f(PI,420),GD); d.line((60,860,360,860),fill=c1,width=26); d.line((60,910,360,910),fill=c1,width=10); out(n,im,8,.08)
fahne('fahne1',BO,CR,0); fahne('fahne2',(22,44,40,255),GD,1); fahne('fahne3',(40,26,66,255),CR,0)
# Schilder
def schildh(n,s,sub=None,w=1024,h=230,c=CR,bg=(58,36,20,255),seed=9,fo=PI):
    im,d=neu(w,h); r=np.random.default_rng(seed); P=[(8+r.integers(0,12),10+r.integers(0,14))]+[(x,8+int(r.integers(0,12))) for x in range(80,w-60,120)]+[(w-10-r.integers(0,22),14),(w-8,h/2),(w-14-r.integers(0,20),h-12)]+[(x,h-8-int(r.integers(0,12))) for x in range(w-80,60,-120)]+[(10,h-14)]; d.polygon(P,fill=bg)
    for y in range(18,h-10,13): d.line([(12,y),(w/2,y+int(r.integers(-4,5))),(w-14,y)],fill=(bg[0]-14,bg[1]-9,bg[2]-6,255),width=3)
    y=h*.5 if not sub else h*.40; txt(d,(w/2+3,y+4),s,fit(s,fo,int(h*(.74 if not sub else .58)),w-80),(0,0,0,160)); txt(d,(w/2,y),s,fit(s,fo,int(h*(.74 if not sub else .58)),w-80),c); sub and txt(d,(w/2,h*.81),sub,fit(sub,GA_,int(h*.20),w-90),c); [d.ellipse((x-7,h/2-7,x+7,h/2+7),fill=(24,20,18,255)) for x in(30,w-32)]; out(n,im,seed,.12)
for i,(n,s,sub) in enumerate((('logo','Schloss Knarzenstein','Rollbrettfreundlich seit 1313'),('w_gruft','Zur Gruft','Vorsicht, bissig'),('w_bib','Bibliothek','Flüstern. Und rollen.'),('w_labor','Hexenküche','Nichts trinken, was winkt'),('w_ahnen','Ahnengalerie','Sie schauen nur'),('w_dach','Aufs Dach','Auf eigene Gefahr'),('w_turm','Uhrturm','Glocke bitte nicht reizen'),('w_kapelle','Kapelle','Dach fehlt. War so.'),('w_friedhof','Friedhof','Ruhezeiten: ewig'),('w_graben','Burggraben','Krokodile haben Urlaub'),('w_kutsche','Geisterkutsche','Pferde sind blass, ziehen aber'),('w_kanone','Burgkanone','Passagiere: 1'),('w_geheim','Hier ist kein Geheimgang',None),('w_spiegel','Bitte nicht hineinfahren',None),('w_beinhaus','Beinhaus','Alle da'),('w_schatz','Privat',None),('w_teppich','Fliegender Teppich','Nicht ausklopfen'),('w_lift','Aufzug','Knarzt. Hält.'),('w_brunnen','Wunschbrunnen','Einwurf nur mit Brett'),('w_wehr','Wehrgang','Linksverkehr'))): schildh(n,s,sub,h=230 if sub else 170,seed=30+i)
# Grabinschriften
for i,(a,b) in enumerate((('HIER RUHT','Kunigunde. Meistens.'),('BALDUR','Der Kürbis war stärker'),('UNBEKANNT','Sagte noch: Halt mal'),('ONKEL WIM','Bin gleich zurück'),('LEER','Zimmer frei'),('ULF VON SCHIEF','Bremste nie'))): im,d=neu(512,420); txt(d,(256,120),a,fit(a,GO_,110,460),(24,24,26,255)); txt(d,(256,235),b,fit(b,GA_,56,460),(24,24,26,255)); brett(d,256,340,200,.0,(24,24,26,255)) if i%2 else fleder(d,256,340,90,(24,24,26,255)); out('grab%d'%(i+1),im,60+i,.35)
# Ahnenbilder: gemalte Köpfe mit Rahmen
def ahne(n,seed,art,name):
    w,h=560,760; r=np.random.default_rng(seed); y=np.linspace(0,1,h)[:,None]; g=noise(h,w,5,5,seed); base=np.array([(46,34,24),(24,38,34),(44,22,26),(30,28,46)][seed%4]); a=base*(.6+.9*g)[...,None]*(1.25-.75*np.abs(np.linspace(-1,1,w))[None,:,None]**1.5); im=Image.fromarray(np.dstack([a.clip(0,255),np.full((h,w),255)]).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im); cx,cy=w/2,h*.40
    e=lambda x,y_,u,v,q:d.ellipse((cx+x-u,cy+y_-v,cx+x+u,cy+y_+v),fill=q); H_=[(222,176,140,255),(196,206,184,255),(214,190,170,255),(232,226,210,255),(150,180,120,255),(206,160,130,255)][art]; S2=tuple(int(q*.72) for q in H_[:3])+(255,)
    d.polygon([(cx-210,h),(cx-150,cy+190),(cx-60,cy+130),(cx+60,cy+130),(cx+150,cy+190),(cx+210,h)],fill=[(70,16,24,255),(24,24,40,255),(40,60,44,255),(18,16,20,255),(70,50,26,255),(56,30,70,255)][art]); e(0,60,52,110,S2); e(0,0,104,132,H_); e(34,14,70,116,S2) if False else None
    if art==0: [e(q*96,20,30,90,(236,232,226,255)) for q in(-1,1)]; e(0,-100,112,66,(236,232,226,255)); [e(math.cos(t)*110,140+math.sin(t)*20,34,24,(240,236,228,255)) for t in np.linspace(0,math.pi,7)]     # Perücke, Halskrause
    if art==1: d.polygon([(cx-104,cy-60),(cx-60,cy-140),(cx+60,cy-140),(cx+104,cy-60),(cx+40,cy-96),(cx,cy-52),(cx-40,cy-96)],fill=(20,18,22,255)); d.polygon([(cx-150,cy+190),(cx-120,cy+30),(cx-50,cy+140)],fill=BO); d.polygon([(cx+150,cy+190),(cx+120,cy+30),(cx+50,cy+140)],fill=BO); [d.polygon([(cx+q*22-7,cy+74),(cx+q*22+7,cy+74),(cx+q*22,cy+96)],fill=W) for q in(-1,1)]
    if art==2: d.pieslice((cx-124,cy-190,cx+124,cy+40),180,360,fill=(120,124,130,255)); d.rectangle((cx-130,cy-84,cx+130,cy-64),fill=GD); d.rectangle((cx-8,cy-84,cx+8,cy+40),fill=(120,124,130,255)); d.line((cx,cy-186,cx+90,cy-260),fill=(180,30,30,255),width=34)
    if art==3: e(0,0,104,132,H_)
    if art==4: d.polygon([(cx-190,cy-76),(cx+190,cy-76),(cx+70,cy-110),(cx+30,cy-330),(cx-70,cy-110)],fill=(18,16,22,255)); d.rectangle((cx-72,cy-112,cx+72,cy-90),fill=(110,50,140,255)); d.polygon([(cx-6,cy-6),(cx+54,cy+52),(cx-2,cy+44)],fill=S2)
    if art==5: [d.polygon([(cx+q*40,cy-104),(cx+q*104,cy-190),(cx+q*100,cy-60)],fill=H_) for q in(-1,1)]; [d.line((cx+q*30,cy+44+k*12,cx+q*150,cy+30+k*22),fill=CR,width=4) for q in(-1,1) for k in(-1,0,1)]
    if art==3: [e(q*42,-4,32,36,(18,14,12,255)) for q in(-1,1)]; d.polygon([(cx-12,cy+48),(cx+12,cy+48),(cx,cy+20)],fill=(18,14,12,255)); [d.line((cx+k*18,cy+70,cx+k*18,cy+104),fill=(18,14,12,255),width=5) for k in range(-3,4)]; [e(q*42,2,7,7,(255,120,40,255)) for q in(-1,1)]
    else:
        [e(q*40,-12,23,17,(246,242,230,255)) for q in(-1,1)]; [e(q*40+7,-10,11,12,(30,20,18,255)) for q in(-1,1)]; [d.arc((cx+q*40-32,cy-58,cx+q*40+32,cy-14),200,340,fill=(60,40,30,255),width=10) for q in(-1,1)]; d.line([(cx,cy-6),(cx+13,cy+34),(cx-6,cy+40)],fill=S2,width=8,joint='curve'); d.arc((cx-44,cy+34,cx+44,cy+88),20 if art!=2 else 200,160 if art!=2 else 340,fill=(110,36,34,255),width=8)
        if art in(0,2): d.line([(cx-54,cy+58),(cx-14,cy+48),(cx,cy+54),(cx+14,cy+48),(cx+54,cy+58)],fill=(70,48,30,255),width=14,joint='curve')
    a=np.asarray(im).astype(float); pin=noise(h,w,46,3,seed+5); a[...,:3]*=(.80+.36*pin)[...,None]; a[...,:3]*=(1-.45*(np.hypot(np.linspace(-1,1,w)[None],np.linspace(-1,1,h)[:,None])**3).clip(0,1))[...,None]; im=Image.fromarray(a.clip(0,255).astype(np.uint8),'RGBA'); d=ImageDraw.Draw(im); d.rectangle((0,0,w-1,h-1),outline=(150,104,34,255),width=44); d.rectangle((8,8,w-9,h-9),outline=(222,176,80,255),width=8); d.rectangle((34,34,w-35,h-35),outline=(70,44,14,255),width=8); d.rectangle((cx-150,h-46,cx+150,h-6),fill=(222,176,80,255)); txt(d,(cx,h-27),name,fit(name,GA_,32,280),(50,30,10,255)); im.save(f'decal/{n}.png')
for i,(a,b) in enumerate(((0,'Freiherr Puder'),(1,'Graf Zahnlos'),(2,'Ritter Rostfrei'),(3,'Tante Adelheid'),(4,'Muhme Warzelin'),(5,'Baron Miau'))): ahne('ahne%d'%(i+1),200+i,a,b)
# Böden und Wände: Hexenkreis, Spinnennetz, Kreide, Kampfspuren, Karte
im,d=neu(1024,1024); [d.ellipse((q,q,1023-q,1023-q),outline=GR,width=12) for q in(16,96)]; P=[(512+400*math.cos(math.radians(-90+i*360*3/8)),512+400*math.sin(math.radians(-90+i*360*3/8))) for i in range(9)]; d.line(P,fill=GR,width=11,joint='curve'); [txt(d,(512+456*math.cos(a),512+456*math.sin(a)),c,f(GO_,58),GR) for a,c in zip(np.radians(np.arange(-90,270,360/20)),'KNARZENSTEINOLLIEHEX')]; brett(d,512,512,330,.3,GR); out('kreis',im,81,.25)
def netz(n,seed,ecke):
    im,d=neu(768,768); r=np.random.default_rng(seed); c0=(0,0) if ecke else (384,384); A=np.radians(np.linspace(4,86,7) if ecke else np.arange(0,360,30)); Rm=1000 if ecke else 380; Le=[Rm*r.uniform(.62,.98) for _ in A]; c=(216,220,226,190); [d.line((*c0,c0[0]+l*math.cos(a),c0[1]+l*math.sin(a)),fill=c,width=4) for a,l in zip(A,Le)]
    for k in range(1,9):
        P=[(c0[0]+l*k/8.6*math.cos(a),c0[1]+l*k/8.6*math.sin(a)) for a,l in zip(A,Le)]; P+=[] if ecke else [P[0]]
        for p,q in zip(P[:-1],P[1:]): m=((p[0]+q[0])/2*.93+c0[0]*.07,(p[1]+q[1])/2*.93+c0[1]*.07); d.line([p,m,q],fill=c,width=3)
    im.save(f'decal/{n}.png')
netz('netz1',91,True); netz('netz2',92,False)
im,d=neu(1024,700,(196,164,108,255)); r=np.random.default_rng(12); [d.line([(x,0),(x+int(r.integers(-30,30)),700)],fill=(176,142,90,255),width=3) for x in range(80,1024,190)]; BR=(70,38,18,255); d.rectangle((330,180,640,470),outline=BR,width=9); d.rounded_rectangle((250,110,720,550),70,outline=BR,width=7); d.rectangle((100,40,900,640),outline=BR,width=14); d.ellipse((560,130,650,220),outline=BR,width=9); [d.line((160+i*40,560,160+i*40,600),fill=BR,width=6) for i in range(6)]; d.line([(180,500),(300,420),(420,520),(540,380),(610,410)],fill=(170,20,20,255),width=9); d.line((590,390,630,430),fill=(170,20,20,255),width=14); d.line((630,390,590,430),fill=(170,20,20,255),width=14); txt(d,(700,90),'Knarzenstein',f(PI,84),BR); txt(d,(230,90),'Schatz?',f(PI,64),(170,20,20,255)); out('karte',im,82,.03)
im,d=neu(512,900); d.rectangle((0,0,511,899),fill=(54,34,20,255)); [d.rectangle((i*102+4,0,i*102+98,899),fill=(74+(i%2)*10,46+(i%2)*6,26,255)) for i in range(5)]; [d.rectangle((0,y,511,y+46),fill=(30,28,30,255)) for y in(120,690)]; [d.ellipse((x-9,y+14,x+9,y+32),fill=(90,88,92,255)) for y in(120,690) for x in range(30,512,64)]; d.ellipse((400,420,460,480),outline=(120,118,124,255),width=12); out('tuer',im,83,.04)
graf('g1','BUH!',(150,255,110,255),(20,140,90,255),84); graf('g2','SPUK DICH',(210,120,255,255),(90,30,190,255),85); graf('g3','ZU ALT FÜR HELL',(255,190,70,255),(230,70,30,255),86); graf('g4','KEINE GEISTERFAHRER',(110,220,255,255),(40,70,210,255),87)
im,d=neu(1024,96); d.rectangle((0,30,1023,66),fill=GD); out('gold',im,88,.35); im,d=neu(256,512); d.polygon([(128,10),(246,190),(170,190),(170,500),(86,500),(86,190),(10,190)],fill=GR); out('pfeil',im,72,.35)
import glob; S=[]
for p in sorted(glob.glob('decal/*.png')): a=cv2.imread(p,-1); k=min(220/a.shape[1],190/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.full((196,226,3),120,np.uint8); m=a[...,3:]/255.; b[:a.shape[0],:a.shape[1]]=(b[:a.shape[0],:a.shape[1]]*(1-m)+a[...,:3]*m).astype(np.uint8); S.append(b)
S+=[S[0]*0]*((-len(S))%8); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+8]) for i in range(0,len(S),8)]))
