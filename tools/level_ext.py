# ================================================================ Ausbaustufe: Keller, Galerie, Dachboden, Dach
V=[]          # Turbolüfter: Start, Ziel, Scheitelhöhe, Tempo danach
def bench(x0,x1,z0,z1,y,h,name,mat='concwall',ax='x',dens=12): ledge(x0,x1,z0,z1,y,y+h,name,mat,ax,dens)
def edge(p,q,name,kind='ledge'):   # Stahlkante mit Grind-Schiene
    L.beam(p,q,.06,.06,'steel',solid=False,dens=8,caps=True); L.rail(name,[(p[0],p[1]+.03,p[2]),(q[0],q[1]+.03,q[2])],kind,group=name)
def post(x,y0,y1,z,r=.022): L.tube([(x,y0,z),(x,y1,z)],r,'steel',seg=6,dens=6)
# ================= KELLER (y = CY)
L.grp=1
KX,KZ=31.,18.5; CAN=(-22.,12.,-3.,3.); CD=1.7
K.floor(-KX,KX,-KZ,KZ,CY,'cfloor',[CAN],dens=13)
K.floor(-KX,KX,-KZ,KZ,CC,'concrete',HOLES,up=False,dens=5)
for h in HOLES:   # Schachtwände durch die Decke
    for a,b,n in(((h[0],h[2]),(h[1],h[2]),(0,1)),((h[0],h[3]),(h[1],h[3]),(0,-1)),((h[0],h[2]),(h[0],h[3]),(1,0)),((h[1],h[2]),(h[1],h[3]),(-1,0))): K.wall(a,b,CC,0,n,'concwall',dens=9)
def kwall(p,q_,n,**k): K.wall(p,q_,CY,CY+1.25,n,'plaster',dens=9,**k); K.wall(p,q_,CY+1.25,CC,n,'cbrick',dens=8,**k)
kwall((-KX,-KZ),(KX,-KZ),(0,1)); kwall((-KX,KZ),(KX,KZ),(0,-1)); kwall((-KX,-KZ),(-KX,KZ),(1,0)); kwall((KX,-15.3),(KX,KZ),(-1,0)); K.wall((KX,-KZ),(KX,-18.3),CY,CC,(-1,0),'cbrick',dens=8); K.wall((KX,-18.3),(KX,-15.3),-2.,CC,(-1,0),'cbrick',dens=8)
# Säulen und Unterzüge
for x in(-24,-16,-8,0,8,16,24):
    for z in(-9.5,9.5):
        if x==-16 and z>0 or x==-24 and z>0 and False: pass
        L.box(x-.42,x+.42,CY,CC,z-.42,z+.42,'concwall',skip='tb',dens=9); L.box(x-.55,x+.55,CY,CY+.22,z-.55,z+.55,'concrete',skip='b',dens=8)
for z in(-9.5,9.5): L.box(-KX,KX,CC-.45,CC,z-.3,z+.3,'concrete',skip='tew',dens=5,solid=False)
for x in(-24,-16,-8,0,8,16,24): 
    for a,b in holes(-KZ,KZ,0,1,[]) and [(-KZ,KZ)]:
        for za,zb in [(-KZ,-15.3 if x in(24,-24,-16,-8,8,16) else -19)]+[(-15.1,14.7)]+[(18.35,KZ)]:
            if zb-za>.3 and not(x==0 and za<-15): L.box(x-.25,x+.25,CC-.35,CC,za,zb,'concrete',skip='tns',dens=5,solid=False)
# Kanal: vier Quarterpipes um eine flache Sohle
cr=1.9; co=cr*math.sin(math.acos(1-CD/cr)); L.flat(CAN[0]+co,CAN[1]-co,CAN[2]+co,CAN[3]-co,CY-CD,'pool',dens=13)
for a,b,n in(((CAN[0],CAN[3]-co),(CAN[1],CAN[3]-co),(0,0,1)),((CAN[0],CAN[2]+co),(CAN[1],CAN[2]+co),(0,0,-1)),((CAN[0]+co,CAN[2]),(CAN[0]+co,CAN[3]),(-1,0,0)),((CAN[1]-co,CAN[2]),(CAN[1]-co,CAN[3]),(1,0,0))):
    L.quarter((a[0],CY-CD,a[1]),(b[0],CY-CD,b[1]),n,cr,CD,0,'pool',sides=(False,False),name='Kanal',dens=12,seg=16,cop='concwall')
