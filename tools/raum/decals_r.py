# Schilder, Bildschirme, Plakate, Bodenmarken und Graffiti der Raumstation (alles eigene Entwürfe)
QU_=open('/home/claude/studio/decals_s.py').read(); i=QU_.index("def stern("); exec(QU_[:QU_.index("# Schriftzug, Hall")]); exec(QU_[QU_.index("def wegw("):QU_.index("wegw('w_ruhe'")]); exec(QU_[QU_.index("def graf("):QU_.index("graf('g1'")])
OR=(226,92,24,255); TE=(24,150,150,255); CR=(238,230,208,255); DK=(16,20,28,255)
def schraube(d,x,y,r,c,c2=DK): # Wappen: Sechskantschraube mit Ring
    P=[(x+r*.62*math.cos(a),y+r*.62*math.sin(a)) for a in np.radians(np.arange(0,360,60)+12)]; d.polygon(P,fill=c); d.ellipse((x-r*.34,y-r*.34,x+r*.34,y+r*.34),fill=c2); d.rectangle((x-r*.26,y-r*.07,x+r*.26,y+r*.07),fill=c)
    for k in range(-3,4): e=lambda a,rr:(x+rr*1.0*math.cos(a)*math.cos(-.4)-rr*.30*math.sin(a)*math.sin(-.4),y+rr*1.0*math.cos(a)*math.sin(-.4)+rr*.30*math.sin(a)*math.cos(-.4)); d.line([e(a,r*(1.+k*.006)) for a in np.linspace(-.35,math.pi+.35,60)],fill=c,width=max(3,int(r*.05)))
im,d=neu(1536,400,DK); d.rectangle((0,0,1535,14),fill=OR); d.rectangle((0,386,1535,399),fill=TE); schraube(d,190,200,150,OR,DK); txt(d,(920,160),'SCHRAUBE LOCKER',fit('SCHRAUBE LOCKER',A,210,1080),CR); txt(d,(920,316),'R A U M S T A T I O N   ·   S E I T   G E S T E R N   I M   O R B I T',f(B,40),(250,190,90,255)); out('logo',im,1,.05)
im,d=neu(768,768); schraube(d,384,384,330,OR,CR); out('wappen',im,2,.15)
for n,s,c in(('m1','1',OR),('m2','2',TE),('m3','3',OR),('m4','4',TE)): im,d=neu(512,640); d.rounded_rectangle((14,14,497,625),50,outline=c,width=22); txt(d,(256,336),s,f(A,540),c); out(n,im,3,.3)
for i,(n,s,a) in enumerate((('w_fracht','FRACHT',180),('w_hangar','HANGAR',0),('w_labor','LABOR',90),('w_prom','PROMENADE',270),('w_kern','REAKTORKERN',90),('w_ring','WOHNRING',90),('w_ring2','ZUM KERN',270),('w_keller','MASCHINENDECK',270),('w_kuppel','GEWÄCHSKUPPEL',45),('w_lift','WELTRAUMLIFT',90),('w_huelle','AUSSENHAUT',0))): wegw(n,s,a,OR if i%2==0 else TE,W if i%2 else DK,seed=20+i)
wegw('w_schwer','DRAUSSEN: 40 % SCHWERKRAFT',None,DK,(140,220,255,255),seed=41); wegw('w_helm','HELM AUF? NA GUT, DANN HALT NICHT.',None,OR,DK,seed=42); wegw('w_post','ROHRPOST',45,(250,200,30,255),DK,seed=43); wegw('w_alien','BITTE NICHT FÜTTERN',None,(120,190,40,255),DK,seed=44); wegw('w_wind','WINDKANAL · FRISUR FESTHALTEN',180,Y,DK,seed=45); wegw('w_kernw','NICHT ANFASSEN. ERNSTHAFT.',None,(190,24,18,255),W,seed=46); wegw('w_scan','GANZKÖRPERSCAN: DURCHFAHREN',None,TE,W,seed=47); wegw('w_dock','DOCKTURM 42',None,OR,DK,seed=48); wegw('w_grav','SCHWERKRAFT-SCHALTER',None,(90,40,150,255),W,seed=49); wegw('w_mensa','MENSA  ·  HEUTE: TUBE',None,CR,DK,seed=50)
# Bildschirme
def schirm(n,w,h,seed,fn,c0=(6,18,26,255)):
    im,d=neu(w,h,c0); fn(d,w,h,np.random.default_rng(seed)); a=np.asarray(im).astype(float); a[::4,:,:3]*=.72; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'decal/{n}.png')
