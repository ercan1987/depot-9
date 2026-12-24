# ================= Einbauten: Kamine, Thron, Hexenkessel, Labor, Bilder, Fahnen, Schilder, Grabinschriften, Fackeln
exec(holf(open('/home/claude/raum/einbau_r.py').read(),'disc_','sd')); FAC=[]
_pw={}
def lampe(x,y,z,e=60,c=(1.,.56,.22)): LAMPL.append([round(float(x),2),round(float(y),2),round(float(z),2),e,*c])
ORA=(1.,.52,.20); GRU=(.35,1.,.32); VIO=(.62,.34,1.); KER=(1.,.62,.28)
def fackel(x,y,z,n,e=95,c=ORA,art=0):   # Wandfackel: n = Richtung in den Raum; art 1 = grüne Flamme
    q={'n':(0,-1),'s':(0,1),'w':(-1,0),'e':(1,0)}[n]; b=(x+q[0]*.34,y,z+q[1]*.34); L.tube([(x,y-.42,z),(x+q[0]*.2,y-.34,z+q[1]*.2),b],.035,'eisen',seg=5,dens=4); lathe((b[0],y,b[2]),[(.05,-.06),(.15,.10),(.17,.24)],'eisen',lambda p:(p[0]-b[0],0,p[2]-b[2]),seg=8,parts=1,dens=5,solid=False); FAC.append([round(b[0],2),round(y+.22,2),round(b[2],2),art]); lampe(b[0]+q[0]*.12,y+.52,b[2]+q[1]*.12,e,GRU if art else c)
def kerzen(x,y,z,n=3,e=26):   # Kerzengruppe auf dem Boden oder Tisch
    r=np.random.default_rng(int(abs(x*31+z*17+y)*10)); 
    for i in range(n): a=r.uniform(0,6.28); d=.0 if n==1 else .13; h=r.uniform(.12,.34); X,Z=x+d*math.cos(a+i*2.1),z+d*math.sin(a+i*2.1); L.tube([(X,y,Z),(X,y+h,Z)],.045,'putz',seg=6,dens=5); FAC.append([round(X,2),round(y+h,2),round(Z,2),2])
    lampe(x,y+.55,z,e,KER)
def pfostenl(x,z,y=0.,h=2.9,e=95,c=KER):   # Laternenpfahl aus Eisen
    L.box(x-.2,x+.2,y,y+.3,z-.2,z+.2,'quader',skip='b',dens=5); L.tube([(x,y+.3,z),(x,y+h,z)],.055,'eisen',seg=6,dens=5,solid=True)
    for dx,dz in((-1,-1),(-1,1),(1,-1),(1,1)): L.tube([(x+dx*.12,y+h,z+dz*.12),(x+dx*.17,y+h+.42,z+dz*.17)],.014,'eisen',seg=4,dens=3)
    L.box(x-.15,x+.15,y+h-.03,y+h+.02,z-.15,z+.15,'eisen',dens=4,solid=False); lathe((x,y+h+.42,z),[(.26,0),(.02,.26)],'eisen',lambda p:(p[0]-x,1,p[2]-z),seg=4,parts=1,dens=4,solid=False); L.box(x-.07,x+.07,y+h+.05,y+h+.32,z-.07,z+.07,'neon_fen',dens=4,solid=False,light=False); lampe(x,y+h-.18,z,e,c)
