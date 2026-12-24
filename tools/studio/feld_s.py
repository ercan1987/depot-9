# ================= Studiogelände: Studiostraße, Stuntplatz, Wassertank, Boulevard mit Tor
Zn('Feld'); BWL=(-42.,-26.,37.5,45.5); WS=(-46.,-12.,-7.,30.); BW2=(BWL[0]-2.65,BWL[1]+2.65,BWL[2]-2.65,BWL[3]+2.65)
HF=[RUT,GRA,SHA,LSH,CUT,BW2,WS]
K.floor(KX0,KX1,HZ1,KZ1,0,'vorfeld',HF,dens=6.2,split=15.5); K.floor(KX0,KX1,KZ0,HZ0,0,'vorfeld',dens=4); K.floor(KX0,M0,HZ0,HZ1,0,'vorfeld',dens=5.5); K.floor(M1,Q0,HZ0,HZ1,0,'vorfeld',dens=6); K.floor(Q1,KX1,HZ0,HZ1,0,'vorfeld',HF,dens=6,split=12)
Zn('West'); K.floor(*WS,0,'wueste',dens=6.6,split=11.4); Zn('Feld')
wanne(*BWL,-2.75,2.65,2.75,'tiles','Wassertank',fuell='vorfeld',dens=9,cop='steel')
# Gemalter Horizont hinter dem Tank: Quarter, darüber senkrechte Leinwand
L.quarter((-52.,0,54.3),(-16.,0,54.3),(0,0,1),2.8,2.9,.5,'plywood',name='Horizont-Quarter',dmat='planks',side_mat='sperr',dens=8); HOZ=57.62
L.box(-53.,-15.,0,12.6,HOZ,HOZ+.3,'sperr',skip='b',dens=4); L.box(-53.,-15.,12.6,12.9,HOZ-.05,HOZ+.35,'gelb',dens=5)
for x in np.arange(-51.,-15,7.): L.beam((x,0,59.8),(x,9.5,HOZ+.3),.2,.2,'brett',dens=4,solid=True)
# Stuntplatz: Absprung, Schrottautos, Landerampe (Bahn für das Stuntauto, z 31.5 bis 36.5)
STZ=34.; SX0,SX1=13.,24.; Lx=np.linspace(0,1,17); hy=lambda t:3.1*(.55*t+.45*t*t)
def schanze(x0,x1,z,w,h,mat='tread',side='zebra',b=0.):   # Bogenrampe von x0 (Fuß) nach x1 (Kante)
    f=lambda t:h*(.55*t+.45*t*t); X_=x0+(x1-x0)*Lx; sg=1 if x1>x0 else -1
    L.patch(orient([[(x,f(t),z-w/2),(x,f(t),z),(x,f(t),z+w/2)] for x,t in zip(X_,Lx)],UP),mat,dens=10,surf='metal',uvrot=True)
    for s in(-1,1): L.patch(orient([[(x,0,z+s*w/2),(x,f(t),z+s*w/2)] for x,t in zip(X_,Lx)],lambda p:(0,0,s)),side,dens=8); L.rail('Stuntschanze',[(x,f(t)+.05,z+s*w/2) for x,t in zip(X_[1:],Lx[1:])],'metal',group='Stuntschanze%.0f%+d'%(x0,s)); L.tube([(x,f(t)+.02,z+s*w/2) for x,t in zip(X_,Lx)],.045,'gelb',seg=6,dens=5)
    K.q((x1,0,z-w/2),(x1,0,z+w/2),(x1,h,z+w/2),(x1,h,z-w/2),(sg,0,0),side,dens=8)
