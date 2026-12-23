# ================= Terminal: Abflughalle (y 0, 16 m hoch), Gate-Ebene (y 6), Gepäckkeller (y -8), Dach (y 16)
TX0,TX1,TZ0,TZ1=-56.,6.,-50.,-20.; GY,RY,BY=6.,16.,-8.; AX=-8.; AZ=-38.; CE=15.4
KX0,KX1,KZ0,KZ1=-62.,62.,-52.,60.
LIFTH=(-40.,-27.5,-24.2,-21.8); CHUTE=(-14.,-11.,-33.,-24.4); BELTH=(-4.6,-1.4,-28.,-20.); SHAFT=(-37.,-33.5,-12.,-8.5)
CUT=(8.,30.,-13.5,-6.5); SK=(-44.,-20.,-34.,-24.); RH=(-.9,2.5,-30.2,-21.6)
Zn('Halle')
K.floor(TX0,TX1,TZ0,TZ1,0,'terrazzo',[LIFTH,CHUTE,BELTH],dens=7.5,split=12)
def lochrand(h,y0,y1,mat='concwall',o=(1,1,1,1)):   # Innenseiten einer Deckenöffnung
    for on,a,b,n in zip(o,((h[0],h[2]),(h[0],h[3]),(h[0],h[2]),(h[1],h[2])),((h[1],h[2]),(h[1],h[3]),(h[0],h[3]),(h[1],h[3])),((0,1),(0,-1),(1,0),(-1,0))):
        if on: K.wall(a,b,y0,y1,n,mat,dens=6)
for h in(LIFTH,CHUTE,BELTH): lochrand(h,-.6,0)
# Außenwände: Süden offen (Glas ab 5,6 m), Ost mit Türen, Nord und West geschlossen
wandl((TX0,TZ0),(TX1,TZ0),0,CE,(0,1),'ltweiss',dens=5); wandl((TX0,TZ0),(TX0,TZ1),0,CE,(1,0),'ltweiss',dens=5)
wandl((TX1,TZ0),(TX1,TZ1),0,CE,(-1,0),'ltweiss',[(16.,22.,0,4.6),(4.,9.5,GY,GY+4.)],dens=5); wandl((AX,TZ1),(TX1,TZ1),0,CE,(0,-1),'ltweiss',[(1.2,12.8,0,4.6),(4.6,7.4,GY,GY+3.1)],dens=5)
wandl((TX0,TZ0-.4),(TX1+.4,TZ0-.4),-.2,RY+.5,(0,-1),'alu',dens=3.5); wandl((TX0-.4,TZ0-.4),(TX0-.4,TZ1+.4),-.2,RY+.5,(-1,0),'alu',dens=4)
wandl((TX1+.4,TZ0-.4),(TX1+.4,TZ1+.4),0,RY+.5,(1,0),'alu',[(16.4,22.4,0,4.6),(4.4,9.9,GY,GY+4.)],dens=4.5); wandl((AX,TZ1+.4),(TX1+.4,TZ1+.4),0,RY+.5,(0,1),'alu',[(1.2,12.8,0,4.6),(4.6,7.4,GY,GY+3.1)],dens=5)
for x0,x1,y0,y1 in((AX+1.2,AX+12.8,0,4.6),(AX+4.6,AX+7.4,GY,GY+3.1)):   # Laibungen Süd
    K.wall((x0,TZ1),(x0,TZ1+.4),y0,y1,(1,0),'stahl',dens=6); K.wall((x1,TZ1),(x1,TZ1+.4),y0,y1,(-1,0),'stahl',dens=6); K.floor(x0,x1,TZ1,TZ1+.4,y1,'stahl',up=False,dens=6)
for z0,z1,y0,y1 in((TZ0+16,TZ0+22,0,4.6),(TZ0+4,TZ0+9.5,GY,GY+4.)):
    K.wall((TX1,z0),(TX1+.4,z0),y0,y1,(0,1),'stahl',dens=6); K.wall((TX1,z1),(TX1+.4,z1),y0,y1,(0,-1),'stahl',dens=6); K.floor(TX1,TX1+.4,z0,z1,y1,'stahl',up=False,dens=6); K.floor(TX1,TX1+.4,z0,z1,y0,'stahl',dens=6)