# ---------- Rittersaal
Zn('Saal')
def kamin(x,z,n,y=0.,w=2.6,h=2.0,ho=CE,mat='quader',glut='neon_o'):   # Kamin vor einer Wand mit Blick n (+1/-1 in z)
    q=z+n*1.0; lo,hi=min(z,q),max(z,q)
    for s in(-1,1): L.box(x+s*(w/2+.25)-.25,x+s*(w/2+.25)+.25,y,y+h,lo,hi,mat,skip='b',dens=6)
    L.box(x-w/2-.6,x+w/2+.6,y+h,y+h+.42,min(z,z+n*1.15),max(z,z+n*1.15),mat,dens=7); K.q((x-w/2-.5,y+h+.42,z+n*1.),(x+w/2+.5,y+h+.42,z+n*1.),(x+.7,y+h+2.4,z+n*.12),(x-.7,y+h+2.4,z+n*.12),(0,.3,n),mat,dens=6)
    for s in(-1,1): K.q((x+s*(w/2+.5),y+h+.42,z),(x+s*(w/2+.5),y+h+.42,z+n*1.),(x+s*.7,y+h+2.4,z+n*.12),(x+s*.7,y+h+2.4,z),(s,.3,0),mat,dens=5)
    K.wall((x-w/2,z+n*.03),(x+w/2,z+n*.03),y,y+h,(0,n),'schwarz',dens=4,solid=False); L.box(x-w/2+.3,x+w/2-.3,y,y+.16,min(z+n*.15,z+n*.8),max(z+n*.15,z+n*.8),glut,skip='b',dens=3,solid=False,light=False); [L.beam((x-.6,y+.2+.1*i,z+n*(.3+.14*i)),(x+.6,y+.26,z+n*(.55-.1*i)),.13,.13,'eiche',dens=4,solid=False,caps=True) for i in range(3)]; L.beam((x-w/2-.6,y+h+.42,z+n*1.15),(x+w/2+.6,y+h+.42,z+n*1.15),.05,.05,'gold',dens=4,solid=False)
    [FAC.append([round(x+d,2),y+.3,round(z+n*.5,2),3]) for d in(-.6,0.,.6)]; lampe(x,y+.9,z+n*.95,260,(1.,.42,.12))
