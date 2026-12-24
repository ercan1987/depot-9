# ================= Außenhaut: vier Felder auf Deckhöhe, Dächer auf 15 m, Kerndach auf 26 m, Dockturm auf 42 m
Zn('Feld'); e=.4; SCH=(-41.,-37.); SCR=10.4; SCT=3.3
FP=[(WX0-e,-20.,-WB-e,WB+e),(20.,EX1+e,-WB-e,WB+e),(-NB_-e,NB_+e,NZ0-e,-20.),(-NB_-e,NB_+e,20.,SZ1+e),(-20.4,20.4,-20.4,20.4)]
QS=(SCH[0]-11.4,SCH[0]+11.4,SCH[1]-11.4,SCH[1]+11.4)
K.floor(KX0,KX1,KZ0,KZ1,0,'deck',FP+[QS,SR2,LH],dens=7,split=13)
for sx in(-1,1):   # Ecken der Reaktorhalle, die zwischen den Modulen frei stehen
    for sz in(-1,1): K.wall((sx*20.4,sz*16.4),(sx*20.4,sz*20.4),-.05,AR,(sx,0),'huelle',dens=5); K.wall((sx*18.4,sz*20.4),(sx*20.4,sz*20.4),-.05,AR,(0,sz),'huelle',dens=5)
Zn('Dach')
for k,(a,b,n) in dict(W=((-20.4,-16.4),(-20.4,16.4),(-1,0)),E=((20.4,-16.4),(20.4,16.4),(1,0)),N=((-18.4,-20.4),(18.4,-20.4),(0,-1)),S=((-18.4,20.4),(18.4,20.4),(0,1))).items():
    m=math.dist(a,b)/2; o=.4 if k in 'WE' else .4; wandl(a,b,RY,AR,n,'huelle',[(m-3.,m+3.,RY,RY+3.8)]+[(m+u,m+v,19.9,23.6) for u,v in((-16.,-6.),(6.,16.))],dens=5)
