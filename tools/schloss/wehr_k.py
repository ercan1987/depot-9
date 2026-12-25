# ================= Ringmauer mit Wehrgang auf 7 m, Bastionen, Hochbrücke, Bresche, Torhaus
Zn('Wehr'); AX0,AX1,AZ0,AZ1=KX0+.6,KX1-.6,KZ0+.6,KZ1-.6; BRE=(20.,24.6); R1T=(-41.,-37.); R2T=(-1.,3.); TGO=(5.2,11.2,0.,5.6); HB_=(-12.,-8.)
wandl((HX0,HZ1),(HX1,HZ1),0,GY,(0,-1),'mauer',[(TGO[0]-HX0,TGO[1]-HX0,0,TGO[3])],dens=5,split=13); wandl((HX0,HZ0),(HX1,HZ0),0,GY,(0,1),'mauer',[(BRE[0]-HX0,BRE[1]-HX0,0,GY)],dens=5,split=13)
wandl((HX0,HZ0),(HX0,HZ1),0,GY,(1,0),'mauer',dens=5,split=13); wandl((HX1,HZ0),(HX1,HZ1),0,GY,(-1,0),'mauer',dens=5,split=13)
K.floor(AX0,AX1,HZ1,AZ1,GY,'pflast',dens=6.5,split=13); K.floor(AX0,AX1,AZ0,HZ0,GY,'pflast',[(BRE[0],BRE[1],AZ0,HZ0)],dens=6.5,split=13)
K.floor(AX0,HX0,HZ0,HZ1,GY,'pflast',dens=6.5,split=13); K.floor(HX1,AX1,HZ0,HZ1,GY,'pflast',dens=6.5,split=13)
zinnen((AX0,AZ1),(AX1,AZ1),(0,1),GY,h0=.8,h1=1.9); zinnen((AX0,AZ0),(AX1,AZ0),(0,-1),GY,h0=.8,h1=1.9); zinnen((AX0,AZ0),(AX0,AZ1),(-1,0),GY,h0=.8,h1=1.9); zinnen((AX1,AZ0),(AX1,AZ1),(1,0),GY,h0=.8,h1=1.9)
# Bresche: eingestürztes Mauerstück, Schuttrampe hinunter in den Hof
for x,n in((BRE[0],1),(BRE[1],-1)): K.wall((x,AZ0),(x,HZ0),0,GY,(n,0),'bruch',dens=5)
K.wall((BRE[0],AZ0),(BRE[1],AZ0),0,GY,(0,1),'bruch',dens=5); L.patch(orient([[(x,y+(.12*math.sin(x*3+z)),z) for x in np.linspace(BRE[0],BRE[1],5)] for z,y in((AZ0,3.6),(-55.,3.2),(HZ0,2.5),(-51.,1.5),(-49.,.62),(-47.2,-.05))],UP),'bruch',dens=6,surf='concrete')
for x,n in((BRE[0],-1),(BRE[1],1)): L.patch(orient([[(x+n*4.4*(1-t),y*t+.01,z) for t in(1,.62,.3,0)] for z,y in((HZ0,2.5),(-51.,1.5),(-49.,.62),(-47.2,.0))],UP),'bruch',dens=6,surf='concrete')   # Schutt läuft zu beiden Seiten flach aus: Kutsche und Board kommen quer hinüber
# Innenbrüstung: Eisengeländer, an Übergängen offen
for a,b in(((46.,HZ1),(TGO[1]+3.4,HZ1)),((TGO[0]-3.4,HZ1),(R1T[1],HZ1)),((R1T[0],HZ1),(-46.,HZ1)),((-56.8,HZ0),(BRE[0],HZ0)),((BRE[1],HZ0),(46.,HZ0)),((HX0,-52.8),(HX0,WGZ[0])),((HX0,WGZ[1]),(HX0,-8.)),((HX0,-2.),(HX0,42.)),((HX1,-42.),(HX1,HB_[0])),((HX1,HB_[1]),(HX1,R2T[0])),((HX1,R2T[1]),(HX1,42.))): gel(a,b,GY,'Wehrgang-Geländer',2.8)
bruest((TGO[0]-3.4,HZ1),(TGO[1]+3.4,HZ1),(0,-1),GY,'Torbalkon',t=.4,h=.62)
# Auffahrten
auf((-20.,0,51.),(-37.,GY,51.),3.6,'Südrampe','pflast',0,(-1,),.6); deckk(R1T[0],R1T[1],49.2,HZ1,GY,'pflast'); gel((R1T[0],49.2),(R1T[1],49.2),GY,'Südrampe'); gel((R1T[0],49.2),(R1T[0],HZ1),GY,'Südrampe'); saeule(-40.4,49.8,0,GY-.35,.4)
auf((55.,0,20.),(55.,GY,3.),3.6,'Ostrampe','pflast',0,(-1,),.6); deckk(53.2,HX1,R2T[0],R2T[1],GY,'pflast'); gel((53.2,R2T[0]),(53.2,R2T[1]),GY,'Ostrampe'); gel((53.2,R2T[0]),(HX1,R2T[0]),GY,'Ostrampe'); saeule(53.8,-.4,0,GY-.35,.4)
# Hochbrücke vom Palas zum Wehrgang
K.slab(ex1,HX1,HB_[0],HB_[1],GY,'pflast','bruch',th=.6,edge='quader',dens=7,ud=4)
for z,s in((HB_[0],1),(HB_[1],-1)): x_=ex1 if s>0 else 28.; L.box(x_,HX1,GY,GY+.62,min(z,z+s*.4),max(z,z+s*.4),'quader',skip='b',dens=6); [L.rail('Hochbrücke',[(a,GY+.66,z+s*.2) for a in(x0,x1)],'ledge',group='Hochbr%.0f%.0f'%(z,x0)) for x0,x1 in((x_+.3,40.),(41.5,56.6))]
# Außentreppe von der Hochbrücke hinauf zur Dachterrasse
ATR=((26.25,GY,-7.9),(26.25,RY,7.2)); K.ramp(*ATR,3.2,'pflast',b=.7,base=None,side='quader',und='bruch',dens=9); ramprail(*ATR,3.2,.7,'Außentreppe',.95,'eisen',.04,(1,)); deckk(ex1-.02,27.85,7.2,ez1,RY,'pflast','bruch'); gel((27.75,7.2),(27.75,ez1),RY,'Außentreppe'); gel((ex1,ez1-.05),(27.75,ez1-.05),RY,'Außentreppe')
for z in(-1.5,4.6): y=GY+(RY-GY)*(z+7.9)/15.1; L.beam((ex1,y-2.2,z),(27.4,y-.5,z),.3,.3,'eiche',dens=4)
for z in(HB_[0]-.35,HB_[1]-.55): L.box(37.3,38.7,0,GY-.02,z,z+.9,'bruch',skip='b',dens=4.5)   # schlanke Doppelpfeiler: der Weg zum Osttor bleibt frei
L.box(45.5,47.5,0,GY-.6,HB_[0]+.2,HB_[1]-.2,'bruch',skip='tb',dens=4.5)
for x0,x1 in((ex1,37.),(39.,45.5),(47.5,57.)):   # Bögen unter der Brücke
    n=11; m=(x0+x1)/2; w=(x1-x0)/2; hb=min(2.6,w*.7)
    for z,s in((HB_[0],-1),(HB_[1],1)): L.patch(orient([[(m+w*u,GY-.6-hb*(1-math.sqrt(max(0,1-u*u))),z),(m+w*u,GY-.58,z)] for u in np.linspace(-1,1,n)],lambda p:(0,0,s)),'bruch',dens=5)
    L.patch(orient([[(m+w*u,GY-.6-hb*(1-math.sqrt(max(0,1-u*u))),z) for z in HB_] for u in np.linspace(-1,1,n)],DN),'bruch',dens=4)