kamin(-2.2,SZ0,1); TH=(8.2,.5,-17.2)
L.box(TH[0]-.7,TH[0]+.7,.5,1.05,-17.5,-16.6,'eiche',skip='b',top='samt',dens=8); L.box(TH[0]-.75,TH[0]+.75,.5,3.3,-17.8,-17.5,'eiche',skip='b',dens=8); wd('wappen',(TH[0]-.55,-17.48),(TH[0]+.55,-17.48),1.6,1.32); [L.box(TH[0]+s*.75-.1,TH[0]+s*.75+.1,1.05,1.5,-17.5,-16.7,'gold',skip='b',dens=6) for s in(-1,1)]; [lathe((TH[0]+s*.68,3.3,-17.65),[(.13,0),(.16,.12),(.01,.34)],'gold',lambda p:(p[0]-TH[0]-s*.68,.3,p[2]+17.65),seg=8,parts=1,dens=5) for s in(-1,1)]
for x in(3.4,8.2,13.0): sd('fahne%d'%(1 if x!=8.2 else 3),'s',SZ0,x,8.0,4.6)
for z in(-6.6,-1.4,3.8): sd('fahne%d'%(1+int(z>0)),'e',SX0,z,8.4,4.4)
sd('wappen','n',SZ1,12.4,9.6,2.6); sd('wappen2','n',SZ1,4.,9.6,2.6); sd('w_bib','e',SX0,-11.4,2.2,.62); sd('w_ahnen','s',SZ0,13.2,2.4,.62) if False else sd('w_ahnen','s',SZ0,21.9,2.6,.62); sd('w_dach','s',SZ0,-5.4,8.5,.55); sd('logo','n',SZ1,8.2,5.75,.62)
sd('g1','n',SZ1,19.4,2.6,2.0); sd('ahne2','n',SZ1,16.,8.6,2.6); sd('ahne5','n',SZ1,19.6,8.6,2.6)
disc_((KES[0],.2,KES[1]),1.52,'neon_g',dens=3,light=False,solid=False); lampe(KES[0],1.1,KES[1],150,GRU); lathe((KES[0],0,KES[1]),[(1.5,.26),(1.42,.14)],'eisen',lambda p:(KES[0]-p[0],1,KES[1]-p[2]),seg=18,parts=3,dens=5,solid=False)
for z in(-5.,3.2,8.4): fackel(SX0,2.9,z,'e') if z<8 else None
for x in(1.4,14.6): fackel(x,2.9,SZ1,'n')
for x in(3.6,12.8): fackel(x,2.9,SZ0,'s')
fackel(SX1,2.9,7.6,'w'); fackel(SX1,2.9,-13.6,'w'); fackel(SX1,GY+2.6,-4.6,'w'); fackel(SX1,GY+2.6,4.,'w'); fackel(1.8,GY+2.6,SZ0,'s'); fackel(18.,GY+2.6,SZ0,'s'); fackel(12.4 if False else 14.2,GY+2.6,SZ1,'n'); fackel(1.4,GY+2.6,SZ1,'n')
# ---------- Bibliothek
Zn('Bib'); kamin(-18.6,IZ0+.5,1,GY) if False else None
sd('karte','e',LX0+.5,0.,4.0,2.2); sd('w_geheim','e',LX0,-14.6 if False else -27.4,2.0,.5); sd('w_gruft','s',IZ0,-22.4 if False else -21.6,3.7,.55); sd('w_spiegel','n',IZ1,-11.4,5.95,.62); sd('ahne6','e',LX0,-31.,8.4,2.6); sd('netz1','s',IZ0,-23.1 if False else -9.2,11.6,2.3); sd('ahne3','n',IZ1,-20.,8.6,2.6); sd('ahne1','n',IZ1,-16.6,8.6,2.6); sd('g2','w',LX1,-1.6,8.6,1.7); sd('w_labor','w',LX1,-22.6,8.9,.6)
for z in(-31.4,-21.2,-15.8,1.8): fackel(LX1,2.9,z,'w')
for z in(-27.,-29.9): fackel(LX0,2.9,z,'e') if z>-28 else None
fackel(LX0,GY+3.75,-20.,'e'); fackel(LX0,GY+3.75,-6.,'e'); fackel(-15.4,2.9,IZ1,'n') if False else fackel(-14.4,3.4,IZ1,'n',70); fackel(-8.6,3.4,IZ1,'n',70); fackel(LX1,GY+2.7,-20.,'w'); fackel(LX1,GY+2.7,-30.8,'w'); fackel(LX1,GY+2.7,-5.,'w'); fackel(LX1,GY+2.7,5.,'w')
for x,z in((-19.,-1.2 if False else -20.4),(-14.,-23.6)): kerzen(x,.85 if z>-22 else 1.15,z,2,20)
# ---------- Ahnengalerie und Hexenküche
Zn('Nord')
for i,x in enumerate((-5.2,-1.4,2.4,13.8,17.2)): sd('ahne%d'%(1+i),'s',IZ0,x,1.9,2.6)
for i,x in enumerate((-5.4,-1.6,2.2,6.,9.8)): sd('ahne%d'%(6-i),'n',NZ1,x,1.9,2.6)
sd('w_ahnen','e',SX0,-21.6,2.4,.6); sd('w_lift','w',SX1,-27.8,2.2,.6); sd('w_spiegel','s',IZ0,AX,6.1,.42)
for x in(4.6,11.8): fackel(x,3.2,IZ0,'s',85) if False else None
for x in(-3.5,.3,4.1,7.9,12.6): L.beam((x,4.85,NZ1-.02),(x,4.85,NZ1-.3),.05,.05,'gold',dens=4,solid=False)
fackel(-3.3,3.0,IZ0,'s',80); fackel(.5,3.0,IZ0,'s',80); fackel(15.5,3.0,IZ0,'s',80); fackel(.3,3.0,NZ1,'n',80); fackel(7.9,3.0,NZ1,'n',80); fackel(SX1,2.9,-23.6,'w',90); fackel(SX0,2.9,-32.4,'e',80)
bdr('kreis',5.4,-26.4,5.6,5.6,0.,GY+.012,8); sd('w_dach','s',IZ0,14.4 if False else 13.2,9.4,.55); sd('w_teppich','e',SX0,-21.4 if False else -31.8,9.2,.5) if False else None; sd('netz1','s',IZ0,-6.4,11.6,2.2); sd('ahne4','n',NZ1,8.6,8.8,2.6); sd('g4','n',NZ1,14.6,9.2,1.4)
def flasche(x,y,z,k=1.,m='neon_g'): lathe((x,y,z),[(.13*k,0),(.15*k,.10*k),(.05*k,.26*k),(.05*k,.38*k),(.07*k,.40*k)],m,lambda p:(p[0]-x,.1,p[2]-z),seg=8,parts=1,dens=3,solid=False,light=False)
for i,(x,z) in enumerate(((-4.4,-22.5),(-3.4,-22.8),(-1.2,-22.4),(.9,-22.7),(6.8,-22.4),(8.1,-22.8),(9.9,-22.5),(11.3,-22.7))): flasche(x,GY+.8,z,[1.1,1.7,.9,1.4][i%4],['neon_g','neon_v','neon_o'][i%3])
for s in(-1,1):   # Spulen neben dem Tisch des Ungeheuers
    x,z=APP[0]+s*2.3,-26.4; L.tube([(x,GY+.45,z),(x,GY+3.2,z)],.13,'stahl',seg=8,dens=5,solid=True); [L.tube([(x+(.36-.04*i)*math.cos(a),GY+.9+.42*i,z+(.36-.04*i)*math.sin(a)) for a in np.linspace(0,2*math.pi,13)[:-1]],.045,'gold',seg=5,dens=4,closed=True) for i in range(5)]; lathe((x,GY+3.45,z),[(.30*math.cos(t),.30*math.sin(t)) for t in np.linspace(-1.5,1.5,9)],'stahl',lambda p:(p[0]-x,p[1]-GY-3.45,p[2]-z),seg=14,parts=2,dens=5)
