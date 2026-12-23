# ================= Osten: Fischmarkt, Werft-Pipe, Mole, Leuchtturm, Ponton; dazu der Containerkran
Zn('Ost'); EX0,EX1,EZ1=34.,62.,12.; TT_=1.5; TX0,TZ1_=44.,-30.
K.floor(EX0,EX1,TZ1_,EZ1,0,'pflaster',dens=7.5,split=14); K.floor(EX0,TX0,KZ0,TZ1_,0,'pflaster',dens=7,split=14); K.floor(TX0,EX1,KZ0,TZ1_,TT_,'pflaster',dens=7,split=14)
mauer((EX0,KLIP[0]-.5),(EX0,EZ1),(-1,0)); mauer((EX0,EZ1),(45.,EZ1),(0,1)); mauer((57.,EZ1),(EX1,EZ1),(0,1)); mauer((EX1,KZ0),(EX1,EZ1),(1,0))
for a,b in(((EX0+.05,KLIP[0]),(EX0+.05,14.)),((EX0,EZ1-.05),(45.,EZ1-.05))): L.beam((a[0],0,a[1]),(b[0],0,b[1]),.16,.16,'steel',dens=5)
K.floor(EX0,37.,EZ1,17.8,0,'kai',dens=7); mauer((EX0,17.8),(37.,17.8),(0,1)); mauer((37.,EZ1),(37.,17.8),(1,0)); mauer((EX0,EZ1),(EX0,17.8),(-1,0))
# Terrasse 1,5 m mit Treppe, Hubbas, Rail und Bankrampen
K.wall((TX0,TZ1_),(51.,TZ1_),0,TT_,(0,1),'backstein',dens=8); K.wall((57.,TZ1_),(EX1,TZ1_),0,TT_,(0,1),'backstein',dens=8); K.wall((TX0,KZ0),(TX0,-46.),0,TT_,(-1,0),'backstein',dens=8); K.wall((TX0,-40.),(TX0,TZ1_),0,TT_,(-1,0),'backstein',dens=8)
treppe((54.,TT_,TZ1_),(0,1),3.,6.,TT_,9,'concwall','concrete')
hz=lambda t:(TZ1_-.6+4.2*t,TT_+.42-TT_*max(0,min(1,(4.2*t-.6)/3.)))
for x in(50.75,57.25):
    for a,b in((0,.143),(.143,.857),(.857,1)):
        (za,ya),(zb,yb)=hz(a),hz(b); L.patch(orient([[(x-.24,ya,za),(x+.24,ya,za)],[(x-.24,yb,zb),(x+.24,yb,zb)]],UP),'concwall',dens=11)
        for s in(-1,1): L.patch(orient([[(x+s*.24,0,za),(x+s*.24,ya,za)],[(x+s*.24,0,zb),(x+s*.24,yb,zb)]],lambda p:(s,0,0)),'concwall',dens=9)
    for t,s in((0,-1),(1,1)): zz,yy=hz(t); K.wall((x-.24,zz),(x+.24,zz),0,yy,(0,s),'concwall',dens=9)
    for g in(-.2,.2): L.rail('Hubba',[(x+g,hz(t)[1]+.02,hz(t)[0]) for t in(0,.143,.857,1)],'ledge',group='Hubba%.0f'%x)