schanze(SX0,SX1,STZ,5.2,3.1); K.ramp((52.6,0,STZ),(42.4,2.6,STZ),6.4,'tread',b=.35,base=0,side='zebra',dens=10,surf='metal'); K.q((42.4,0,STZ-3.2),(42.4,0,STZ+3.2),(42.4,2.6,STZ+3.2),(42.4,2.6,STZ-3.2),(-1,0,0),'zebra',dens=8)
# Schrottautos quer unter der Flugbahn: Dächer grindbar
AUT=[27.2,30.0,32.8,35.6,38.4]
def schrott(x,z,a,mat):
    c_,s_=math.cos(a),math.sin(a); Q=lambda u,y,v:(x+u*c_-v*s_,y,z+u*s_+v*c_)   # v = Längsachse
    pf=[(-2.15,.35),(-2.2,.78),(-1.45,.92),(-1.0,1.36),(.55,1.40),(1.05,.96),(2.05,.86),(2.15,.38)]; 
    for i in range(len(pf)-1): (v0,y0),(v1,y1)=pf[i],pf[i+1]; m='schwarz' if i in(2,4) else mat; K.q(Q(-.84,y0,v0),Q(.84,y0,v0),Q(.84,y1,v1),Q(-.84,y1,v1),(0,1,0) if 0<i<6 else tuple(np.array(Q(0,0,v0))-Q(0,0,0)),m,dens=8)
    for s in(-1,1):
        L.patch(orient([[Q(s*.84,.35,v),Q(s*.84,y,v)] for v,y in pf],lambda p:tuple(np.array(Q(s,0,0))-Q(0,0,0))),mat,dens=8); K.q(Q(s*.85,.94,-1.0),Q(s*.85,.94,.62),Q(s*.85,1.30,.40),Q(s*.85,1.30,-.86),tuple(np.array(Q(s,0,0))-Q(0,0,0)),'schwarz',dens=6,solid=False)
        for v in(-1.35,1.35): c=np.array(Q(s*.80,.34,v)); e=np.array(Q(s*.60,.34,v)); L.tube([c,e],.34,'schwarz',seg=12,dens=6); d=(c-e)/np.linalg.norm(c-e); K.disc(tuple(c),.34,'schwarz',1 if (d[0] if abs(d[0])>.7 else d[2])>0 else -1,12,axis='x' if abs(d[0])>.7 else 'z',dens=6)
        L.rail('Schrottautos',[Q(s*.80,1.42,-.95),Q(s*.80,1.44,.5)],'ledge',group='Schrottautos%.1f%+d'%(x,s))