# Endrampen West und Ost
L.quarter((-28.,CY,-11.),(-28.,CY,11.),(-1,0,0),2.0,2.0,1.0,'plywood',name='Kellerwand West',dmat='planks',side_mat='planks',dens=12)
L.quarter((27.9,CY,-12.),(27.9,CY,13.),(1,0,0),2.0,2.0,1.1,'plywood',name='Kellerwand Ost',dmat='planks',side_mat='planks',dens=12)
for x,z in [(x,z) for x in(-18.,-9.,0.,8.) for z in(-3.9,3.9)]+[(33.,-16.8),(-26.8,-16.)]:   # Neonröhren
    y=-4.4 if x<32 else -2.05; L.box(x-.8,x+.8,y-.05,y,z-.05,z+.05,'neon',skip='',dens=4,solid=False); [L.tube([(xx,y,z),(xx,CC if x<32 else -2.,z)],.012,'steel',seg=6,dens=4) for xx in(x-.6,x+.6) if x<32]
for x,z in((-26.5,7.),(-26.5,-7.),(-12.,-9.5),(-12.,12.6),(9.,-9.),(12.,8.5),(24.5,-3.5),(24.5,8.),(24.5,-15.5),(1.5,16.6)): L.tube([(x,CC-1.6,z),(x,CC,z)],.02,'steel',seg=6,dens=4,solid=False)   # Pendel der Kellerlampen
# Kellerabfahrt aus der Halle
K.ramp((-24.5,0,16.6),(-10.,CY,16.6),3.4,'concrete',b=.7,base=CY,side='concwall',dens=14)
ledge(-24.8,-9.7,14.55,14.9,0,.36,'Abfahrtskante'); L.box(-10.,-9.7,0,.36,14.9,18.3,'concwall',skip='b',dens=12); L.beam((-9.85,.36,14.9),(-9.85,.36,18.3),.05,.05,'steel',solid=False,dens=8)
handrail([(-24.2,.55,18.55),(-22.6,.55,18.55),(-11.4,.55,18.55)],'Kellergeländer',[((x,.55,18.55),0) for x in(-24,-20.5,-17,-13.5,-11.6)])
# Rohrleitungen: lange, gewellte Grinds quer durch den Keller
def pipe(z,name,pts,r=.11):
    L.tube(pts,r,'rust',seg=12,dens=9); L.rail(name,[(a,b+r,c) for a,b,c in pts],'metal')
    for a,b,c in pts[1:-1:2]: L.box(a-.05,a+.05,CY,b-r+.01,c-.09,c+.09,'girder',skip='tb',dens=6,solid=False)