# Glasfassade Süd: Träger, Pfosten, Scheiben
FX=[-56.,-50.4,-44.8,-39.2,-33.6,-28.,-22.4,-16.8,-12.4,-8.]; FY=(5.6,10.5,CE)
L.box(TX0,AX,5.,5.6,TZ1-.3,TZ1+.3,'stahl',dens=6); L.box(TX0,AX,10.38,10.62,TZ1-.12,TZ1+.12,'stahl',skip='',dens=4) if False else L.box(FX[1],AX,10.38,10.62,TZ1-.12,TZ1+.12,'stahl',dens=4)
for x in FX: L.box(x-.16,x+.16,5.6,CE,TZ1-.16,TZ1+.16,'stahl',skip='tb',dens=4)
for x in(-56.,-44.8,-33.6,-22.4,-8.): L.box(x-.4,x+.4,0,5.,TZ1-.4,TZ1+.4,'ltweiss',skip='tb',dens=6)
for i,(a,b) in enumerate(zip(FX[:-1],FX[1:])):
    if i==0: continue   # hier fährt die Kofferbahn hinaus
    for y0,y1 in zip(FY[:-1],FY[1:]): glas((a+.16,y0,TZ1),(b-.16,y0,TZ1),(b-.16,y1,TZ1),(a+.16,y1,TZ1),1)
solid(FX[1],AX,5.6,CE,TZ1-.06,TZ1+.06,'glass')
# Dach: Decke, Oberlicht, Dachhaut
Zn('Dach'); K.floor(TX0,TX1,TZ0,TZ1,RY,'asphalt',[SK,RH],dens=6.5,split=13); 
for h in(SK,RH): lochrand(h,CE,RY,'stahl')
Zn('Halle'); K.floor(TX0,TX1,TZ0,TZ1,CE,'decke',[SK,RH],up=False,dens=3.6,split=14)
# Gate-Ebene: Platte Nord und Ost
Zn('Gate'); K.floor(TX0,TX1,TZ0,AZ,GY,'teppich2',dens=8,split=12); K.floor(AX,TX1,AZ,TZ1,GY,'teppich2',dens=8,split=12); K.floor(TX0,TX1,TZ0,AZ,GY-.45,'decke',up=False,dens=5); K.floor(AX,TX1,AZ,TZ1,GY-.45,'decke',up=False,dens=5)
K.wall((TX0,AZ),(AX,AZ),GY-.45,GY,(0,1),'stahl',dens=6); K.wall((AX,AZ),(AX,TZ1),GY-.45,GY,(-1,0),'stahl',dens=6)
def brust(a,b,y,name,h=1.0):   # Glasbrüstung mit Handlauf
    a=np.array(a,float);b=np.array(b,float); n=max(1,int(round(np.linalg.norm(b-a)/2.4))); P=[a+(b-a)*i/n for i in range(n+1)]
    for p in P: L.tube([(p[0],y,p[1]),(p[0],y+h,p[1])],.03,'stahl',seg=6,dens=5)
    for p,q in zip(P[:-1],P[1:]): e=(q-p)*.03; glas((p[0]+e[0],y+.1,p[1]+e[1]),(q[0]-e[0],y+.1,q[1]-e[1]),(q[0]-e[0],y+h-.06,q[1]-e[1]),(p[0]+e[0],y+h-.06,p[1]+e[1]),0)
    L.tube([(a[0],y+h,a[1]),(b[0],y+h,b[1])],.04,'stahl',seg=8,dens=8); L.rail(name,[(a[0],y+h+.04,a[1]),(b[0],y+h+.04,b[1])],'metal',group=name+'%.0f%.0f'%(a[0],a[1]))
