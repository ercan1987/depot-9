# ================= Das Zimmer: Dielen, Tapete, Tür, Fenster, Fensterbank, Heizung, Fußleisten
Zn('Raum'); TUE=(-6.,14.); MH=(18.5,22.5,0.,4.4); PA=(-14.4,-9.2,0.,5.); PB=(29.4,34.6,0.,5.); FEN=(-24.,20.,21.,46.)
K.floor(-RX,RX,-RZ,RZ,0,'diele',[AST,LH,(TX0,TX1,TZ0,TZ1)],dens=5.6,split=13)
q=dict(dens=1.5,split=22)
wandl((-RX,RZ),(RX,RZ),0,CE,(0,-1),'tapete',[(a+RX,b+RX,c,d) for a,b,c,d in((*TUE,0,41.),MH,PA)],**q); wandl((-RX,-RZ),(RX,-RZ),0,CE,(0,1),'tapete',[(a+RX,b+RX,c,d) for a,b,c,d in(FEN,PB)],**q)
wandl((-RX,-RZ),(-RX,RZ),0,CE,(1,0),'tapete',**q); wandl((RX,-RZ),(RX,RZ),0,CE,(-1,0),'tapete',**q); K.floor(-RX,RX,-RZ,RZ,CE,'putz',up=False,dens=1.2,split=22)
def fussl(a,b,n):   # Fußleiste, oben grindbar
    t=.55; x0,x1=sorted((a[0],b[0]+n[0]*t)); z0,z1=sorted((a[1],b[1]+n[1]*t)); L.box(x0,x1,0,2.1,z0,z1,'leiste',skip='b',dens=4); c=[(a[0]+n[0]*t,2.1,a[1]+n[1]*t),(b[0]+n[0]*t,2.1,b[1]+n[1]*t)]; kante(c[0],c[1],'Fußleiste','leiste',.05)
for x0,x1 in((-15.2+.8 if False else -9.2,-6.6),(14.6,18.5),(22.5,24.)): fussl((x0,RZ),(x1,RZ),(0,-1))
for x0,x1 in((-36.,-24.6),(20.6,29.4),(34.6,42.)): fussl((x0,-RZ),(x1,-RZ),(0,1))
fussl((-RX,14.6),(-RX,41.),(1,0)); fussl((RX,8.),(RX,18.),(-1,0)); fussl((-RX,-46.),(-RX,13.),(1,0)); fussl((RX,-27.),(RX,7.),(-1,0))
# Tür: zwei Füllungen, Klinke, warmer Lichtspalt
x0,x1=TUE; zt=RZ+.5; K.wall((x0,zt),(x1,zt),.7,41.,(0,-1),'leiste',dens=2.2); K.wall((x0,zt+.6),(x1,zt+.6),0,.7,(0,-1),'neon_tuer',dens=1,light=False); K.floor(x0,x1,RZ,zt+.6,0,'diele',dens=4)
for x,s in((x0,1),(x1,-1)): K.wall((x,RZ),(x,zt+.6),0,41.,(s,0),'leiste',dens=2)
for y0,y1 in((3.4,17.),(22.,38.)):
    for a,b,c,d in((x0+3,x1-3,y0,y0+.5),(x0+3,x1-3,y1-.5,y1),(x0+3,x0+3.5,y0,y1),(x1-3.5,x1-3,y0,y1)): L.box(a,b,c,d,zt-.3,zt,'leiste',skip='s',dens=2)
for a,b,c,d in((x0-1.8,x0,0,42.8),(x1,x1+1.8,0,42.8),(x0,x1,41.,42.8)): L.box(a,b,c,d,RZ-.45,RZ,'leiste',skip='sb',dens=2.5)
L.tube([(11.6,20.4,zt),(11.6,20.4,zt-2.),(7.6,20.2,zt-2.)],.42,'stahl',seg=10,dens=4,solid=True); L.box(10.7,12.5,16.6,22.4,zt-.2,zt,'stahl',skip='s',dens=3); L.rail('Türklinke',[(11.4,20.85,zt-2.),(7.7,20.65,zt-2.)],'metal')
# Fenster: Laibung, Rahmen, Sprossen, Vorhänge
a,b,c,d=FEN; zw=-RZ-1.6
for x,s in((a,1),(b,-1)): K.wall((x,zw),(x,-RZ),c,d,(s,0),'leiste',dens=2)
K.floor(a,b,zw,-RZ,c,'leiste',dens=2); K.floor(a,b,zw,-RZ,d,'leiste',up=False,dens=2)
for e,f,g,h in((a,b,c,c+1.),(a,b,d-1.,d),(a,a+1.,c,d),(b-1.,b,c,d),((a+b)/2-.7,(a+b)/2+.7,c,d),(a,b,36.2,37.)): L.box(e,f,g,h,zw-.5,zw+.1,'leiste',dens=2)
for e,f,g,h in((a-1.4,a,c-1.,d+1.4),(b,b+1.4,c-1.,d+1.4),(a,b,d,d+1.4)): L.box(e,f,g,h,-RZ,-RZ+.4,'leiste',skip='n',dens=2)
L.tube([(-33.,48.4,-52.6),(29.,48.4,-52.6)],.4,'gelb',seg=10,dens=3,solid=True); L.rail('Gardinenstange',[(-32.,48.85,-52.6),(28.,48.85,-52.6)],'metal')
for s,e in((-32.,-24.6),(20.6,28.)):
    U=np.linspace(s,e,33); w=lambda u:-52.4+.75*math.sin((u-s)*2.55); P=[[(u,48.,w(u)),(u,34.,w(u)),(u,19.6 if s<0 else 19.6,w(u)*1.0)] for u in U]; L.patch(orient(P,lambda p:(0,0,1)),'vorhang' if False else 'tuerk',dens=3,surf='asphalt'); L.patch(orient(P,lambda p:(0,0,-1)),'tuerk',dens=1.5,solid=False)
# Fensterbank mit Kante
K.slab(FX0,FX1,-RZ,FZ0,SY,'leiste','leiste',th=.9,edge='leiste',dens=6,ud=3); kante((FX0,SY,FZ0),(FX1,SY,FZ0),'Fensterbank','leiste',.06)
for x in(-26.,22.): L.box(x-.5,x+.5,9.,SY-.9,-RZ,-47.,'leiste',skip='nt',dens=3)
# Heizung: Rippen, klingen wie eine Orgel
HZR=[]
for i in range(19):
    x=-22.5+i*2.25; HZR.append([round(x,2),9.,-50.4]); L.box(x-.72,x+.72,2.6,15.4,-52.6,-50.4,'weiss',skip='n',dens=3)
for y in(3.4,14.6): L.box(-23.6,19.4,y-.5,y+.5,-52.2,-50.9,'weiss',skip='n',dens=2)
L.tube([(19.4,3.4,-51.6),(23.,3.4,-51.6),(23.,0,-51.6)],.45,'weiss',seg=8,dens=3,solid=True); L.rail('Heizungsrohr',[(19.6,3.9,-51.6),(22.8,3.9,-51.6)],'metal')
# Papierlampe an der Decke
ell((0.,43.,6.),(5.2,4.7,5.2),'papier',seg=24,rows=9,dens=3); L.tube([(0,47.6,6.),(0,CE,6.)],.12,'weiss',seg=6,dens=2)