SPU=[[round(APP[0]+s*2.3,2),GY+3.45,-26.4] for s in(-1,1)]
L.box(16.4,18.8,GY+.45,GY+1.25,-25.2,-23.6,'eiche',skip='b',dens=7); fackel(SX0,GY+2.6,-20.4,'e',70,art=1); fackel(3.,GY+2.7,IZ0,'s',80,art=1) if False else fackel(-3.,GY+2.7,IZ0,'s',80,art=1); fackel(12.4,GY+2.7,NZ1,'n',80,art=1); fackel(SX1,GY+2.7,-20.4,'w',85); lampe(5.4,GY+1.2,-26.4,60,GRU)
# ---------- Gruft
Zn('Gruft')
for x,z,n in((-53.98,-38.,'e'),(-53.98,-22.,'e'),(-53.98,-8.,'e'),(25.98,-20.,'w'),(25.98,-4.,'w'),(25.98,-41.,'w')): fackel(x,BY+3.,z,n,125,art=int(z in(-22.,-4.,-41.)))
for x in(-46.,-34.,-20.,-8.,6.,17.): fackel(x,BY+3.,BZ0,'s',120,art=int(x in(-34.,6.)))
for x in(-38.,-24.,-10.,4.,16.): fackel(x,BY+3.6,BZ1,'n',110,art=int(x in(-24.,16.)))
for x,z,n in((-28.28,-24.4,'e'),(-28.28,-15.8,'e'),(5.28,-9.,'w'),(5.28,.6,'w'),(-41.72,-20.,'w'),(8.,-14.72,'n'),(17.6,-14.72,'n')): fackel(x,BY+3.,z,n,115)
for x,z in((-37.,-14.),(-31.,-26.)): fackel(x,BY+3.,SK[3] if z>-20 else SK[2],'n' if z>-20 else 's',120)
fackel(BH_[0],BY+3.,2.,'e',150); fackel(BH_[1],BY+3.,-9.,'w',120,art=1); fackel(12.,BY+3.,BH_[3],'n',150); fackel(BH_[1],BY+3.,1.,'w',150); lampe(-13.,BY-.6,-5.6,70,GRU)
sd('w_beinhaus','w',BH_[0]-.7,-.6 if False else -7.7,BY+2.6,.55) if False else sd('w_beinhaus','w',BH_[0]-.7,-4.4,BY+4.1,.6); sd('w_schatz','e',SK[1]+.7,-20.4,BY+4.1,.5); sd('w_brunnen','e',BX0,9.4,BY+2.6,.7); sd('w_lift','e',BX0,0,0,.01) if False else sd('w_lift','s',BZ0,21.6,BY+3.4,.7); sd('g3','s',BZ0,-14.,BY+2.4,2.2); sd('netz2','n',BZ1,-17.,BY+3.4,2.8); sd('g1','e',SK[1]+.7,-15.6 if False else -14.6,BY+.7,1.5) if False else None
for x,z in((-43.,-40.4),(-10.2,-40.2),(-49.8,-14.2),(-33.8,-8.6),(-37.4,-14.8)): kerzen(x,BY+.66,z,3,30)
# ---------- Hof: Schilder, Grabinschriften, Fackeln, Laternen
Zn('Hof')
fackel(OT[0]-1.3,3.2,ez1,'s',150); fackel(OT[1]+1.3,3.2,ez1,'s',150); fackel(ex1,2.9,OD[0]-1.2,'e',120); fackel(ex1,2.9,OD[1]+1.2,'e',120); fackel(LN[0]-1.2,2.9,ez0,'n',120); fackel(LN[1]+1.2,2.9,ez0,'n',120); fackel(OT[0]-1.4,3.,HZ1,'n',130); fackel(OT[1]+1.4,3.,HZ1,'n',130)
for x,z,n in((HX0,16.,'e'),(HX0,-2. if False else 2.,'e'),(-28.,HZ0,'s'),(0.,HZ0,'s'),(34.,HZ0,'s'),(HX1,-6.,'w'),(HX1,24. if False else 22.4,'w'),(HX1,-37.6,'w'),(-14.,HZ1,'n'),(24.,HZ1,'n'),(38.,HZ1,'n'),(-44.6,HZ1,'n')): fackel(x,3.,z,n,125)
for x,z in((1.6,27.),(14.6,27.),(-22.,27.2),(-48.,27.6),(-45.8,-6.),(-46.2,-22.),(-24.,-52.3),(8.,-52.3),(43.6,-43.),(44.2,-12.2),(44.4,14.6),(-27.,36.8),(-46.6,24.8),(-13.,47.2),(17.2,38.)): pfostenl(x,z,e=105)
wd('logo',(AX-3.4,HZ1-.05),(AX-3.4,HZ1-.05),0,.01) if False else sd('logo','n',HZ1,AX,5.95,.86); sd('logo','s',ez1,AX,6.0,1.1); sd('w_graben','s',ez1,1.2,1.8,.66); sd('w_bib','n',ez0,-12.2,1.8,.6); sd('w_wehr','e',HX0,-1.,1.8,.62); sd('w_wehr','n',HZ1,-22.,1.6,.62) if False else None
def pfahls(n,x,z,a,h=.62,y=1.5):   # Holzschild am Pfahl, blickt in Richtung a
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); from PIL import Image; im=Image.open(f'decal/{n}.png'); w=h*im.size[0]/im.size[1]/2; f=lambda u,v:(x+u*c+v*s,z-u*s+v*c); L.beam((x,0,z),(x,y+h+.1,z),.11,.11,'eiche',dens=5,caps=True); wd(n,f(-w,.09),f(w,.09),y,h,9); wd(n,f(w,-.09),f(-w,-.09),y,h,9); Q=[f(-w,.07),f(w,.07),f(w,-.07),f(-w,-.07)]
    for (p,q),m in zip(((Q[0],Q[1]),(Q[2],Q[3])),((s,c),(-s,-c))): K.q((p[0],y+.04,p[1]),(q[0],y+.04,q[1]),(q[0],y+h-.04,q[1]),(p[0],y+h-.04,p[1]),(m[0],0,m[1]),'eiche',dens=5)
