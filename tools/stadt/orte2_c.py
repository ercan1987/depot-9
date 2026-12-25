B2=lambda x0,x1,z0,z1:sg.box(x0,z0,x1,z1)
def gebaeude(g,h,lay,f=None,seed=.4,dach=True,erd=None):
    q=ecken(g); HOCH.append((g,h+.8))
    for i in range(len(q)):
        a,b=q[i],q[(i+1)%len(q)]; n=aussen(a,b,g); y0=GY
        if erd: leer(a,b,GY,E0,erd,n); y0=E0
        wand(a,b,y0,h,lay,n,seed); leer(a,b,h,h+.85,GES.get(lay,'beton'),n)
    dach and dachauf(g,h,h,'x',seed)
def baumkasten(x,z,s=1.3,h=.5,lay='granit',name='Pflanzkasten'): sims(x-s,x+s,z-s,z+s,GY,h,lay,name); M.poly(B2(x-s+.25,x+s-.25,z-s+.25,z+s-.25),GY+h+.01,'erde',2.,solid=None); setz('Baum_%d'%q_.integers(3),x,z,q_.uniform(0,6),y=GY+h,sc=q_.uniform(.8,1.05))
# ================= Zentralpark
P=PARK.buffer(-.0); parkg=next(b['gw'] for b in BL if b['v']=='park'); TEICH=affinity.scale(sg.Point(-112,-178).buffer(1,quad_segs=10),34,19).union(affinity.scale(sg.Point(-86,-188).buffer(1,quad_segs=8),20,13)).buffer(-3).buffer(3)
WEG=[sg.LineString([(-172,-150),(-140,-142),(-100,-146),(-60,-150),(-20,-150),(20,-150),(52,-150)]),sg.LineString([(-60,-235),(-56,-205),(-44,-175),(-20,-150),(-34,-120),(-60,-90),(-60,-65)]),sg.LineString([(-150,-235),(-154,-205),(-150,-172),(-140,-142),(-150,-110),(-128,-84),(-90,-80),(-60,-90),(-20,-84),(20,-96),(34,-124),(20,-150),(32,-182),(12,-214),(-30,-222),(-56,-205),(-90,-214),(-128,-206),(-154,-205)])]
wege=unary_union([w.buffer(2.2,join_style='round') for w in WEG]).union(sg.Point(-20,-150).buffer(18.5)).union(B2(-142,-112,-104,-85)); wege=wege.intersection(parkg.buffer(-.3))
rand=parkg.difference(parkg.buffer(-3.2)); loecher=unary_union([beckf(k) for k in('brunnen','hof')]); wege=wege.union(rand.difference(parkg.difference(parkg.buffer(-.3)))).difference(loecher).difference(TEICH)
kacheln(parkg.difference(parkg.buffer(-.3)),GY,'granit',3.)
kacheln(wege,GY,'pflaster',4.); wiese=parkg.buffer(-.3).difference(wege).difference(TEICH).difference(loecher); kacheln(wiese,GY,'gras',5.,solid='asphalt')
q=np.array(parkg.exterior.coords)
for a,c in zip(q[:-1],q[1:]): np.linalg.norm(c-a)>.02 and leer(a,c,0.,GY,'granit',aussen(a,c,parkg),3.)
[M.rail('Bordstein',[(p[0],GY+.02,p[1]) for p in q[i:i+31]],'ledge') for i in range(0,len(q)-1,30)]
q=np.array(TEICH.exterior.coords)   # Teich: Steinrand, flaches Becken
for a,c in zip(q[:-1],q[1:]): n=-aussen(a,c,TEICH); leer(a,c,GY-1.1,GY,'beton',n,3.)
M.poly(TEICH,GY-1.1,'erde',4.,solid='asphalt'); WASSER.append([[round(float(v),2) for v in p] for p in q[:-1]]+[GY-.35]); 
# gewölbte Brücke über den Teich
nb=22; br=[(-92.+0*i,GY+2.1*math.sin(math.pi*i/nb),-212.+i*48./nb) for i in range(nb+1)]
for a,b in zip(br[:-1],br[1:]):
    M.quad((a[0]-2.2,a[1],a[2]),(a[0]+2.2,a[1],a[2]),(b[0]+2.2,b[1],b[2]),(b[0]-2.2,b[1],b[2]),'holz',n=(0,1,0),sc=2.,solid='ramp_wood'); M.quad((a[0]-2.2,a[1]-.3,a[2]),(a[0]+2.2,a[1]-.3,a[2]),(b[0]+2.2,b[1]-.3,b[2]),(b[0]-2.2,b[1]-.3,b[2]),'holz',n=(0,-1,0),sc=2.)
    for s in(-2.2,2.2): M.quad((a[0]+s,a[1]-.3,a[2]),(b[0]+s,b[1]-.3,b[2]),(b[0]+s,b[1],b[2]),(a[0]+s,a[1],a[2]),'granit',n=(s,0,0),sc=2.)
