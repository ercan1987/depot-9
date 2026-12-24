# ================= Rand: Studiomauer rundum, dahinter Stadt, Palmen, Hügel (Kulisse)
Zn('Fern'); MH=5.2
def mauer(a,b,n,h=MH):
    wandl(a,b,0,h,n,'ltweiss',dens=5*2.2); a=np.array(a,float);b=np.array(b,float); q=np.array(n,float)*-.35; wandl(tuple(a+q),tuple(b+q),-.1,h,(-n[0],-n[1]),'ltweiss',dens=1.5,solid=False)
    L.beam((a[0]+q[0]/2,h+.1,a[1]+q[1]/2),(b[0]+q[0]/2,h+.1,b[1]+q[1]/2),.7,.24,'frot',dens=5); m=max(1,round(math.dist(a,b)/9.)); d=(b-a)/m
    for i in range(m+1): p=a+d*i; L.box(p[0]-.35 if n[1] else min(p[0],p[0]+n[0]*.25),p[0]+.35 if n[1] else max(p[0],p[0]+n[0]*.25),0,h,p[1]-.35 if n[0] else min(p[1],p[1]+n[1]*.25),p[1]+.35 if n[0] else max(p[1],p[1]+n[1]*.25),'fblau',skip='tb',dens=5)
    L.rail('Studiomauer',[(a[0]+q[0]/2,h+.24,a[1]+q[1]/2),(b[0]+q[0]/2,h+.24,b[1]+q[1]/2)],'ledge',group='Studiomauer%.0f%.0f'%(a[0]+b[0],a[1]+b[1]))
mauer((KX0,KZ1),(24.,KZ1),(0,-1)); mauer((40.,KZ1),(KX1,KZ1),(0,-1)); mauer((KX0,KZ0),(KX0,KZ1),(1,0)); mauer((KX1,KZ0),(KX1,KZ1),(-1,0)); mauer((KX0,KZ0),(KX1,KZ0),(0,1))
# Schlagbaum-Tor: geschlossene Gitterflügel
for x0,x1 in((24.,32.),(32.,40.)):
    for y in(.3,2.2,4.2): L.beam((x0,y,KZ1),(x1,y,KZ1),.08,.1,'schwarz',dens=5)
    for i in range(int((x1-x0)/.5)+1): L.box(x0+i*.5-.025,x0+i*.5+.025,.1,4.4,KZ1-.025,KZ1+.025,'schwarz',skip='tb',dens=3,solid=False)
solid(24.,40.,0,5.,KZ1-.05,KZ1+.05,'glass')
K.floor(-260.,260.,KZ1,82.,-.03,'vorfeld',dens=.9,split=40,solid=False)
BORD=[[0,18.,KZ0-.5,130,26,.6],[0,18.,KZ1+.5,130,26,.6],[KX0-.5,18.,4.,.6,26,116],[KX1+.5,18.,4.,.6,26,116]]
def block(x0,x1,z0,z1,h,mat,dach='asphalt'):
    for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x0,z1),(x1,z1),(0,1)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): K.wall(a,b,-.1,h,n,mat,dens=1.2,split=30,solid=False)
    K.floor(x0,x1,z0,z1,h,dach,dens=1.,split=30,solid=False)
r3=np.random.default_rng(9)
for i in range(46):   # Nachbarhallen und Häuser im Ring
    a=2*math.pi*i/46+r3.uniform(-.03,.03); d=r3.uniform(92,150); x,z=d*1.12*math.cos(a),4+d*math.sin(a); w,t=r3.uniform(10,24),r3.uniform(10,20); h=r3.uniform(6,11) if d<115 else r3.uniform(9,24)
    if 58<z+t/2 and z-t/2<84: z+=(86-z+t/2) if z>=71 else 0
    if 58<z+t/2 and z-t/2<84: continue
    block(x-w/2,x+w/2,z-t/2,z+t/2,h,['ltweiss','backstein','stadt1','stadt3','stadt2'][i%5])
