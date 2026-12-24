# ================= Uhrturm: Turmzimmer (15 m), Uhrwerk (24 m), Glockenplattform (34 m)
Zn('Turm'); tx0,tx1,tz0,tz1=TX0-.5,ex1,ez0,TZ1+.5; SO=(15.4,19.8); WO=(-30.2,-25.8)
def turmwand(y0,y1,OS,OW,OE,ON,innen_=True):
    for a,b,n,o,s0 in(((tx0,tz1),(tx1,tz1),(0,1),OS,tx0),((tx0,tz0),(tx0,tz1),(-1,0),OW,tz0),((tx1,tz0),(tx1,tz1),(1,0),OE,tz0),((tx0,tz0),(tx1,tz0),(0,-1),ON,tx0)): wandl(a,b,y0,y1,n,'bruch',[(p-s0,q-s0,r,s) for p,q,r,s in o],dens=5,split=13)
    for a,b,n,o,s0 in(((TX0,TZ1),(TX1,TZ1),(0,-1),OS,TX0),((TX0,TZ0),(TX0,TZ1),(1,0),OW,TZ0),((TX1,TZ0),(TX1,TZ1),(-1,0),OE,TZ0),((TX0,TZ0),(TX1,TZ0),(0,1),ON,TX0)): wandl(a,b,y0,y1,n,'quader',[(p-s0,q-s0,r,s) for p,q,r,s in o],dens=5.5,split=13)
def lai(OS,OW,OE,ON,bo='gruftb'):
    for p,q,r,s in OS: tor2('x',p,q,TZ1,tz1,r,s,boden=bo); spitz('x',p,q,s,[(TZ1,-1),(tz1,1)],y0=r)
    for p,q,r,s in ON: tor2('x',p,q,tz0,TZ0,r,s,boden=bo); spitz('x',p,q,s,[(tz0,-1),(TZ0,1)],y0=r)
    for p,q,r,s in OW: tor2('z',p,q,tx0,TX0,r,s,boden=bo); spitz('z',p,q,s,[(tx0,-1),(TX0,1)],y0=r)
    for p,q,r,s in OE: tor2('z',p,q,TX1,tx1,r,s,boden=bo); spitz('z',p,q,s,[(TX1,-1),(tx1,1)],y0=r)
A1=([(*SO,TB,TB+4.4)],[(*WO,TB,TB+4.4)],[],[]); A2=([(*SO,TC,TC+4.6)],[(*WO,TC,TC+4.6)],[(*WO,TC,TC+4.6)],[(*SO,TC,TC+4.6)])
turmwand(RY,TC,*A1); turmwand(TC,TY,*A2); lai(*A1); lai(*A2)
K.floor(TX0,TX1,TZ0,TZ1,TB,'gruftb',[LH],dens=7,split=12); K.slab(TX0,TX1,TZ0,TZ1,TC,'diele','eiche',th=.4,hs=[LH],edge='eiche',dens=8,ud=4); K.floor(TX0,TX1,TZ0,TZ1,TY-.7,'eiche',[LH],up=False,dens=3.5,split=14); K.floor(tx0,tx1,tz0,tz1,TY,'pflast',[LH],dens=7,split=13); lochrand(LH,TY-.7,TY,'eiche'); lochrand(LH,CE,RY,'eiche')
for a,b,n in(((tx0,tz1),(tx1,tz1),(0,1)),((tx0,tz0),(tx0,tz1),(-1,0)),((tx1,tz0),(tx1,tz1),(1,0)),((tx0,tz0),(tx1,tz0),(0,-1))):   # Gesimse
    for y,t in((RY+8.6,.22),(TY-.5,.34)): x0,x1=sorted((a[0],b[0]+n[0]*t)); z0,z1=sorted((a[1],b[1]+n[1]*t)); L.box(x0-(0 if n[0] else t),x1+(0 if n[0] else t),y,y+.4,z0,z1,'quader',dens=4)
    zinnen(a,b,n,TY,'bruch') if n!=(-1,0) else [zinnen((tx0,tz0),(tx0,-31.),n,TY,'bruch'),zinnen((tx0,-25.),(tx0,tz1),n,TY,'bruch')]