for s in(-2.1,2.1): stange('Parkbrücke',[(p[0]+s,p[1]+.8,p[2]) for p in br],lay='gruen',st=1.6)
becken(*[BECK['brunnen'][i] for i in(0,1,2,3)],GY,BECK['brunnen'][4],BECK['brunnen'][5],lay='granit',name='Brunnenbecken',boden='pflaster',eck=BECK['brunnen'][6]); M.dreh((-20,GY-2.1,-150),[(1.5,0),(1.4,.4),(.7,.6),(.5,2.6),(1.9,3.1),(1.95,3.3),(.2,3.4),(.35,4.6),(.1,5.4)],'granit',16,'concrete')
becken(*[BECK['hof'][i] for i in(0,1,2,3)],GY,BECK['hof'][4],BECK['hof'][5],lay='beton',name='Parkbowl',eck=BECK['hof'][6])
for i in range(8): w=i*math.tau/8+math.pi/8; x,z=-20+16.6*math.cos(w),-150+16.6*math.sin(w); setz('Bank',x,z,math.atan2(-(x+20),-(z+150))+math.pi)
def imgras(x,z,r_=2.5): return wiese.contains(sg.Point(x,z).buffer(r_))
z_=0
while z_<150:
    x,z=q_.uniform(-168,48),q_.uniform(-231,-69)
    if imgras(x,z) and not any(abs(m[0]-x)+abs(m[2]-z)<6 for t in('Baum_0','Baum_1','Baum_2') for m in MOE.get(t,[])[-400:]): setz('Baum_%d'%q_.integers(3),x,z,q_.uniform(0,6),sc=q_.uniform(1.0,1.75))
    z_+=1
for w in WEG:
    for d in np.arange(6,w.length-4,19.):
        p=w.interpolate(d); k=w.interpolate(d+.5); n=np.array([-(k.y-p.y),k.x-p.x]); n/=np.linalg.norm(n); s=1 if int(d/19)%2 else -1; x,z=p.x+n[0]*2.6*s,p.y+n[1]*2.6*s
        if imgras(x,z,.3) or True:
            if not TEICH.buffer(1).contains(sg.Point(x,z)) and math.hypot(x+20,z+150)>19.5: setz('Laterne',x,z,gyaw(-n*s)) if int(d/19)%3!=2 else setz('Bank',x-n[0]*.2*s,z-n[1]*.2*s,gyaw(-n*s)+0)
