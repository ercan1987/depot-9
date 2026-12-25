# ================= Nordflügel: unten Ahnengalerie mit dem großen Spiegel, oben Hexenküche
Zn('Nord'); HR=(-6.4,11.2,-33.6,-30.)   # Durchbruch zum Dach
RT_=((10.6,GY,-31.8),(-5.6,RY,-31.8))
for y0,y1,mu,mo in((0,GY-.35,'taefer','samt'),(GY,CE,'quader','putz')):
    f=lambda hs:[(p,q,r,s) for p,q,r,s in hs if r<y1 and s>y0]
    for a,b,n,hs in(((SX0,IZ0),(SX1,IZ0),(0,1),[(AX-2.6-SX0,AX+2.6-SX0,0,4.7)]),((SX0,NZ1),(SX1,NZ1),(0,-1),[(D[0]-SX0,D[1]-SX0,D[2],D[3]) for D in(D3,D4)]),((SX0,IZ0),(SX0,NZ1),(1,0),[(D[0]-IZ0,D[1]-IZ0,D[2],D[3]) for D in(B1,B2)]),((SX1,IZ0),(SX1,NZ1),(-1,0),[])):
        u=y0+2.2; wandl(a,b,y0,u,n,mu,f([h for h in hs if h[2]<u]),dens=6,split=11.); wandl(a,b,u,y1,n,mo,f([(p,q,max(r,u),s) for p,q,r,s in hs if s>u]),dens=5,split=11.)
K.floor(SX0,SX1,IZ0,NZ1,0,'schach',[LH],dens=8,split=12); deckk(SX0,SX1,IZ0,NZ1,GY,'gruftb','taefer',[LH],dens=8); K.floor(SX0,SX1,IZ0,NZ1,CE,'eiche',[LH,HR],up=False,dens=3.5,split=14); lochrand(HR,CE,RY,'eiche')
spiegelr('ahnen',AX,0,IZ0,1,5.2,4.7); nische(AX,0,IZ0,1,5.2,4.7,.55)
K.ramp(*RT_,3.4,'diele',b=.45,base=None,side='eiche',und='eiche',dens=9); ramprail(*RT_,3.4,.45,'Dachtreppe',.95,'eisen',.04,(-1,1))
# Ahnengalerie: Vitrinen, Seile, Läufer
K.floor(-6.6,20.4 if False else 14.6,-27.6,-24.4,.012,'teppich',dens=8,solid=False)
for x0,x1,z in((-5.6,.4,-22.),(3.4,9.4,-22.)): pult(x0,x1,z-.55,z+.55,0,.75,'Vitrine','taefer','eiche')
for x0,x1,z in((-5.8,2.6,-30.6),(14.,19.,-30.6)): p=[(x0,.85,z),(x1,.85,z)]; handrail(p,'Kordel',[((x,.85,z),0) for x in np.linspace(x0,x1,4)],r=.045,mat='gold',group='Kordel%.0f'%x0)
for x,z in((-3.,-26.),(20.4,-26.),(12.4,-20.2)): pass
# Hexenküche: Labortische, Podest des Apparats
for x0,x1,z in((-5.,2.,-22.6),(6.,12.,-22.6)): pult(x0,x1,z-.6,z+.6,GY,.8,'Labortisch','quader','eiche')
APP=(17.6,GY,-24.6); L.box(14.6,20.6,GY,GY+.45,-27.,-22.2,'quader',skip='b',top='gruftb',dens=8)
for a,b in(((14.6,-22.2),(20.6,-22.2)),((14.6,-27.),(20.6,-27.))): kante((a[0],GY+.45,a[1]),(b[0],GY+.45,b[1]),'Apparat-Podest')
K.ramp((12.4,GY,-24.6),(14.6,GY+.45,-24.6),3.,'eiche',b=.3,base=GY,side='quader',dens=9)
