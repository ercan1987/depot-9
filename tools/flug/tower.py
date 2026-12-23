# ================= Tower: Sockel mit Dach auf 4 m, Schaft, Kanzel auf 26 m, Seile nach drei Seiten
Zn('Tower'); TC_=np.array([17.,0.,-35.]); TY=26.; TR_=6.6
L.box(11.,23.,0,4.,-41.,-30.,'ltweiss',skip='bt',dens=6); K.floor(11.,23.,-41.,-30.,4.,'asphalt',dens=8)
for nm,a,b in(('s',(11.,-30.),(23.,-30.)),('n',(11.,-41.),(23.,-41.)),('w',(11.,-41.),(11.,-30.)),('o',(23.,-41.),(23.,-30.))): L.beam((a[0],4.02,a[1]),(b[0],4.02,b[1]),.16,.10,'stahl',dens=6,solid=False); L.rail('Towersockel',[(a[0],4.08,a[1]),(b[0],4.08,b[1])],'ledge',group='Towersockel'+nm)
K.ramp((14.,0,-19.),(14.,4.,-30.),3.2,'concrete',b=.4,base=0,side='concwall',dens=10); wd_=lambda *a:None
T_=lambda p:(p[0]-TC_[0],0,p[2]-TC_[2])
for y0,y1 in((4.,11.),(11.,18.),(18.,21.)): lathe(TC_,[(2.3,y0),(2.3,y1)],'ltweiss',T_,seg=32,parts=4,dens=6)
for y in(11.,18.): lathe(TC_,[(2.36,y-.5),(2.36,y+.5)],'frot',T_,seg=32,parts=2,dens=6)
lathe(TC_,[(2.3,21.),(3.0,22.6),(4.7,24.6),(TR_,25.6)],'ltweiss',lambda p:(p[0]-TC_[0],-2.,p[2]-TC_[2]),seg=36,parts=4,dens=5); lathe(TC_,[(TR_,25.6),(TR_,TY)],'frot',T_,seg=36,parts=2,dens=6); K.disc(tuple(TC_+[0,TY,0]),TR_,'tread',1,36,dens=8)
gA=np.radians(np.arange(0,360,12)); G_=lambda a,y,r=TR_-.12:tuple(TC_+[r*math.cos(a),y,r*math.sin(a)])
GAPS_=[(-20,20)]   # Lücke im Geländer nach Osten zum Aufzug
arc_=[math.radians(q) for q in range(24,337,12)]
L.tube([G_(a,TY+.95) for a in arc_],.04,'gelb',seg=8,dens=7); L.rail('Towergeländer',[G_(a,TY+.99) for a in arc_],'metal'); [L.tube([G_(a,TY),G_(a,TY+.95)],.022,'gelb',seg=5,dens=5) for a in arc_[::2]]
lathe(TC_,[(3.3,TY),(3.3,TY+.9)],'ltweiss',T_,seg=16,parts=2,dens=7); lathe(TC_,[(3.3,TY+.9),(3.9,TY+3.2)],'schwarz',T_,seg=16,parts=2,dens=6); lathe(TC_,[(3.9,TY+3.2),(4.6,TY+3.4)],'ltweiss',lambda p:(0,-1,0),seg=24,parts=2,dens=5); lathe(TC_,[(4.6,TY+3.4),(4.6,TY+3.7)],'frot',T_,seg=24,parts=2,dens=6); TK=TY+3.7; K.disc(tuple(TC_+[0,TK,0]),4.6,'asphalt',1,24,dens=8)
L.tube([tuple(TC_+[1.6,TK,1.6]),tuple(TC_+[1.6,TK+4.6,1.6])],.07,'zebra',seg=8,dens=5,solid=True)
tramp('Radarböe',tuple(TC_+[-1.,TY,5.0]),tuple(TC_+[-1.2,TK,1.6]),TK+3.2,3.,'duese')
LFT=(TC_[0]+TR_+1.35,TC_[2])
for x in(LFT[0]-1.35,LFT[0]+1.35):
    for z in(LFT[1]-1.35,LFT[1]+1.35): L.tube([(x,0,z),(x,TY+2.8,z)],.07,'kran',seg=6,dens=3,solid=True)