for i,x in enumerate(AUT): schrott(x,STZ,[.05,-.06,.03,-.04,.06][i],['frot','fblau','gelb','weissm','orange'][i])
# Feuerring: hängt über den Autos (Flammen im Spiel)
RNG=(33.4,6.3,STZ); RR=3.0
L.tube([(RNG[0],RNG[1]+RR*math.sin(a),RNG[2]+RR*math.cos(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],.14,'zebra',seg=8,dens=7,closed=True,solid=False)
for s in(-1,1): L.box(RNG[0]-.2,RNG[0]+.2,0,10.2,STZ+s*4.4-.2,STZ+s*4.4+.2,'gelb',skip='b',dens=5); L.beam((RNG[0],RNG[1],STZ+s*3.1),(RNG[0],RNG[1],STZ+s*4.2),.16,.16,'stahl',dens=5)
L.box(RNG[0]-.2,RNG[0]+.2,9.8,10.2,STZ-4.2,STZ+4.2,'gelb',dens=5); L.rail('Ringportal',[(RNG[0],10.22,STZ-4.3),(RNG[0],10.22,STZ+4.3)],'ledge')
# Tribüne im Osten: fünf Stufen, Kanten grindbar
TBX=61.4
for i in range(5):
    y=.55*(i+1); x0=55.6+i*1.1; L.box(x0,TBX,y-.55,y,3.,27.,'brett',skip='b' if i else 'b',top='steg',dens=8) if i==4 else (L.box(x0,x0+1.1,0,y,3.,27.,'brett',skip='be',top='steg',dens=8)); L.rail('Tribüne',[(x0+.03,y+.03,3.2),(x0+.03,y+.03,26.8)],'ledge',group='Tribüne%d'%i); L.beam((x0+.02,y,3.),(x0+.02,y,27.),.05,.05,'steel',solid=False,dens=6)
for z,s in((3.,-1),(27.,1)): L.patch(orient([[(55.6+i*1.1+q,0,z),(55.6+i*1.1+q,.55*(i+1),z)] for i in range(5) for q in(0,1.1)],lambda p:(0,0,s)),'brett',dens=7)
K.ramp((57.8,0,37.6),(57.8,2.75,27.),3.0,'steg',b=.35,base=0,side='brett',dens=10)
# Regieturm mit Ölfässern davor
RTX,RTZ,RTY=12.,10.,10.4
K.slab(RTX-2.6,RTX+2.6,RTZ-2.6,RTZ+2.6,RTY,'steg','brett',th=.22,dens=10); [L.box(RTX+a-.12,RTX+a+.12,0,RTY-.22,RTZ+b-.12,RTZ+b+.12,'gelb',skip='tb',dens=4) for a in(-2.4,2.4) for b in(-2.4,2.4)]
for a,b in(((-2.4,-2.4),(2.4,-2.4)),((2.4,-2.4),(2.4,2.4)),((2.4,2.4),(-2.4,2.4)),((-2.4,2.4),(-2.4,-2.4))):
    for y in(.6,5.4): L.tube([(RTX+a[0],y+(1.4 if y<1 else 0),RTZ+a[1]),(RTX+b[0],y+4.6,RTZ+b[1])],.05,'gelb',seg=5,dens=3)
gelaender((RTX-2.5,RTZ-2.5),(RTX+2.5,RTZ-2.5),RTY,'Regieturm'); gelaender((RTX+2.5,RTZ-2.5),(RTX+2.5,RTZ+2.5),RTY,'Regieturm'); gelaender((RTX-2.5,RTZ+2.5),(RTX-2.5,RTZ-2.5),RTY,'Regieturm',mid=True)
# Wohnwagen der Stars
def wagen(x0,z0,l,mat,nm,ax='x'):
    x1,z1=(x0+l,z0+2.7) if ax=='x' else (x0+2.7,z0+l); L.box(x0,x1,.5,3.1,z0,z1,mat,skip='b',top='weissm',dens=8); L.box(x0-.012,x1+.012,.75,1.15,z0-.012,z1+.012,'weissm',skip='tb',dens=6,solid=False); L.box(x0+.3,x1-.3,.0,.5,z0+.3,z1-.3,'schwarz',skip='tb',dens=5); L.box(x0+.7,x1-2.,1.6,2.5,z0-.02,z1+.02,'schwarz',skip='tbwe',dens=6,solid=False)
    E_=[((x0+.1,z0+.04),(x1-.1,z0+.04)),((x0+.1,z1-.04),(x1-.1,z1-.04))] if ax=='x' else [((x0+.04,z0+.1),(x0+.04,z1-.1)),((x1-.04,z0+.1),(x1-.04,z1-.1))]
    [L.rail(nm,[(a[0],3.14,a[1]),(b[0],3.14,b[1])],'ledge',group='%s%.0f%.0f%d'%(nm,x0,z0,i)) for i,(a,b) in enumerate(E_)]
wagen(-8.,43.4,8.,'alu','Wohnwagen'); wagen(3.,43.4,8.,'fblau','Wohnwagen'); wagen(14.,43.4,8.,'frot','Wohnwagen')
K.ramp((-16.6,0,44.75),(-8.,3.1,44.75),2.4,'tread',b=.4,base=0,side='zebra',dens=10,surf='metal'); K.ramp((30.4,0,44.75),(22.,3.1,44.75),2.4,'tread',b=.4,base=0,side='zebra',dens=10,surf='metal')
# Studiotor am Boulevard
TX_=32.; TZ_=57.6
for s in(-1,1): L.box(TX_+s*7.-1.,TX_+s*7.+1.,0,7.6,TZ_-1.,TZ_+1.,'ltweiss',skip='b',dens=7); L.box(TX_+s*7.-1.2,TX_+s*7.+1.2,7.6,8.0,TZ_-1.2,TZ_+1.2,'frot',dens=7)
AR=[(TX_-6.+12.*t,7.2+3.0*4*t*(1-t)*.6,TZ_) for t in np.linspace(0,1,13)]; L.patch(orient([[(x,y-.5,TZ_-.5),(x,y+.3,TZ_-.5)] for x,y,_ in AR],lambda p:(0,0,-1)),'frot',dens=7); L.patch(orient([[(x,y-.5,TZ_+.5),(x,y+.3,TZ_+.5)] for x,y,_ in AR],lambda p:(0,0,1)),'frot',dens=7); L.patch(orient([[(x,y+.3,TZ_-.5),(x,y+.3,TZ_+.5)] for x,y,_ in AR],UP),'gelb',dens=7); L.patch(orient([[(x,y-.5,TZ_-.5),(x,y-.5,TZ_+.5)] for x,y,_ in AR],DN),'frot',dens=5); L.rail('Studiotor',[(x,y+.34,TZ_-.4) for x,y,_ in AR],'ledge')
# Roter Teppich mit Treppchen
K.floor(28.6,35.4,48.4,56.4,.012,'rteppich',dens=9,solid=False); 
for x in(28.2,35.8): handrail([(x,.55,49.),(x,.55,55.8)],'Absperrkordel',[((x,.55,49.2),0),((x,.55,52.4),0),((x,.55,55.6),0)],r=.05,mat='frot')
L.quarter((3.,0,55.7),(20.,0,55.7),(0,0,1),2.7,2.8,1.2,'concrete',name='Boulevard-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5); L.quarter((57.9,0,-14.),(57.9,0,0.),(1,0,0),2.8,2.9,1.0,'concrete',name='Zaun-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5)
L.quarter((-57.9,0,40.),(-57.9,0,52.),(-1,0,0),2.7,2.8,1.,'concrete',name='Zaun-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5) if False else None
pult(40.,50.,46.4,47.2,0,.5,'Bordstein','concwall','steel'); pult(44.,52.,55.4,56.2,0,.5,'Bordstein','concwall','steel'); pult(-4.,6.,51.,51.8,0,.45,'Bordstein','concwall','steel'); handrail([(6.,.5,29.),(12.,.5,29.),(17.,.28,29.)],'Set-Rail',[((6.4,.5,29.),0),((11.6,.5,29.),0),((16.4,.3,29.),0)],r=.045,mat='frot')
handrail([(-6.,.55,-8.),(6.,.55,-8.)],'Schrankenrail',[((-5.6,.55,-8.),0),((0.,.55,-8.),0),((5.6,.55,-8.),0)],r=.045,mat='gelb'); PCX,PCZ=46.,40.
# Funbox auf dem Stuntplatz
def pyramide(PX,PZ,a,b,h,mat='concrete',nm='Funbox-Rail'):
    for s in(-1,1): K.q((PX+s*a,0,PZ-b),(PX+s*a,0,PZ+b),(PX+s*b,h,PZ+b),(PX+s*b,h,PZ-b),(s,1,0),mat,dens=9); K.q((PX-b,0,PZ+s*a),(PX+b,0,PZ+s*a),(PX+b,h,PZ+s*b),(PX-b,h,PZ+s*b),(0,1,s),mat,dens=9)
    for sx in(-1,1):
        for sz in(-1,1): K.q((PX+sx*a,0,PZ+sz*b),(PX+sx*b,0,PZ+sz*a),(PX+sx*b,h,PZ+sz*b),(PX+sx*b,h,PZ+sz*b),(sx,1,sz),mat,dens=9)
    K.floor(PX-b,PX+b,PZ-b,PZ+b,h,mat,dens=10); handrail([(PX-1.6,h+.42,PZ),(PX+1.6,h+.42,PZ)],nm,[((PX-1.3,h+.42,PZ),h),((PX+1.3,h+.42,PZ),h)],r=.045,mat='frot')
pyramide(1.,16.5,4.8,1.8,1.25)
# Kamerakran: Sockel (Säule und Ausleger bewegen sich im Spiel)
KRN=(-3.,0.,28.); L.box(KRN[0]-1.5,KRN[0]+1.5,0,.7,KRN[2]-1.5,KRN[2]+1.5,'fgrau',skip='b',top='tread',dens=9); [L.rail('Kransockel',[(KRN[0]-1.5,.72,KRN[2]+s*1.5),(KRN[0]+1.5,.72,KRN[2]+s*1.5)],'ledge',group='Kransockel%+d'%s) for s in(-1,1)]