zg=lambda xs,f:[(float(x),CY+f(i),0) for i,x in enumerate(xs)]
pipe(-6.4,'Rohrleitung Nord',[(x,CY+(.52 if i%4<2 else .86),-6.4) for i,x in enumerate(np.linspace(-23,17,17))])
pipe(6.4,'Rohrleitung Süd',[(x,CY+(.86 if i%6 in(2,3) else .5),6.4) for i,x in enumerate(np.linspace(-21,21,22))])
pipe(-13.6,'Fernwärme',[(x,CY+.62,-13.6+(1.2*math.sin(i*.55))) for i,x in enumerate(np.linspace(-19,-1,14))])
for z in(-17.9,-17.4,17.9): L.tube([(-KX,CC-.5,z),(KX,CC-.5,z)] if z<0 else [(-8,CC-.5,z),(KX,CC-.5,z)],.13,'rust' if z!=-17.4 else 'steel',seg=10,dens=5)
# Podest Süd mit Kicker, Treppe und Ledge
pz0,pz1,ph=11.4,18.5,.95
L.flat(-5.,9.,pz0,pz1,CY+ph,'concrete',dens=13); K.wall((-5,pz0),(9,pz0),CY,CY+ph,(0,-1),'concwall',dens=10); K.wall((9,pz0),(9,pz1),CY,CY+ph,(1,0),'concwall',dens=10); edge((-5,CY+ph,pz0),(9,CY+ph,pz0),'Podestkante')
K.ramp((-9.4,CY,14.95),(-5.,CY+ph,14.95),7.1,'concrete',b=.5,base=CY,side='concwall'); 
for i in range(4): x=9+i*.42; yy=CY+ph*(3-i)/4; L.box(x,x+.42,CY,yy,14.6,18.5,'concwall',skip='bw',dens=10,solid=False) if yy>CY+.01 else None
K.q((9,CY+ph,14.6),(9,CY+ph,18.5),(10.9,CY,18.5),(10.9,CY,14.6),(.4,1,0),'concrete',vis=False,light=False,surf='stairs')
handrail([(8.2,CY+ph+.55,14.4),(9.1,CY+ph+.55,14.4),(11.2,CY+.5,14.4),(12.2,CY+.5,14.4)],'Kellergeländer Podest',[((8.4,CY+ph+.5,14.4),CY+ph),((10.2,CY+1.0,14.4),CY+.0),((12.,CY+.5,14.4),CY)])
bench(-1,5,14.6,15.4,CY+ph,.42,'Podest-Ledge')
# Kesselraum Ost
def boiler(x0,x1,z,r=1.45):
    y=CY+r+.25; an=[(x0,y,z),(x0+.05,y,z),(x1-.05,y,z),(x1,y,z)]; a=np.linspace(0,2*np.pi,25); P=np.array([[(x,y+r*math.cos(q),z+r*math.sin(q)) for x in np.linspace(x0,x1,4)] for q in a]); n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]); P=P if n[1]>0 else P[::-1]
    for i in range(0,24,6): L.patch(P[i:i+7],'wagon',dens=8,solid=False)
    K.disc((x0,y,z),r,'rust',-1,axis='x',dens=10,solid=False); K.disc((x1,y,z),r,'rust',1,axis='x',dens=8,solid=False); K.disc((x0-.03,y-.45,z),.5,'steel',-1,axis='x',dens=12,solid=False)
    L.box(x0,x1,CY,y+r*.72,z-r*.72,z+r*.72,'wagon',vis=False,light=False,surf='metal',skip='b')
    for x in(x0+.6,(x0+x1)/2,x1-.6): L.tube([(x,y+(r+.02)*math.cos(q),z+(r+.02)*math.sin(q)) for q in a],.05,'steel',seg=6,dens=6)
    for x in(x0+.8,x1-.8): L.box(x-.25,x+.25,CY,CY+.75,z-r*.8,z+r*.8,'concwall',skip='b',dens=8,solid=False)
    L.tube([(x1-1.2,y+r-.1,z),(x1-1.2,CC,z)],.2,'rust',seg=12,dens=6)
boiler(15.2,21.6,-10.4+.4); boiler(15.2,21.6,12.6)
bench(15.5,20.5,3.9,4.8,CY,.46,'Kohlebunker'); bench(-19.,-13.,9.9,10.8,CY,.46,'Kellerbank'); handrail([(13.6,CY+.5,-1.),(22.6,CY+.5,-1.)],'Kellerrail',[((x,CY+.5,-1.),CY) for x in(13.9,18.1,22.3)])
L.box(14.,20.,CY,CY+.26,-5.6,-3.4,'plywood',skip='b',dens=13)
for z in(-5.6,-3.4): L.rail('Paletten',[(14,CY+.29,z),(20,CY+.29,z)],'wood',group='Paletten')
def kick2(x0,x1,z0,z1,y,h,mat='plywood',curve=.35):
    n0=len(L.p); c0=len(L.col); kicker(x0,x1,z0,z1,h,mat,curve=curve)
    for p in L.p[n0:]: p['P']=p['P']+np.array([0,y,0])
    for i in range(c0,len(L.col)): L.col[i]=(L.col[i][0],L.col[i][1]+np.array([0,y,0]))