# ================= Marktplatz mit Bühne und Treppenset
Y1=GY+1.2; M.box(-46,46,GY,Y1,38,51,'granit',sc=3.,skip='bn'); [leer((a,38),(b,38),GY,Y1,'granit',(0,-1),3.) for a,b in((-46,-12),(12,46))]; treppe_(-12,12,34.4,38,GY,Y1,8,hand=(-4.5,4.5),name='Marktgeländer')
for s in(-1,1): x=s*13.; M.box(x-.9,x+.9,GY,Y1+.55,38,39.6,'granit',sc=2.); rampe((x,GY+.45,33.6),(x,Y1+.55,38),1.8,'granit','granit','concrete',GY); [M.rail('Markt-Hubba',[(x+k*.9,GY+.47,33.6),(x+k*.9,Y1+.57,38.),(x+k*.9,Y1+.57,39.6)],'ledge') for k in(-1,1)]
M.rail('Bühnenkante',[(-46,Y1+.02,38),(-14,Y1+.02,38)],'ledge'); M.rail('Bühnenkante',[(14,Y1+.02,38),(46,Y1+.02,38)],'ledge'); [rampe((s*46+s*8,GY,44.5),(s*46,Y1,44.5),8.,'beton','granit') for s in(-1,1)] if False else [rampe((s*30,GY,28.),(s*30,Y1,38.),6.,'beton','granit') for s in(-1,1)]
quarter((-22,Y1,47.2),(22,Y1,47.2),(0,1),2.6,2.2,1.2,'beton','granit','Markt-Quarter',surf='ramp_concrete')
[sims(x-3.2,x+3.2,z-.45,z+.45,GY,.46,'granit','Marktkante',top='schwarz') for x,z in((-38,20),(-24,20),(24,20),(38,20))]; [baumkasten(x,z) for x in(-46,-10,10,46) for z in(12,)]; [setz('Imbiss',x,9.4,0.) for x in(-32,-20,20,32)]
M.dreh((0,GY,22),[(3.2,0),(3.2,.42),(2.6,.42),(2.6,.44),(.9,.5),(.8,2.4),(1.,2.6),(.01,2.6)],'granit',20,'concrete'); M.rail('Denkmalrand',[(3.2*math.cos(w),GY+.44,22+3.2*math.sin(w)) for w in np.linspace(0,math.tau,25)],'ledge')
# ================= Schulhof
sch=B2(-290,-190,127,140); gebaeude(sch,E0+3*FH,'f_ziegel1','x',.3,erd='ziegel'); leer((-246,140.03),(-234,140.03),GY,3.4,'gruen',(0,1),2.,solid=None)
for x0,x1 in((-288,-250),(-230,-196)): rampe(((x0+x1)/2,GY,146.4),((x0+x1)/2,GY+1.9,142.4),x1-x0,'asphalt2','asphalt2'); M.quad((x0,GY+1.9,140),(x1,GY+1.9,140),(x1,GY+1.9,142.4),(x0,GY+1.9,142.4),'asphalt2',n=(0,1,0),solid='asphalt'); [M.quad((x,GY,140),(x,GY,142.4),(x,GY+1.9,142.4),(x,GY+1.9,140),'asphalt2',n=(s,0,0)) for x,s in((x0,-1),(x1,1))]; stange('Schulbank-Geländer',[(x0+2,GY+2.7,141.6),(x1-2,GY+2.7,141.6)],lay='blau')
for cx in(-272,-218):   # Basketballfelder
    for s in(-1,1): x=cx+s*12.; M.rohr([(x,GY,160),(x,GY+3.4,160),(x-s*1.2,GY+3.7,160)],.08,'metall',8,'metal'); M.box(x-s*1.25-.04,x-s*1.25+.04,GY+2.9,GY+3.95,159.1,160.9,'weiss',skip='',solid='metal'); w=np.linspace(0,math.tau,15); M.rohr([(x-s*1.65+.24*math.cos(a),GY+3.05,160+.24*math.sin(a)) for a in w],.02,'rot',5); ORTE.setdefault('koerbe',[]).append([x-s*1.65,GY+3.05,160.])
    strich((cx-14,152.5),(cx+14,152.5),.08,'farbe',GY+.012); strich((cx-14,167.5),(cx+14,167.5),.08,'farbe',GY+.012); strich((cx,152.5),(cx,167.5),.08,'farbe',GY+.012); [strich((cx+s*14,152.5),(cx+s*14,167.5),.08,'farbe',GY+.012) for s in(-1,1)]
