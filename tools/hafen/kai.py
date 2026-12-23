# ================= Trockendock: Riesenbecken unter freiem Himmel, R = 8 m, Westende rund, Osttor
DX0,DX1=-42.,18.; DZ0,DZ1=-9.,5.; DR=8.; Zn('Dock')
KLIP=(DZ0-DR,DZ1+DR)   # Dockkanten bei z=-17 und z=13
TUN=(-13.,-7.)        # Pumpentunnel in der Nordwand
# Nordwand mit Tunnelöffnung: das Becken wird in Abschnitte geteilt
def dockwand(xa,xb,s):
    n=max(1,int((xb-xa)/5)); fz=DZ1 if s>0 else DZ0; ph=np.linspace(0,math.pi/2,17)
    for i in range(n): a,b=xa+(xb-xa)*i/n,xa+(xb-xa)*(i+1)/n; L.patch(orient([[(x,DB+DR*(1-math.cos(p)),fz+s*DR*math.sin(p)) for p in ph] for x in(a,b)],lambda p:(0,.6,-s)),'dock',dens=8,surf='ramp_concrete')
dockwand(DX0,DX1,1); dockwand(DX0,TUN[0],-1); dockwand(TUN[1],DX1,-1)
for c,a0,a1 in(((DX0,DZ0),270,180),((DX0,DZ1),180,90)):
    A=np.radians(np.linspace(a0,a1,13)); ph=np.linspace(0,math.pi/2,17)
    for i in(0,6): L.patch(orient([[(c[0]+DR*math.sin(p)*math.cos(a),DB+DR*(1-math.cos(p)),c[1]+DR*math.sin(p)*math.sin(a)) for p in ph] for a in A[i:i+7]],lambda p:(1,.6,0)),'dock',dens=8,surf='ramp_concrete')
    Q=[]
    for a in A: d=(math.cos(a),math.sin(a)); m=max(abs(d[0]),abs(d[1])); Q.append([(c[0]+d[0]*DR,0,c[1]+d[1]*DR),(c[0]+d[0]*DR/m,0,c[1]+d[1]*DR/m)])
    L.patch(orient(Q,UP),'kai',dens=8)
for z0,z1 in((DZ0,-2.),(-2.,DZ1)): L.patch(orient([[(DX0-DR*math.sin(p),DB+DR*(1-math.cos(p)),z) for p in np.linspace(0,math.pi/2,17)] for z in(z0,z1)],lambda p:(1,.6,0)),'dock',dens=8,surf='ramp_concrete')
K.floor(DX0,DX1,DZ0,DZ1,DB,'dock',dens=8,split=12)
arc=lambda c,a0,a1,n=9:[(c[0]+DR*math.cos(a),0,c[1]+DR*math.sin(a)) for a in np.radians(np.linspace(a0,a1,n))]
lipW=[(TUN[0],0,KLIP[0])]+arc((DX0,DZ0),270,180)+arc((DX0,DZ1),180,90)+[(DX1,0,KLIP[1])]; lipO=[(DX1,0,KLIP[0]),(TUN[1],0,KLIP[0])]
for nm,pts in(('Dockkante',lipW),('Dockkante Nord',lipO)):
    L.tube([(a,b+.0,c) for a,b,c in pts],.06,'steel',seg=8,dens=5); L.rail(nm,[(a,b+.06,c) for a,b,c in pts],'coping',lip=True,out='pool'); L.rails[-1]['c']=[0.,ZC]
# Tunnelportal in der Nordwand (Öffnung 6 x 5 m) und Tunnel nach Norden
tx0,tx1=TUN; TH=5.; TZ1=-40.; yq=lambda z:DB+DR-math.sqrt(max(0,DR*DR-(DZ0-z)**2))
for x,s in((tx0,1),(tx1,-1)):   # Wangen im Rundungsbereich
    zz=np.linspace(DZ0,KLIP[0],13); L.patch(orient([[(x,DB,z),(x,max(yq(z),DB+.001),z)] for z in zz],lambda p:(s,0,0)),'concwall',dens=7)
