# ================= Riesenschiff „Hoffnung III“: 84 m, Mitte z=29, Hauptdeck 5 m
Zn('Schiff'); SX0_,SXB=-60.,24.; ZM=29.; HB=9.; FD=7.2; FX=5.9   # Back (Vordeck) ab x=FX auf 7,2 m
hbu=lambda u:HB*(.80+.20*min(1,u/.06)**.5 if u<.06 else (1. if u<.72 else math.sqrt(max(0,1-((u-.72)/.28)**2.1))))
RK=.62   # Vorsteven fällt nach unten zurück
sxu=lambda u,y,yt:SX0_+u*(SXB-SX0_-RK*(yt-y))
def rumpf(u0,u1,n,ya,yb,mat,s,yt=FD+1.,k=3,**kw):
    U=np.linspace(u0,u1,n+1)
    for i in range(0,n,4):
        q=U[i:i+5]; L.patch(orient([[(sxu(u,y,yt),y,ZM+s*hbu(u)*(1-.10*max(0,(yt-y)/11)*max(0,(u-.6)/.4))) for y in np.linspace(ya,yb,k)] for u in q],lambda p:(0,0,s)),mat,dens=5.5,**kw)
uF=(FX-SX0_)/(SXB-SX0_)
UP0,UP1=(-39.-SX0_)/84.,(-33.-SX0_)/84.   # Seitenpforte zum Kai
def ux(x,y,yt=FD+1.): return (x-SX0_)/(SXB-SX0_-RK*(yt-y))
for s in(-1,1):
    rumpf(0,1,40,WY-2.6,-1.4,'unter',s); rumpf(0,1,40,-1.4,-1.15,'dweiss',s,k=2)
    if s>0: rumpf(0,1,40,-1.15,SD,'rumpf',s)
    else:
        for a,b,ya in((-60.,-39.,-1.15),(-33.,23.9,-1.15)):   # Kaiseite mit Seitenpforte x -39..-33, y 0..4.7
            n=max(2,int((b-a)/3)); X=np.linspace(a,b,n+1)
            for i in range(0,n,3): L.patch(orient([[(x if x<20 else sxu(ux(x,SD),y,FD+1.),y,ZM-hbu(min(1,ux(x,SD)))) for y in(ya,1.9,SD)] for x in X[i:i+4]],lambda p:(0,0,-1)),'rumpf',dens=5.5)
        for ya,yb in((-1.15,0.),(4.7,SD)): L.quad((-39,ya,20.),(-33,ya,20.),(-33,yb,20.),(-39,yb,20.),'rumpf',dens=5) if False else L.patch(orient([[(x,y,20.) for y in(ya,yb)] for x in(-39.,-33.)],lambda p:(0,0,-1)),'rumpf',dens=5)
    # Back: Bordwand bis zum Vordeck und Schanzkleid darüber
    rumpf(uF+.004,1,14,SD,FD+.95,'rumpf',s); U=np.linspace(uF+.004,1,15); L.patch(orient([[(sxu(u,y,FD+1.)-.10,y,ZM+s*max(0,hbu(u)-.14)) for y in(FD,FD+.95)] for u in U],lambda p:(-.2,0,-s)),'dweiss',dens=6)
    top=[(sxu(u,FD+.95,FD+1.)-.05,FD+.97,ZM+s*max(0.02,hbu(u)-.07)) for u in U]; L.tube(top,.07,'dweiss',seg=8,dens=6); L.rail('Schanzkleid',[(a,b+.07,c) for a,b,c in top],'metal',group='Schanzkleid%+d'%s)