[sims(x-1.6,x+1.6,154-.4,154+.4,GY,.48,'holz','Picknickbank',kind='wood') or M.box(x-1.6,x+1.6,GY+.72,GY+.78,155.2-.45,155.2+.45,'holz',skip='') or M.rail('Picknicktisch',[(x-1.6,GY+.80,155.2-.45),(x+1.6,GY+.80,155.2-.45)],'wood') or M.box(x-.08,x+.08,GY,GY+.72,155.1,155.3,'schwarz') for x in(-250,-245,-240)]
quarter((-193.5,GY,150),(-193.5,GY,170),(1,0),2.6,2.2,1.4,'holz','holz','Schul-Quarter'); zaun([(-291,142),(-291,174.4),(-252,174.4)],3.4); zaun([(-244,174.4),(-189,174.4),(-189,142)],3.4)
# ================= Kirchplatz
ki=B2(-384,-334,198,216); gebaeude(ki,11.,'f_kalk','x',.6,dach=False,erd='kalk'); zc=207.
for s in(-1,1): M.quad((-385,10.8,zc+s*10),(-333,10.8,zc+s*10),(-333,20.5,zc),(-385,20.5,zc),'dachpappe',n=(0,1,s),sc=4.); 
for x,s in((-384,-1),(-334,1)): M.tri([(x,11.8,198),(x,11.8,216),(x,20.,207)],[(0,1),(3,1),(1.5,0)],'kalk',n=(s,0,0))
tu=B2(-396,-386,202,212); gebaeude(tu,27.,'f_kalk','x',.62,dach=False,erd='kalk'); HOCH.append((tu,30.)); P_t=[(-396.6,201.4),(-385.4,201.4),(-385.4,212.6),(-396.6,212.6)]; [M.tri([(a[0],27.8,a[1]),(b[0],27.8,b[1]),(-391,44,207)],[(0,2),(2,2),(1,0)],'dachpappe',n=(((a[0]+b[0])/2+391),.4,((a[1]+b[1])/2-207))) for a,b in zip(P_t,P_t[1:]+P_t[:1])]
M.box(-404,-396,GY,GY+1.35,201,213,'granit',sc=2.,skip='bw'); treppe_(-407.6,-404,201,213,GY,GY+1.35,9,ax='x',hand=(207,),name='Kirchengeländer')
for z in(200.4,213.6): M.box(-404,-396,GY,GY+1.9,z-.6,z+.6,'granit',sc=2.); rampe((-408.4,GY+.45,z),(-404,GY+1.9,z),1.2,'granit','granit','concrete',GY); [M.rail('Kirchen-Hubba',[(-408.4,GY+.47,z+k*.6),(-404,GY+1.92,z+k*.6),(-396,GY+1.92,z+k*.6)],'ledge') for k in(-1,1)]
[baumkasten(x,z,1.5) for x,z in((-372,191),(-352,191),(-332,191),(-320,206),(-320,222),(-372,226),(-352,226),(-332,226))]; [sims(x-3,x+3,z-.4,z+.4,GY,.45,'granit','Kirchbank') for x,z in((-362,191),(-342,191),(-362,226),(-342,226))]
# ================= Museum mit großer Freitreppe
mu=B2(206,284,-113.5,-98); YM=GY+2.4; gebaeude(mu,17.,'f_kalk','x',.8,erd='kalk'); M.box(200,288,GY,YM,-98,-88,'granit',sc=3.,skip='bs'); [leer((a,-88),(b,-88),GY,YM,'granit',(0,1),3.) for a,b in((200,212),(276,288))]
treppe_(212,276,-80.8,-88,GY,YM,14,hand=(232.,256.),name='Museumsgeländer'); 
for x in(211.,244.,277.): M.box(x-1.1,x+1.1,GY,YM+.6,-89.5,-88,'granit',sc=2.); rampe((x,GY+.5,-80.),(x,YM+.6,-88),2.2,'granit','granit','concrete',GY); [M.rail('Museums-Hubba',[(x+k*1.1,GY+.52,-80.),(x+k*1.1,YM+.62,-88),(x+k*1.1,YM+.62,-89.5)],'ledge') for k in(-1,1)]
for x in np.linspace(214,276,9): M.dreh((x,YM,-94.5),[(.95,0),(.95,.3),(.72,.5),(.62,9.),(.9,9.4),(.95,9.8)],'kalk',14,'concrete')
M.box(211,279,YM+9.8,YM+12.2,-98,-93.2,'kalk',sc=3.,skip=''); M.tri([(210,YM+12.2,-93.1),(280,YM+12.2,-93.1),(245,YM+17.4,-93.1)],[(0,1),(8,1),(4,0)],'kalk',n=(0,0,1)); [M.quad((210,YM+12.2,z0),(245,YM+17.4,z0),(245,YM+17.4,z1),(210,YM+12.2,z1),'dachpappe',n=(-.3,1,0)) or M.quad((280,YM+12.2,z0),(245,YM+17.4,z0),(245,YM+17.4,z1),(280,YM+12.2,z1),'dachpappe',n=(.3,1,0)) for z0,z1 in((-98,-93.1),)]
[rampe((s,GY,-93.),(s2,YM,-93.),7.,'beton','granit') for s,s2 in((190,200),(298-.0,288))] if False else rampe((190.5,GY,-93.),(200,YM,-93.),7.,'beton','granit'); [sims(x-4,x+4,-72.4,-71.6,GY,.48,'granit','Museumskante') for x in(214,230,258,274)]; [setz('Laterne',x,-68.,math.pi) for x in(205,244,283)]
# ================= Bankplatz: schwarzer Granit auf zwei Höhen
YB=GY+.72; M.box(-46,46,GY,YB,212,232,'granit',sc=3.,skip='bn'); [leer((a,212),(b,212),GY,YB,'granit',(0,-1),3.) for a,b in((-46,-30),(-14,14),(30,46))]; treppe_(-30,-14,210.2,212,GY,YB,4,hand=(-22,),name='Dreierstange'); treppe_(14,30,210.2,212,GY,YB,4,hand=(22,),name='Dreierstange'); rampe((0,GY,206.),(0,YB,212.),8.,'granit','granit')
[M.rail('Plaza-Stufe',[(a,YB+.02,212),(b,YB+.02,212)],'ledge') for a,b in((-46,-30.2),(30.2,46))]; [sims(x-5,x+5,z-.5,z+.5,y,.5,'schwarz','Black Ledge') for x,z,y in((-36,196,GY),(-20,196,GY),(20,196,GY),(36,196,GY),(-34,222,YB),(34,222,YB))]; [sims(x-3,x+3,z-2,z+2,y,.32,'granit','Manualpad') for x,z,y in((0,197,GY),(-16,225,YB),(16,225,YB))]
we=[(x,YB+.45+.35*math.sin(x*.55),218.+1.6*math.sin(x*.4)) for x in np.linspace(-9,9,25)]; [M.box(a[0],b[0]+.01,YB,(a[1]+b[1])/2,min(a[2],b[2])-.5,max(a[2],b[2])+.5,'rot',sc=2.) for a,b in zip(we[:-1],we[1:])]; [M.rail('Rote Welle',[(p[0],p[1]+.03,p[2]+k*.5) for p in we],'ledge') for k in(-1,1)]
R3=np.array([[1,1,1],[1,-1,0],[1,1,-2]],float); R3/=np.linalg.norm(R3,axis=1)[:,None]; W3=lambda p:tuple(np.array([0,YB+4.6,227.])+(R3[1]*p[0]+R3[0]*p[1]+R3[2]*p[2])[[0,1,2]]*2.4); [M.quad(*[W3(v) for v in f],'rot',n=np.array(W3(np.mean(f,0)*2))-W3((0,0,0)),solid='metal',sc=3.) for f in(((-1,-1,-1),(1,-1,-1),(1,1,-1),(-1,1,-1)),((-1,-1,1),(1,-1,1),(1,1,1),(-1,1,1)),((-1,-1,-1),(-1,1,-1),(-1,1,1),(-1,-1,1)),((1,-1,-1),(1,1,-1),(1,1,1),(1,-1,1)),((-1,-1,-1),(1,-1,-1),(1,-1,1),(-1,-1,1)),((-1,1,-1),(1,1,-1),(1,1,1),(-1,1,1)))]; [baumkasten(x,z,1.4) for x in(-44,44) for z in(190,203)]
# ================= Skatepark am Hafen
kacheln(B2(309,411,66,114).difference(unary_union([beckf('bowl'),beckf('nieren')])),GY+.006,'beton',4.,solid=None)
for k,nme in(('bowl','Tiefe Schüssel'),('nieren','Niere')): b=BECK[k]; becken(b[0],b[1],b[2],b[3],GY,b[4],b[5],name=nme,eck=b[6])
quarter((346,GY,112.6),(400,GY,112.6),(0,1),2.7,2.4,.9,'beton','beton','Südwand',surf='ramp_concrete'); quarter((410.2,GY,70),(410.2,GY,110),(1,0),2.9,2.6,.9,'beton','beton','Ostwand',surf='ramp_concrete')
for a,b in(((374,GY,84),(379,GY+1.3,84)),((392,GY,84),(387,GY+1.3,84))): rampe(a,b,7.,'holz','holz','ramp_wood')
M.box(379,387,GY,GY+1.3,80.5,87.5,'holz',sc=2.); sims(379,387,87.5,88.5,GY,1.75,'schwarz','Funbox-Kante',edges='ns'); stange('Funbox-Stange',[(373,GY+.75,82),(379,GY+2.05,82),(387,GY+2.05,82),(393,GY+.75,82)],fuss=lambda p:GY); stange('Flachstange',[(350,GY+.45,96),(362,GY+.45,96)],fuss=lambda p:GY); sims(366,376,98.6,99.6,GY,.5,'schwarz','Parkbox'); sims(382,392,97,101,GY,.32,'granit','Parkpad')
# Halfpipe
hz0,hz1=68.,78.; [quarter((x,GY+.02,hz0),(x,GY+.02,hz1),(s,0),3.2,3.0,1.6,'holz','holz','Halfpipe') for x,s in((350.,-1),(358.,1))]; M.quad((350,GY+.02,hz0),(358,GY+.02,hz0),(358,GY+.02,hz1),(350,GY+.02,hz1),'holz',n=(0,1,0),sc=2.,solid='wood')
zaun([(310,115),(343,115)],2.8); zaun([(352,115),(412,115),(412,65)],2.8)
# ================= Lagerhof: Rampen, Laderampe, Container
for g,h,l in((B2(310,346,-54,-34),9.5,'f_lager'),(B2(376,410,-54,-30),12.,'f_blech')): gebaeude(g,h,l,'x',.5,erd='ziegel' if l=='f_lager' else 'metall')
sims(312,344,-34,-29.5,GY,1.15,'beton','Laderampe',edges='s',top='beton'); rampe((353.,GY,-31.75),(344.,GY+1.15,-31.75),4.5,'beton','beton'); [leer((x-1.8,-33.96),(x+1.8,-33.96),GY+1.15,5.,'metall',(0,1),2.,solid=None) for x in(319,328,337)]
for i,(x,z,y,l,a) in enumerate(((330,-14,0,'blau',0),(343,-14,0,'rot',0),(336,-14,2.6,'gruen',0),(396,-14,0,'rot',0),(396,-17.2,0,'gelb',0),(362,-46,0,'blau',90))): w,d=(6.05,1.22) if not a else (1.22,6.05); M.box(x-w,x+w,GY+y,GY+y+2.59,z-d,z+d,l,sc=2.6,solid='metal'); M.rail('Containerkante',[(x-w,GY+y+2.61,z+d),(x+w,GY+y+2.61,z+d)] if not a else [(x+w,GY+y+2.61,z-d),(x+w,GY+y+2.61,z+d)],'metal')
rampe((316.,GY,-14.),(323.95,GY+2.59,-14.),2.44,'holz','holz','ramp_wood'); quarter((372,GY,-26),(384,GY,-26),(0,-1),2.4,2.,.9,'holz','holz','Hof-Quarter') if False else quarter((358,GY,-7.6),(384,GY,-7.6),(0,1),2.5,2.1,.8,'holz','holz','Hof-Quarter')
# ================= Baustelle: Rohbau mit drei Decken, Holzrampen, Erdhügel, Kran
kacheln(B2(190.5,289.5,246.5,293.5),GY+.01,'erde',5.,solid=None); YD=[GY,4.2,8.2,12.2]; bx0,bx1,bz0,bz1=214.,254.,250.,272.
for i,y in enumerate(YD[1:]):
    l=B2(216,222,252,270) if i%2==0 else B2(246,252,252,270); g=B2(bx0,bx1,bz0,bz1).difference(l); M.poly(g,y,'beton',4.); M.poly(g,y-.3,'beton',4.,-1); [leer(a,b,y-.3,y,'beton',n,3.) for a,b,n in(((bx0,bz0),(bx1,bz0),(0,-1)),((bx1,bz0),(bx1,bz1),(1,0)),((bx1,bz1),(bx0,bz1),(0,1)),((bx0,bz1),(bx0,bz0),(-1,0)))]; q=np.array(l.exterior.coords); [leer(a,b,y-.3,y,'beton',-aussen(a,b,l),3.) for a,b in zip(q[:-1],q[1:])]
    M.rail('Rohbaukante',[(bx0,y+.02,bz0),(bx1,y+.02,bz0),(bx1,y+.02,bz1),(bx0,y+.02,bz1)],'ledge'); x=219. if i%2==0 else 249.; rampe((x,YD[i],269.6 if True else 0),(x,y,251.98),4.6,'holz','holz','ramp_wood',basis=YD[i]) if i%2==0 else rampe((x,YD[i],252.4),(x,y,270.02),4.6,'holz','holz','ramp_wood',basis=YD[i])
