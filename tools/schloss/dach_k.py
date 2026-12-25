# ================= Dächer auf 15 m: Dachterrasse über dem Saal, Dachstuhl über der Bibliothek, First als Schiene
Zn('Dach'); AT0,AT1=IZ0-WD,4.; AXM=(LX0+LX1)/2-.0; FH=21.6; EV=8.9   # Traufe ±8.9 um die Mitte
K.floor(SX0-.5,ex1,ez0,ez1,RY,'pflast',[LOCH,HR,(TX0-.0,ex1,ez0,TZ1+.0)],dens=6.5,split=13); K.floor(ex0,SX0-.5,AT1,ez1,RY,'pflast',dens=6.5,split=13)
# Satteldach: zwei Schrägen, Giebel im Norden und Süden
xl,xr=AXM-EV,AXM+EV
for s,x in((-1,xl),(1,xr)):
    n=4
    for i in range(n): z0,z1=AT0+(AT1-AT0)*i/n,AT0+(AT1-AT0)*(i+1)/n; K.q((x,RY+.02,z0),(x,RY+.02,z1),(AXM,FH,z1),(AXM,FH,z0),(s,1,0),'schiefer',dens=6,surf='ramp_concrete')
    if s<0: L.box(x-.1,x+.25,RY-.3,RY+.02,AT0,AT1,'quader',dens=4)
L.tube([(AXM,FH+.03,AT0),(AXM,FH+.03,AT1)],.12,'eisen',seg=8,dens=6,solid=True); L.rail('Dachfirst',[(AXM,FH+.15,z) for z in np.linspace(AT0+.2,AT1-.2,12)],'metal')
GT=(AXM-1.9,AXM+1.9,RY,RY+3.5)
def giebel(z,n,loch,mat='mauer'):
    U=[(xl+.3,RY),(AXM,FH-.12),(xr-.3,RY)]
    def h(x): return RY+(FH-.12-RY)*(1-abs(x-AXM)/(EV-.3))
    X_=[xl+.3,-20.,GT[0],AXM,GT[1],-12.,xr-.3] if loch else [xl+.3,-20.,AXM,-12.,xr-.3]
    for a,b in zip(X_[:-1],X_[1:]):
        lo=GT[3] if loch and GT[0]-.01<=a and b<=GT[1]+.01 else RY; L.patch(orient([[(a,lo,z),(a,max(h(a),lo),z)],[(b,lo,z),(b,max(h(b),lo),z)]],lambda p:(0,0,n)),mat,dens=5)
giebel(AT1,1,True); giebel(AT0,-1,False); fenster('n',AT0,AXM,16.6,1.6,3.,n=3); fenster('s',AT1,AXM,18.9 if False else 18.75,1.1,1.5,n=2)
Zn('Stuhl'); K.floor(LX0,LX1,IZ0,AT1-.4,RY,'diele',dens=7,split=12)
for s,x in((-1,LX0+.2),(1,LX1-.2)): K.q((x,RY+.3,IZ0),(x,RY+.3,AT1-.4),(AXM,FH-.35,AT1-.4),(AXM,FH-.35,IZ0),(-s,-1,0),'diele',dens=5); K.wall((x,IZ0),(x,AT1-.4),RY,RY+.32,(-s,0),'eiche',dens=4)
giebel_i=lambda z,n,loch:giebel(z,n,loch,'putz'); giebel_i(IZ0+.02,1,False); giebel_i(AT1-.4,-1,True); tor2('x',GT[0],GT[1],AT1-.4,AT1,RY,GT[3],'eiche','diele')
for z in np.arange(IZ0+3.,AT1-2.,4.6):   # Dachbinder: Kehlbalken (grindbar), Pfosten
    xk=(FH-.35-RY-2.9)/(FH-.35-RY-.3)*(8.-.2) if False else 4.6; 
    for s in(-1,1): L.beam((AXM+s*7.7,RY+.35,z),(AXM,FH-.45,z),.24,.3,'eiche',dens=4,solid=False)
    L.beam((AXM-4.1,RY+3.0,z),(AXM+4.1,RY+3.0,z),.22,.26,'eiche',dens=5,caps=True); L.rail('Kehlbalken',[(AXM-3.6,RY+3.15,z),(AXM+3.6,RY+3.15,z)],'ledge',group='Kehl%.0f'%z)