# Schüssel: großes rundes Becken mit Empfänger
Zn('Feld'); r_=4.4; f=math.acos(1-SCT/r_); o=r_*math.sin(f); pr_=[((SCR-o)*k,-SCT) for k in(0.,.5,1.)]+[(SCR-o+r_*math.sin(t),-SCT+r_*(1-math.cos(t))) for t in np.linspace(0,f,14)[1:]]
lathe((SCH[0],0,SCH[1]),pr_,'schale',lambda p:(SCH[0]-p[0],2.,SCH[1]-p[2]),seg=56,parts=8,dens=8,uvs=5.,surf='ramp_concrete')
P_=[(SCH[0]+SCR*math.cos(a),.02,SCH[1]+SCR*math.sin(a)) for a in np.linspace(0,2*math.pi,49)[:-1]]; L.tube(P_,.05,'steel',seg=8,dens=5,closed=True); L.rail('Antennenschüssel',[(x,y+.05,z) for x,y,z in P_],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=list(SCH)
ring_sq((SCH[0],0,SCH[1]),SCR,11.4,'deck',UP,seg=56,uvs=7.,dens=7)
for a in np.radians((60,180,300)): c_,s_=math.cos(a),math.sin(a); L.tube([(SCH[0]+11.2*c_,0,SCH[1]+11.2*s_),(SCH[0]+.8*c_,6.8,SCH[1]+.8*s_)],.09,'weissr',seg=8,dens=5,solid=True); L.rail('Empfängerstrebe',[(SCH[0]+11.2*c_,.12,SCH[1]+11.2*s_),(SCH[0]+.8*c_,6.92,SCH[1]+.8*s_)],'metal',group='Strebe%.1f'%a)
lathe((SCH[0],0,SCH[1]),[(.3,5.6),(.9,6.4),(1.3,6.9)],'oranger',lambda p:(p[0]-SCH[0],-.3,p[2]-SCH[1]),seg=20,parts=4,dens=7); K.disc((SCH[0],6.9,SCH[1]),1.3,'weissr',1,20,dens=8)
def panel(x,z,dx,dz,w,ln_,h0,h1,nm='Solarpanel'):   # schräges Solarfeld: tiefe Kante bei (x,z), steigt in Richtung (dx,dz)
    d=np.array([dx,dz],float); s=np.array([-dz,dx],float)*w/2; a=np.array([x,z]); b=a+d*ln_; f=lambda p,y:(p[0],y,p[1])
    K.q(f(a+s,h0),f(a-s,h0),f(b-s,h1),f(b+s,h1),(-dx,2,-dz),'solar',dens=9,surf='ramp_concrete')
    for q in(-1,1): K.q(f(a+s*q,0 if h0<.3 else h0-.25),f(b+s*q,0),f(b+s*q,h1),f(a+s*q,h0),(s[0]*q,0,s[1]*q),'weissr',dens=6)
    K.q(f(b+s,0),f(b-s,0),f(b-s,h1),f(b+s,h1),(dx,0,dz),'weissr',dens=6); k=[f(b+s,h1+.02),f(b-s,h1+.02)]; L.tube(k,.045,'steel',seg=8,dens=6); L.rail(nm,[(v[0],v[1]+.045,v[2]) for v in k],'coping',group=nm+'%.0f%.0f'%(x,z))
# Südwest: Solarfeld
for x,z,dz in((-54.,30.,1),(-54.,48.,-1),(-44.,30.,1),(-44.,48.,-1),(-28.,24.,1),(-28.,45.,-1)): panel(x,z,0,dz,5.2,4.6,0.,1.9)
for s in(-1,1): panel(-36.+s*6.4,39.,-s,0,6.,4.4,0.,1.5,'Solarplateau')
L.box(-38.,-34.,0,1.5,36.,42.,'weissr',skip='b',dens=8); [kante((-38.,1.52,z),(-34.,1.52,z),'Plateaukante') for z in(36.,42.)]
for a,b,y in(((-60.,.55,54.6),(-24.,.55,54.6),0),((-59.8,.7,20.),(-59.8,.7,44.),0)): L.tube([a,b],.1,'oranger',seg=8,dens=7,solid=True); L.rail('Versorgungsleitung',[(a[0],a[1]+.1,a[2]),(b[0],b[1]+.1,b[2])],'metal',group='Vers%.0f'%a[0]); n=8; [L.box(a[0]+(b[0]-a[0])*i/n-.08,a[0]+(b[0]-a[0])*i/n+.08,0,a[1]-.05,a[2]+(b[2]-a[2])*i/n-.08,a[2]+(b[2]-a[2])*i/n+.08,'stahl',skip='tb',dens=5) for i in range(n+1)]
# Südost: ausgediente Raketenstufe, der Länge nach aufgeschnitten
RKZ=(30.4,42.); L.quarter((26.,0,RKZ[0]+3.4),(50.,0,RKZ[0]+3.4),(0,0,-1),3.5,3.4,1.5,'weissr',name='Raketen-Halfpipe',side_mat='dunkel',dmat='huelle',dens=9,back=True); L.quarter((26.,0,RKZ[1]-3.4+2.),(50.,0,RKZ[1]-3.4+2.),(0,0,1),3.5,3.4,1.5,'weissr',name='Raketen-Halfpipe',side_mat='dunkel',dmat='huelle',dens=9,back=True)
RZ=(RKZ[0]+RKZ[1]+2.)/2
for s,z in((-1,RKZ[0]-1.5),(1,RKZ[1]+2.+1.5)): K.ramp((20.4+.0,0,z-s*0),(26.,3.4,z),2.,'hex') if False else None
auf((55.6,0,RKZ[0]-.75),(50.,3.4,RKZ[0]-.75),1.5,'Raketenaufgang','hex',0,()); auf((55.6,0,RKZ[1]+2.75),(50.,3.4,RKZ[1]+2.75),1.5,'Raketenaufgang','hex',0,())
kiste(24.,34.,50.6,52.,0,.6,'oranger','Ladekante','ns'); kiste(40.,50.,52.,53.,0,.85,'petrol','Ladekante','ns'); K.ramp((22.6,0,22.6),(28.,1.3,22.6),4.,'solar',b=.5,base=0,side='weissr',dens=10,surf='ramp_concrete'); K.ramp((38.6,0,22.6),(33.6,1.3,22.6),4.,'solar',b=.5,base=0,side='weissr',dens=10,surf='ramp_concrete')
# Nordost: Kugeltanks, Leitungen, Lüfter
for x,z in((56.6,-52.),(56.6,-44.)): lathe((x,2.7,z),[(2.6*math.cos(t),2.6*math.sin(t)) for t in np.linspace(-1.35,1.45,12)],'folie',lambda p,x=x,z=z:(p[0]-x,p[1]-2.7,p[2]-z),seg=28,parts=4,dens=6); lathe((x,0,z),[(1.5,0),(.9,.35)],'stahl',lambda p,x=x,z=z:(p[0]-x,.5,p[2]-z),seg=20,parts=2,dens=5)
for z,x0,x1,y in((-31.,27.,42.,.6),(-52.,24.,42.,.75)): L.tube([(x0,y,z),(x1,y,z)],.12,'kupfer',seg=8,dens=7,solid=True); L.rail('Außenleitung',[(x0,y+.12,z),(x1,y+.12,z)],'metal',group='Aussen%.0f'%z); [L.box(x-.09,x+.09,0,y-.05,z-.09,z+.09,'stahl',skip='tb',dens=5) for x in np.linspace(x0+.5,x1-.5,5)]
panel(33.,-36.,0,-1,7.,4.4,0.,1.8); panel(33.,-47.6,0,1,7.,4.4,0.,1.8)   # Rücken an Rücken mit Lücke: Sprung von Panel zu Panel
gelaender((45.2,-48.),(45.2,-29.),0,'Schachtgeländer',.95,'gelb'); gelaender((49.8,-48.),(49.8,-29.),0,'Schachtgeländer',.95,'gelb'); gelaender((45.2,-48.),(49.8,-48.),0,'Schachtgeländer',.95,'gelb')
# ---------- Dächer
Zn('Dach')
def attika(a,b,n,y=RY,h=.5,nm='Hüllenkante'):   # niedriger Randwulst außen, oben grindbar
    a=np.array(a,float);b=np.array(b,float); x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1])); q=.2; L.box(x0-(q if n[0] else 0),x1+(q if n[0] else 0),y,y+h,z0-(q if n[1] else 0),z1+(q if n[1] else 0),'oranger',skip='b',dens=6); L.rail(nm,[(a[0],y+h+.02,a[1]),(b[0],y+h+.02,b[1])],'ledge',group=nm+'%.0f%.0f%.0f%.0f'%(a[0],a[1],b[0],b[1]))