kicker((44.4,GY,-10.),(1,0),2.6,2.6,.7,'pflast','quader')
# ---------- Bastionen (Oberkante 7 m)
def bast(b,kant,hs=()):
    x0,x1,z0,z1=b; K.floor(x0,x1,z0,z1,GY,'pflast',hs,dens=6.5,split=13)
    if x0>0: K.wall((x0,z0),(x0,z1),0,GY,(-1,0),'bruch',dens=5)
    else: K.wall((x1,z0),(x1,z1),0,GY,(1,0),'bruch',dens=5)
    if z0>0: K.wall((x0,z0),(x1,z0),0,GY,(0,-1),'bruch',dens=5)
    else: K.wall((x0,z1),(x1,z1),0,GY,(0,1),'bruch',dens=5)
NOR=(49.9,53.1,-49.6,-45.4); rn,hn=2.4,2.2; en=rn*math.sin(math.acos(1-hn/rn)); NOL=(NOR[0]-en,NOR[1]+en,NOR[2]-en,NOR[3]+en)
bast(BA_NO,'sw',[NOL]); wanne(*NOR,GY-hn,rn,hn,'glatt','Taufbecken',dens=9,fuell='pflast',cop='eisen'); gel((46.,-53.),(46.,-42.),GY,'Bastion Nord'); gel((46.,-42.),(57.,-42.),GY,'Bastion Nord')
bast(BA_SO,'nw'); L.quarter((47.4,GY,46.4),(56.,GY,46.4),(0,0,-1),2.4,1.7,1.,'glatt',name='Bastions-Pipe',dmat='eiche',side_mat='bruch',dens=9,back=True); L.quarter((47.4,GY,49.6),(56.,GY,49.6),(0,0,1),2.4,1.7,1.,'glatt',name='Bastions-Pipe',dmat='eiche',side_mat='bruch',dens=9,back=True); gel((46.,42.),(46.,53.),GY,'Bastion Süd')
bast(BA_SW,'ne'); gel((-46.,42.),(-46.,53.),GY,'Bastion West'); gel((-57.,42.),(-46.,42.),GY,'Bastion West')
KAN=(-51.5,GY,47.5); lathe((KAN[0],GY,KAN[2]),[(2.3,0),(2.2,.18),(.01,.18)],'eiche',lambda p:(p[0]-KAN[0],1,p[2]-KAN[2]),seg=24,parts=4,dens=7)   # Drehkranz der Kanone
# ---------- Torhaus im Süden: Durchfahrt mit Fallgitter, darüber der Wehrgang
q=HZ1+2.8; tor2('x',TGO[0],TGO[1],HZ1,q,0,TGO[3],boden='kopf'); spitz('x',TGO[0],TGO[1],TGO[3],[(HZ1,-1)],r=.24); K.wall((TGO[0],q),(TGO[1],q),0,TGO[3],(0,-1),'torholz',dens=6)
for x in np.linspace(TGO[0]+.35,TGO[1]-.35,9): L.box(x-.05,x+.05,.1,TGO[3],HZ1+1.5,HZ1+1.6,'eisen',skip='tb',dens=4)
for y in np.linspace(.9,5.,6): L.box(TGO[0],TGO[1],y-.05,y+.05,HZ1+1.48,HZ1+1.62,'eisen',skip='we',dens=4)
L.col.append(('concrete',np.array([[[TGO[0],0,HZ1+1.45],[TGO[1],0,HZ1+1.45],[TGO[1],6,HZ1+1.45]],[[TGO[0],0,HZ1+1.45],[TGO[1],6,HZ1+1.45],[TGO[0],6,HZ1+1.45]]])))
def turmchen(x,z,r,y0,y1,yd,mat='bruch',seg=18):   # runder Wehrturm außen an der Mauer, mit Kegeldach
    lathe((x,0,z),[(r*1.08,y0),(r,y0+6.),(r,y1-1.),(r*1.16,y1-.4),(r*1.16,y1)],mat,lambda p:(p[0]-x,0,p[2]-z),seg=seg,parts=3,dens=4); lathe((x,0,z),[(r*1.42,y1-.1),(r*.85,y1+(yd-y1)*.42),(.03,yd)],'schiefer',lambda p:(p[0]-x,1.5,p[2]-z),seg=seg,parts=3,dens=5); lathe((x,0,z),[(r*1.42,y1-.1),(r*1.,y1+.1)],'eiche',DN,seg=seg,parts=3,dens=3,solid=False)
    L.tube([(x,yd-.2,z),(x,yd+1.6,z)],.05,'eisen',seg=5,dens=3)