brust((TX0+.4,AZ-.08),(-45.,AZ-.08),GY,'Galeriegeländer'); brust((-40.,AZ-.08),(-26.,AZ-.08),GY,'Galeriegeländer'); brust((-21.,AZ-.08),(AX-.4,AZ-.08),GY,'Galeriegeländer'); brust((AX+.08,-34.),(AX+.08,TZ1-.5),GY,'Galeriegeländer')
for x in(-44.8,-33.6,-22.4,-11.2): K.cyl((x,0,AZ-1.2),.42,GY-.45,'ltweiss',seg=20,dens=6); K.cyl((x,GY,AZ-1.2),.36,CE-GY,'ltweiss',seg=20,dens=5)
# Auffahrt Halle -> Gates
K.ramp((-25.,0,-36.1),(AX,GY,-36.1),3.2,'teppich2',b=.35,und='stahl',side='stahl',th=.25,dens=10,surf='wood')
def ramprail(p0,p1,w,b,name,h=.95,mat='stahl',r=.035,s_=(-1,1)):
    p0=np.array(p0,float);p1=np.array(p1,float); H=p1-p0; H[1]=0; d=H/np.linalg.norm(H); q=np.array([-d[2],0,d[0]])*w/2; T=np.linspace(0,1,15)
    for s in s_:
        e=[p0+H*t+np.array([0,(p1[1]-p0[1])*(t*(1-b)+t*t*(3-2*t)*b)+h,0])+q*s*.97 for t in T]; L.tube(e,r,mat,seg=8,dens=7); L.rail(name,[tuple(p+[0,r,0]) for p in e],'metal',group=name+'%+d'%s); [L.tube([p-[0,h,0],p],.022,mat,seg=5,dens=5) for p in e[::2]]
ramprail((-25.,0,-36.1),(AX,GY,-36.1),3.2,.35,'Gate-Handlauf')
# Aufstieg Gates -> Dach (zwei Läufe)
K.ramp((4.2,GY,-22.),(4.2,11.,-36.),2.8,'teppich2',b=.3,und='stahl',side='stahl',th=.22,dens=9,surf='wood'); K.slab(-1.,5.9,-39.4,-36.,11.,'teppich2','stahl',th=.22,dens=9); K.ramp((.8,11.,-36.),(.8,RY,-22.),2.8,'teppich2',b=.3,und='stahl',side='stahl',th=.22,dens=9,surf='wood')
ramprail((4.2,GY,-22.),(4.2,11.,-36.),2.8,.3,'Dachaufgang',s_=(1,-1)); gelaender((-.9,-39.3),(5.8,-39.3),11.,'Podestgeländer',mat='gelb'); gelaender((-.9,-39.2),(-.9,-36.2),11.,'Podestgeländer',mat='gelb')
for x,z in((-.6,-39.),(-.6,-36.4),(5.5,-39.)): L.tube([(x,GY,z),(x,10.8,z)],.12,'stahl',seg=8,dens=5,solid=True)
# Halle: Quarter West, Check-in-Tresen, Gepäckkarussell (dreht im Spiel), Bänke
Zn('Halle')
L.quarter((-52.7,0,-37.),(-52.7,0,-27.),(-1,0,0),2.6,2.7,.7,'plywood',name='Hallen-Quarter',dmat='planks',side_mat='frot',dens=11)
for i in range(5):
    x=-51.+i*7.4; pult(x,x+5.2,-42.6,-41.6,0,.95,'Check-in-Tresen','frot' if i%2 else 'fblau','stahl')
for x in(-48.2,-33.4): L.box(x-.55,x+.55,0,.35,-44.8,-42.7,'schwarz',skip='b',dens=9)
KAR=(-26.,0.,-29.); KR=4.3   # Karussell-Sockel
lathe(KAR,[(KR+.55,0),(KR+.55,.32),(KR+.08,.36)],'stahl',lambda p:(p[0]-KAR[0],.8,p[2]-KAR[2]),seg=48,parts=4,dens=8); L.rail('Karussellrand',[(KAR[0]+(KR+.33)*math.cos(a),.37,KAR[2]+(KR+.33)*math.sin(a)) for a in np.linspace(0,2*math.pi,37)[:-1]],'ledge',closed=True)
K.cyl((KAR[0],.3,KAR[2]),.55,1.5,'fblau',seg=20,top='stahl',dens=7)
pult(-47.,-41.,-29.3,-28.5,0,.45,'Wartebank','stahl','planks'); pult(-19.,-13.5,-22.6,-21.8,0,.45,'Wartebank','stahl','planks') if False else None
kicker((-37.6,0,-32.),(1,0),3.0,2.4,.75,'plywood','planks'); pult(-50.,-44.,-23.4,-22.6,0,.45,'Wartebank','stahl','planks')
# Sicherheitsschleusen: vier Rahmen (Piep im Spiel)
SCHL=[[-7.2,0.,z] for z in(-36.4,-34.4,-32.4,-30.4)]
for x,_,z in SCHL:
    for s in(-1,1): L.box(x-.32,x+.32,0,2.25,z+s*.78-.11,z+s*.78+.11,'weissm',skip='b',dens=9)
    L.box(x-.32,x+.32,2.25,2.55,z-.89,z+.89,'fblau',dens=9)