kick2(-27.,-24.2,-1.2,1.2,CY,.75)
# Schmugglerkammer Nordwest: hinter einer Bretterwand
sx,sz=-22.4,-13.2
for a,b,n in(((-KX,sz),(-28.4,sz),(0,1)),((-25.4,sz),(sx,sz),(0,1)),((sx,-KZ),(sx,sz),(1,0))): kwall(a,b,n); m=.24; a2,b2=(np.array(a)-np.array(n)*m,np.array(b)-np.array(n)*m); kwall(tuple(a2),tuple(b2),(-n[0],-n[1]))
for x,n in((-28.4,1),(-25.4,-1)): K.wall((x,sz-.24),(x,sz),CY,CC,(n,0),'concwall',dens=8)
for z,n in((sz,1),): L.box(-28.4,-25.4,CY+2.6,CC,sz-.24,sz,'concwall',skip='tew',dens=8)
# Verbindungstunnel zum Hof und Ausfahrtsrampe
tz0,tz1=HYA[2],HYA[3]
K.floor(KX,38.5,tz0,tz1,CY,'cfloor',dens=12); K.floor(KX,38.5,tz0,tz1,-2.,'concrete',up=False,dens=6)
for z,n in((tz0,1),(tz1,-1)): K.wall((KX,z),(38.5,z),CY,-2.,(0,n),'cbrick',dens=9); K.wall((38.5,z),(52.5,z),CY,0,(0,n),'concwall',dens=9)
K.wall((38.5,tz0),(38.5,tz1),-2.,0,(1,0),'concwall',dens=9); K.ramp((38.5,CY,-16.8),(52.5,0,-16.8),3.0,'concrete',b=.7,base=CY,side='concwall',dens=13)
ledge(38.3,52.9,-15.3,-14.98,0,.36,'Tunnelkante'); L.box(38.2,38.5,0,.36,-18.3,-15.3,'concwall',skip='b',dens=10); L.box(38.2,52.9,0,.36,-18.62,-18.3,'concwall',skip='b',dens=8); edge((38.2,.36,-18.3),(52.9,.36,-18.3),'Tunnelkante')
L.grp=0
# ================= LASTENAUFZUG
for x in(HLI[0]-.09,HLI[1]+.09):
    for z in(-18.9,-15.1): L.box(x-.09,x+.09,0 if z>-16 else 0,RY-1.6,z-.09,z+.09,'girder',skip='tb',dens=6,solid=False)
    for y0 in(.3,2.7,5.4,): L.beam((x,y0,-18.9),(x,y0+2.2,-15.1),.05,.05,'girder',dens=4,solid=False) if y0!=5.4 else None
L.box(HLI[0]-.25,HLI[1]+.25,RY-1.6,RY-1.35,-19.0,-15.0,'steel',dens=6,solid=False); L.box(2.2,3.8,RY-1.35,RY-.5,-17.8,-16.2,'wagon',dens=7,solid=False)
L.grp=1
for x in(HLI[0]-.09,HLI[1]+.09):
    for z in(-18.9,-15.1): L.box(x-.09,x+.09,CY,CC,z-.09,z+.09,'girder',skip='tb',dens=6,solid=False)
L.grp=0
# ================= GALERIE (y = GY)
GN=-15.6; ST=[(-21.5,-18.5),(18.5,21.5)]; BW,BE=(-13.,-10.6),(10.6,13.)
K.slab(-32.,HLI[0],-Z,GN,GY,'tread','girder',dens=11); K.slab(HLI[1],32.,-Z,GN,GY,'tread','girder',dens=11)
K.slab(HLI[0],HLI[1],-15.1,GN,GY,'tread','girder') if False else None
gaps_=[(-32,-30.2),ST[0],BW,(HLI[0]-.1,HLI[1]+.1),BE,ST[1],(30.2,32)]; x=-32.
for a,b in gaps_:
    if a-x>.6: edge((x,GY,GN),(a,GY,GN),'Galeriekante')
    x=b
for a,b in((-29.8,-22.2),(-9.8,0),(14.,18)):   # Geländer mit Handlauf zum Grinden
    handrail([(a,GY+.62,GN+.12),(b,GY+.62,GN+.12)],'Galeriegeländer',[((x,GY+.62,GN+.12),GY) for x in np.linspace(a+.2,b-.2,max(2,int((b-a)/2.4)))])
for x in range(-28,30,8):
    if not 0<x<6: L.beam((x,GY-.3,-Z),(x,GY-.3,GN),.14,.2,'girder',dens=4,solid=False); L.beam((x,GY-1.9,-Z),(x,GY-.35,GN+.5),.09,.09,'girder',dens=4,solid=False)
