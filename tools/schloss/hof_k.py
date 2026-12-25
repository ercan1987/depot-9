# ================= Burghof: Pflaster, Friedhof, Brunnen, Gruftabgang, Rosengarten, Hexenturm, Kürbisfeld
Zn('Hof'); BRU=(-45.4,9.6); BRR=1.9; GRB=(-53.8,-49.2,-31.,-5.); HTM=(-49.,-45.); ROS=(48.5,-26.); ROR=6.
BA_NO=(46.,57.,-53.,-42.); BA_SO=(46.,57.,42.,53.); BA_SW=(-57.,-46.,42.,53.)
QB=(BRU[0]-2.6,BRU[0]+2.6,BRU[1]-2.6,BRU[1]+2.6); QR=(ROS[0]-7.4,ROS[0]+7.4,ROS[1]-7.4,ROS[1]+7.4)
# Bodenfelder: außerhalb des Grabens in vier Streifen, Ecken am Graben gerundet
G0=(GA[0]-bi,GA[1]+bi,GA[2]-bi,GA[3]+bi); rg=gra+bi; LO=[QB,GRB,QR,BA_NO,BA_SO,BA_SW,(KAP0:=(20.6,45.4,28.2,47.8))]
K.floor(HX0,HX1,HZ0,G0[2],0,'kopf',LO,dens=6.5,split=13); K.floor(HX0,G0[0],G0[2],G0[3],0,'kopf',LO,dens=6.5,split=13); K.floor(G0[1],HX1,G0[2],G0[3],0,'gras',LO,dens=6,split=13)
FRI=(-57.,-10.,27.,53.); K.floor(HX0,HX1,G0[3],27.,0,'kopf',LO,dens=6.5,split=13); K.floor(FRI[0],FRI[1],27.,HZ1,0,'erde2',LO,dens=6.5,split=13); K.floor(-10.,20.6,27.,HZ1,0,'kopf',LO,dens=6.5,split=13); K.floor(20.6,HX1,27.,HZ1,0,'erde2',LO,dens=6.5,split=13)
for sx,sz,w in((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)):
    c=((G0[1]-rg) if sx>0 else (G0[0]+rg),(G0[3]-rg) if sz>0 else (G0[2]+rg)); eckb(c,w,rg,'kopf',False)
# ---------- Friedhof
def grab(x,z,a=0,art=0,h=1.05,w=.9,t=.2):   # Grabstein mit rundem oder spitzem Kopf, davor eine Platte
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); f=lambda u,y,v:(x+u*c+v*s,y,z-u*s+v*c); g=w/2
    U=[(-g,0.),(-g,h*.7)]+([(g*math.cos(q),h*.7+g*.75*math.sin(q)) for q in np.linspace(math.pi,0,7)[1:-1]] if art==0 else [(0.,h*1.15)] if art==1 else [(-g*.5,h*.7),(-g*.5,h),(g*.5,h),(g*.5,h*.7)])+[(g,h*.7),(g,0.)]
    m=(0.,h*.45)
    for d in(-1,1):   # ebene Textur statt Fächer, sonst sieht der Stein aus wie Hirnholz
        P_=np.asarray(orient([[f(m[0],m[1],d*t/2),f(u,y,d*t/2)] for u,y in U+[U[0]]],lambda p:(s*d,0,c*d)),float); L.patch(P_,'bruch',dens=7,uv=np.stack([((P_[...,0]-x)*c-(P_[...,2]-z)*s)/1.6+x*.37,P_[...,1]/1.6+z*.31],2))
    for (u0,y0),(u1,y1) in zip(U[:-1],U[1:]): K.q(f(u0,y0,-t/2),f(u1,y1,-t/2),f(u1,y1,t/2),f(u0,y0,t/2),((y0-y1)*-c if True else 0,(u1-u0)+1e-4 if abs(u1-u0)>1e-6 else 0,(y0-y1)*s) if abs(u1-u0)>1e-6 else ((-1 if u0<0 else 1)*c,0,-(-1 if u0<0 else 1)*s),'quader',dens=6)