W_,E_=WX0-.2,EX1+.2
for a,b,n in(((W_,-16.2),(-40.,-16.2),(0,1)),((-34.,-16.2),(-20.6,-16.2),(0,1)),((W_,16.2),(-46.,16.2),(0,1)),((-40.,16.2),(-20.6,16.2),(0,1)),((W_,-16.),(W_,16.),(1,0)),
  ((26.,-16.2),(E_,-16.2),(0,1)),((20.6,16.2),(34.,16.2),(0,1)),((40.,16.2),(E_,16.2),(0,1)),((E_,-16.),(E_,-3.),(1,0)),((E_,3.),(E_,16.),(1,0)),
  ((-18.2,NZ0-.2),(-3.,NZ0-.2),(0,1)),((3.,NZ0-.2),(18.2,NZ0-.2),(0,1)),((-18.2,NZ0),(-18.2,-40.),(1,0)),((-18.2,-34.),(-18.2,-20.6),(1,0)),((18.2,NZ0),(18.2,-26.),(1,0))): attika(a,b,n)
L.quarter((-55.2,RY,-11.),(-55.2,RY,11.),(-1,0,0),2.9,2.6,.05,'schale',name='Dach-Quarter West',side_mat='oranger',dens=9,back=True)
for s in(-1,1): panel(-36.+s*7.6,0.,-s,0,8.,5.2,RY,RY+1.9) if False else None
def roofkick(x0,x1,z,w,y,h,mat='solar'):   # Doppelrampe quer: rauf, Lücke, runter
    K.ramp((x0,y,z),(x0+4.6,y+h,z),w,mat,b=.5,base=y,side='weissr',dens=10,surf='ramp_concrete'); K.ramp((x1,y,z),(x1-4.6,y+h,z),w,mat,b=.5,base=y,side='weissr',dens=10,surf='ramp_concrete')
    for xx,n in((x0+4.6,1),(x1-4.6,-1)): K.q((xx,y,z-w/2),(xx,y,z+w/2),(xx,y+h,z+w/2),(xx,y+h,z-w/2),(n,0,0),'weissr',dens=6)