for x in np.linspace(bx0+.4,bx1-.4,6):
    for z in(bz0+.4,(bz0+bz1)/2,bz1-.4): M.box(x-.25,x+.25,GY,14.2,z-.25,z+.25,'rost',skip='b',solid='metal') if not(z==(bz0+bz1)/2 and(x<223 or x>245)) else None
HOCH.append((B2(bx0,bx1,bz0,bz1),12.2)); quarter((226,YD[3],269.),(242,YD[3],269.),(0,1),2.4,2.1,.7,'holz','holz','Rohbau-Quarter')
kx,kz=268.,284.; M.box(kx-1,kx+1,GY,46,kz-1,kz+1,'gelb',sc=2.,solid='metal'); M.box(kx-34,kx+12,46,47.4,kz-.7,kz+.7,'gelb',sc=2.,skip='',solid='metal'); M.box(kx+8,kx+12,43.6,46,kz-1.2,kz+1.2,'beton',skip=''); M.rohr([(kx-28,46,kz),(kx-28,20,kz)],.05,'schwarz',5); M.box(kx-30,kx-26,19.4,20,kz-1.2,kz+1.2,'rost',skip='',solid='metal')
for x,z,rr,hh in((200,262,6.,1.9),(272,262,7.,2.2),(204,284,5.,1.5)):   # Erdhügel als runde Kicker
    A=np.linspace(0,math.tau,25); D=np.linspace(0,1,8); f=lambda d,a:(x+rr*d*math.cos(a),GY+hh*(1+math.cos(math.pi*d))/2,z+rr*d*math.sin(a)); [M.quad(f(d0,a),f(d0,b),f(d1,b),f(d1,a),'erde',n=(0,1,0),sc=3.,solid='ramp_concrete') for d0,d1 in zip(D[:-1],D[1:]) for a,b in zip(A[:-1],A[1:])]