L.box(-20.6,-19.8,RY,RY+.5,-28.,-20.,'eiche',skip='b',dens=7); [kante((x,RY+.5,-28.),(x,RY+.5,-20.),'Dachbodenbalken') for x in(-20.6,-19.8)]
L.box(-12.2,-11.4,RY,RY+.45,-14.,-5.,'eiche',skip='b',dens=7); [kante((x,RY+.45,-14.),(x,RY+.45,-5.),'Dachbodenbalken') for x in(-12.2,-11.4)]
kicker((AXM,RY,-15.6),(0,-1),2.6,2.4,.7,'diele','eiche')
# Brüstungen der Terrasse
Zn('Dach'); S1=ez1
zinnen((ex0,S1),(-15.,S1),(0,1),RY); bruest((-15.,S1),(-4.,S1),(0,1),RY,'Brüstung Süd'); zinnen((-4.,S1),(4.,S1),(0,1),RY); bruest((4.,S1),(12.4,S1),(0,1),RY,'Brüstung Süd'); zinnen((12.4,S1),(ex1,S1),(0,1),RY)
zinnen((ex0,AT1),(ex0,ez1),(-1,0),RY); zinnen((ex1,TZ1+.4),(ex1,-1.),(1,0),RY); bruest((ex1,-1.),(ex1,ez1-3.8),(1,0),RY,'Brüstung Ost')
zinnen((SX0-.2,ez0),(TX0,ez0),(0,-1),RY)
# Skaten auf der Terrasse: Quarter vor dem Satteldach geht nicht (Schräge ist die Rampe), dafür Quarter im Süden und Doppelschanze
L.quarter((13.6,RY,6.8),(20.2,RY,6.8),(0,0,1),2.6,2.3,1.,'glatt',name='Terrassen-Quarter',dmat='eiche',side_mat='mauer',dens=9,back=True)
for s,z in((-1,-1.4),(1,-14.6)):   # Rampen links und rechts vom Loch im Dach: Sprung über den Saal
    K.ramp((8.6 if False else 13.5,RY,z+(-s)*(3.4)),(13.5,RY+1.1,z-(0)),4.4,'eiche',b=.5,base=RY,side='quader',dens=9,surf='ramp_wood') if False else None
K.ramp((4.2,RY,-9.5),(9.2,RY+1.9,-9.5),4.6,'eiche',b=.5,base=RY,side='quader',dens=9,surf='ramp_wood'); K.q((9.2,RY,-11.8),(9.2,RY,-7.2),(9.2,RY+1.9,-7.2),(9.2,RY+1.9,-11.8),(1,0,0),'quader',dens=5)
K.ramp((22.8,RY,-9.5),(17.8,RY+.8,-9.5),4.6,'eiche',b=.5,base=RY,side='quader',dens=9,surf='ramp_wood'); K.q((17.8,RY,-11.8),(17.8,RY,-7.2),(17.8,RY+.8,-7.2),(17.8,RY+.8,-11.8),(-1,0,0),'quader',dens=5)
L.box(-1.,6.,RY,RY+.55,-22.6,-21.4,'quader',skip='b',dens=7); [kante((-1.,RY+.55,z),(6.,RY+.55,z),'Kaminsockel') for z in(-22.6,-21.4)]
for x,z,h in((1.,-22.,4.2),(4.,-22.,3.4)): L.box(x-.6,x+.6,RY+.55,RY+h,z-.45,z+.45,'mauer',skip='b',dens=5); L.box(x-.75,x+.75,RY+h,RY+h+.25,z-.6,z+.6,'quader',dens=5)
gel((HR[0],HR[2]+3.6),(HR[1],HR[2]+3.6),RY,'Dachluke'); gel((HR[1],HR[2]),(HR[1],HR[2]+3.6),RY,'Dachluke')
for a,b in(((10.,-13.),(17.,-13.)),((10.,-6.),(17.,-6.))): L.box(a[0],b[0],RY,RY+.22,a[1]-(.3 if a[1]<-9 else 0),a[1]+(0 if a[1]<-9 else .3),'eiche',skip='b',dens=5)