roofkick(-46.,-27.,-6.6,5.,RY,1.5); L.box(-44.,-30.,RY,RY+.55,5.4,6.8,'petrol',skip='b',dens=8); [kante((-44.,RY+.57,z),(-30.,RY+.57,z),'Antennensockel') for z in(5.4,6.8)]
p=[(-48.,RY+.6,11.6),(-24.,RY+.6,11.6)]; L.tube(p,.09,'kupfer',seg=8,dens=7,solid=True); L.rail('Dachleitung',[(v[0],v[1]+.09,v[2]) for v in p],'metal'); [L.box(x-.08,x+.08,RY,RY+.55,11.52,11.68,'stahl',skip='tb',dens=5) for x in np.linspace(-47.4,-24.6,6)]
roofkick(-9.,9.6,-46.,5.,RY,1.4); L.box(-13.,-4.,RY,RY+.6,-33.6,-32.4,'petrol',skip='b',dens=8); [kante((-13.,RY+.62,z),(-4.,RY+.62,z),'Antennensockel') for z in(-33.6,-32.4)]
L.quarter((3.,RY,-29.2),(14.,RY,-29.2),(0,0,1),2.6,2.2,1.2,'schale',name='Dach-Quarter Nord',side_mat='oranger',dens=9,back=True)
for x,z,h in((-15.,-50.,6.),(15.,-51.,8.),(-15.4,-24.,5.)): L.tube([(x,RY,z),(x,RY+h,z)],.09,'weissr',seg=8,dens=5,solid=True); [L.tube([(x-.7,RY+h*k,z),(x+.7,RY+h*k,z)],.03,'stahl',seg=5,dens=4) for k in(.7,.82,.94)]
# Hangardach: Greifarm und Ladewiege
KRN=(40.,RY,3.); WIE=(27.5,RY,-4.); lathe(KRN,[(1.5,0),(1.5,.35),(1.0,.8),(.62,.9)],'stahl',lambda p:(p[0]-KRN[0],.6,p[2]-KRN[2]),seg=24,parts=4,dens=8); K.disc((KRN[0],RY+.9,KRN[2]),.62,'stahl',1,20)
K.disc((WIE[0],RY+.02,WIE[2]),3.,'petrol',1,32,dens=8,solid=False); P_=[(WIE[0]+3.*math.cos(a),RY+.22,WIE[2]+3.*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]]; L.tube(P_,.07,'oranger',seg=8,dens=5,closed=True); L.rail('Ladewiege',[(x,y+.07,z) for x,y,z in P_],'metal',closed=True); [L.tube([(WIE[0]+3.*math.cos(a),RY,WIE[2]+3.*math.sin(a)),(WIE[0]+3.*math.cos(a),RY+.22,WIE[2]+3.*math.sin(a))],.05,'stahl',seg=6,dens=5) for a in np.linspace(0,2*math.pi,9)[:-1]]
L.quarter((27.,RY,12.4),(38.,RY,12.4),(0,0,1),2.6,2.2,1.,'schale',name='Dach-Quarter Ost',side_mat='oranger',dens=9,back=True)
# Kerndach
for a,b,n in(((-20.2,-20.2),(-3.,-20.2),(0,1)),((3.,-20.2),(16.6,-20.2),(0,1)),((-20.2,20.2),(-3.,20.2),(0,1)),((3.,20.2),(20.2,20.2),(0,1)),((-20.2,-20.),(-20.2,-3.),(1,0)),((-20.2,3.),(-20.2,20.),(1,0)),((20.2,-3.),(20.2,20.),(1,0))): attika(a,b,n,AR)
L.quarter((-16.6,AR,-12.),(-16.6,AR,12.),(-1,0,0),2.6,2.3,.9,'schale',name='Kerndach-Quarter',side_mat='oranger',dens=9,back=True)
panel(13.,17.4,0,-1,7.,4.,0,1.) if False else None; K.ramp((12.,AR,18.6),(12.,AR+1.3,14.),6.,'solar',b=.5,base=AR,side='weissr',dens=10,surf='ramp_concrete'); K.q((9.,AR,14.),(15.,AR,14.),(15.,AR+1.3,14.),(9.,AR+1.3,14.),(0,0,-1),'weissr',dens=6)
# Stege zum Lift und Dockturm
def steg(x0,x1,z0,z1,y,hs=()): K.slab(x0,x1,z0,z1,y,'gitter','wandd',th=.3,hs=hs,edge='oranger',dens=7,ud=4)
steg(LH[0],LH[1],LH[3],-16.4,RY); steg(18.4,LH[0],LH[2],LH[3],RY); steg(16.8,LH[0],LH[2],-20.4,AR)
for a,b in(((LH[0],LH[3]),(LH[0],-16.4)),((LH[1],LH[3]),(LH[1],-16.4)),((18.4,LH[2]),(LH[0],LH[2])),((18.4,LH[3]),(LH[0],LH[3]))): gelaender(a,b,RY,'Liftsteg',.95,'gelb')
for a,b in(((16.8,LH[2]),(LH[0],LH[2])),((16.8,LH[2]),(16.8,-20.4)),((LH[0],LH[3]),(LH[0],-20.4))): gelaender(a,b,AR,'Liftsteg',.95,'gelb')
Zn('Turm'); TR=11.; c_=(LF[0],TY,LF[1])
def scheibe(y,mat,up,**k):   # runde Plattform mit quadratischem Liftloch
    A=np.linspace(0,2*math.pi,57); P=np.array([[(c_[0]+1.45*math.cos(a)/max(abs(math.cos(a)),abs(math.sin(a))),y,c_[2]+1.45*math.sin(a)/max(abs(math.cos(a)),abs(math.sin(a)))),*[(c_[0]+r*math.cos(a),y,c_[2]+r*math.sin(a)) for r in(5.,8.,TR)]] for a in A])
    for i in range(0,56,14): L.patch(orient(P[i:i+15],up),mat,**k); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/7.,Q[...,2]/7.],2)