for k in range(3): M.rohr([(228+k*2.6-1.3*(k==2)*0,GY+1.1,286.),(228+k*2.6,GY+1.1,292.)],1.1,'beton',14,'concrete')
zaun([(189.6,246),(189.6,294)],2.6,'gelb'); zaun([(196,245.6),(232,245.6)],2.6,'gelb'); zaun([(242,245.6),(290,245.6),(290,294.4)],2.6,'gelb')
# ================= Nachbarschaftsgarten mit Miniramp
kacheln(B2(70,170,-293,-247),GY+.008,'gras',5.,solid=None); [quarter((x,GY+.02,-276),(x,GY+.02,-264),(s,0),2.2,1.7,1.4,'holz','holz','Miniramp') for x,s in((117.5,-1),(122.5,1))]; M.quad((117.5,GY+.02,-276),(122.5,GY+.02,-276),(122.5,GY+.02,-264),(117.5,GY+.02,-264),'holz',n=(0,1,0),sc=2.,solid='wood')
for x in(78,86,94,146,154,162):
    for z in(-284,-272,-260): sims(x-2.6,x+2.6,z-1.4,z+1.4,GY,.45,'holz','Hochbeet',kind='wood'); M.poly(B2(x-2.4,x+2.4,z-1.2,z+1.2),GY+.47,'erde',2.,solid=None); [ball_(x+q_.uniform(-2,2),GY+.55,z+q_.uniform(-1,1)) for _ in ()]