bench(-6.5,-1.5,-18.2,-17.4,GY,.42,'Galeriebank'); 
L.tube([(6.5,GY+.5,-18.3),(17.5,GY+.5,-18.3)],.09,'rust',seg=12,dens=9); L.rail('Galerierohr',[(6.5,GY+.59,-18.3),(17.5,GY+.59,-18.3)],'metal')
for x in(7,12,17): post(x,GY,GY+.5,-18.3,.04)
# Rampen von den Quarter-Decks zur Galerie
for s,nm in((-1,'West'),(1,'Ost')): K.ramp((s*31.1,3.,-9.2),(s*31.1,GY,-15.6),1.8,'planks',b=.6,base=3.0,side='planks',dens=13)
# Brücken
def bridge(x0,x1,z0,z1,nm):
    K.slab(x0,x1,z0,z1,GY,'tread','girder',dens=11)
    for x in(x0,x1): edge((x,GY,z0),(x,GY,z1),nm)
    for x in(x0+.05,x1-.05): L.beam((x,GY-.3,z0),(x,GY-.3,z1),.1,.28,'paint',dens=5,solid=False)
    for z in(-14.25,14.25):
        if z0<z<z1:
            for x in(x0-.04,x1+.04): L.tube([(x,GY-.2,z),(x,8.1,z)],.018,'steel',seg=6,dens=4)
    for z in(-7,0,7):
        for x in(x0-.04,x1+.04): L.tube([(x,GY-.2,z),(x,ry(z)-.2,z)],.018,'steel',seg=6,dens=4) if abs(z)>6.1 or z>1.6 else None
bridge(BW[0],BW[1],GN,18.95,'Brücke West'); bridge(BE[0],BE[1],GN,14.0,'Brücke Ost')
handrail([(-11.8,GY+.5,-9),(-11.8,GY+.5,1),(-11.8,GY+.5,8)],'Brückenrail',[((-11.8,GY+.5,z),GY) for z in(-8.8,-4,1,4.5,7.8)])
# Südost: Podest mit Rampe entlang der Südwand
K.slab(9.2,13.6,14.,Z-.02,GY,'tread','girder',dens=11); edge((9.2,GY,14.),(9.2,GY,18.9),'Podest Südost'); edge((9.2,GY,14.),(10.6,GY,14.),'Podest Südost')
K.ramp((27.2,0,17.65),(13.6,GY,17.65),2.5,'planks',b=.62,base=0,side='planks',dens=13)
for z in(16.4,): L.rail('Auffahrtkante',[(27.2,.05,z),(24.8,.45,z)],'wood') if False else None
# ================= DACHBODEN (y = AY)
AZ0,AZ1=-6.,1.5
K.slab(-31.98,-3.,AZ0,AZ1,AY,'attic','planks',th=.22,edge='planks',dens=11); K.slab(5.,31.98,AZ0,AZ1,AY,'attic','planks',th=.22,edge='planks',dens=11,)
K.slab(13.6,17.4,AZ1,6.,AY,'attic','planks',th=.22,edge='planks',dens=11)
for a,b,z in((-31.9,-3.,AZ1),(5.,13.6,AZ1),(17.4,31.9,AZ1),(-31.9,-21.5,AZ0),(-18.5,-3,AZ0),(5,18.5,AZ0),(21.5,31.9,AZ0)): edge((a,AY,z),(b,AY,z),'Dachbodenkante','wood')
for (a,b),nm in zip(ST,('West','Ost')): K.ramp(((a+b)/2,GY,GN),((a+b)/2,AY,AZ0),b-a,'planks',b=.6,side='planks',und='planks',th=.22,dens=12)
for z,y in((-4.4,AY+.42),(0,AY+.62)):   # Balken über dem Abgrund
    L.beam((-5.5,y-.1,z),(7.5,y-.1,z),.2,.2,'planks',dens=12,caps=True); L.rail('Balken über dem Abgrund',[(-5.5,y+.01,z),(7.5,y+.01,z)],'wood',group='Balken %d'%z)
    for x in(-5.3,-3.2,5.2,7.3): L.box(x-.08,x+.08,AY,y-.2,z-.08,z+.08,'planks',skip='tb',dens=6,solid=False)