scheibe(TY,'huelle',UP,dens=8); scheibe(TY-1.2,'dunkel',DN,dens=4); lathe(c_,[(TR,0.),(TR+.7,-.3),(TR+.7,-.9),(TR,-1.2)],'oranger',lambda p:(p[0]-c_[0],0,p[2]-c_[2]),seg=56,parts=8,dens=7); lochrand((LH[0],LH[1],LH[2],LH[3]),TY-1.2,TY,'oranger')
P_=[(c_[0]+TR*math.cos(a),TY+.03,c_[2]+TR*math.sin(a)) for a in np.linspace(0,2*math.pi,57)[:-1]]; L.tube(P_,.07,'steel',seg=8,dens=5,closed=True); L.rail('Dockring',[(x,y+.07,z) for x,y,z in P_],'coping',closed=True)
for a0,a1 in((-60.,60.),): # gebogene Bande im Osten der Plattform
    r1,h_=8.2,2.2; R_=2.4; po_=R_*math.sin(math.acos(1-h_/R_)); lathe(c_,[(r1+R_*math.sin(t),R_*(1-math.cos(t))) for t in np.linspace(0,math.acos(1-h_/R_),12)],'schale',lambda p:(c_[0]-p[0],2.,c_[2]-p[2]),seg=60,a0=a0,a1=a1,parts=4,dens=9,surf='ramp_concrete')
    lathe(c_,[(TR+.05,0),(TR+.05,h_)],'oranger',lambda p:(p[0]-c_[0],0,p[2]-c_[2]),seg=60,a0=a0,a1=a1,parts=4,dens=5); lathe(c_,[(r1+po_,h_),(TR+.05,h_)],'oranger',UP,seg=60,a0=a0,a1=a1,parts=4,dens=5); q=[(c_[0]+(r1+po_)*math.cos(a),TY+h_+.02,c_[2]+(r1+po_)*math.sin(a)) for a in np.radians(np.linspace(a0,a1,25))]; L.tube(q,.045,'steel',seg=8,dens=6); L.rail('Dock-Bande',[(x,y+.045,z) for x,y,z in q],'coping',lip=True,out='pool'); L.rails[-1]['c']=[c_[0],c_[2]]
    for a in(a0,a1): u=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]); L.patch(orient([[(c_[0]+u[0]*r,TY,c_[2]+u[1]*r),(c_[0]+u[0]*r,TY+y,c_[2]+u[1]*r)] for r,y in [(r1+R_*math.sin(t),R_*(1-math.cos(t))) for t in np.linspace(0,math.acos(1-h_/R_),12)]+[(TR+.05,h_)]],lambda p,a=a,u=u:(-u[1]*(1 if a>0 else -1)*-1,0,u[0]*(1 if a>0 else -1))),'oranger',dens=6)
for x,z in((LH[0],LH[2]),(LH[1],LH[2]),(LH[0],LH[3]),(LH[1],LH[3])): L.tube([(x,BY,z),(x,TY+3.6,z)],.09,'stahl',seg=8,dens=3,solid=True)
for y in(4.,8.,12.,19.,30.,34.,38.):
    for a,b in(((LH[0],LH[2]),(LH[1],LH[2])),((LH[0],LH[3]),(LH[1],LH[3])),((LH[0],LH[2]),(LH[0],LH[3])),((LH[1],LH[2]),(LH[1],LH[3]))): L.tube([(a[0],y,a[1]),(b[0],y,b[1])],.05,'stahl',seg=6,dens=3)
kiste(16.6,21.,-30.6,-29.2,TY,TY+.6,'petrol','Dockbank','ns')