C1=(90,230,240,255); C2=(255,170,70,255); C3=(120,255,130,255)
def s_orbit(d,w,h,r):
    d.ellipse((w*.30,h*.62,w*1.1,h*1.9),fill=(20,70,110,255),outline=C1,width=5); [d.arc((w*.05-k,h*.18-k,w*1.3+k,h*1.7+k),180,330,fill=C1 if k==0 else (30,90,110,255),width=5 if k==0 else 2) for k in(0,26,52)]; d.ellipse((w*.34-12,h*.24-12,w*.34+12,h*.24+12),fill=C2); txt(d,(w*.27,h*.10),'ORBIT STABIL (ISH)',f(B,int(h*.10)),C1); [d.line((x,0,x,h),fill=(16,44,56,255)) for x in range(0,w,48)]
def s_graph(d,w,h,r):
    [d.line((x,0,x,h),fill=(14,44,54,255)) for x in range(0,w,40)]; [d.line((0,y,w,y),fill=(14,44,54,255)) for y in range(0,h,40)]
    for c,o,a in((C1,.35,.10),(C2,.55,.08),(C3,.75,.06)): v=np.cumsum(r.normal(0,1,90)); v=(v-v.mean())/np.abs(v).max(); d.line([(i*w/89,h*(o+a*q)) for i,q in enumerate(v)],fill=c,width=5)
    txt(d,(w*.5,h*.12),'KERN  98,6 %  ·  LAUNE  104 %',fit('KERN  98,6 %  ·  LAUNE  104 %',B,int(h*.11),w-40),C1)
def s_radar(d,w,h,r):
    c=(w/2,h/2); [d.ellipse((c[0]-q,c[1]-q,c[0]+q,c[1]+q),outline=(30,120,80,255),width=4) for q in(h*.14,h*.28,h*.44)]; d.pieslice((c[0]-h*.44,c[1]-h*.44,c[0]+h*.44,c[1]+h*.44),-70,-30,fill=(30,110,70,255)); [d.ellipse((x-7,y-7,x+7,y+7),fill=C3) for x,y in((w*.42,h*.3),(w*.62,h*.44),(w*.5,h*.72))]; txt(d,(w*.14,h*.1),'ENTE?',f(B,int(h*.09)),C2)
def s_text(d,w,h,r):
    for i,s in enumerate(('> DRUCK ........ OK','> SAUERSTOFF ... OK','> KAFFEE ....... KRITISCH','> SCHRAUBE 4711  LOCKER','> SKATER AN BORD: 1','> HAFTUNG: KEINE')): d.text((w*.05,h*(.06+i*.15)),s,font=f(B,int(h*.115)),fill=C2 if 'KRIT' in s or 'LOCKER' in s else C3)
def s_karte(d,w,h,r):
    d.rectangle((w*.40,h*.30,w*.60,h*.66),outline=C1,width=6); [d.rectangle(tuple(np.array(q)*[w,h,w,h]),outline=C1,width=4) for q in((.10,.36,.38,.60),(.62,.36,.88,.60),(.41,.05,.59,.28),(.41,.68,.59,.94))]; d.ellipse((w*.46,h*.42,w*.54,h*.54),fill=C2); txt(d,(w*.8,h*.1),'DU BIST HIER',f(B,int(h*.08)),C2); d.line((w*.72,h*.15,w*.52,h*.44),fill=C2,width=4)
for n,fn,sd in(('s_orbit',s_orbit,1),('s_graph',s_graph,2),('s_radar',s_radar,3),('s_text',s_text,4),('s_karte',s_karte,5)): schirm(n,768,448,sd,fn)
# Plakate
def alien(d,x,y,s,c=(130,210,60,255)):
    e=lambda a,b,u,v,q:d.ellipse((x+(a-u)*s,y+(b-v)*s,x+(a+u)*s,y+(b+v)*s),fill=q); e(0,0,.8,.7,c); [d.line((x+q*.3*s,y-.5*s,x+q*.55*s,y-1.05*s),fill=c,width=int(.10*s)) for q in(-1,1)]; [e(q*.55,-1.08,.14,.14,c) for q in(-1,1)]; [e(a,-.08,.22,.26,W) for a in(-.42,.06,.50)]; [e(a+.03,-.04,.10,.14,K) for a in(-.42,.06,.50)]; d.arc((x-.4*s,y+.05*s,x+.45*s,y+.52*s),10,170,fill=K,width=int(.08*s))
