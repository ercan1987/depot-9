# ================= Reaktorhalle: rundes Halfpipe-Becken um den Kern, Galerien auf 7 und 15 m, offener Schacht bis aufs Dach
GY,RY,AR,BY,CE,TY=7.,15.,26.,-8.,14.,42.; KX0,KX1,KZ0,KZ1=-62.,62.,-58.,58.; AQ=20.; AD=25.2; SR=8.
WX0,WX1=-58.,-20.6; EX0,EX1=20.6,52.; NZ0,NZ1=-54.,-20.6; SZ0,SZ1=20.6,54.; WB=16.; NB_=18.   # Module: Fracht, Hangar, Labor, Promenade
LF=(24.,-24.)   # Weltraumlift
Zn('Kern'); RI,RO=6.2,14.4; PT=2.9; PR=3.2; po=PR*math.sin(math.acos(1-PT/PR)); T_=np.linspace(0,math.acos(1-PT/PR),12)
prof=[(RI+po-PR*math.sin(t),-PT+PR*(1-math.cos(t))) for t in T_[::-1]]; proa=[(RO-po+PR*math.sin(t),-PT+PR*(1-math.cos(t))) for t in T_]
lathe((0,0,0),prof,'schale',lambda p:(p[0],2.,p[2]),seg=64,parts=8,dens=9,surf='ramp_concrete')
lathe((0,0,0),proa,'schale',lambda p:(-p[0],2.,-p[2]),seg=64,parts=8,dens=9,surf='ramp_concrete')
lathe((0,0,0),[(RI+po,-PT),((RI+RO)/2,-PT),(RO-po,-PT)],'schalet',UP,seg=64,parts=8,dens=9,uvs=5.)
for r_,nm,s in((RI,'Kerninsel',-1),(RO,'Kernbecken',1)):
    P_=[(r_*math.cos(a),.0,r_*math.sin(a)) for a in np.linspace(0,2*math.pi,57)[:-1]]; L.tube(P_,.05,'steel',seg=8,dens=5,closed=True); L.rail(nm,[(x,.05,z) for x,y,z in P_],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=[0,0]
    if s<0: L.rails[-1]['c']=[100,0]
lathe((0,0,0),[(3.2,0),(4.6,0),(RI,0)],'oranger',UP,seg=48,parts=4,dens=9,uvs=3.)
ring_sq((0,0,0),RO,AQ,'hex',UP,seg=64,uvs=4.6,dens=8)
# Kern: Säule mit leuchtenden Ringen, oben offen
lathe((0,0,0),[(3.2,0),(3.2,1.1),(2.5,1.7)],'stahl',lambda p:(p[0],.4,p[2]),seg=32,parts=4,dens=8)
KH=22.
for y0 in np.arange(1.7,KH,3.4):
    lathe((0,0,0),[(2.35,y0),(2.35,y0+2.5)],'neon_kern',lambda p:(p[0],0,p[2]),seg=32,parts=4,dens=3,light=False); lathe((0,0,0),[(2.5,y0+2.5),(2.85,y0+2.6),(2.85,y0+3.3),(2.5,y0+3.4)],'stahl',lambda p:(p[0],0,p[2]),seg=32,parts=4,dens=6)
lathe((0,0,0),[(2.5,KH+.1),(1.9,KH+1.2),(.01,KH+1.5)],'oranger',lambda p:(p[0],2,p[2]),seg=24,parts=4,dens=6)
for a in np.radians((45,135,225,315)):   # Kühlrohre an der Säule
    x,z=3.05*math.cos(a),3.05*math.sin(a); L.tube([(x,1.1,z),(x,KH-.4,z)],.14,'kupfer',seg=8,dens=5,solid=True)
# Außenwände mit Toren zu den Modulen (unten 14 m breit), Durchgängen auf 7 m und auf 15 m
T0=(AQ-7,AQ+7,0.,6.); G1=dict(W=(AQ-15.,AQ-11.4,GY,GY+3.6),E=(AQ+11.4,AQ+15.,GY,GY+3.6),N=(AQ-17.4,AQ-14.8,GY,GY+3.6),S=(AQ+14.8,AQ+17.4,GY,GY+3.6)); G2=(AQ-3.,AQ+3.,RY,RY+3.8)
SEI=dict(W=((-AQ,-AQ),(-AQ,AQ),(1,0)),E=((AQ,-AQ),(AQ,AQ),(-1,0)),N=((-AQ,-AQ),(AQ,-AQ),(0,1)),S=((-AQ,AQ),(AQ,AQ),(0,-1)))
FEN=[(AQ+a,AQ+b,19.9,23.6) for a,b in((-16.,-6.),(6.,16.))]
for k,(a,b,n) in SEI.items(): wandl(a,b,0,AD,n,'wand',[T0,G1[k],G2,*FEN],dens=6,split=10)
def laib(k,o,t=.6,mat='oranger',boden='tread'):
    a,b,c,d=o; s=dict(W=-1,E=1,N=-1,S=1)[k]; q=s*AQ; r=q+s*t; lo,hi=min(q,r),max(q,r)
    if k in 'WE':
        K.wall((lo,a-AQ),(hi,a-AQ),c,d,(0,1),mat,dens=6); K.wall((lo,b-AQ),(hi,b-AQ),c,d,(0,-1),mat,dens=6); K.floor(lo,hi,a-AQ,b-AQ,d,mat,up=False,dens=6); K.floor(lo,hi,a-AQ,b-AQ,c,boden,dens=6)
    else:
        K.wall((a-AQ,lo),(a-AQ,hi),c,d,(1,0),mat,dens=6); K.wall((b-AQ,lo),(b-AQ,hi),c,d,(-1,0),mat,dens=6); K.floor(a-AQ,b-AQ,lo,hi,d,mat,up=False,dens=6); K.floor(a-AQ,b-AQ,lo,hi,c,boden,dens=6)
for k in 'WENS': laib(k,T0); laib(k,G1[k]); laib(k,G2)
for k in 'WENS':
    for o in FEN: laib(k,o,.4,'stahl','stahl')
def glasw(k,o,t=.3):
    a,b,c,d=o; s=dict(W=-1,E=1,N=-1,S=1)[k]; q=s*(AQ+t); f=(lambda u,y:(q,y,u-AQ)) if k in 'WE' else (lambda u,y:(u-AQ,y,q)); m=(a+b)/2; [glas(f(u,c),f(v,c),f(v,d),f(u,d)) for u,v in((a,m),(m,b))]; L.beam(f(m,c),f(m,d),.14,.14,'stahl',dens=5)
for k in 'WENS': [glasw(k,o) for o in FEN]
# Galerien: innen offen, Geländer mit Lücken zum Hineinspringen
def galerie(y,w,mat,und,nm,lu,gm):
    q=AQ-w; K.floor(-AQ,AQ,-AQ,AQ,y,mat,[(-q,q,-q,q)],dens=7,split=12); K.floor(-AQ,AQ,-AQ,AQ,y-.35,und,[(-q,q,-q,q)],up=False,dens=5,split=12)
    for a,b,n in(((-q,-q),(q,-q),(0,1)),((-q,q),(q,q),(0,-1)),((-q,-q),(-q,q),(1,0)),((q,-q),(q,q),(-1,0))): K.wall(a,b,y-.35,y,n,'oranger',dens=6)
    for a,b in lu: gelaender(a,b,y,nm,.95,gm,2.6)
q=AQ-3.5; galerie(GY,3.5,'hex','wandd','Galerie 7',[((-q,-q),(-4.,-q)),((4.,-q),(q,-q)),((-q,q),(-4.,q)),((4.,q),(q,q)),((-q,-q),(-q,-4.)),((-q,4.),(-q,q)),((q,-q),(q,-4.)),((q,4.),(q,q))],'gelb')
q=AQ-3.; galerie(RY,3.,'hex','wandd','Galerie 15',[((-q,-q),(-9.,-q)),((-3.,-q),(q,-q)),((-q,q),(3.,q)),((9.,q),(q,q)),((-q,-q),(-q,3.)),((-q,9.),(-q,q)),((q,-q),(q,-9.)),((q,-3.),(q,q))],'gelb')
for x in(-1,1):
    for z in(-1,1):   # Eckpfeiler und schräge Bank in jeder Ecke
        L.box(*sorted((x*19.2,x*AQ)),0,AD,*sorted((z*19.2,z*AQ)),'wandd',skip='tb',dens=5)
# Decke mit rundem Schacht, Dach darüber
ring_sq((0,AD,0),SR,AQ,'wandd',DN,seg=48,uvs=5.,dens=4); Zn('Dach'); ring_sq((0,AR,0),SR,AQ+.4,'huelle',UP,seg=48,uvs=7.,dens=7); Zn('Kern')
lathe((0,0,0),[(SR,AD),(SR,AR)],'oranger',lambda p:(-p[0],0,-p[2]),seg=48,parts=4,dens=6); P_=[(SR*math.cos(a),AR+.02,SR*math.sin(a)) for a in np.linspace(0,2*math.pi,45)[:-1]]; Zn('Dach'); L.tube(P_,.06,'steel',seg=8,dens=5,closed=True); L.rail('Schachtrand',[(x,y+.06,z) for x,y,z in P_],'coping',closed=True); Zn('Kern')
for a in np.radians(range(0,360,45)):   # Deckenrippen
    c_,s_=math.cos(a),math.sin(a); e=AQ/max(abs(c_),abs(s_))-.3; L.beam((SR*c_+.2*c_,AD-.35,SR*s_+.2*s_),(e*c_,AD-.35,e*s_),.4,.7,'stahl',dens=3)
# Rampe vom Deck auf die Insel gibt es nicht: zwei Rohre zum Grinden und Kicker gegenüber
for a in(35.,215.):
    c_,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); p=[((RI-.6)*c_,.62,(RI-.6)*s_),((RO+1.4)*c_,.62,(RO+1.4)*s_)]; L.tube(p,.07,'orange' if False else 'gelb',seg=8,dens=7,solid=True); L.rail('Kernsteg',[(v[0],v[1]+.07,v[2]) for v in p],'metal',group='Kernsteg%d'%a); [L.tube([(v[0]*k_,0,v[2]*k_),(v[0]*k_,.6,v[2]*k_)],.05,'stahl',seg=6,dens=5,solid=True) for v,k_ in((p[0],.97),(p[1],.985))]
for x,z in((-1,-1),(1,1)):   # Eckbänke: schräge Anlauframpe unter der Galerie
    d=np.array([x,z])/math.sqrt(2); t=np.array([-d[1],d[0]]); m=d*(AQ*math.sqrt(2)-4.4); a=m-t*3.; b=m+t*3.; hh=2.; e=d*3.2; f=lambda p,y:(p[0],y,p[1]); K.q(f(a,0),f(b,0),f(b+e,hh),f(a+e,hh),(-d[0],1,-d[1]),'petrol',dens=9,surf='ramp_concrete'); K.q(f(a+e,hh),f(b+e,hh),f(b+e*1.2,hh),f(a+e*1.2,hh),(0,1,0),'petrol',dens=7)
    for s,p in((-1,a),(1,b)): K.q(f(p,0),f(p+e*1.2,0),f(p+e*1.2,hh),f(p+e,hh),(t[0]*s,0,t[1]*s),'petrol',dens=6)
    k=[f(a+e,hh+.03),f(b+e,hh+.03)]; L.tube(k,.04,'steel',seg=8,dens=6); L.rail('Eckbank',[(v[0],v[1]+.03,v[2]) for v in k],'coping',group='Eckbank%d'%x)