dz=(AZ0+AZ1)/2; K.ramp((-28.9,AY,dz),(-30.3,AY+.85,dz),AZ1-AZ0-.04,'plywood',b=0,base=AY,side='planks',dens=12); L.box(-31.95,-30.3,AY,AY+.85,AZ0+.02,AZ1-.02,'planks',skip='bew',dens=11); L.rail('Dachboden-Schräge',[(-30.3,AY+.88,AZ0+.1),(-30.3,AY+.88,AZ1-.1)],'wood',group='Dachboden-Schräge')
bench(-24,-18.6 if False else -19.,-1.6,-.8,AY,.44,'Dachboden-Ledge','planks'); kick2(-9.,-6.2,-2.8,-.9,AY,.62); kick2(10.8,8.2,-2.8,-.9,AY,.62)
L.box(20.,26.,AY,AY+.28,-3.9,-1.9,'plywood',skip='b',dens=13)
for z in(-3.9,-1.9): L.rail('Dachboden-Pad',[(20,AY+.31,z),(26,AY+.31,z)],'wood',group='Dachboden-Pad')
L.tube([(-17,AY+.5,-4.7),(-8,AY+.5,-4.7)],.07,'steel',seg=10,dens=9); L.rail('Dachboden-Rail',[(-17,AY+.57,-4.7),(-8,AY+.57,-4.7)],'metal')
for x in(-16.6,-12.5,-8.4): post(x,AY,AY+.5,-4.7,.03)
# Vogelnest: über den Binder zu erreichen
L.rail('Binder zum Vogelnest',[(8,8.14,1.5),(8,8.14,8.4)],'metal'); L.box(7.9,8.1,7.9,8.12,1.5,8.5,'girder',vis=False,light=False,surf='metal')
K.slab(6.2,10.6,8.4,11.4,8.12,'attic','planks',th=.16,edge='planks',dens=11)
# ================= DACH
L.grp=1
yr=lambda z:ry(z)+.16
for s in(-1,1):   # Blechkanten an Oberlichtern und Traufe
    for z,n,hh in((4.2,1,[(14.,17.)] if s>0 else []),(10.5,-1,[]),(19.8,1,[])): L.grp=1; K.q((X0-.6,ry(z)-.02,s*z),(X1+.6,ry(z)-.02,s*z),(X1+.6,yr(z),s*z),(X0-.6,yr(z),s*z),(0,0,s*n),'steel',dens=4)
for a,b,n in(((HLI[0],HLI[2]),(HLI[0],HLI[3]),(1,0)),((HLI[1],HLI[2]),(HLI[1],HLI[3]),(-1,0))): K.q((a[0],ry(18.9),a[1]),(b[0],ry(15.1),b[1]),(b[0],yr(15.1),b[1]),(a[0],yr(18.9),a[1]),(n[0],0,0),'steel',dens=6)
for z,n in((-18.9,1),(-15.1,-1)): K.wall((HLI[0],z),(HLI[1],z),ry(z),yr(z),(0,n),'steel',dens=6)
def topdeck(x0,x1):
    K.floor(x0,x1,-1.6,1.6,RY,'tread',dens=10)
    for s in(-1,1): K.q((x0,RY,s*1.6),(x1,RY,s*1.6),(x1,yr(4.1)+.01,s*4.1),(x0,yr(4.1)+.01,s*4.1),(0,1,s*.4),'roof',dens=9)
    zs=[-4.1,-1.6,-.8,0,.8,1.6,4.1]
    for x,n in((x0,-1),(x1,1)):
        P=np.array([[(x,yr(z)-.02,z),(x,max(RY if abs(z)<1.7 else yr(4.1)+.01,yr(z)),z)] for z in zs]); m=np.cross(P[3,0]-P[2,0],P[2,1]-P[2,0]); L.patch(P if m[0]*n>0 else P[::-1],'steel',dens=7)
for a,b in((-29.,-9.),(-5.,9.),(13.,30.)): 
    for k in range(2): topdeck(a+(b-a)*k/2,a+(b-a)*(k+1)/2)
for a,b in((-25,-18),): bench(a,b,-.28,.28,RY,.44,'First-Ledge','cont')
handrail([(-4.4,RY+.5,0),(8.4,RY+.5,0)],'First-Rail',[((x,RY+.5,0),RY) for x in(-4.1,0,4.2,8.1)])
handrail([(-8.8,RY+.02,1.2),(-5.2,RY+.02,1.2)],'Dachspalt-Rail',[]) if False else None
for x0,x1 in((-9.,-5.),(9.,13.)):   # Dachspalte: Rohr als Abkürzung
    L.tube([(x0-1.2,RY+.38,-1.1),(x1+1.2,RY+.38,-1.1)],.06,'rust',seg=10,dens=9); L.rail('Dachspalt-Rohr',[(x0-1.2,RY+.44,-1.1),(x1+1.2,RY+.44,-1.1)],'metal',group='Dachspalt %d'%x0)
    for x in(x0-.9,x1+.9): post(x,RY,RY+.4,-1.1,.03)