# Gate-Ebene: Quarter West und Nord, Rollsteige, Sitzreihen
Zn('Gate')
L.quarter((-52.9,GY,-49.4),(-52.9,GY,-42.6),(-1,0,0),2.4,2.4,.7,'plywood',name='Gate-Quarter West',dmat='planks',side_mat='fblau',dens=11)
L.quarter((-6.,GY,-47.),(2.,GY,-47.),(0,0,-1),2.3,2.3,.7,'plywood',name='Gate-Quarter Nord',dmat='planks',side_mat='fblau',dens=11)
for z,s in((-41.2,1),(-43.4,-1)):
    x0,x1=-46.,-16.; belt((x0 if s>0 else x1,GY+.02,z),(x1 if s>0 else x0,GY+.02,z),1.5,3.4*1.)
    for zz in(z-.9,z+.9): pult(x0-.6,x1+.6,zz-.12,zz+.12,GY,.62,'Rollsteig','stahl','schwarz',edges=(0,) if zz<z else (1,),dens=8)
for i in range(3): x=-44.+i*9.; pult(x,x+5.,-48.4,-47.6,GY,.45,'Gate-Sitze','fblau','stahl',dens=10)
pult(-4.6,-3.8,-33.,-26.,GY,.45,'Gate-Sitze','fblau','stahl',ax='z',dens=10)
# ================= Gepäckkeller
Zn('Keller'); BX0,BX1,BZ0,BZ1=-50.,8.,-40.,-6.
K.floor(BX0,BX1,BZ0,BZ1,BY,'hboden',dens=7,split=13); K.floor(BX0,BX1,BZ0,BZ1,-.6,'concwall',[LIFTH,CHUTE,BELTH,SHAFT],up=False,dens=3.6,split=14)
wandl((BX0,BZ0),(BX1,BZ0),BY,-.6,(0,1),'tiles',dens=5); wandl((BX0,BZ1),(BX1,BZ1),BY,-.6,(0,-1),'tiles',dens=5); wandl((BX0,BZ0),(BX0,BZ1),BY,-.6,(1,0),'tiles',dens=5); wandl((BX1,BZ0),(BX1,BZ1),BY,-.6,(-1,0),'tiles',[(26.5,33.5,BY,-.6)],dens=5)
for x in(-38.,-14.,-3.): 
    for z in(-26.5,-15.): 
        if not(x==-14. and z>-20 or x==-3.): L.box(x-.35,x+.35,BY,-.6,z-.35,z+.35,'concwall',skip='tb',dens=6); L.box(x-.37,x+.37,BY,BY+1.1,z-.37,z+.37,'zebra',skip='tb',dens=6,solid=False)
