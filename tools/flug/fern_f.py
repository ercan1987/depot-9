# ================= Umgebung: Zaun, verlängerte Piste, ferne Hallen, abgestellte Flugzeuge, Funkfeuer (Kulisse)
Zn('Fern'); 
for x0,x1 in((-210.,KX0),(KX1,210.)): K.floor(x0,x1,46.,KZ1,-.012,'weg',dens=1.4,split=38,solid=False)
K.floor(90.,150.,-40.,20.,-.03,'vorfeld',dens=1.,split=40,solid=False); K.floor(KX1,90.,-14.,2.,-.03,'vorfeld',dens=1.,split=40,solid=False); K.floor(-150.,-90.,-50.,10.,-.03,'vorfeld',dens=1.,split=40,solid=False); K.floor(-90.,KX0,-10.,6.,-.03,'vorfeld',dens=1.,split=40,solid=False)
def halle(x0,x1,z0,z1,h,mat='ltweiss',dach='wellblech',saw=0):
    for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x0,z1),(x1,z1),(0,1)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): K.wall(a,b,-.1,h,n,mat,dens=1.3,split=30,solid=False)
    K.floor(x0,x1,z0,z1,h,dach,dens=1.3,split=30,solid=False)
halle(-146.,-104.,-92.,-60.,12.,'alu'); halle(-92.,-70.,-86.,-66.,7.); halle(-40.,-6.,-104.,-84.,9.,'alu'); halle(20.,54.,-112.,-90.,8.); halle(96.,140.,-84.,-52.,13.,'alu'); halle(-140.,-118.,24.,34.,5.,'frot')
for x,z,r in((-160.,-20.,6.),(150.,60.,7.),(168.,-40.,6.)): lathe((x,0,z),[(r*math.sin(a),r*.9+r*math.cos(a)) for a in np.linspace(2.4,.02,8)],'fweiss',lambda p,x=x,z=z,r=r:(p[0]-x,p[1]-r*.9,p[2]-z),seg=24,parts=2,dens=1.2,solid=False)
def fjet(cx,cz,yaw,k=.8,m1='frot',m2='fblau'):
    c_,s_=math.cos(yaw),math.sin(yaw); Q=lambda x,y,z:(cx+(x*c_-z*s_)*k,y*k,cz+(x*s_+z*c_)*k); X_=[NX-.05,17.2,15.5,13.,9.,0.,-16.,-31.,-36.,-40.,HX]; A_=np.linspace(0,2*math.pi,17)
    def P(x,a): q=JP(x,a); return Q(q[0]+13.,q[1],q[2]-JZ)
    for i in range(0,16,4): L.patch(orient([[P(x,a) for x in X_] for a in A_[i:i+5]],lambda p,i=i:tuple(np.array(P(0.,A_[i+2]))-np.array(P(0.,A_[i+2]+math.pi)))),'fweiss' if i in(0,12) else m1,dens=1.2,solid=False)
    for s in(-1,1):
        q=[Q(8.,4.4,s*2.9),Q(-4.3,5.5,s*22.),Q(-9.6,5.5,s*22.),Q(-7.,4.4,s*2.9)]; K.q(*q,(0,1,0),'fgrau',dens=1.2,solid=False); K.q(*[tuple(np.array(v)-[0,.5*k,0]) for v in q],(0,-1,0),'fgrau',dens=1.,solid=False)
        q=[Q(-24.6,7.55,s*1.6),Q(-28.,7.9,s*8.2),Q(-30.4,7.9,s*8.2),Q(-30.2,7.55,s*.9)]; K.q(*q,(0,1,0),'fweiss',dens=1.2,solid=False); K.q(*q,(0,-1,0),'fgrau',dens=1.,solid=False)
        K.q(*[Q(x+13.,y,s*.2) for x,y in FQ],(-s*s_,0,s*c_),m2,dens=1.2,solid=False); ax=[Q(1.,2.2,s*9.5),Q(7.,2.2,s*9.5)]; L.tube(ax,1.5*k,m2,seg=10,dens=1.2)
    for x,z in((-2.,-2.4),(-2.,2.4),(22.,0.)): L.tube([Q(x,0,z),Q(x,3.,z)],.4*k,'schwarz',seg=6,dens=1.)
fjet(112.,-10.,math.radians(200),.85,'fweiss','frot'); fjet(-112.,-26.,math.radians(-30),.8,'fblau','frot'); fjet(-124.,10.,math.radians(-14),.62,'fweiss','fblau')
# Zaun rundum (Schrift mit Durchsicht), an Halle und Tor offen
zn=[((KX0,KZ0),(KX0,46.)),((KX1,46.),(KX1,KZ0)),((KX0,KZ1),(KX1,KZ1)),((KX1,KZ0),(KX0,KZ0))]
for a,b in zn:
    a=np.array(a);b=np.array(b); n=max(1,round(np.linalg.norm(b-a)/6.))
    n_=np.array([-(b-a)[1],(b-a)[0]])/np.linalg.norm(b-a)
    if n_@(np.array([0.,4.])-(a+b)/2)<0: n_=-n_   # zeigt nach innen
    for i in range(n):
        p=a+(b-a)*i/n; q=a+(b-a)*(i+1)/n; po=p-n_*.07; qo=q-n_*.07; wd('zaun',tuple(p),tuple(q),0,2.4,3); wd('zaun',tuple(q),tuple(p),0,2.4,2)
        L.tube([(po[0],0,po[1]),(po[0],2.62,po[1])],.055,'stahl',seg=6,dens=4,solid=False); L.tube([(po[0],2.42,po[1]),(qo[0],2.42,qo[1])],.035,'stahl',seg=5,dens=3,solid=False)
        L.box(min(po[0],qo[0])-.05,max(po[0],qo[0])+.05,0,.18,min(po[1],qo[1])-.05,max(po[1],qo[1])+.05,'concwall',skip='b',dens=3,solid=False)
        if i%4==2: m=(p+q)/2+n_*.04; e=np.array([-n_[1],n_[0]])*1.35; wd('still',tuple(m+e),tuple(m-e),1.0,1.1,8)
# Pfosten der Schiebetore an beiden Pistenenden
for x,s in((KX0,-1),(KX1,1)):
    for z in(46.,KZ1): L.box(x+s*.02,x+s*.42,0,3.3,z-.2,z+.2,'zebra',skip='b',dens=6,solid=False)
BORD=[[0,7.5,KZ0-.35,130,45,.6],[0,7.5,KZ1+.35,130,45,.6],[KX0-.35,7.5,4.,.6,45,116],[KX1+.35,7.5,4.,.6,45,116]]
BAUTEN=[[-146.,-104.,-92.,-60.,12.],[-92.,-70.,-86.,-66.,7.],[-40.,-6.,-104.,-84.,9.],[20.,54.,-112.,-90.,8.],[96.,140.,-84.,-52.,13.],[-140.,-118.,24.,34.,5.]]
