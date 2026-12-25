# ================= Palas: Außenmauern und Rittersaal
Zn('Hof'); OT=(5.2,11.2,0.,5.4); OD=(-12.,-8.,0.,4.6); OG=(-12.,-8.,GY,GY+3.8); LN=(-18.,-14.,0.,4.2)
o_=WD; ex0,ex1,ez0,ez1=IX0-o_,IX1+o_,IZ0-o_,IZ1+o_
wandl((ex0,ez1),(ex1,ez1),-.05,RY,(0,1),'mauer',[(OT[0]-ex0,OT[1]-ex0,0,OT[3])],dens=5,split=13)
wandl((ex1,ez0),(ex1,ez1),-.05,RY,(1,0),'mauer',[(OD[0]-ez0,OD[1]-ez0,0,OD[3]),(OG[0]-ez0,OG[1]-ez0,GY,OG[3])],dens=5,split=13)
wandl((ex0,ez0),(ex1,ez0),-.05,RY,(0,-1),'mauer',[(LN[0]-ex0,LN[1]-ex0,0,LN[3])],dens=5,split=13)
wandl((ex0,ez0),(ex0,ez1),-.05,RY,(-1,0),'mauer',dens=5,split=13)
for x in np.linspace(ex0+5,ex1-5,8):   # Strebepfeiler
    if not OT[0]-2<x<OT[1]+2: L.box(x-.5,x+.5,0,10.,ez1,ez1+.7,'quader',skip='bn',dens=4)
    if not LN[0]-1.4<x<LN[1]+1.4: L.box(x-.5,x+.5,0,10.,ez0-.7,ez0,'quader',skip='bs',dens=4)
for z in np.linspace(ez0+4,ez1-4,7):
    L.box(ex0-.7,ex0,0,10.,z-.5,z+.5,'quader',skip='be',dens=4)
for x in(-21.,-15.,-9.8 if False else -11.,-1.,17.,22.): fenster('s',ez1,x,3.2 if x<-8 else 2.6,1.7,3.6,n=1+int(abs(x))%2); fenster('s',ez1,x,9.,1.6,3.4,n=2-int(abs(x))%2)
for z in(-28.,-20.,-11.,-3.,5.): fenster('w',ex0,z,3.2,1.7,3.6,n=1); fenster('w',ex0,z,9.,1.6,3.4,n=2)
for x in(-22.,-10.,0.,8.,15.): fenster('n',ez0,x,9.,1.6,3.4,n=1); x!=8. and fenster('n',ez0,x,2.6,1.6,3.2,n=2)
for z in(-30.,-23.,-3.,): fenster('e',ex1,z,2.8,1.6,3.4,n=1)
for z in(-30.,-23.): fenster('e',ex1,z,9.,1.6,3.4,n=2)
fenster('s',ez1,AX,7.6,4.2,5.6,n=3)   # großes Fenster über dem Haupttor
# ---------- Rittersaal
Zn('Saal'); D1=(-17.4,-13.4,0.,4.4); D2=(-16.,-13.,GY,GY+3.6); D3=(15.,20.,0.,4.6); D4=(-4.,0.,GY,GY+3.6)
def innen(a,b,n,hs,y1=CE,u=2.4,mu='quader',mo='putz',split=11.):   # unten Quader, oben Putz
    wandl(a,b,0,u,n,mu,[h for h in hs if h[2]<u],dens=6,split=split); wandl(a,b,u,y1,n,mo,[(p,q,max(r,u),s) for p,q,r,s in hs if s>u],dens=5,split=split)