lochrand(SHAFT,-.6,0)
# Rampe vom Vorfeld herunter (geteilt mit der Kofferbahn an der Nordseite)
Zn('Feld'); yr=lambda x:BY*(1-(x-CUT[0])/(CUT[1]-CUT[0])); X_=np.linspace(CUT[0],CUT[1],9); L.patch(orient([[(x,yr(x),z) for z in CUT[2:]] for x in X_],UP),'concrete',dens=8,surf='concrete')
for z,s in((CUT[2],1),(CUT[3],-1)): L.patch(orient([[(x,yr(x)-.01,z),(x,0,z)] for x in X_],lambda p:(0,0,s)),'concwall',dens=7); L.beam((CUT[0],.06,z-s*.16),(CUT[1],.06,z-s*.16),.32,.14,'zebra',dens=7,solid=True); L.rail('Rampenmauer',[(CUT[0]+.2,.14,z-s*.16),(CUT[1]-.2,.14,z-s*.16)],'ledge',group='Rampenmauer%+d'%s)
K.wall((CUT[0],CUT[2]),(CUT[0],CUT[3]),-.6,0,(1,0),'concwall',dens=7); L.beam((CUT[0]-.16,.06,CUT[2]),(CUT[0]-.16,.06,CUT[3]),.32,.14,'zebra',dens=7,solid=True)
# Kofferrutsche, Steigband
Zn('Keller')
K.ramp((-12.5,0,CHUTE[2]),(-12.5,BY,-21.),2.8,'stahl',b=.35,und='stahl',side='gelb',th=.2,dens=10,surf='metal')
BA,BB=np.array([-3.,BY,-12.5]),np.array([-3.,0.,-28.]); d_=(BB-BA)/np.linalg.norm(BB-BA)
K.ramp(tuple(BA),tuple(BB),3.0,'stahl',b=0.,und='stahl',side='gelb',th=.25,dens=8,surf='metal'); belt(BA+d_*.4+[0,.02,0],BB-d_*.3+[0,.02,0],2.6,4.6)
# Quarter Süd und Doppelrampe in der Mitte
L.quarter((-31.,BY,-8.8),(-8.,BY,-8.8),(0,0,1),2.3,2.35,.45,'concrete',name='Keller-Quarter',dmat='concrete',side_mat='concwall',dens=9)
for s in(-1,1): L.quarter((-27.+s*2.25,BY,-30.6),(-27.+s*2.25,BY,-18.),(-s,0,0),2.2,1.85,.0,'plywood',name='Koffer-Spine',side_mat='planks',dens=11)
K.floor(-27.1,-26.9,-30.6,-18.,BY+1.86,'steel',dens=6)
# Kofferbänder im Keller: hüfthoch, laufen wirklich
def band(a,b,w,y,v):
    x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1])); ax='x' if x1-x0>z1-z0 else 'z'
    if ax=='x': z0-=w/2+.14; z1+=w/2+.14
    else: x0-=w/2+.14; x1+=w/2+.14
    L.box(x0,x1,BY+.12,y,z0,z1,'stahl',skip='b',top='schwarz',dens=8); belt((a[0],y+.01,a[1]),(b[0],y+.01,b[1]),w,v)
    for s in(0,1):
        if ax=='x': z=(z0+.05,z1-.05)[s]; e=((x0,y+.05,z),(x1,y+.05,z))
        else: x=(x0+.05,x1-.05)[s]; e=((x,y+.05,z0),(x,y+.05,z1))
        L.beam(*e,.10,.10,'gelb',dens=6); L.rail('Kofferband',[(p[0],p[1]+.055,p[2]) for p in e],'metal',group='Kofferband%.0f%.0f%d'%(a[0],a[1],s))
band((-41.,-33.6),(-15.,-33.6),1.3,BY+.6,3.6)
kicker((-10.5,BY,-33.6),(-1,0),3.0,2.2,.6,'plywood','planks')
for x in(-44.,-30.,-16.,-2.):
    for z in(-31.,-20.5,-12.5): neon((x-1.,-.75,z),(x+1.,-.75,z),(.80,.93,1.) if z>-25 else (1.,.82,.55),70)