for x in(TGO[0]-3.6,TGO[1]+3.6): turmchen(x,KZ1+1.8,2.7,-9.,14.5,20.5)
for x,z in((KX0-1.4,14.),(KX1+1.4,-27.),(KX1+1.4,26.),(-22.,KZ0-1.4),(36.,KZ0-1.4),(-26.,KZ1+1.4),(33.,KZ1+1.4),(KX0-1.4,-20.)): turmchen(x,z,2.3,-9.,13.,18.5)
# ---------- Sachen auf dem Wehrgang
pult(-59.9,-58.9,20.,26.,GY,.55,'Steinbank','quader','quader',ax='z'); pult(-59.9,-58.9,-14.,-9.,GY,.55,'Steinbank','quader','quader',ax='z') ; pult(58.6,59.6,28.,34.,GY,.6,'Steinbank','quader','quader',ax='z'); pult(58.8,59.8,-32.,-26.,GY,.5,'Steinbank','quader','quader',ax='z')
pult(-12.,-5.,54.6,55.6,GY,.55,'Steinbank','quader','quader'); pult(24.,31.,54.8,55.8,GY,.65,'Steinbank','quader','quader'); pult(-34.,-28.,-55.6,-54.6,GY,.55,'Steinbank','quader','quader'); pult(-8.,-1.,-55.8,-54.8,GY,.6,'Steinbank','quader','quader')
kicker((17.4,GY,-55.2),(1,0),2.4,2.6,.8,'pflast','quader'); kicker((27.2,GY,-55.2),(-1,0),2.4,2.6,.8,'pflast','quader'); kicker((59.2,GY,14.),(0,-1),2.2,2.6,.7,'pflast','quader'); kicker((-59.2,GY,2.),(0,-1),2.2,2.6,.7,'pflast','quader') if False else None
for a,b in(((-20.,55.2),(-14.,55.2)),((-59.2,-32.),(-59.2,-26.)),((-46. if False else -20.,-55.2),(-14.,-55.2))): handrail([(a[0],GY+.7,a[1]),(b[0],GY+.7,b[1])],'Pechrinne',[((a[0]+(b[0]-a[0])*t,GY+.7,a[1]+(b[1]-a[1])*t),GY) for t in(.05,.5,.95)],r=.07,mat='eisen',group='Pech%.0f%.0f'%a)