kick2(-13.2,-10.6,-.2,1.4,RY,.5); kick2(16.8,14.2,-.2,1.4,RY,.5)
for x0,x1,s in((-31.6,31.6,1),(-31.6,.2,-1),(5.8,31.6,-1)): # Traufen-Quarterpipes
    n=max(1,round((x1-x0)/16)); 
    for k in range(n):
        a,b=x0+(x1-x0)*k/n,x0+(x1-x0)*(k+1)/n; A,B=((a,yr(17.2),s*17.2),(b,yr(17.2),s*17.2)); rn=len(L.rails); L.quarter(A,B,(0,0,s),2.2,1.7,.5,'plywood',sides=(k==0,k==n-1),dmat='planks',side_mat='planks',name='Traufe Süd' if s>0 else 'Traufe Nord',dens=10,back=True)
        if k: L.rails[rn-1 if False else -1]['_j']=1
# zusammenhängende Coping-Schienen
def merge(nm):
    r=[q for q in L.rails if q['name']==nm]; 
    if len(r)<2: return
    by=sorted(r,key=lambda q:min(p[0] for p in q['pts'])); cur=None
    for q in by:
        a,b=sorted(q['pts'],key=lambda p:p[0])
        if cur and abs(cur['pts'][1][0]-a[0])<.05: cur['pts'][1]=b; L.rails.remove(q)
        else: q['pts']=[a,b]; cur=q
merge('Traufe Süd'); merge('Traufe Nord')
for q in L.rails: q.pop('_j',None)
# Lüftungshauben und Kabelkanal auf den Schrägen
def hood(x,z,w=1.7,h=1.05):
    y=yr(abs(z)+w/2)-.1; L.box(x-w/2,x+w/2,y,yr(z)+h,z-w/2,z+w/2,'cont',skip='b',dens=8); L.box(x-w/2-.1,x+w/2+.1,yr(z)+h,yr(z)+h+.07,z-w/2-.1,z+w/2+.1,'steel',dens=8)
    for zz in(z-w/2-.1,z+w/2+.1): L.rail('Lüftungshaube',[(x-w/2-.1,yr(z)+h+.09,zz),(x+w/2+.1,yr(z)+h+.09,zz)],'ledge',group='Haube %d %d'%(x,z))
for x,z in((-24,13.2),(-6,13.2),(24,13.2),(-24,-13.2),(20,-13.2)): hood(x,z)
for s,x0,x1 in((1,-20.,-10.),(1,6.,12.),(-1,8.,17.)):
    z=s*15.3 if s>0 else s*12.; y=yr(z)+.42; L.tube([(x0,y,z),(x1,y,z)],.08,'steel',seg=10,dens=8); L.rail('Dachrohr',[(x0,y+.08,z),(x1,y+.08,z)],'metal',group='Dachrohr %d'%x0)
    for x in np.linspace(x0+.4,x1-.4,3): post(x,yr(z),y,z,.03)
# Wassertank mit Aussicht
tx_,tz_=-14.,-12.6; tb=yr(-12.6)+2.0; TT=tb+2.5
for a in(-1.35,1.35):
    for b in(-1.35,1.35): L.box(tx_+a-.09,tx_+a+.09,yr(tz_+b)-.05,tb,tz_+b-.09,tz_+b+.09,'girder',skip='tb',dens=6)