handrail([(54.,TT_+.88,TZ1_-.7),(54.,TT_+.88,TZ1_-.1),(54.,.88,-27.),(54.,.62,-26.)],'Fischtreppe',[((54.,TT_+.88,TZ1_-.4),TT_),((54.,1.6,-28.6),.7),((54.,.75,-26.4),0)],r=.04,mat='gelb')
K.ramp((38.6,0,-43.),(TX0,TT_,-43.),6.,'concrete',b=.6,base=0,side='concwall',dens=10); pult(47.,55.,-39.,-38.2,TT_,.45,'Marktbank','concwall',None); pult(47.,55.,-44.6,-43.8,TT_,.45,'Marktbank','concwall',None)
L.quarter((48.,TT_,-48.4),(60.,TT_,-48.4),(0,0,-1),2.6,2.6,.9,'concrete',name='Terrassen-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5)
# Ostkante: Quarterpipe unter freiem Himmel
L.quarter((58.2,0,-22.),(58.2,0,4.),(1,0,0),2.7,3.,1.05,'concrete',name='Molen-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5)
# Werft-Pipe aus Schiffsplanken
WX,WZ0,WZ1=43.,-9.5,-1.; 
for s in(-1,1): L.quarter((WX+s*3.1,0,WZ0),(WX+s*3.1,0,WZ1),(s,0,0),2.8,2.9,1.5,'plywood',name='Halfpipe',dmat='planks',side_mat='dweiss',back=True,dens=12)
L.flat(WX-3.1,WX+3.1,WZ0,WZ1,.012,'plywood',dens=12,solid=False)
# Marktstände: Tresen als Ledge, Markise als Trampolin
def marktstand(x,z,k,nm):
    pult(x-1.9,x+1.9,z+.5,z+1.25,0,.9,'Fischtresen','mblau' if k%2 else 'planks','steel'); pult(x-1.9,x+1.9,z-1.35,z-.75,0,.9,'Fischtresen','planks','planks',edges=(0,))
    for a in(-1.85,1.85):
        for b in(-1.3,1.2): L.tube([(x+a,0,z+b),(x+a,2.75 if b<0 else 2.35,z+b)],.045,'weissm',seg=6,dens=5,solid=False)
    L.patch(orient([[(x-2.15,2.95,z-1.6),(x-2.15,2.2,z+1.9)],[(x+2.15,2.95,z-1.6),(x+2.15,2.2,z+1.9)]],UP),['markise','markise2','markise3'][k%3],dens=10); L.patch(orient([[(x-2.15,2.90,z-1.6),(x-2.15,2.15,z+1.9)],[(x+2.15,2.90,z-1.6),(x+2.15,2.15,z+1.9)]],DN),'planks',dens=5,solid=False); wd(nm,(x-1.9,z+1.93),(x+1.9,z+1.93),1.78,.40,12)
    tramp('Markisenhüpfer',(x,2.6,z+.1),(x+(5.6 if k<2 else 5.4),2.6 if k<2 else 0.,z+.1),5.2,4.,'markise')
for k,x in enumerate((37.4,43.,48.6)): marktstand(x,-17.6,k,['s_fisch','s_brot','s_tran'][k])
pult(37.5,43.5,-24.4,-23.6,0,.46,'Fischbank','concwall','steel'); handrail([(46.4,.5,-23.6),(53.6,.5,-23.6)],'Marktrail',[((46.8,.5,-23.6),0),((50.,.5,-23.6),0),((53.2,.5,-23.6),0)],r=.045,mat='rot'); L.box(36.6,40.6,0,.30,3.6,6.4,'planks',skip='b',dens=11)
for z in(3.6,6.4): L.rail('Marktpodest',[(36.6,.32,z),(40.6,.32,z)],'wood',group='Marktpodest')
kicker((46.6,0,5.6),(1,0),2.8,2.6,.8,'plywood','planks'); L.box(49.4,52.4,0,.8,4.3,6.9,'planks',skip='bw',top='plywood',dens=10); kicker((55.2,0,5.6),(-1,0),2.8,2.6,.8,'plywood','planks')
# Ankerdenkmal
AX_,AZ_=39.5,-1.6; aa=[(AX_+ -1.7*math.cos(t),2.6-1.5*math.sin(t),8.8) for t in np.linspace(.15,math.pi-.15,15)]
# ================= Mole und Leuchtturm
MZ=41.; K.floor(45.,57.,EZ1,32.,0,'kai',dens=7.5,split=12); K.floor(42.,60.,32.,50.,0,'kai',dens=7.5,split=12)
for a,b,n in(((45.,EZ1),(45.,32.),(-1,0)),((57.,EZ1),(57.,32.),(1,0)),((42.,32.),(45.,32.),(0,-1)),((57.,32.),(60.,32.),(0,-1)),((42.,32.),(42.,50.),(-1,0)),((60.,32.),(60.,50.),(1,0)),((42.,50.),(60.,50.),(0,1))): mauer(a,b,n)
for a,b,nm in(((45.05,EZ1),(45.05,32.),'Molenkante'),((56.95,EZ1),(56.95,32.),'Molenkante'),((42.05,32.),(42.05,50.),'Molenkopf'),((42.,49.95),(60.,49.95),'Molenkopf'),((59.95,32.),(59.95,50.),'Molenkopf')): L.beam((a[0],.0,a[1]),(b[0],.0,b[1]),.18,.18,'concwall',dens=6); L.rail(nm,[(a[0],.095,a[1]),(b[0],.095,b[1])],'ledge')
pult(48.,49.,15.,22.,0,.5,'Molenbank','concwall',None,ax='z'); pult(53.,54.,22.,29.,0,.5,'Molenbank','concwall',None,ax='z'); handrail([(51.,.55,15.),(51.,.55,20.),(51.,.28,24.)],'Molenrail',[((51.,.55,15.4),0),((51.,.55,20.),0),((51.,.32,23.4),0)],r=.045,mat='rot')
Zn('Turm'); LC=np.array([51.,0.,MZ]); lr=lambda y:3.15-.045*y; LT=3; LS=5.0; r0,r1=3.3,6.5; T0=-math.pi/2   # Auffahrt beginnt im Norden, 3 Umläufe zu je 5 m
tp=lambda r,t,y:LC+np.array([r*math.cos(T0+t),y,r*math.sin(T0+t)]); yy_=lambda t:min(LT*LS,max(0,LS*(t-.35)/(2*math.pi))); tE=.35+2*math.pi*LT; tt=np.linspace(0,tE+1.5,(LT*8+2)*5+1)
for i in range(0,len(tt)-1,5):
    q=tt[i:i+6]; L.patch(orient([[tp(r,t,yy_(t)) for r in(r0-.3,(r0+r1)/2,r1)] for t in q],UP),'concrete',dens=7); (yy_(q[0])>.6) and L.patch(orient([[tp(r,t,yy_(t)-.32) for r in(r0-.3,r1+.18)] for t in q],DN),'ltweiss',dens=4)
tr=[t for t in tt if yy_(t)>1.0]   # Brüstung ab 1 m Höhe
for i in range(0,len(tr)-1,6):
    q=tr[i:i+7]; L.patch(orient([[tp(r1,t,yy_(t)),tp(r1,t,yy_(t)+.85)] for t in q],lambda p:(LC[0]-p[0],0,LC[2]-p[2])),'ltweiss',dens=6); L.patch(orient([[tp(r1+.18,t,yy_(t)-.32),tp(r1+.18,t,yy_(t)+.85)] for t in q],lambda p:(p[0]-LC[0],0,p[2]-LC[2])),'ltrot',dens=5); L.patch(orient([[tp(r1,t,yy_(t)+.85),tp(r1+.18,t,yy_(t)+.85)] for t in q],UP),'steel',dens=6)
L.rail('Leuchtturmspirale',[tuple(tp(r1+.04,t,yy_(t)+.875)) for t in tr[::2]],'ledge')
for q,s in((tr[0],1),(tr[-1],-1)): e=tp(r1,q,yy_(q)-.32);f=tp(r1+.18,q,yy_(q)-.32); K.q(e,f,f+[0,1.17,0],e+[0,1.17,0],tuple(-s*np.array([-math.sin(T0+q),0,math.cos(T0+q)])),'ltweiss',dens=6)
Y_=np.linspace(0,20.,6)
for i in range(5): lathe(LC,[(lr(y),y) for y in(Y_[i],Y_[i+1])],'ltrot' if i%2 else 'ltweiss',lambda p:(p[0]-LC[0],0,p[2]-LC[2]),seg=36,parts=4,dens=7)
GAL=20.; K.disc(tuple(LC+[0,GAL,0]),4.1,'tread',1,36,dens=8); K.disc(tuple(LC+[0,GAL-.25,0]),4.1,'ltweiss',-1,36,dens=4); lathe(LC,[(4.1,GAL-.25),(4.1,GAL)],'ltrot',lambda p:(p[0]-LC[0],0,p[2]-LC[2]),seg=36,parts=2,dens=6)
gA=np.radians(np.arange(0,360,12)); L.tube([tuple(LC+[4.*math.cos(a),GAL+.95,4.*math.sin(a)]) for a in gA],.04,'gelb',seg=8,dens=7,closed=True); L.rail('Laternengeländer',[tuple(LC+[4.*math.cos(a),GAL+.99,4.*math.sin(a)]) for a in gA],'metal',closed=True); [L.tube([tuple(LC+[4.*math.cos(a),GAL,4.*math.sin(a)]),tuple(LC+[4.*math.cos(a),GAL+.95,4.*math.sin(a)])],.022,'gelb',seg=5,dens=5) for a in gA[::3]]
lathe(LC,[(1.35,GAL),(1.35,GAL+.8)],'ltrot',lambda p:(p[0]-LC[0],0,p[2]-LC[2]),seg=20,parts=2,dens=7); lathe(LC,[(1.6,GAL+3.),(1.3,GAL+3.7),(.02,GAL+4.3)],'ltrot',lambda p:(p[0]-LC[0],1.5,p[2]-LC[2]),seg=20,parts=2,dens=6); solid(LC[0]-1.1,LC[0]+1.1,GAL+.8,GAL+3.,MZ-1.1,MZ+1.1,'glass')
for a in np.radians(np.arange(0,360,45)): L.tube([tuple(LC+[1.35*math.cos(a),GAL+.8,1.35*math.sin(a)]),tuple(LC+[1.35*math.cos(a),GAL+3.,1.35*math.sin(a)])],.045,'ltrot',seg=6,dens=5)
tq=tE+1.0; pq=tp(4.9,tq,LT*LS); tramp('Nebelhorn',tuple(pq),tuple(LC+[3.2*math.cos(T0+tq+.7),GAL,3.2*math.sin(T0+tq+.7)]),GAL+2.6,2.4,'dampf')
wd('turm',(LC[0]+1.1,MZ-lr(2)-.16),(LC[0]-1.1,MZ-lr(2)-.16),1.0,2.3,10) if False else None
# ================= Ponton im Süden des Schiffs
Zn('Ost'); PX0_,PX1_,PZ0_,PZ1_=-20.,6.,40.6,50.6; PYO=-1.5
L.box(PX0_,PX1_,WY-.8,PYO,PZ0_,PZ1_,'grau',skip='bt',dens=5); K.floor(PX0_,PX1_,PZ0_,PZ1_,PYO,'steg',dens=8.5); [L.beam((PX0_,PYO,z),(PX1_,PYO,z),.14,.14,'zebra',dens=7) for z in(PZ0_+.05,PZ1_-.05)]; [L.rail('Pontonkante',[(PX0_+.3,PYO+.075,z),(PX1_-.3,PYO+.075,z)],'wood',group='Pontonkante%.0f'%z) for z in(PZ0_+.05,PZ1_-.05)]
for s,x in((-1,-17.),(1,3.)): L.quarter((x,PYO,42.),(x,PYO,49.2),(s,0,0),1.9,1.7,.7,'plywood',name='Ponton-Pipe',dmat='planks',side_mat='planks',back=True,dens=11)
pult(-12.6,-7.4,46.2,47.2,PYO,.5,'Pontonkiste','planks','planks'); tramp('Wasserfontäne',(-15.,PYO,41.6),(-15.,SD,37.2),SD+2.2,5.,'dampf')
# ================= Containerkran „Greta“: Portal über dem Dock, Ausleger bis über das Schiff
Zn('Kran'); GX=-6.; GY_=25.; LZ=(-19.4,16.4); LXs=(-12.,0.); BZ0,BZ1=-47.,45.
for x in LXs:
    for z in LZ: L.box(x-.55,x+.55,0,GY_-1.4,z-.55,z+.55,'kran',skip='b',dens=5); L.box(x-1.3,x+1.3,0,.9,z-.8,z+.8,'zebra',skip='b',dens=6)
    L.box(x-.45,x+.45,9.6,10.8,LZ[0],LZ[1],'kran',skip='',dens=4); L.box(x-.45,x+.45,GY_-2.6,GY_-1.4,LZ[0]-.55,LZ[1]+.55,'kran',skip='',dens=4)
    for a,b in(((LZ[0],10.8),(-1.5,GY_-2.6)),((LZ[1],10.8),(-1.5,GY_-2.6))): L.beam((x,a[1],a[0]),(x,b[1],b[0]),.4,.4,'kran',dens=3.5)
for z in LZ: L.box(LXs[0],LXs[1],GY_-2.6,GY_-1.4,z-.5,z+.5,'kran',skip='ew',dens=4); L.box(LXs[0],LXs[1],9.9,10.7,z-.4,z+.4,'kran',skip='ew',dens=4)
for x0,x1 in((-9.7,-7.9),(-4.1,-2.3)):   # zwei Hauptträger mit Laufsteg oben
    L.box(x0,x1,GY_-1.4,GY_-.06,BZ0,BZ1,'kran',skip='t',dens=4); K.floor(x0,x1,BZ0,BZ1,GY_,'tread',dens=8,split=12)
    for x in(x0,x1): L.beam((x,GY_-.03,BZ0),(x,GY_-.03,BZ1),.07,.10,'gelb',dens=4,solid=False)
for a,b in((-47.,-44.),(-21.4,-17.4),(14.6,18.2),(42.,45.)): K.floor(-7.9,-4.1,a,b,GY_,'tread',dens=8); K.floor(-7.9,-4.1,a,b,GY_-.5,'kran',up=False,dens=4); [K.wall((-7.9,z),(-4.1,z),GY_-.5,GY_,(0,n),'kran',dens=5) for z,n in((a,-1),(b,1))]
gelaender((-9.6,-44.),(-9.6,-22.),GY_,'Kranreling',mat='gelb'); gelaender((-9.6,-17.),(-9.6,14.),GY_,'Kranreling',mat='gelb'); gelaender((-2.4,-17.),(-2.4,14.),GY_,'Kranreling',mat='gelb'); gelaender((-9.6,19.),(-9.6,41.),GY_,'Kranreling',mat='gelb'); gelaender((-2.4,19.),(-2.4,41.),GY_,'Kranreling',mat='gelb'); gelaender((-9.6,44.9),(-2.4,44.9),GY_,'Auslegerspitze',mat='gelb')
for nm,x,y0 in(('Laufkatzschiene',-7.9,0),('Laufkatzschiene',-4.1,0)): [L.rail(nm,[(x,GY_+.02,a),(x,GY_+.02,b)],'metal',group=nm+'%.0f%.0f'%(x,a)) for a,b in((-44.,-21.4),(-17.4,14.6),(18.2,42.))]
L.box(-12.6,-9.8,GY_,GY_+.06,-21.,-17.8,'tread',skip='b',dens=7); L.box(-9.4,-8.0,GY_,GY_+2.6,-46.8,-44.6,'kran',skip='b',dens=6) if False else None
# Pylon mit Abspannseilen
for x in(-9.4,-2.6): L.box(x-.3,x+.3,GY_,GY_+9.,-1.8,-1.2,'kran',skip='b',dens=4)
L.box(-9.4,-2.6,GY_+8.2,GY_+9.,-1.8,-1.2,'kran',dens=4)
for x in(-9.4,-2.6):
    for z in(-42.,-22.,20.,40.): L.tube([(x,GY_+8.6,-1.5),(x,GY_+.0,z)],.06,'schwarz',seg=6,dens=2)
# Aufzug am Nordbein
LFT=(3.1,-19.4); 
for x in(LFT[0]-1.35,LFT[0]+1.35):
    for z in(LFT[1]-1.35,LFT[1]+1.35): L.tube([(x,0,z),(x,GY_+2.6,z)],.07,'kran',seg=6,dens=3,solid=True)
for y in np.arange(4.5,GY_+3,4.6): L.tube([(LFT[0]-1.35,y,LFT[1]+1.35),(LFT[0]+1.35,y,LFT[1]+1.35)],.05,'kran',seg=6,dens=3); L.tube([(LFT[0]+1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]+1.35)],.05,'kran',seg=6,dens=3)
K.slab(-2.3,LFT[0]-1.27,-20.7,-18.1,GY_,'tread','kran',dens=9); L.tube([(-2.2,GY_+.95,-18.15),(LFT[0]-1.4,GY_+.95,-18.15)],.035,'gelb',seg=6,dens=6)
wd('kran_name',(LXs[1]+.47,14.),(LXs[1]+.47,2.),9.75,.95,8); wd('kran_name',(LXs[0]-.47,2.),(LXs[0]-.47,14.),9.75,.95,8)