[setz('Baum_%d'%q_.integers(3),x,z,q_.uniform(0,6),sc=q_.uniform(.9,1.3)) for x,z in((104,-288),(112,-252),(134,-288),(130,-252),(74,-250),(168,-250),(74,-290),(166,-290))]
# ================= Ufer: Seebrücke, Hubschrauberplatz, Anleger, große Hängebrücke
def steg(x0,x1,z0,z1,y=GY): M.poly(B2(x0,x1,z0,z1),y,'holz',3.,solid='wood'); M.poly(B2(x0,x1,z0,z1),y-.4,'holz',3.,-1); [leer(a,b,y-.4,y,'holz',n,2.) for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x1,z0),(x1,z1),(1,0)),((x1,z1),(x0,z1),(0,1)))]; [M.dreh((x,-9,z),[(.3,0),(.3,9+y-.4)],'holz',8,'wood') for x in np.arange(x0+2,x1,8) for z in(z0+.5,z1-.5)]
steg(451.,500.,20.,36.); [stange('Seebrücke',P,lay='weiss') for P in([(452,GY+.95,20.3),(499.6,GY+.95,20.3),(499.6,GY+.95,35.7),(452,GY+.95,35.7)],)]; [setz('Laterne',x,28.,math.pi/2 if i%2 else -math.pi/2) for i,x in enumerate((462,476,490))]; quarter((484,GY,23),(484,GY,33),(1,0),2.4,2.1,1.,'holz','holz','Pier-Quarter')
steg(451.,474.,-60.,-54.,GY-1.2); rampe((457.6,GY-1.2,-57),(451.9,GY,-57),5.6,'holz','holz','ramp_wood',basis=GY-1.2)
hp=(438.,-206.); M.dreh((hp[0],GY,hp[1]),[(8.2,0),(8.2,.25),(.01,.25)],'beton',28,'concrete'); w=np.linspace(0,math.tau,33); [strich((hp[0]+6.6*math.cos(a),hp[1]+6.6*math.sin(a)),(hp[0]+6.6*math.cos(b),hp[1]+6.6*math.sin(b)),.35,'gelb',GY+.262) for a,b in zip(w[:-1],w[1:])]; [strich((hp[0]+x,hp[1]-2.4),(hp[0]+x,hp[1]+2.4),.6,'farbe',GY+.262) for x in(-1.6,1.6)]; strich((hp[0]-1.6,hp[1]),(hp[0]+1.6,hp[1]),.6,'farbe',GY+.262); ORT('heli',hp[0],hp[1],GY+.25,0.)
# Brücke nach Osten: Auffahrt ab der Uferallee, zwei Türme, Seile
ZB=210.; prof=[(429.,GY),(445.,GY+1.),(470.,GY+4.5),(510.,GY+9.),(560.,GY+12.5),(620.,GY+14.5),(700.,GY+15.5),(780.,GY+14.5),(900.,GY+12.)]
for (x0,y0),(x1,y1) in zip(prof[:-1],prof[1:]):
    M.quad((x0,y0,ZB-7),(x1,y1,ZB-7),(x1,y1,ZB+7),(x0,y0,ZB+7),'asphalt',n=(0,1,0),sc=8.,solid='asphalt'); M.quad((x0,y0-.9,ZB-7.4),(x1,y1-.9,ZB-7.4),(x1,y1-.9,ZB+7.4),(x0,y0-.9,ZB+7.4),'metall',n=(0,-1,0),sc=4.)
    for s in(-1,1): M.quad((x0,y0-.9,ZB+s*7.4),(x1,y1-.9,ZB+s*7.4),(x1,y1+1.05,ZB+s*7.4),(x0,y0+1.05,ZB+s*7.4),'granit' if x1<520 else 'metall',n=(0,0,s),sc=4.); M.quad((x0,y0,ZB+s*7),(x1,y1,ZB+s*7),(x1,y1+1.05,ZB+s*7),(x0,y0+1.05,ZB+s*7),'granit',n=(0,0,-s),sc=4.); M.quad((x0,y0+1.05,ZB+s*7),(x1,y1+1.05,ZB+s*7),(x1,y1+1.05,ZB+s*7.4),(x0,y0+1.05,ZB+s*7.4),'granit',n=(0,1,0)); M.rail('Brückenkante',[(x0,y0+1.07,ZB+s*7.2),(x1,y1+1.07,ZB+s*7.2)],'ledge')
    strich((x0,ZB),(x1,ZB),.14,'gelb',0) if False else M.quad((x0,y0+.012,ZB-.08),(x1,y1+.012,ZB-.08),(x1,y1+.012,ZB+.08),(x0,y0+.012,ZB+.08),'gelb',n=(0,1,0),solid=None)