L.beam((tx_-1.35,tb-.1,tz_-1.35),(tx_+1.35,yr(tz_)+.3,tz_-1.35),.05,.05,'girder',dens=4,solid=False); L.beam((tx_+1.35,tb-.1,tz_+1.35),(tx_-1.35,yr(tz_)+.3,tz_+1.35),.05,.05,'girder',dens=4,solid=False)
K.cyl((tx_,tb,tz_),2.15,2.5,'planks',seg=24,top='attic',dens=9); K.disc((tx_,tb,tz_),2.15,'planks',-1,dens=6)
for y in(tb+.35,tb+1.25,tb+2.15): L.tube([(tx_+2.17*math.cos(q),y,tz_+2.17*math.sin(q)) for q in np.linspace(0,2*np.pi,25)],.03,'steel',seg=6,dens=6)
# Werbetafel West (Schriftzug), Kante oben grindbar
bx=-30.9; L.box(bx-.12,bx+.12,RY+.9,RY+3.6,-4.6,4.6,'cont',dens=8)
for z in(-4.2,-1.5,1.5,4.2): L.box(bx-.3,bx-.12,yr(z)-.2,RY+3.5,z-.07,z+.07,'girder',skip='b',dens=5,solid=False)
L.beam((bx,RY+3.62,-4.6),(bx,RY+3.62,4.6),.3,.06,'steel',solid=False,dens=6)
# Giebelabschluss West
for s in(-1,1): L.beam((-32.45,yr(19.6)+.2,s*19.6),(-32.45,yr(0)+.2,0),.22,.7,'concwall',dens=5,caps=True)
# ================= UMGEBUNG: Gelände, Schornstein, Nachbarhallen
def ground(x0,x1,z0,z1): K.floor(x0,x1,z0,z1,-.02,'asphalt',dens=1.2,split=40)
ground(-90,110,22.4,80); ground(-90,110,-80,-22.4); ground(-90,-32.5,-22.4,22.4); ground(-32.5,32.5,19.5,22.4); ground(-32.5,32.5,-22.4,-19.5); ground(72.4,110,-22.4,22.4)
K.cyl((-15.5,0,-27.),1.9,27.,'cbrick',seg=24,r2=1.25,dens=3)
for y in(8,14,20,25.5): L.tube([(-15.5+(1.92-.65*y/27)*math.cos(q),y,-27.+(1.92-.65*y/27)*math.sin(q)) for q in np.linspace(0,2*np.pi,25)],.07,'steel',seg=6,dens=3)
K.disc((-15.5,26.9,-27.),1.2,'rust',dens=3,solid=False)
def block(x0,x1,z0,z1,h,mat='cbrick',saw=False):
    for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x0,z1),(x1,z1),(0,1)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): K.wall(a,b,0,h,n,mat,dens=1.6,split=30)
    K.floor(x0,x1,z0,z1,h,'roof',dens=1.6,split=30)
    if saw:
        n=int((x1-x0)/6)
        for i in range(n):
            a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; K.q((a,h,z0),(a,h,z1),(a,h+2.4,z1),(a,h+2.4,z0),(-1,0,0),'wagon',dens=2); K.q((a,h+2.4,z0),(a,h+2.4,z1),(b,h,z1),(b,h,z0),(1,1,0),'roof',dens=2)
            for z,nn in((z0,-1),(z1,1)): K.q((a,h,z),(b,h,z),(a,h+2.4,z),(a,h+2.4,z),(0,0,nn),mat,dens=2)
block(-34,6,-58,-38,7.5,saw=True); block(14,40,-52,-34,9.5); block(50,74,-56,-40,6.5,'plaster'); block(-30,-4,38,56,8.5,saw=True); block(6,34,42,60,7.); block(46,70,40,54,8.,'plaster'); block(-74,-52,-20,16,9.,saw=False); block(-60,-44,26,44,11.)
L.grp=0
# ================= Turbolüfter
V+=[dict(p=[16,0,-10.6],to=[16,GY,-17.3],top=6.7,v=3.,name='Lüfter zur Galerie'),dict(p=[4,CY,-11.2],to=[4,0,-6.2],top=1.9,v=5.,name='Lüfter zur Halle'),
 dict(p=[15.5,AY,4.9],to=[15.5,yr(12.2),12.2],top=13.2,v=4.,name='Lüfter aufs Dach'),dict(p=[35.4,0,13.],to=[30.0,yr(13.),13.],top=12.4,v=4.,name='Lüfter vom Hof aufs Dach'),dict(p=[-17.2,RY,-.9],to=[-14.2,TT,-12.6],top=TT+2.6,v=1.2,name='Lüfter zum Wassertank'),
 dict(p=[-26.4,CY,3.2+5.],to=[-26.4,CY+2.1,11.],top=0,v=0,name='')][:5]