bruest((tx0,-31.),(tx0,-25.),(-1,0),TY,'Turmkante',h=.5)
# Zifferblätter an allen Seiten
UHR=[((SO[0]+SO[1])/2,31.,tz1+.05,0),(tx0-.05,31.,(WO[0]+WO[1])/2,270),(tx1+.05,31.,(WO[0]+WO[1])/2,90),((SO[0]+SO[1])/2,31.,tz0-.05,180)]
def blatt(c,a,r,n='uhr'):
    s,co=math.sin(math.radians(a)),math.cos(math.radians(a)); f=lambda u,v:(c[0]+u*co,c[1]+v,c[2]-u*s); L.quad(f(-r,-r),f(r,-r),f(r,r),f(-r,r),'decal_'+n,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=9)
    P=[f((r-.02)*math.cos(q),(r-.02)*math.sin(q)) for q in np.linspace(0,2*math.pi,33)[:-1]]; L.tube(P,.12,'gold',seg=6,dens=5,closed=True)
for x,y,z,a in UHR: blatt((x,y,z),a,2.0)
# Turmzimmer
pult(13.,15.,-33.4,-31.,TB,.7,'Truhe','eiche','eiche',ax='z')
# Uhrwerk: Drehscheibe im Boden, Zahnradwelle, Rohr zum Grinden
RAD=(17.4,TC,-27.6,3.4); lathe((RAD[0],TC+.02,RAD[2]),[(3.42,0),(3.8,0)],'eisen',UP,seg=32,parts=4,dens=7,solid=False)
p=[(12.6,TC+.9,-33.2),(19.2,TC+.9,-33.2)]; handrail(p,'Uhrwerkwelle',[((x,TC+.9,-33.2),TC) for x in(12.8,16.,19.)],r=.08,mat='gold')
# Glockenstuhl auf der Plattform
GLO=(17.8,TY,-28.6)
for sx in(-1,1):
    for sz in(-1,1): L.box(GLO[0]+sx*1.7-.16,GLO[0]+sx*1.7+.16,TY,TY+4.4,GLO[2]+sz*1.7-.16,GLO[2]+sz*1.7+.16,'eiche',skip='bt',dens=5)
for sx in(-1,1): L.beam((GLO[0]+sx*1.7,TY+4.4,GLO[2]-2.),(GLO[0]+sx*1.7,TY+4.4,GLO[2]+2.),.3,.3,'eiche',dens=4,caps=True)
L.beam((GLO[0]-1.9,TY+4.2,GLO[2]),(GLO[0]+1.9,TY+4.2,GLO[2]),.26,.3,'eiche',dens=4,caps=True)
pk=[(GLO[0]+a*2.5,TY+4.5,GLO[2]+b*2.5) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; sp=(GLO[0],TY+7.6,GLO[2])
for i in range(4): a,b=pk[i],pk[(i+1)%4]; m=((a[0]+b[0])/2-GLO[0],1.2,(a[2]+b[2])/2-GLO[2]); K.q(a,b,sp,sp,m,'schiefer',dens=6); K.q(a,b,(GLO[0],TY+4.5,GLO[2]),(GLO[0],TY+4.5,GLO[2]),(0,-1,0),'eiche',dens=4,solid=False)
L.tube([(sp[0],sp[1]-.1,sp[2]),(sp[0],sp[1]+1.6,sp[2])],.05,'eisen',seg=6,dens=5)
L.quarter((13.8,TY,-24.9),(20.6,TY,-24.9),(0,0,1),2.5,2.2,.15,'glatt',name='Turm-Quarter',dmat='eiche',side_mat='bruch',dens=9,back=False)
# Aufzugsgitter: Schacht durch alle Geschosse
for y0,y1 in((0,GY-.35),(GY,CE),(TB,TC-.4),(TC,TY-.7),(BY,CK)):
    for x,z in((LH[0]-.1,LH[2]-.1),(LH[0]-.1,LH[3]+.1),(LH[1]+.1,LH[3]+.1)): L.box(x-.07,x+.07,y0,y1,z-.07,z+.07,'eisen',skip='tb',dens=5)