by=lambda x:float(np.interp(x,[p[0] for p in prof],[p[1] for p in prof]))
for X in(590.,810.):
    for s in(-1,1): M.box(X-3,X+3,-12,58,ZB+s*10.5-2.5,ZB+s*10.5+2.5,'kalk',sc=4.)
    M.box(X-2.6,X+2.6,by(X)-3,by(X)-1.,ZB-8,ZB+8,'kalk',skip=''); M.box(X-3,X+3,44,58,ZB-8,ZB+8,'kalk',sc=4.,skip='')
for s in(-1,1):
    z=ZB+s*9.; hs=lambda x:(58 if x<=590 else 58)*0+(by(480)+ (57-by(480))*((x-480)/110)**1.35 if x<590 else (22+35*((x-700)/110)**2 if x<810 else 57-(57-14)*((x-810)/90)**.8)); X=np.linspace(480,900,43); M.rohr([(x,hs(x),z) for x in X],.28,'schwarz',6); [M.rohr([(x,by(x)+1.,ZB+s*7.4),(x,hs(x),z)],.04,'schwarz',3) for x in X[2::2]]
zaun([(640.,ZB-7.),(640.,ZB+7.)],0.01) if False else [M.box(560,560.6,by(560),by(560)+1.1,ZB-7+k*2.4+.1,ZB-7+k*2.4+2.2,'weiss' if k%2 else 'rot',skip='') for k in range(6)]; [M.quad((560.3,by(560),ZB-7),(560.3,by(560),ZB+7),(560.3,by(560)+8,ZB+7),(560.3,by(560)+8,ZB-7),'rot',n=(-1,0,0),vis=False) for _ in(0,)]
# Benannte Orte für Geschichte und Karte
for n,x,z in(('zuhause',-240,56.4),('brettladen',-168,122.),('imbiss',-32,11.8),('markt',0,30),('schulhof',-245,158),('kirche',-400,207),('museum',244,-76),('bank',0,206),('skatepark',360,92),('baustelle',236,280),('lager',360,-20),('garten',120,-252),('brunnen',-20,-128),('kreuzung',180,120),('pier',476,28),('anleger',455,-57),('bruecke',436,210)): ORT(n,x,z)