for y in np.arange(4.6,TY+3,4.3): L.tube([(LFT[0]-1.35,y,LFT[1]+1.35),(LFT[0]+1.35,y,LFT[1]+1.35)],.05,'kran',seg=6,dens=3); L.tube([(LFT[0]+1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]+1.35)],.05,'kran',seg=6,dens=3); L.tube([(LFT[0]-1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]-1.35)],.05,'kran',seg=6,dens=3)
K.slab(TC_[0]+TR_-1.0,LFT[0]-1.27,TC_[2]-1.3,TC_[2]+1.3,TY,'tread','stahl',dens=9)
def seil(nm,a,b,n=14,durch=.35):
    P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-durch*4*t*(1-t),a[2]+(b[2]-a[2])*t) for t in np.linspace(0,1,n)]; L.tube(P,.045,'schwarz',seg=6,dens=3); L.rail(nm,[(x,y+.045,z) for x,y,z in P],'metal')
seil('Seil zum Terminal',G_(math.radians(200),TY+.98),(-5.,RY+.9,-43.)); seil('Seil zum Vorfeld',G_(math.radians(75),TY+.98),(27.5,.75,33.5),24,.9); seil('Seil zum Hangar',G_(math.radians(35),TY+.98),(43.,16.7,-26.),14,.4)
L.box(27.2,27.8,0,.75,33.2,34.4,'zebra',skip='b',dens=8); L.box(-5.3,-4.7,RY,RY+.85,-43.8,-42.7,'zebra',skip='b',dens=8)
# ================= Hangar: Tonnendach, vorn und hinten offen (Durchflug!), Halfpipe, Galerie
Zn('Hangar'); GX0,GX1,GZ0,GZ1=28.,60.,-50.,-18.; GR=21.8; rh=lambda x:16.-(GR-math.sqrt(GR*GR-(x-44.)**2)); XR=np.linspace(GX0-.3,GX1+.3,17)
for i in range(0,16,4):
    for z0,z1 in((GZ0,-39.3),(-39.3,-28.6),(-28.6,GZ1)): L.patch(orient([[(x,rh(x),z) for z in(z0,z1)] for x in XR[i:i+5]],UP),'wellblech',dens=6,surf='metal'); L.patch(orient([[(x,rh(x)-.35,z) for z in(z0,z1)] for x in XR[i:i+5]],DN),'wellblech',dens=3.6)
for z,s in((GZ0,-1),(GZ1,1)): L.patch(orient([[(x,rh(x)-.35,z),(x,rh(x),z)] for x in XR],lambda p:(0,0,s)),'frot',dens=6); L.patch(orient([[(x,10.6,z-s*.02),(x,max(10.61,rh(x)-.35),z-s*.02)] for x in XR[1:-1]],lambda p:(0,0,s)),'fblau',dens=6); L.patch(orient([[(x,10.6,z-s*.3),(x,max(10.61,rh(x)-.35),z-s*.3)] for x in XR[1:-1]],lambda p:(0,0,-s)),'wellblech',dens=5); K.floor(GX0+1.6,GX1-1.6,*sorted((z-s*.3,z-s*.02)),10.6,'stahl',up=False,dens=5)
wandl((GX0+.3,GZ0),(GX0+.3,GZ1),0,9.2,(1,0),'wellblech',[(14.,21.,0,4.8)],dens=5); wandl((GX0,GZ0),(GX0,GZ1),0,9.2,(-1,0),'wellblech',[(14.,21.,0,4.8)],dens=5); wandl((GX1-.3,GZ0),(GX1-.3,GZ1),0,9.2,(-1,0),'wellblech',dens=5); wandl((GX1,GZ0),(GX1,GZ1),0,9.2,(1,0),'wellblech',dens=5)
for z,n in((GZ0+14,1),(GZ0+21,-1)): K.wall((GX0,z),(GX0+.3,z),0,4.8,(0,n),'gelb',dens=7)
K.floor(GX0,GX0+.3,GZ0+14,GZ0+21,4.8,'gelb',up=False,dens=6)
for z,s in((GZ0,-1),(GZ1,1)):
    for x0,x1 in((GX0,GX0+.3),(GX1-.3,GX1)): K.wall((x0,z),(x1,z),0,9.2,(0,s),'gelb',dens=5)
