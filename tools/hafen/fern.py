# ================= Hinterland: Vorfeld, Lagerhäuser, Tanks, Containerreihen und zwei Kräne hinter der Mauer (nur Kulisse)
Zn('Fern'); FK=dict(solid=False)
def feld(x0,x1,z0,z1,mat='weg',y=-.06,d=1.): K.floor(x0,x1,z0,z1,y,mat,dens=d,split=40,solid=False)
feld(-150.,150.,-150.,KZ0-.6); feld(-150.,KX0-.6,KZ0-.6,-34.)
def halle(x0,x1,z0,z1,h,mat='backstein',dach='roof',saw=0):
    for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x0,z1),(x1,z1),(0,1)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): K.wall(a,b,-.1,h,n,mat,dens=1.4,split=30,solid=False)
    K.floor(x0,x1,z0,z1,h,dach,dens=1.4,split=30,solid=False)
    for i in range(saw):
        a,b=x0+(x1-x0)*i/saw,x0+(x1-x0)*(i+1)/saw; K.q((a,h,z0),(a,h,z1),(a,h+2.6,z1),(a,h+2.6,z0),(-1,0,0),'grau',dens=1.4,solid=False); K.q((a,h+2.6,z0),(a,h+2.6,z1),(b,h,z1),(b,h,z0),(1,1,0),dach,dens=1.4,solid=False)
        for z,nn in((z0,-1),(z1,1)): K.q((a,h,z),(b,h,z),(a,h+2.6,z),(a,h+2.6,z),(0,0,nn),mat,dens=1.4,solid=False)
halle(-60.,-22.,-86.,-62.,9.,saw=4); halle(-8.,20.,-92.,-70.,12.); halle(34.,70.,-84.,-62.,8.,saw=3); halle(-110.,-74.,-80.,-50.,10.,'dweiss'); halle(84.,120.,-96.,-66.,11.,'dweiss')
for x,z in((-104.,-108.),(-88.,-104.),(-96.,-122.)): lathe((x,0,z),[(7.,-.1),(7.,8.),(.05,9.2)],'dweiss',lambda p,x=x,z=z:(p[0]-x,.6,p[2]-z),seg=24,parts=2,dens=1.2,solid=False)
for i in range(16):
    x=-52+(i%8)*13.4; z=-104.-(i//8)*6; k=1+int(rng.integers(0,4)); L.box(x,x+12.2,-.05,k*2.6,z,z+2.5,CO_[int(rng.integers(0,7))],skip='b',dens=1.2,solid=False)
for cx in(26.,58.):   # Portalkräne in der Ferne
    for x in(cx-6,cx+6):
        for z in(-128.,-114.): L.box(x-.6,x+.6,0,26.,z-.6,z+.6,'hblau',skip='b',dens=1.,solid=False)
    for z in(-128.,-114.): L.box(cx-6.6,cx+6.6,24.6,26.,z-.6,z+.6,'hblau',dens=1.,solid=False)
    for x in(cx-3,cx+3): L.box(x-.7,x+.7,26.,27.4,-146.,-88.,'hblau',dens=1.,solid=False)
    L.beam((cx,27.4,-120.),(cx,38.,-116.),.8,.8,'hblau',dens=1.,solid=False); [L.tube([(cx,37.6,-116.),(cx,27.4,z)],.12,'schwarz',seg=5,dens=1) for z in(-144.,-92.)]