def plak(n,t1,t2,c1,c2,seed,art):
    im,d=neu(640,900,c1); r=np.random.default_rng(seed); [d.ellipse((x-q,y-q,x+q,y+q),fill=(*CR[:3],255)) for x,y,q in zip(r.integers(0,640,70),r.integers(0,620,70),r.choice([1,2,3],70))]
    if art==0: d.ellipse((90,150,550,610),fill=c2); d.arc((-20,300,660,470),165,375,fill=CR,width=18); d.polygon([(300,300),(330,180),(360,300)],fill=OR)
    if art==1: alien(d,320,400,190)
    if art==2: d.rounded_rectangle((90,370,550,440),36,fill=OR); [d.ellipse((x-30,440,x+30,500),fill=CR) for x in(170,470)]; [d.polygon([(550,380+i*22),(640,370+i*22),(550,394+i*22)],fill=Y) for i in range(3)]; schraube(d,320,220,110,CR,c1)
    if art==3: [d.ellipse((320-q,380-q,320+q,380+q),outline=c2 if i%2 else CR,width=22) for i,q in enumerate(range(50,280,46))]; d.rectangle((296,180,344,580),fill=OR)
    y=640
    for s,h_,c in((t1,130,CR),(t2,48,(250,200,110,255))): txt(d,(320,y+h_/2),s,fit(s,A,h_,590),c,4,K); y+=h_+26
    d.rectangle((6,6,633,893),outline=CR,width=12); out(n,im,seed,.05)
plak('pl1','UMLAUFBAHN','EINMAL RUM, IMMER RUM',(14,20,46,255),TE,61,0); plak('pl2','GLIBBER','BEISST NUR DIENSTAGS',(40,20,60,255),TE,62,1); plak('pl3','NULL G','NULL AUSREDEN',(10,50,60,255),TE,63,2); plak('pl4','DER KERN','SUMMT. DAS SOLL SO.',(60,16,14,255),TE,64,3)
# Fenster, Tür, Boden
im,d=neu(512,512); d.rounded_rectangle((20,20,491,491),60,fill=(24,30,38,255),outline=OR,width=22); d.line((256,40,256,470),fill=(90,96,104,255),width=10); [d.rounded_rectangle((70+q*200,90,240+q*200-40,250),24,fill=(90,190,220,255)) for q in(0,1)]; txt(d,(256,360),'ZU',f(A,90),(230,60,40,255)); out('tuer',im,70,.1)
im,d=neu(1024,128); [d.polygon([(i*64,0),(i*64+32,0),(i*64,128),(i*64-32,128)],fill=Y) for i in range(18)]; out('streif',im,71,.35)
im,d=neu(256,512); d.polygon([(128,10),(246,190),(170,190),(170,500),(86,500),(86,190),(10,190)],fill=OR); out('pfeil',im,72,.4)
im,d=neu(1024,1024); d.ellipse((24,24,999,999),outline=Y,width=34); d.ellipse((150,150,873,873),outline=W,width=16); [d.line((512+380*math.cos(a),512+380*math.sin(a),512+480*math.cos(a),512+480*math.sin(a)),fill=W,width=22) for a in np.radians(range(0,360,30))]; txt(d,(512,520),'H-42',f(A,300),W); out('lande',im,73,.4)
im,d=neu(512,512); d.ellipse((20,20,491,491),outline=(170,110,255,255),width=30); [pf(d,256+q*90,256,130,90 if q<0 else 270,(170,110,255,255),34) for q in(-1,1)]; out('gravi',im,74,.2)
im,d=neu(1024,96); [d.line((0,y,1024,y),fill=(238,230,208,255),width=8) for y in(16,80)]; out('bahn',im,75,.4)
graf('g1','ORBIT',(255,120,60,255),(200,20,90,255),81); graf('g2','KEIN OBEN',(60,220,240,255),(40,60,200,255),82); graf('g3','SCHWERELOS',(140,240,90,255),(10,130,120,255),83); graf('g4','T MINUS JETZT',(255,214,60,255),(240,80,40,255),84)
import glob; S=[]
for p in sorted(glob.glob('decal/*.png')): a=cv2.imread(p,-1); k=min(220/a.shape[1],150/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.full((156,226,3),110,np.uint8); m=a[...,3:]/255.; b[:a.shape[0],:a.shape[1]]=(b[:a.shape[0],:a.shape[1]]*(1-m)+a[...,:3]*m).astype(np.uint8); S.append(b)
S+=[S[0]*0]*((-len(S))%8); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+8]) for i in range(0,len(S),8)]))