pfahls('w_friedhof',-28.6 if False else -31.,26.9,0); pfahls('w_kutsche',-1.6,28.6,20); pfahls('w_kapelle',15.4,35.,-60); pfahls('w_gruft',-47.4,-1.6,30) if False else pfahls('w_gruft',-46.4,-1.2,20); pfahls('w_brunnen',-48.6,12.8,40); pfahls('w_kanone',-44.6,44.4,-60) if False else None
GI_=[(x,z) for z in(32.6,37.4) for x in(-42.,-37.6,-33.2,-24.,-19.6,-15.2)]
for i,(x,z) in enumerate(GI_): wd('grab%d'%(i%6+1),(x-.36,z+.14),(x+.36,z+.14),.28,.58,12) if i%2==0 or i%3==0 else None
sd('w_gruft','s',-2.6,-51.5,4.68,.46) if False else None; lampe(-51.5,2.6,-8.,90,GRU); lampe(-51.5,-6.,-24.,110,GRU); lampe(BRU[0],-1.6,BRU[1],80,GRU)
bdr('pfeil',-51.5,-3.4 if False else -2.8,1.6,3.2,0.,.02,8) if False else None
# ---------- Wehrgang, Türme, Dächer
Zn('Wehr')
for x,z in((-59.6,-34.),(-59.6,10.),(-59.4,36.),(59.6,-18.),(59.6,8.),(59.6,38.),(-40.,-55.6),(10.,-55.6),(42.,-55.6),(-30.,55.6),(20.,55.6),(40.,55.6),(-1.,55.8)): pfostenl(x,z,GY,2.4,85)
pfostenl(KAN[0]+3.4,KAN[2]-4.2,GY,2.4,80); sd('w_kanone','s',0,0,0,.01) if False else None
Zn('Dach')
for x,z in((-6.2,-10.),(-6.2,-24.),(1.,9.4),(-13.,9.4),(23.4,2.),(9.,-17.4)): pfostenl(x,z,RY,2.3,85)
sd('w_turm','s',TZ1+.5,14.2 if False else 22.2,RY+2.2,.62); sd('w_teppich','s',AT1,-11.2,RY+1.6,.6)
Zn('Stuhl'); [lampe(AXM,RY+4.2,z,230,KER) for z in(-28.,-14.,-1.)]; [kerzen(x,RY+.5,z,2,24) for x,z in((-20.2,-22.),(-11.8,-7.))]; sd('netz1','s',IZ0+.02,-13.4,RY+1.4,2.3); sd('g3','s',IZ0+.02,-18.4,RY+.5,1.6)
Zn('Turm'); fackel(TX0,TB+2.8,-24.,'e',110); fackel(TX1,TB+2.8,-26.,'w',110); fackel(14.,TB+2.8,TZ0,'s',110); fackel(TX0,TC+3.,-32.4,'e',120); fackel(TX1,TC+3.,-23.6,'w',120); fackel(13.6,TC+3.,TZ1,'n',110); pfostenl(12.8,-33.2,TY,2.2,80); pfostenl(23.4,-23.,TY,2.2,80); sd('w_lift','n',TZ1,22.,TB+2.4,.55); sd('karte','w',TX1,-29.4 if False else -25.,TB+.0+1.2,.01) if False else None
# ---------- Kapelle
Zn('Kapelle'); [fackel(x,yD+2.4,kz0,'s',100) for x in(24.,38.8)]; [fackel(x,yD+2.4,kz1,'n',100) for x in(27.,40.)]; [kerzen(43.0,.85 if False else 2.2,z,3,34) for z in()]; kerzen(43.,.85,kz-.8,2,30); kerzen(43.,.85,kz+.8,2,30); lampe(43.,4.6,kz,110,VIO); lampe(47.4,6.,kz,120,VIO)
# ---------- Spiegelsaal: Kronleuchter wachsen vom Boden, Bilder hängen verkehrt herum
Zn('Spiegel')
def sdk(n,wand_,c,s,y,h):   # kopfstehendes Bild
    from PIL import Image; im=Image.open(f'decal/{n}.png'); w=h*im.size[0]/im.size[1]; g=w/2; o=.03; a,b={'s':((s-g,c+o),(s+g,c+o)),'n':((s+g,c-o),(s-g,c-o))}[wand_]; L.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),'decal_'+n,uv=np.array([[(1,1),(1,0)],[(0,1),(0,0)]],float),solid=False,dens=10)