def platte(x0,x1,z0,z1,h,nm='Grabplatte',mat='quader'): L.box(x0,x1,0,h,z0,z1,mat,skip='b',dens=7); [kante(a,b,nm) for a,b in ((((x0,h,z),(x1,h,z)) for z in(z0,z1)) if x1-x0>z1-z0 else (((x,h,z0),(x,h,z1)) for x in(x0,x1)))]
for i,(x,z) in enumerate([(x,z) for z in(32.6,37.4) for x in(-42.,-37.6,-33.2,-24.,-19.6,-15.2)]): grab(x,z,float(rng.uniform(-7,7)),i%3,float(rng.uniform(.95,1.3)))
for x0,x1,z0,z1,h in((-43.,-38.,42.6,44.,.55),(-34.,-28.4,42.4,43.8,.7),(-24.,-18.6,43.,44.4,.5),(-29.6,-28.,31.,36.4,.6)): platte(x0,x1,z0,z1,h)
kicker((-25.6,0,40.2),(-1,0),2.6,2.4,.75,'quader','bruch'); kicker((-14.6,0,40.2),(-1,0),2.6,2.4,.7,'quader','bruch')
for a,b in(((-44.6,28.),(-31.,28.)),((-26.,28.),(-11.,28.)),((-11.,28.),(-11.,36.)),((-11.,41.),(-11.,47.4)),((-44.6,28.),(-44.6,33.)),((-44.6,38.),(-44.6,42.))):   # Friedhofszaun aus Eisen, oben grindbar
    gelaender(a,b,0,'Friedhofszaun',1.05,'eisen',1.2,mid=True); A_=np.array(a);B_=np.array(b); n=int(math.dist(a,b)/.4); 
    for i in range(1,n): p=A_+(B_-A_)*i/n; L.tube([(p[0],.05,p[1]),(p[0],1.04,p[1])],.014,'eisen',seg=4,dens=2)
# offenes Grab: Mulde zum Durchfahren
# ---------- Gruftabgang unter dem Mausoleum
K.ramp((-51.5,0,-5.),(-51.5,BY,-31.),4.6,'gruftb',b=.4,base=None,side='gruftw',und='gruftw',dens=8); lochrand(GRB,CK,0,'quader')
for a,b in(((-53.8,-31.),(-53.8,-9.6)),((-49.2,-31.),(-49.2,-9.6)),((-53.8,-31.),(-49.2,-31.))): gel(a,b,0,'Gruftgeländer')
for x in(-54.6,-48.4):
    for z in(-9.2,-3.4): saeule(x,z,0,4.6,.3)