# Dach: Quarter, Oberlichtrand, Rohre, Landeplatz
Zn('Dach')
L.quarter((-43.,RY,-47.3),(-18.,RY,-47.3),(0,0,-1),2.4,2.5,.6,'concrete',name='Dach-Quarter Nord',dmat='concrete',side_mat='concwall',dens=8.5)
L.quarter((3.2,RY,-48.),(3.2,RY,-33.),(1,0,0),2.4,2.5,.5,'concrete',name='Dach-Quarter Ost',dmat='concrete',side_mat='concwall',dens=8.5)
for a,b in(((SK[0]-.25,SK[2]-.25),(SK[1]+.25,SK[2]-.25)),((SK[0]-.25,SK[3]+.25),(SK[1]+.25,SK[3]+.25)),((SK[0]-.25,SK[2]),(SK[0]-.25,SK[3])),((SK[1]+.25,SK[2]),(SK[1]+.25,SK[3]))):
    x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1])); L.box(x0-.25,x1+.25,RY,RY+.4,z0-.25,z1+.25,'stahl',skip='b',dens=7); L.rail('Oberlicht',[(a[0],RY+.42,a[1]),(b[0],RY+.42,b[1])],'ledge',group='Oberlicht%.0f%.0f'%(a[0]+b[0],a[1]+b[1]))
for x in(-38.,-32.,-26.): L.beam((x,RY-.2,SK[2]),(x,RY-.2,SK[3]),.18,.3,'stahl',dens=4,solid=False)
L.tube([(-17.,RY+.55,-22.4),(-6.,RY+.55,-22.4),(-3.4,RY+.55,-24.6),(-3.4,RY+.55,-34.)],.30,'alu',seg=14,dens=7,solid=True); L.rail('Lüftungsrohr',[(-16.8,RY+.86,-22.4),(-6.,RY+.86,-22.4),(-3.4,RY+.86,-24.6),(-3.4,RY+.86,-33.8)],'metal')
for x0,z0 in((-14.,-31.),(-14.,-40.)): L.box(x0,x0+4.,RY,RY+.95,z0-1.1,z0+1.1,'alu',skip='b',dens=8); [L.rail('Klimakasten',[(x0,RY+.97,z),(x0+4.,RY+.97,z)],'ledge',group='Klimakasten%.0f%.0f'%(z0,z)) for z in(z0-1.1,z0+1.1)]
for a,b in(((TX0-.2,TZ0-.4),(TX0-.2,TZ1+.4)),): L.box(TX0-.4,TX0,RY,RY+.5,TZ0-.4,TZ1+.4,'concwall',skip='bw',dens=6); L.rail('Dachkante West',[(TX0-.2,RY+.52,TZ0+.5),(TX0-.2,RY+.52,TZ1-.5)],'ledge')
L.box(TX0,TX1+.4,RY,RY+.5,TZ0-.4,TZ0,'concwall',skip='bn',dens=6); L.box(TX1,TX1+.4,RY,RY+.5,TZ0,TZ1+.4,'concwall',skip='be',dens=6); L.rail('Dachkante Ost',[(TX1+.2,RY+.52,-32.),(TX1+.2,RY+.52,TZ1-.2)],'ledge')
L.beam((TX0,RY-.02,TZ1+.2),(-46.,RY-.02,TZ1+.2),.4,.1,'stahl',dens=6); L.beam((-38.,RY-.02,TZ1+.2),(TX1,RY-.02,TZ1+.2),.4,.1,'stahl',dens=6); [L.rail('Dachkante Süd',[(a,RY+.04,TZ1+.3),(b,RY+.04,TZ1+.3)],'ledge',group='Dachkante Süd%.0f'%a) for a,b in((TX0+.5,-46.4),(-37.6,TX1))]
wandl((TX0,TZ1+.4),(AX,TZ1+.4),CE,RY,(0,1),'alu',dens=6)
# Dachwelle: 16 m Gefälle vom Dach bis aufs Vorfeld
WLX=-42.; K.ramp((WLX,RY,TZ1),(WLX,0,3.5),8.,'alu',b=.62,und='stahl',side='fblau',th=.35,n=34,dens=8.5,surf='metal'); ramprail((WLX,RY,TZ1),(WLX,0,3.5),8.,.62,'Dachwelle',h=.12,mat='gelb',r=.05)
wy=lambda z:RY*(1-((z-TZ1)/23.5*(1-.62)+(lambda t:t*t*(3-2*t))((z-TZ1)/23.5)*.62))
for z in(-15.,-9.):
    for s in(-3.4,3.4): L.tube([(WLX+s,0,z),(WLX+s,wy(z)-.35,z)],.16,'weissm',seg=8,dens=5,solid=True)