for i,x in enumerate((-11.2,-2.,2.)): sdk('ahne%d'%(1+i),'n',PZ,x,PT_-5.2,2.7)
for i,x in enumerate((1.6,6.8,11.4)): sdk('ahne%d'%(4+i),'s',-PZ,x,PT_-5.2,2.7)
sdk('uhr','s',-PZ,-2.6,PT_-5.2,2.7); sdk('wappen','n',PZ,14.6,PT_-5.,2.6)
for s in(-1,1): K.wall((s*(PX-.03),-3.),(s*(PX-.03),3.),PT_-3.1,PT_-.1,(-s,0),'neon_o' if s<0 else 'neon_v',dens=2,solid=False,light=False); L.box(min(s*PX,s*(PX-.6)),max(s*PX,s*(PX-.6)),PT_-3.6,PT_-3.1,-3.6,3.6,'gold',dens=5); [L.box(min(s*PX,s*(PX-.6)),max(s*PX,s*(PX-.6)),PT_-3.1,PT_,q*3.3-.3,q*3.3+.3,'gold',dens=5) for q in(-1,1)]; lampe(s*(PX-1.6),PT_-1.8,0.,260,(1.,.42,.12) if s<0 else VIO)
for x,z in((-12.,-7.4),(12.,7.4),(-3.6,7.4),(3.6,-7.4)): lampe(x,PD+1.7,z,120,KER)
for x in(-10.,0.,10.): lampe(x,FR+5.6,0.,150,(.72,.60,1.))