for z in(-44.,-34.,-24.): L.beam((GX0+.3,10.9,z),(GX1-.3,10.9,z),.22,.28,'kran',dens=3.5,solid=False); [L.beam((x,11.,z),(x,rh(x)-.35,z),.12,.12,'kran',dens=3,solid=False) for x in(34.,39.,44.,49.,54.)]
L.box(43.7,44.3,rh(43.7)-.1,16.38,GZ0+1.,GZ1-1.,'stahl',skip='b',dens=6); [L.rail('Hangarfirst',[(x,16.4,GZ0+1.),(x,16.4,GZ1-1.)],'ledge',group='Hangarfirst%.0f'%(x*10)) for x in(43.7,44.3)]
for x in(GX0-.25,GX1+.25): L.beam((x,rh(max(GX0,min(GX1,x)))+.0,GZ0),(x,rh(max(GX0,min(GX1,x)))+.0,GZ1),.12,.16,'gelb',dens=5); L.rail('Hangartraufe',[(x,rh(max(GX0,min(GX1,x)))+.09,GZ0+.3),(x,rh(max(GX0,min(GX1,x)))+.09,GZ1-.3)],'ledge',group='Hangartraufe%.0f'%x)
HPX,HP0,HP1=43.,-46.,-35.
for s in(-1,1): L.quarter((HPX+s*3.3,0,HP0),(HPX+s*3.3,0,HP1),(s,0,0),3.0,3.2,1.5,'plywood',name='Halfpipe',dmat='planks',side_mat='fblau',back=True,dens=11)
L.flat(HPX-3.3,HPX+3.3,HP0,HP1,.012,'plywood',dens=11,solid=False)
K.slab(56.8,59.7,-48.,-23.,5.,'tread','stahl',dens=8); gelaender((56.9,-47.8),(56.9,-34.),5.,'Hangargalerie',mat='gelb'); gelaender((56.9,-29.),(56.9,-23.2),5.,'Hangargalerie',mat='gelb')
for z in(-46.,-36.,-26.): L.box(56.9,57.2,0,4.8,z-.15,z+.15,'kran',skip='tb',dens=5)
K.ramp((58.2,0,-20.3 if False else -8.6+0.),(58.2,0,-8.5),1.,'tread') if False else None
tramp('Druckluft',(53.6,0,-26.),(58.2,5.,-31.5),8.2,4.,'duese'); tramp('Windhose',(26.2,0,-46.),(33.4,rh(33.4),-46.),19.,3.,'duese')
handrail([(32.4,.55,-31.),(32.4,.55,-21.)],'Werkstattrail',[((32.4,.55,-30.6),0),((32.4,.55,-26.),0),((32.4,.55,-21.4),0)],r=.045,mat='rot'); pult(48.6,49.5,-31.,-24.,0,.5,'Werkbank','stahl','planks',ax='z'); kicker((38.6,0,-22.),(0,-1),3.0,2.6,.75,'plywood','planks'); L.box(37.3,39.9,0,.75,-29.4,-26.6,'planks',skip='b',top='plywood',dens=10); kicker((38.6,0,-32.4),(0,1),3.0,2.6,.75,'plywood','planks')
for x in(31.,36.,52.,57.):
    for z in(-42.,-28.): neon((x-1.2,9.2,z),(x+1.2,9.2,z),(1.,.93,.80),110)