innen((SX0,SZ1),(SX1,SZ1),(0,-1),[(OT[0]-SX0,OT[1]-SX0,0,OT[3])]); innen((SX0,SZ0),(SX1,SZ0),(0,1),[(D3[0]-SX0,D3[1]-SX0,0,D3[3]),(D4[0]-SX0,D4[1]-SX0,D4[2],D4[3])])
innen((SX0,SZ0),(SX0,SZ1),(1,0),[(D1[0]-SZ0,D1[1]-SZ0,0,D1[3]),(D2[0]-SZ0,D2[1]-SZ0,D2[2],D2[3])]); innen((SX1,SZ0),(SX1,SZ1),(-1,0),[(OD[0]-SZ0,OD[1]-SZ0,0,OD[3]),(OG[0]-SZ0,OG[1]-SZ0,OG[2],OG[3])])
K.floor(SX0,SX1,SZ0,SZ1,0,'parkett',dens=8,split=12); K.floor(SX0,SX1,SZ0,SZ1,CE,'eiche',[LOCH],up=False,dens=3.5,split=14); lochrand(LOCH,CE,RY,'eiche')
for z in(-15.2,-4.8,-1.2,3.,7.4): L.box(SX0,SX1,CE-.6,CE,z-.22,z+.22,'eiche',skip='twe',dens=4,solid=False)
for x in(9.8,17.2): L.box(x-.2,x+.2,CE-.5,CE,LOCH[2]-.4,LOCH[3]+.4,'eiche',skip='t',dens=4,solid=False)
for i,(x,l,r) in enumerate(((11.2,2.1,.2),(13.,1.2,-.3),(15.6,2.6,.35))): L.beam((x,CE+.3,LOCH[2]-.1),(x+r,CE-.2-.25*i,LOCH[2]+l),.26,.3,'eiche',dens=4,solid=False,caps=True)   # abgebrochene Balken am Loch
# Türen: Laibungen und Spitzbögen
tor2('x',OT[0],OT[1],IZ1,ez1,0,OT[3]); spitz('x',OT[0],OT[1],OT[3],[(IZ1,-1),(ez1,1)],r=.22)
for D,s in((OD,1),(OG,1)): tor2('z',D[0],D[1],IX1,ex1,D[2],D[3]); spitz('z',D[0],D[1],D[3],[(IX1,-1),(ex1,1)],y0=D[2])
for D in(D1,D2): tor2('z',D[0],D[1],LX1,SX0,D[2],D[3]); spitz('z',D[0],D[1],D[3],[(LX1,-1),(SX0,1)],y0=D[2])
for D in(D3,D4): tor2('x',D[0],D[1],NZ1,SZ0,D[2],D[3]); spitz('x',D[0],D[1],D[3],[(NZ1,-1),(SZ0,1)],y0=D[2])
# Galerien auf 7 m: Nord, Ost, Süd; Freitreppe an der Westwand
deckk(SX0,SX1,SZ0,-14.6,GY); deckk(20.4,SX1,-14.6,SZ1,GY); deckk(0.,20.4,6.6,SZ1,GY); deckk(SX0,-4.,-14.6,-9.4,GY)
auf((-5.8,0,8.6),(-5.8,GY,-9.4),3.6,'Freitreppe','teppich',0,(1,),.5)
for a,b in(((-4.,-14.6),(1.,-14.6)),((5.,-14.6),(16.,-14.6)),((-4.,-14.6),(-4.,-9.4)),((20.4,-14.6),(20.4,-7.)),((20.4,-3.),(20.4,6.6)),((0.,6.6),(5.,6.6)),((11.4,6.6),(20.4,6.6)),((0.,6.6),(0.,SZ1))): gel(a,b,GY,'Saalgalerie')
for x,z in((-1.,-14.9),(4.,-14.9),(9.4,-14.9),(20.7,-14.9),(20.7,-1.2),(20.7,6.9),(13.8,6.9),(2.6,6.9)): saeule(x,z,0,GY-.35,.32)
# Tafeln, Podest, Quarter
def tafel(x0,x1,z,h=.82,w=1.3,nm='Rittertafel'):   # lange Holztafel mit Böcken
    L.box(x0,x1,h-.14,h,z-w/2,z+w/2,'eiche',dens=8); [kante((x0,h,z+s*w/2),(x1,h,z+s*w/2),nm) for s in(-1,1)]
    for x in np.linspace(x0+.8,x1-.8,3): L.box(x-.12,x+.12,0,h-.14,z-w*.36,z+w*.36,'eiche',skip='bt',dens=5)
tafel(-1.6,7.6,3.4); tafel(-1.6,7.6,-8.6 if False else -11.6)
L.quarter((17.3,0,-6.2),(17.3,0,5.4),(1,0,0),2.6,2.4,.25,'glatt',name='Saal-Quarter',dmat='parkett',side_mat='eiche',dens=9)
L.box(4.4,12.,0,.5,-17.9,-15.6 if False else -14.9,'quader',skip='bn',top='teppich',dens=8); kante((4.4,.5,-14.9),(12.,.5,-14.9),'Thronstufe')
K.ramp((8.2,0,-11.2) if False else (8.2,0,-12.4),(8.2,.5,-14.9),3.,'teppich',b=.3,base=0,side='quader',dens=9)
KES=(13.5,-9.5); lathe((KES[0],0,KES[1]),[(1.9,0),(1.75,.22),(1.5,.26)],'bruch',lambda p:(p[0]-KES[0],1,p[2]-KES[1]),seg=18,parts=3,dens=6)   # Feuerstelle des Hexenkessels
KRL=(7.2,3.9,-4.2); kicker((13.,0,-4.2),(-1,0),2.6,2.4,1.15,'parkett','eiche')   # Kronleuchter: hängt an der Decke, zum Mitschwingen