L.patch(orient([[(SX0_,y,ZM+z*hbu(0)) for y in(WY-2.6,0,SD)] for z in np.linspace(-1,1,7)],lambda p:(-1,0,0)),'rumpf',dens=5)
# Hauptdeck
H1=(-24.,-4.,22.4,35.6); H2=(-39.4,-28.4,23.,35.); xk=np.linspace(-60,-55,6)
K.floor(-55.,FX,20.,38.,SD,'deck',[H1],dens=7.5,split=12); L.patch(orient([[(x,SD,ZM+t*hbu((x+60)/84)) for t in(-1,-.33,.33,1)] for x in xk],UP),'deck',dens=7)
L.patch(orient([[(x,FD,ZM+t*max(0,hbu(ux(x,FD))-.1)) for t in(-1,-.5,0,.5,1)] for x in np.linspace(FX,SXB-.65,16)],UP),'deck',dens=8.5)
# Laderaum 1: offenes Riesenbecken, R 4,5 / 6 m tief
wanne(-19.5,-8.5,26.9,31.1,SD-6.,4.5,6.,'unter','Laderaum-Becken',fuell='deck',dens=9.5,fmat='tread')
# Back-Quarter: Stirnwand des Vordecks
L.quarter((3.7,SD,21.2),(3.7,SD,36.8),(1,0,0),2.2,2.2,0.,'dweiss',name='Back-Quarter',dmat='deck',side_mat='dweiss',dens=9)
for a,b in((20.,21.2),(36.8,38.)): K.wall((FX,a),(FX,b),SD,FD,(-1,0),'dweiss',dens=7)
L.quarter((-43.6,SD,23.2),(-43.6,SD,34.8),(-1,0,0),2.2,2.2,.2,'dweiss',name='Brückenwand',dmat='deck',side_mat='dweiss',dens=9)
# Luke 2 mit Deckcontainern
L.box(H2[0],H2[1],SD,SD+.8,H2[2],H2[3],'grau',skip='b',top='deck',dens=8)
for i,(a,b) in enumerate((((H2[0],H2[2]),(H2[1],H2[2])),((H2[0],H2[3]),(H2[1],H2[3])),((H2[1],H2[2]),(H2[1],H2[3])))): L.beam((a[0],SD+.8,a[1]),(b[0],SD+.8,b[1]),.06,.06,'steel',dens=6,solid=False); L.rail('Lukenrand',[(a[0],SD+.83,a[1]),(b[0],SD+.83,b[1])],'ledge',group='Lukenrand%d'%i)
kicker((-24.9,SD,33.4),(-1,0),3.1,2.4,.8,'tread','grau'); kicker((-24.9,SD,24.6),(-1,0),3.1,2.4,.8,'tread','grau')
cont(-39.,23.6,2,9.,col=['ct','co'],y=SD+.8); cont(-39.,31.9,1,9.,col='cr',y=SD+.8)
K.ramp((-35.5,SD+.8+CH_,31.9),(-35.5,SD+.8+2*CH_,26.1),2.2,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal'); rampe((-26.0+.0,SD,37.),(-26.1,SD,37.),1.) if False else None
rampe((-24.6,SD,33.15+.0),(-29.2,SD+.8+CH_,33.15),2.2) if False else None
K.ramp((-28.4,SD+.8,28.6),(-28.4,SD+.8,28.61),1.,'tread') if False else None
K.ramp((-30.2,SD+.8,28.3),(-36.4,SD+.8+CH_,28.3),1.9,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal') if False else None
tramp('Lukenlüfter',(-29.2,SD+.8,29.),(-34.,SD+.8+CH_,33.1),SD+6.,4.5,'dampf')
# Ladebaum über dem Becken: Mast und schräger Baum
mx=-26.2; L.box(mx-.4,mx+.4,SD,18.5,ZM-.4,ZM+.4,'kran',skip='b',dens=6); L.box(mx-1.2,mx+1.2,SD,SD+1.,ZM-1.2,ZM+1.2,'grau',skip='b',dens=7); bA,bB=(mx+.5,12.4,ZM),(-5.,9.0,ZM)
L.beam(bA,bB,.34,.34,'kran',dens=6,caps=True,solid=False); L.rail('Ladebaum',[(bA[0],bA[1]+.19,ZM),(bB[0],bB[1]+.19,ZM)],'metal')
for t in(.35,.7,.98): q=np.array(bA)*(1-t)+np.array(bB)*t; L.tube([(mx,18.3,ZM),tuple(q+[0,.17,0])],.025,'schwarz',seg=5,dens=2)
L.tube([(bB[0]+.05,bB[1]-.1,ZM),(bB[0]+.05,bB[1]-1.6,ZM)],.03,'schwarz',seg=5,dens=3); L.box(bB[0]-.2,bB[0]+.3,bB[1]-2.1,bB[1]-1.6,ZM-.14,ZM+.14,'gelb',dens=8,solid=False)
# Reling mit Lücken für Landgang und Sprünge
def reling(x0,x1,z,nm='Reling'): gelaender((x0,z),(x1,z),SD,nm,h=.98,mat='weissm',step=2.4)
geo.TILE.update(weissm=2.); geo.SURF.update(weissm='metal')
reling(-44.,-27.,20.15); reling(-18.5,-13.4,20.15); reling(-2.6,FX-.2,20.15); reling(-44.,-30.,37.85); reling(-24.,FX-.2,37.85)
# Landgang: Gangway längs über dem Spalt
K.slab(8.6,11.2,17.4,20.,0,'tread','girder',dens=9); K.ramp((8.6,0,18.95),(-3.6,SD,18.95),1.9,'planks',b=.3,und='planks',th=.14,dens=10,surf='wood'); K.slab(-13.,-3.6,17.9,20.05,SD,'tread','girder',dens=9)
for zz in(18.02,19.88): e=[(8.6-12.2*t,5*(t*.7+(t*t*(3-2*t))*.3)+.92,zz) for t in np.linspace(0,1,13)]; L.tube(e,.035,'weissm',seg=8,dens=7); L.rail('Gangway',[(a,b+.035,c) for a,b,c in e],'metal',group='Gangway%.0f'%zz); [L.tube([(a,b-.92,c),(a,b,c)],.02,'weissm',seg=5,dens=5) for a,b,c in e[::3]]
# ================= Laderaum 2 (innen): Boden auf Kaihöhe, 4,8 m hoch, Zufahrt durch die Seitenpforte
Zn('Aufbau',2); lx0,lx1,lz0,lz1=-46.,-27.,20.3,37.6; LH=4.85
K.floor(lx0,lx1,lz0,lz1,0,'tread',dens=7); K.floor(lx0,lx1,lz0,lz1,LH,'grau',up=False,dens=4); K.wall((lx0,lz1),(lx1,lz1),0,LH,(0,-1),'grau',dens=5); K.wall((lx0,lz0),(lx0,lz1),0,LH,(1,0),'grau',dens=5); K.wall((lx1,lz0),(lx1,lz1),0,LH,(-1,0),'grau',dens=5)
K.wall((lx0,lz0),(-39.,lz0),0,LH,(0,1),'grau',dens=5); K.wall((-33.,lz0),(lx1,lz0),0,LH,(0,1),'grau',dens=5); K.wall((-39.,lz0),(-33.,lz0),4.7,LH,(0,1),'grau',dens=5)
K.slab(-39.,-33.,17.6,20.35,0.0,'tread','girder',dens=9)
for x,n in((-39.,1),(-33.,-1)): K.wall((x,20.),(x,lz0),0,4.7,(n,0),'zebra',dens=7)
L.quad((-39,4.7,20),(-39,4.7,20.3),(-33,4.7,20.3),(-33,4.7,20),'zebra',dens=6) if False else None
pult(-44.6,-39.6,26.,27.4,0,.55,'Frachtkiste','planks','planks'); pult(-37.,-31.,31.6,32.4,0,.45,'Ladebalken','planks','steel'); kicker((-32.2,0,27.),(1,0),2.2,2.6,.5,'plywood','planks'); L.box(-30.,-27.4,0,.5,25.7,28.3,'planks',skip='be',dens=9)
handrail([(-44.,.5,34.6),(-36.,.5,34.6)],'Laderaumrail',[((-43.6,.5,34.6),0),((-40.,.5,34.6),0),((-36.4,.5,34.6),0)],r=.045,mat='rot')
for x in np.arange(-45,-27,3.): L.box(x-.10,x+.10,0,LH,lz1-.35,lz1,'grau',skip='tb',dens=4); L.box(x-.10,x+.10,LH-.35,LH,lz0,lz1,'grau',skip='t',dens=3,solid=False)
for x in(-41.,-31.):
    for z in(24.5,33.): NEONL.append(dict(a=[x-.8,LH-.45,z],b=[x+.8,LH-.45,z],col=[1,.78,.45] if x<-35 else [.7,.9,1],e=60,n=[0,-1,0])); L.tube([(x-.8,LH-.40,z),(x+.8,LH-.40,z)],.05,'neon_w',seg=6,solid=False,light=False)
# ================= Aufbauten achtern: drei Terrassen
Zn('Aufbau'); A1,A2,A3=9.5,14.,17.2; ax=-46.
def haus(x0,x1,z0,z1,y0,y1,mat='dweiss',f=True,dens=6.5):
    L.box(x0,x1,y0,y1,z0,z1,mat,skip='tb',dens=dens)
    if f:
        for a,b,n in(((x1+.012,z1-.5),(x1+.012,z0+.5),1),):
            m=max(1,int((z1-z0-1)/2.2)); 
            for i in range(m): z=z0+.5+(z1-z0-1)*(i+.5)/m; wd('bullauge',(x1+.014,z+.38),(x1+.014,z-.38),y0+2.5,.76,9)
        for s_,z in((1,z1),(-1,z0)):
            m=max(1,int((x1-x0-1)/2.6))
            for i in range(m): x=x0+.5+(x1-x0-1)*(i+.5)/m; wd('bullauge',(x-.38*s_,z+s_*.014),(x+.38*s_,z+s_*.014),y0+2.0,.76,9)
haus(-58.6,ax,22.4,35.6,SD,A1-.18); K.slab(-59.6,ax,20.2,37.8,A1,'steg','dweiss',th=.18,dens=9)
haus(-58.,-50.6,24.,34.,A1,A2-.18); K.slab(-58.6,-50.,23.4,34.6,A2,'steg','dweiss',th=.18,dens=9); K.slab(-55.4,-51.4,20.,23.4,A2,'steg','dweiss',th=.18,dens=9); K.slab(-55.4,-51.4,34.6,38.,A2,'steg','dweiss',th=.18,dens=9)
haus(-55.6,-52.,25.6,32.4,A2,A3-.16,f=False); K.slab(-56.4,-51.2,25.,33.,A3,'deck','dweiss',th=.16,dens=9); wd('bruecke_f',(-51.985,32.2),(-51.985,25.8),A2+1.15,1.35,10); wd('bruecke_f',(-55.4,32.415),(-52.2,32.415),A2+1.15,1.35,8); wd('bruecke_f',(-52.2,25.585),(-55.4,25.585),A2+1.15,1.35,8)
for zz,s in((21.25,-1),(36.75,1)): K.ramp((-35.4,SD,zz),(ax,A1,zz),2.0,'tread',b=.35,und='girder',th=.16,dens=10,surf='metal'); gelaender_=[(-35.4-10.6*t,SD+4.5*(t*.65+(t*t*(3-2*t))*.35)+.95,zz-s*1.0) for t in np.linspace(0,1,12)]; L.tube(gelaender_,.035,'weissm',seg=8,dens=7); L.rail('Niedergang',[(a,b+.035,c) for a,b,c in gelaender_],'metal',group='Niedergang%+d'%s); [L.tube([(a,b-.95,c),(a,b,c)],.02,'weissm',seg=5,dens=4) for a,b,c in gelaender_[::3]]
K.ramp((-48.3,A1,36.4),(-48.3,A2,26.4),2.2,'tread',b=.35,und='girder',th=.16,dens=10,surf='metal'); K.slab(-50.,-47.2,24.2,26.4,A2,'steg','dweiss',th=.16,dens=9)
gelaender((-59.4,20.35),(ax-2.4,20.35),A1,'Promenadenreling',mat='weissm'); gelaender((-59.4,37.65),(ax-2.4,37.65),A1,'Promenadenreling',mat='weissm'); gelaender((-59.45,20.4),(-59.45,37.6),A1,'Heckreling',mat='weissm'); gelaender((ax-.1,22.6),(ax-.1,35.4),A1,'Promenadenfront',mat='weissm')
gelaender((-55.2,20.15),(-51.6,20.15),A2,'Nockreling',mat='weissm'); gelaender((-55.2,37.85),(-51.6,37.85),A2,'Nockreling',mat='weissm'); gelaender((-50.1,26.8),(-50.1,34.4),A2,'Brückendeckreling',mat='weissm')
# Schornstein mit Ringen, Radarmast, Rettungsboote
lathe((-57.2,0,29.),[(1.05,A2),(1.0,20.4),(.82,20.4),(.8,19.6)],'rumpf',lambda p:(p[0]+57.2,.01,p[2]-29),seg=24,parts=3,dens=7); lathe((-57.2,0,29.),[(1.075,17.6),(1.065,18.9)],'orange',lambda p:(p[0]+57.2,0,p[2]-29),seg=24,parts=2,dens=6,solid=False)
L.tube([(-54.6,A3,29.),(-54.6,21.6,29.)],.10,'weissm',seg=8,dens=6,solid=True); L.tube([(-54.6,20.2,27.6),(-54.6,20.2,30.4)],.05,'weissm',seg=6,dens=5)
tramp('Schornsteinzug',(-51.2+.4,A2,33.4),(-53.4,A3,31.6),20.2,4.,'dampf') if False else tramp('Schornsteinzug',(-57.2,A2,33.),(-54.6,A3,31.8),20.4,4.,'dampf')
def boot(x,z,y):
    P=np.array([[(x+3.1*math.sin(t)*1.0,y+(.95*math.sin(a) if math.sin(a)>0 else .75*math.sin(a))*max(.05,math.cos(t))**.5,z+1.05*math.cos(a)*max(.05,math.cos(t))**.5) for a in np.linspace(0,2*math.pi,17)] for t in np.linspace(-math.pi/2+.02,math.pi/2-.02,13)])
    for j in(0,8): L.patch(orient(P[:,j:j+9],lambda p:(0,p[1]-y,p[2]-z)),'orange',dens=9,surf='metal')
    L.rail('Rettungsboot',[(x-2.6,y+.62,z),(x-1.4,y+.93,z),(x+1.4,y+.93,z),(x+2.6,y+.62,z)],'metal',group='Rettungsboot%.0f'%z)
    for xx in(x-2.1,x+2.1): L.tube([(xx,A1,z),(xx,y-.6,z)],.09,'weissm',seg=8,dens=5)
boot(-54.6,21.6+.0,A1+1.6) if False else None
for z in(21.4,36.6): boot(-57.6+2.8,z,A1+1.45) if False else None
boot(-56.2,22.0,A1+1.4); boot(-56.2,36.0,A1+1.4)
# Vordeck: Ankerwinde, Poller, Klüse
Zn('Schiff'); L.box(11.6,13.4,FD,FD+.55,27.4,30.6,'grau',skip='b',dens=9); lathe((0,0,0),[(1,1)],'grau',UP) if False else None; K.cyl((12.5,FD+.55,28.),.5,.7,'orange',seg=16,dens=8); K.cyl((12.5,FD+.55,30.),.5,.7,'orange',seg=16,dens=8)
pult(8.4,10.8,33.4,34.2,FD,.45,'Vordeckbank','planks','planks'); pult(8.4,10.8,23.8,24.6,FD,.45,'Vordeckbank','planks','planks'); L.tube([(21.6,FD,29),(21.6,FD+4.2,29)],.07,'weissm',seg=8,dens=6)
wd('name',(-2.,19.985) if False else (1.6,19.98),(-18.4+6,19.98),2.7,1.5,9); wd('name_h',(SX0_-.015,25.),(SX0_-.015,33.),2.4,1.9,8)