L.box(-55.4,-47.6,4.6,5.2,-10.,-2.6,'quader',dens=5)
for s in(-1,1): K.q((-51.5+s*3.9,5.2,-10.),(-51.5+s*3.9,5.2,-2.6),(-51.5,7.0,-2.6),(-51.5,7.0,-10.),(s,1.5,0),'schiefer',dens=6)
for z,n in((-10.,-1),(-2.6,1)): L.patch(orient([[(-55.4,5.2,z),(-55.4,5.2,z)],[(-51.5,5.2,z),(-51.5,7.0,z)],[(-47.6,5.2,z),(-47.6,5.2,z)]],lambda p:(0,0,n)),'quader',dens=5)
# ---------- Brunnen: Schacht bis in die Gruft
ring_sq((BRU[0],0,BRU[1]),BRR+.4,2.6,'kopf',UP,seg=32,uvs=4.4,dens=7); lathe((BRU[0],0,BRU[1]),[(BRR+.4,0),(BRR+.4,.62)],'bruch',lambda p:(p[0]-BRU[0],0,p[2]-BRU[1]),seg=24,parts=4,dens=6); lathe((BRU[0],0,BRU[1]),[(BRR+.4,.62),(BRR,.62)],'quader',UP,seg=24,parts=4,dens=6); lathe((BRU[0],0,BRU[1]),[(BRR,.62),(BRR,-2.),(BRR,CK)],'gruftw',lambda p:(BRU[0]-p[0],0,BRU[1]-p[2]),seg=24,parts=4,dens=6)
Pb=[(BRU[0]+(BRR+.2)*math.cos(a),.66,BRU[1]+(BRR+.2)*math.sin(a)) for a in np.linspace(0,2*math.pi,25)[:-1]]; L.tube(Pb,.05,'eisen',seg=6,dens=5,closed=True); L.rail('Brunnenrand',[(x,y+.05,z) for x,y,z in Pb],'metal',closed=True)
for s in(-1,1): L.box(BRU[0]+s*(BRR+.2)-.12,BRU[0]+s*(BRR+.2)+.12,.62,3.6,BRU[1]-.12,BRU[1]+.12,'eiche',skip='b',dens=5)
L.tube([(BRU[0]-BRR-.4,3.1,BRU[1]),(BRU[0]+BRR+.4,3.1,BRU[1])],.13,'eiche',seg=8,dens=5,solid=True)
for s in(-1,1): K.q((BRU[0]-2.6,3.5,BRU[1]+s*1.5),(BRU[0]+2.6,3.5,BRU[1]+s*1.5),(BRU[0]+2.6,4.6,BRU[1]),(BRU[0]-2.6,4.6,BRU[1]),(0,1.4,s),'schiefer',dens=6); K.q((BRU[0]-2.6,3.44,BRU[1]+s*1.5),(BRU[0]+2.6,3.44,BRU[1]+s*1.5),(BRU[0]+2.6,4.54,BRU[1]),(BRU[0]-2.6,4.54,BRU[1]),(0,-1.4,-s),'eiche',dens=5,solid=False)
# ---------- Rosengarten: runde Schale mit Springbrunnenfigur, Hecken
r_=3.4; T_=2.5; f_a=math.acos(1-T_/r_); o_r=r_*math.sin(f_a); pr_=[((ROR-o_r)*k,-T_) for k in(.0,.5,1.)]+[(ROR-o_r+r_*math.sin(t),-T_+r_*(1-math.cos(t))) for t in np.linspace(0,f_a,13)[1:]]
lathe((ROS[0],0,ROS[1]),pr_,'glatt',lambda p:(ROS[0]-p[0],2.,ROS[1]-p[2]),seg=48,parts=6,dens=8,uvs=5.,surf='ramp_concrete'); ring_sq((ROS[0],0,ROS[1]),ROR,7.4,'pflast',UP,seg=48,uvs=4.4,dens=7)
Pr=[(ROS[0]+ROR*math.cos(a),.02,ROS[1]+ROR*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]]; L.tube(Pr,.05,'eisen',seg=8,dens=5,closed=True); L.rail('Brunnenschale',[(x,y+.05,z) for x,y,z in Pr],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=list(ROS)
def hecke(x0,x1,z0,z1,h=1.15): L.box(x0,x1,0,h,z0,z1,'gras',skip='b',dens=6); [L.rail('Heckenkante',[(a[0],h+.03,a[1]),(b[0],h+.03,b[1])],'ledge',group='Hecke%.0f%.0f%.0f'%(a[0],a[1],b[0])) for a,b in ((((x0+.1,z),(x1-.1,z)) for z in(z0+.1,z1-.1)) if x1-x0>z1-z0 else (((x,z0+.1),(x,z1-.1)) for x in(x0+.1,x1-.1)))]
for q in((55.4,56.4,-40.,-14.),(45.6,53.6,-16.4,-15.4),(45.,51.4,-38.,-37.),(43.6,44.6,-16.4,-13.)): hecke(*q)
for q in((41.8,46.6,-3.4,-2.4),(41.8,42.8,-2.4,6.),(44.6,51.,2.6,3.6),(45.6,46.6,8.6,15.),(42.4,45.6,11.6,12.6)): hecke(*q)
# ---------- Hexenturm mit Wendelrampe
WR0,WR1,WH=3.6,7.0,14.; WA0=math.radians(-9.); WU=1.55*2*math.pi   # Start im Süden, aufwärts gegen den Uhrzeiger (von oben)
lathe((HTM[0],0,HTM[1]),[(WR0,0),(WR0,5.),(WR0,10.),(WR0,WH)],'bruch',lambda p:(p[0]-HTM[0],0,p[2]-HTM[1]),seg=32,parts=8,dens=5)
wf=lambda k:(WA0+WU*k,WH*(k*(1-.12)+.12*k*k*(3-2*k)))
nW=78
def wp(r,k,dy=0.): a,y=wf(k); return (HTM[0]+r*math.sin(a),y+dy,HTM[1]+r*math.cos(a))
for i in range(0,nW,6):
    ks=[j/nW for j in range(i,min(i+6,nW)+1)]
    L.patch(orient([[wp(r,k) for r in(WR0,(WR0+WR1)/2,WR1)] for k in ks],UP),'pflast',dens=7); L.patch(orient([[wp(r,k,-.35) for r in(WR0,WR1)] for k in ks],DN),'bruch',dens=4); L.patch(orient([[wp(WR1,k,-.35),wp(WR1,k)] for k in ks],lambda p:(p[0]-HTM[0],0,p[2]-HTM[1])),'quader',dens=5)
for k0,k1,i in((.015,.455,0),(.545,1.,1)):   # Geländer der Wendel, am Übergang zum Wehrgang offen
    WE=[wp(WR1-.12,k,.95) for k in np.linspace(k0,k1,30)]; L.tube(WE,.05,'eisen',seg=8,dens=6); L.rail('Wendelgeländer',[(x,y+.05,z) for x,y,z in WE],'metal',group='Wendel%d'%i); [L.tube([wp(WR1-.12,k),wp(WR1-.12,k,.95)],.025,'eisen',seg=5,dens=4) for k in np.linspace(k0,k1,23)]
_k=np.linspace(.462,.538,7); L.patch(orient([[(HX0-.05,GY,wp(WR1,k)[2]),wp(WR1,k)] for k in _k],UP),'pflast',dens=7); L.patch(orient([[(HX0-.05,GY-.35,wp(WR1,k)[2]),wp(WR1,k,-.35)] for k in _k],DN),'bruch',dens=4); WGZ=(wp(WR1,_k[-1])[2],wp(WR1,_k[0])[2]) if wp(WR1,_k[-1])[2]<wp(WR1,_k[0])[2] else (wp(WR1,_k[0])[2],wp(WR1,_k[-1])[2])
for k in np.linspace(.12,.98,16):   # Konsolen unter der Wendel
    a,y=wf(k); L.beam((HTM[0]+WR0*math.sin(a),y-1.5,HTM[1]+WR0*math.cos(a)),(HTM[0]+(WR1-.6)*math.sin(a),y-.36,HTM[1]+(WR1-.6)*math.cos(a)),.24,.24,'eiche',dens=4,solid=False)
a_e=wf(1.)[0]; K.disc((HTM[0],WH,HTM[1]),WR0+.02,'pflast',1,32,dens=7)
AR_=np.linspace(a_e,a_e+math.radians(240),31)   # Podest oben: läuft fast ganz herum
for i in range(0,30,6): L.patch(orient([[(HTM[0]+r*math.sin(a),WH,HTM[1]+r*math.cos(a)) for r in(WR0,WR1-.8)] for a in AR_[i:i+7]],UP),'pflast',dens=7); L.patch(orient([[(HTM[0]+r*math.sin(a),WH-.35,HTM[1]+r*math.cos(a)) for r in(WR0,WR1-.8)] for a in AR_[i:i+7]],DN),'bruch',dens=4); L.patch(orient([[(HTM[0]+(WR1-.8)*math.sin(a),y,HTM[1]+(WR1-.8)*math.cos(a)) for y in(WH-.35,WH)] for a in AR_[i:i+7]],lambda p:(p[0]-HTM[0],0,p[2]-HTM[1])),'quader',dens=5)
HK=[(HTM[0]+(WR1-.9)*math.sin(a),WH+.95,HTM[1]+(WR1-.9)*math.cos(a)) for a in np.linspace(a_e+.35,a_e+math.radians(232),30)]; HK1=HK[:14]; HK2=HK[19:]
for q in(HK1,HK2): L.tube(q,.05,'eisen',seg=8,dens=6); L.rail('Hexenbalkon',[(x,y+.05,z) for x,y,z in q],'metal',group='Hexenb%.0f'%q[0][0]); [L.tube([(x,WH,z),(x,y,z)],.025,'eisen',seg=5,dens=4) for x,y,z in q[::2]]
for a in np.radians(range(0,360,60)): x,z=HTM[0]+2.9*math.sin(a),HTM[1]+2.9*math.cos(a); L.box(x-.17,x+.17,WH,WH+5.,z-.17,z+.17,'eiche',skip='tb',dens=5)
lathe((HTM[0],WH+5.,HTM[1]),[(5.2,-.5),(3.4,1.6),(2.1,4.4),(1.1,7.6),(.05,11.)],'schiefer',lambda p:(p[0]-HTM[0],1.5,p[2]-HTM[1]),seg=24,parts=4,dens=5); lathe((HTM[0],WH+5.,HTM[1]),[(5.2,-.5),(.05,.4)],'eiche',DN,seg=24,parts=4,dens=4,solid=False)
# ---------- Kürbisfeld im Südosten mit Riesenkürbis (befahrbar), Vogelscheuche; Kutschenremise
KUE=(50.6,0.,31.); kr_,kh_=4.4,1.7; kR=(kr_**2+kh_**2)/(2*kh_)
def kprof(d): return math.sqrt(kR*kR-d*d)-(kR-kh_)
def kuerbisd(a,d): f=1-.06*abs(math.cos(a*6)); return (KUE[0]+d*f*math.sin(a),kprof(d)*(1-.05*(1-abs(math.cos(a*6)))) if d<kr_ else -.05,KUE[2]+d*f*math.cos(a))
for i in range(0,48,8): L.patch(orient([[kuerbisd(math.radians(7.5*j),d) for d in(.45,1.4,2.4,3.3,4.,kr_)] for j in range(i,i+9)],UP),'kuerbis',dens=8,surf='ramp_wood')
L.tube([(KUE[0],1.4,KUE[2]),(KUE[0]+.1,2.3,KUE[2]),(KUE[0]+.55,2.9,KUE[2]+.1),(KUE[0]+1.5,3.1,KUE[2]+.2)],.42,'gras',seg=10,dens=6,solid=True)