K.floor(tx0,tx1,TZ1,DZ0,DB,'dock',dens=7); K.floor(tx0,tx1,TZ1,KLIP[0],DB+TH,'concwall',up=False,dens=4); K.wall((tx0,KLIP[0]),(tx1,KLIP[0]),DB+TH,0,(0,1),'concwall',dens=7)
for x,n in((tx0,1),(tx1,-1)): K.wall((x,TZ1),(x,KLIP[0]),DB,DB+TH,(n,0),'backstein',dens=6)
L.beam((tx0,0,KLIP[0]),(tx1,0,KLIP[0]),.14,.12,'steel',dens=6); L.rail('Pumpenportal',[(tx0,.07,KLIP[0]),(tx1,.07,KLIP[0])],'metal')
# Pumpenkammer unter dem Yard: 5 m hoch, Bänke statt Quarterpipes, Schacht mit Dampfstoß nach oben
px0,px1,pz0,pz1=-22.,2.,-50.,-40.; PSH=(-3.,1.,-49.,-45.)
K.floor(px0,px1,pz0,pz1,DB,'dock',dens=7); K.floor(px0,px1,pz0,pz1,DB+TH,'concwall',[PSH],up=False,dens=4)
K.wall((px0,pz0),(px1,pz0),DB,DB+TH,(0,1),'backstein',dens=6); K.wall((px0,pz0),(px0,pz1),DB,DB+TH,(1,0),'backstein',dens=6); K.wall((px1,pz0),(px1,pz1),DB,DB+TH,(-1,0),'backstein',dens=6); K.wall((px0,pz1),(tx0,pz1),DB,DB+TH,(0,-1),'backstein',dens=6); K.wall((tx1,pz1),(px1,pz1),DB,DB+TH,(0,-1),'backstein',dens=6)
for a,b,n in(((PSH[0],PSH[2]),(PSH[1],PSH[2]),(0,1)),((PSH[0],PSH[3]),(PSH[1],PSH[3]),(0,-1)),((PSH[0],PSH[2]),(PSH[0],PSH[3]),(1,0)),((PSH[1],PSH[2]),(PSH[1],PSH[3]),(-1,0))): K.wall(a,b,DB+TH,0,n,'concwall',dens=6)
tramp('Dampfstoß',(-1.,DB,-47.),(-6.,0.,-41.6),4.2,5.,'dampf')
pult(-19.,-13.,-48.6,-47.7,DB,.5,'Pumpensockel','concwall','steel'); K.ramp((-20.6,DB,-41.2),(-21.9,DB+.9,-41.2),2.2,'concrete',b=0,base=DB,side='concwall') if False else None
for x,z in((-17.,-44.),(-6.,-48.)):
    L.box(x-1.5,x+1.5,DB,DB+.5,z-1.,z+1.,'concwall',skip='b',dens=9); K.cyl((x-.4,DB+.5,z),.75,1.5,'hblau',seg=20,dens=8); L.tube([(x+.4,DB+1.4,z),(x+1.3,DB+1.4,z),(x+1.3,DB+TH,z)],.22,'rust',seg=10,dens=6)
for z,c in((-22.,(1,.75,.45)),(-31.,(.7,.9,1)),(-38.,(1,.75,.45))): NEONL.append(dict(a=[-10.8,DB+TH-.12,z],b=[-9.2,DB+TH-.12,z],col=list(c),e=48,n=[0,-1,0])); L.tube([(-10.8,DB+TH-.08,z),(-9.2,DB+TH-.08,z)],.05,'neon_w',seg=6,solid=False,light=False)
for x in(-17.,-10.,-3.5): NEONL.append(dict(a=[x-.8,DB+TH-.12,-45.],b=[x+.8,DB+TH-.12,-45.],col=[1,.8,.5],e=52,n=[0,-1,0])); L.tube([(x-.8,DB+TH-.08,-45.),(x+.8,DB+TH-.08,-45.)],.05,'neon_w',seg=6,solid=False,light=False)
# Docktor im Osten: Stahlkasten, davor eine kleine Rundung (R 3), oben ein Laufsteg
TX=21.; e3=3.; L.patch(orient([[(DX1+e3*math.sin(p),DB+e3*(1-math.cos(p)),z) for p in np.linspace(0,math.pi/2,11)] for z in(DZ0-DR,ZC,DZ1+DR)],lambda p:(-1,.6,0)),'grau',dens=8,surf='ramp_concrete')
K.wall((TX,KLIP[0]),(TX,KLIP[1]),DB+e3,.0,(-1,0),'grau',dens=7); L.box(TX,TX+2.4,WY-6,.0,KLIP[0]-.5,KLIP[1]+.5,'grau',skip='bwt',dens=6); K.floor(TX,TX+2.4,KLIP[0]-.5,KLIP[1]+.5,0,'tread',dens=10)
for i in range(5): z=KLIP[0]+3+i*6; L.box(TX-.16,TX,DB+e3+.4,-.1,z-.14,z+.14,'grau',skip='e',dens=5)
gelaender((TX+2.3,KLIP[0]+.3),(TX+2.3,KLIP[1]-.3),0,'Torgeländer',h=.95,mat='gelb'); L.beam((TX+.05,.0,KLIP[0]),(TX+.05,0,KLIP[1]),.12,.1,'steel',dens=6); L.rail('Torkante',[(TX+.05,.055,KLIP[0]),(TX+.05,.055,KLIP[1])],'ledge')
for z,s in((KLIP[0],1),(KLIP[1],-1)):   # Stirnflächen zwischen Rundung und Tor
    ph=np.linspace(0,math.pi/2,13); fz=DZ0 if s>0 else DZ1; L.patch(orient([[(x,DB+DR*(1-math.cos(p)),fz-s*DR*math.sin(p)) for p in ph] for x in(DX1,TX)],lambda p:(0,.6,s)),'dock',dens=7,surf='ramp_concrete')
# Kielpallen, U-Boot, Dampf am Dockboden
for i in range(6): x=-38.+i*4.6; pult(x,x+3.2,-2.7,-1.3,DB,.42 if i%2 else .62,'Kielpallen','planks','planks')
pult(-20.,-15.,-7.6,-6.9,DB,.5,'Schleppkette','steel','steel') if False else None
UX,UZ,UR=6.,-2.,1.55; UY=DB+.75+UR   # Forschungs-U-Boot „Pippa“
prof=[(0.02,-9.2),(.62,-8.9),(1.1,-8.2),(1.42,-7.2),(UR,-5.8),(UR,-2.),(UR,2.),(UR,4.6),(1.38,6.6),(1.0,8.2),(.5,9.4),(.14,9.9)]
A=np.linspace(0,2*math.pi,29); PU=np.array([[(UX+x,UY+r*math.cos(a),UZ+r*math.sin(a)) for x in [q[1] for q in prof] for r in [dict((q[1],q[0]) for q in prof)[x]]] for a in A])
for i in range(0,28,7): L.patch(orient(PU[i:i+8],lambda p:(0,p[1]-UY,p[2]-UZ)),'uboot',dens=9,surf='metal')
L.box(UX-2.2,UX+1.4,UY+UR-.25,UY+UR+1.25,UZ-.55,UZ+.55,'uboot',skip='b',dens=10); L.tube([(UX-.9,UY+UR+1.2,UZ),(UX-.9,UY+UR+2.3,UZ),(UX-.5,UY+UR+2.3,UZ)],.06,'steel',seg=8,dens=6)
L.rail('U-Boot-Rücken',[(UX-8.2,UY+1.1,UZ),(UX-5.8,UY+UR,UZ),(UX-2.3,UY+UR+.02,UZ)],'metal',group='U-Boot'); L.rail('U-Boot-Rücken',[(UX+1.5,UY+UR+.02,UZ),(UX+4.6,UY+UR,UZ),(UX+8.2,UY+1.0,UZ)],'metal',group='U-Boot'); L.rail('U-Boot-Turm',[(UX-2.2,UY+UR+1.27,UZ-.5),(UX+1.4,UY+UR+1.27,UZ-.5)],'metal',group='U-Boot'); L.rail('U-Boot-Turm',[(UX-2.2,UY+UR+1.27,UZ+.5),(UX+1.4,UY+UR+1.27,UZ+.5)],'metal',group='U-Boot')
for x in(UX-5.,UX,UX+4.4): L.box(x-.35,x+.35,DB,DB+.95,UZ-1.5,UZ+1.5,'planks',skip='b',dens=8)
kicker((UX-13.4,DB,UZ),(1,0),3.4,3.2,1.0,'plywood','planks')
for g in(-1,1): L.box(UX+7.6,UX+9.2,UY-.05,UY+.05,UZ+g*.4,UZ+g*2.0,'uboot',skip='',dens=7); 
for dy in(-1,1): L.box(UX+7.8,UX+9.3,*sorted((UY+dy*.4,UY+dy*1.6)),UZ-.05,UZ+.05,'uboot',dens=7)
tramp('Dockpumpe',(-29.,DB,1.6),(-29.,0.,17.4),2.6,5.,'dampf'); tramp('Dockpumpe Nord',(-24.,DB,-7.),(-24.,0.,-20.),2.6,5.,'dampf')
# ================= Kaiflächen
Zn('Kai'); KX0,KX1=-62.,34.; KZ0=-52.; KS=18.   # Kaikante Süd bei z=18
HOL=[(DX0-DR,TX,KLIP[0],KLIP[1]),PSH]
K.floor(KX0,DX0-DR,KZ0,KS,0,'kai',dens=7,split=14); K.floor(DX0-DR,TX,KLIP[1],KS,0,'kai',dens=8,split=12)
K.floor(DX0-DR,TX,KZ0,KLIP[0],0,'weg',[PSH],dens=7,split=14); K.floor(TX,KX1,KZ0,KLIP[0]-.5,0,'weg',dens=7,split=14); K.floor(TX,TX+2.4,KLIP[1]+.5,KS,0,'kai',dens=7)
# Hafenbecken hinter dem Tor (x 23.4..30 Wasser); Kaimauern
def mauer(a,b,n,y1=0,mat='concwall'): K.wall(a,b,WY-2.6,y1,n,mat,dens=5,split=14)
mauer((KX0,KS),(TX+2.4,KS),(0,1)); mauer((TX+2.4,KLIP[1]+.5),(TX+2.4,KS),(1,0)); L.beam((KX0,.0,KS-.05),(TX+2.4,.0,KS-.05),.16,.16,'steel',dens=5); L.rail('Kaikante',[(KX0+4,.085,KS-.05),(TX+2.2,.085,KS-.05)],'ledge')
BKX=(TX+2.4,KX1)
mauer((BKX[0],KLIP[0]-.5),(BKX[1],KLIP[0]-.5),(0,1))
# Klappbrücke über die Dockzufahrt
K.slab(TX+2.4,KX1,14.4,17.6,0,'tread','girder',dens=10)
for z in(14.4,17.6): gelaender((TX+2.6,z),(KX1-.2,z),0,'Brückengeländer',h=.95,mat='gelb')
for x in(TX+3.2,KX1-.8):
    for z in(14.1,17.9): L.box(x-.25,x+.25,0,5.2,z-.25,z+.25,'girder',skip='b',dens=6)
    L.beam((x,5.1,14.1),(x,5.1,17.9),.35,.3,'girder',dens=5)
# Fender und Poller
for x in np.arange(-56,21,7.):
    if not(-23<x<-13): K.cyl((x,0,KS-1.1),.26,.42,'steel',seg=14,dens=8); L.disc((x,.42,KS-1.1),.36,'steel') if False else K.cyl((x,.42,KS-1.1),.38,.10,'steel',seg=14,dens=8)
for x in np.arange(-52.5,21,7.): L.tube([(x,WY-.6,KS+.42),(x,-.5,KS+.42)],.42,'schwarz',seg=12,dens=6)
# Kai Süd: Leitungen, Bänke, Kicker
handrail([(-48.,.5,15.4),(-38.,.5,15.4)],'Festmacherrail',[((-47.6,.5,15.4),0),((-43.,.5,15.4),0),((-38.4,.5,15.4),0)],r=.045,mat='gelb'); pult(-8.,-1.,15.,15.9,0,.46,'Kaibank','concwall',None); pult(6.,13.,15.2,16.1,0,.5,'Taukiste','planks','planks')
