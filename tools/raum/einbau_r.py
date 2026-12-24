# ================= Einbauten: Labortanks, Scanner, Turbinen, Pulte, Läden, Möbel
def disc_(c,r,mat,uvs=4.,**k): lathe(c,[(r,0),(r*.5,0),(.01,0)],mat,UP,seg=40,parts=4,uvs=uvs,**k)
def saeule(x,z,y0,y1,r,mat,**k): L.tube([(x,y0,z),(x,y1,z)],r,mat,seg=12,dens=5,solid=True,**k)
def konsole(x,y,z,a,n='s_text',w=2.4):   # Pult mit schrägem Bildschirm, blickt in Richtung a (Grad um y, 0 = +z)
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); f=lambda u,v,h:(x+u*c+v*s,y+h,z-u*s+v*c); g=w/2; n_=(s,.0,c)
    K.q(f(-g,.35,0),f(g,.35,0),f(g,.35,.8),f(-g,.35,.8),(s,0,c),'weissr',dens=7); K.q(f(-g,.35,.8),f(g,.35,.8),f(g,-.05,1.),f(-g,-.05,1.),(s*.4,1,c*.4),'petrol',dens=7); K.q(f(-g,-.05,1.),f(g,-.05,1.),f(g,-.3,2.1),f(-g,-.3,2.1),(s,.2,c),'wandd0',dens=6); K.q(f(-g,-.45,0),f(g,-.45,0),f(g,-.45,2.1),f(-g,-.45,2.1),(-s,0,-c),'wandd0',dens=5); K.q(f(-g,-.3,2.1),f(g,-.3,2.1),f(g,-.45,2.1),f(-g,-.45,2.1),(0,1,0),'oranger',dens=5)
    for q in(-1,1):
        for v0,v1,h0,h1 in((-.45,.35,0,.8),(-.45,-.05,.8,1.),(-.45,-.3,1.,2.1)): K.q(f(q*g,v0,h0),f(q*g,v1,h0),f(q*g,v1 if h0==0 else(-.3 if h0==1. else -.05),h1),f(q*g,v0,h1),(q*c,0,-q*s),'weissr',dens=5)
    o=.03; k=g-.12; L.quad(f(-k,-.075+o,1.08),f(k,-.075+o,1.08),f(k,-.28+o,2.02),f(-k,-.28+o,2.02),'decal_'+n,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=8)
def sd(n,wand_,c,s,y,h,off=.03,dens=9):   # Schild an einer Wand: wand_ = Blickrichtung der Fläche (n,s,w,e), c = Ebene, s = Mitte entlang
    from PIL import Image; im=Image.open(f'decal/{n}.png'); w=h*im.size[0]/im.size[1]; g=w/2
    a,b={'s':((s-g,c+off),(s+g,c+off)),'n':((s+g,c-off),(s-g,c-off)),'e':((c+off,s+g),(c+off,s-g)),'w':((c-off,s-g),(c-off,s+g))}[wand_]; wd(n,a,b,y,h,dens)
def tankgl(x,y,z,r,h,mat='neon_t'):   # Glaszylinder mit leuchtender Füllung
    K.cyl((x,y,z),r+.12,.5,'weissr',seg=16,top='weissr',dens=6); K.cyl((x,y+h-.4,z),r+.12,.4,'weissr',seg=16,top='weissr',dens=6); K.cyl((x,y+.5,z),r,h-.9,mat,seg=16,dens=3,light=False)
TANKL=[]
# ---------- Reaktorhalle
Zn('Kern'); q=AQ
for k,w_,c in(('w_fracht','e',-q),('w_hangar','w',q),('w_labor','s',-q),('w_prom','n',q)): sd(k,w_,c,0.,6.12,.78) if False else sd(k,w_,c,-8.6 if w_ in 'es' else 8.6,4.6,.62)
for w_,c,s,n in(('e',-q,11.,'m1'),('w',q,-11.,'m2'),('s',-q,11.,'m3'),('n',q,-11.,'m4')): sd(n,w_,c,s,2.2,2.6)
for w_,c,s,n in(('e',-q,-12.,'pl4'),('w',q,12.,'pl1'),('s',-q,-12.,'pl3'),('n',q,12.,'pl2')): sd(n,w_,c,s,2.0,3.0)
sd('logo','s',-q,-9.,10.2,2.2); sd('logo','n',q,-9. if False else 9.,10.2,2.2); sd('s_karte','e',-q,8.,9.,2.2) ; sd('s_graph','w',q,-8.,9.,2.2); sd('wappen','e',-q,-9.,16.4,2.6); sd('wappen','w',q,9.,16.4,2.6)
sd('w_kernw','s',-q,7.4 if False else 0.,12.6,.7); sd('w_huelle','e',-q,-6.4,17.2,.55); sd('w_huelle','w',q,6.4,17.2,.55); sd('w_huelle','s',-q,-6.4,17.2,.55); sd('w_kuppel','n',q,6.4,17.2,.55)
sd('w_schwer','e',-q,0.,19.1,.5); sd('w_schwer','w',q,0.,19.1,.5)
konsole(-12.6,0,-18.8,0,'s_graph'); konsole(12.6,0,18.8,180,'s_text')
for i,(x,z) in enumerate(((-16.,-10.),(16.,10.),(-10.,16.),(10.,-16.))): pass
# ---------- Fracht
Zn('Fracht'); sd('g4','e',WX0,2.,8.4,2.4); sd('w_kern','w',WX1,9.6,4.6,.6); sd('m1','e',WX0,-13.4,2.4,3.6); sd('w_helm','n',WB,-32.,6.3,.6); sd('pl2','n',WB,-23.,2.2,2.8); sd('s_radar','s',-WB,-40.,GY+1.6,2.0)
for x0,x1,z0,z1,h,m in((-57.6,-53.,-15.6,-12.2,2.5,'oranger'),(-52.4,-49.,-15.6,-12.6,1.3,'petrol'),(-46.4,-42.,-15.6,-13.,2.5,'weissr')): kiste(x0,x1,z0,z1,0,h,m,'Frachtkiste','se')
for x in(-54.,-44.,-34.,-26.): L.box(x-.16,x+.16,GY,CE,-15.98,-15.7,'stahl',skip='tb',dens=4)
kiste(-57.6,-54.,-15.6,-12.6,GY,GY+1.2,'petrol','Frachtkiste','se'); kiste(-38.,-33.,-15.7,-14.,GY,GY+.6,'oranger','Frachtkiste','s')
# ---------- Hangar
Zn('Hangar'); sd('lande','s',0,0,0,.01) if False else bdr('lande',39.,0.,9.4,9.4,0.,.03,9); sd('g1','s',-WB,38.,5.2,3.0); sd('g3','n',WB,38.,5.2,3.0); sd('w_kern','e',EX0,-9.6,4.6,.6); sd('m2','e',EX0,13.,2.2,3.2) ; sd('w_helm','w',EX1,0.,10.6,.8); sd('s_orbit','e',EX0,0.,8.6,2.6)
for z in(-13.4,13.4): kiste(21.,23.2,z-1.6,z+1.6,0,1.1,'petrol','Werkbank','e')
konsole(22.,GY,0.,90,'s_radar'); saeule(24.4,-13.,0,GY-.3,.22,'stahl'); saeule(24.4,8.,0,GY-.3,.22,'stahl')
bdr('streif',EX1+.9,0.,23.,1.4,math.pi/2,.02,8)
# ---------- Labor: Tanks, Scanner, Wendeltechnik
Zn('Labor'); [(K.cyl((15.6,0,z),1.07,.5,'weissr',seg=16,top='weissr',dens=6),K.cyl((15.6,3.0,z),1.07,.4,'weissr',seg=16,top='weissr',dens=6),K.cyl((15.6,.5,z),.95,2.5,'neon_t',seg=12,vis=False,light=False,surf='metal'),TANKL.append((15.6,1.8,z))) for z in(-51.,-47.6,-44.2,-40.8)]; sd('w_alien','w',NB_,-46.,4.2,.6); sd('w_kern','n',NZ1,-9.4,4.6,.6); sd('pl2','s',NZ0,7.6,1.8,3.); sd('g2','e',-NB_,-32.,2.2,2.4); sd('w_ring','s',NZ0,0.,5.2,.6); sd('w_keller','n',NZ1,-13.4,2.8,.55)
SC=(-1.,-24.6); P_=[(SC[0]+2.6*math.cos(a),2.45+2.5*math.sin(a),SC[1]) for a in np.linspace(-math.pi/2+.62,1.5*math.pi-.62,29)]; T_a=np.gradient(np.array(P_),axis=0); L.tube(P_,.42,'weissr',seg=10,dens=8,solid=True); P2=[(SC[0]+2.17*math.cos(a),2.45+2.07*math.sin(a),SC[1]) for a in np.linspace(-math.pi/2+.7,1.5*math.pi-.7,29)]; L.tube(P2,.06,'neon_t',seg=6,solid=False,light=False)
L.box(SC[0]-2.4,SC[0]+2.4,0,.012,SC[1]-.7,SC[1]+.7,'petrol',skip='b',dens=7,solid=False); sd('w_scan','s',SC[1]+.44,SC[0],5.35,.5,dens=8) if False else None
konsole(5.6,0,-24.,180,'s_graph'); konsole(-8.4,0,-51.6,40,'s_text'); kiste(6.6,9.,-52.8,-49.,0,1.,'petrol','Laborschrank','sw')
ZF_=(3.4,GY,-46.); disc_((ZF_[0],GY+.01,ZF_[2]),5.6,'wandd0',dens=6,solid=False); sd('w_lift','e',-NB_,-30.,GY+2.,.55); sd('g3','s',NZ0,-8.,GY+2.4,2.4); sd('s_radar','w',NB_,-46.,GY+2.,2.4); sd('s_orbit','s',NZ0,8.,GY+2.4,2.4)
for z in(-52.,-49.): tankgl(16.2,GY,z,.8,3.,'neon_t' if z<-50 else 'neon_o')
# ---------- Promenade
Zn('Prom'); sd('logo','s',SZ0,-9. if False else -12.2,8.2,1.9); sd('w_kern','s',SZ0,-9.4,4.6,.6); sd('w_mensa','n',SZ1,-9.,3.2,.7); sd('w_ring','n',SZ1,0.,5.2,.6); sd('w_post','w',NB_,27.4,2.2,.6); sd('w_kuppel','n',SZ1,8.6,GY+3.2,.6); sd('g2','n',SZ1,-9.,GY+2.2,2.6); sd('pl1','e',-NB_,48.,2.,3.); sd('pl3','w',NB_,40.6,2.,3.); sd('pl4','w',NB_,49.,GY+1.4,3.); sd('s_karte','s',SZ0,9.6,3.4,1.9); sd('m4','e',-NB_,46.,GY+1.6,3.4)
def laden(x0,x1,z,n,m1,m2):   # Ladenfront vor der Rückwand
    s=1 if n[1]>0 else -1; d=1.5; lo,hi=sorted((z,z+s*d)); L.box(x0,x1,0,.95,lo,hi,m1,skip='b',dens=8); L.rail('Ladentheke',[(x0,.97,z+s*d),(x1,.97,z+s*d)],'ledge',group='Laden%.0f'%x0); L.beam((x0,.95,z+s*d),(x1,.95,z+s*d),.05,.05,'steel',solid=False,dens=5); L.box(x0,x1,3.1,3.5,lo,hi+(.0 if s>0 else 0),m2,dens=7)
    for x in(x0+.12,x1-.12): L.box(x-.1,x+.1,.95,3.1,*sorted((z+s*(d-.2),z+s*d)),m2,skip='tb',dens=5)
laden(-16.,-6.,SZ1,(0,-1),'petrol','oranger'); laden(7.,16.,SZ1,(0,-1),'oranger','petrol')
PLAN=[((-12.,11.2,30.),1.1,'oranger'),((-6.,12.,37.),.7,'petrol'),((0.,11.4,25.),.85,'folie'),((3.,12.2,38.),.5,'weissr'),((-1.,11.6,32.),1.5,'folie')]
for (x,y,z),r,m in PLAN:   # Planetenmobile
    lathe((x,y,z),[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(-1.5,1.5,13)],m,lambda p,x=x,y=y,z=z:(p[0]-x,p[1]-y,p[2]-z),seg=24,parts=4,dens=6,solid=False); L.tube([(x,y+r,z),(x,CE,z)],.015,'stahl',seg=4,dens=2)
    if r>1.2: lathe((x,y,z),[(1.9,.02),(2.7,.02)],'weissr',UP,seg=32,parts=4,dens=5,solid=False); lathe((x,y,z),[(1.9,.0),(2.7,.0)],'weissr',DN,seg=32,parts=4,dens=5,solid=False)
kiste(6.4,8.6,23.4,24.6,0,.55,'petrol','Pflanzkasten','ns'); kiste(-9.,-6.,37.4,38.6,0,.5,'oranger','Sitzbank','ns')
# ---------- Maschinendeck: Turbinen, Generatoren
Zn('Keller')
def turbine(c,ax,r,ln_,m='weissr'):   # liegender Triebwerksmantel
    c=np.array(c,float); u=np.array([1.,0,0] if ax=='x' else [0,0,1.]); v=np.array([0,1.,0]); w=np.cross(u,v); pr_=[(r*.72,0),(r,ln_*.10),(r,ln_*.55),(r*.78,ln_*.78),(r*.86,ln_)]
    P=np.array([[c+u*(l-ln_/2)+(v*math.sin(a)+w*math.cos(a))*q for q,l in pr_] for a in np.linspace(0,2*math.pi,25)])
    for i in range(0,24,6): L.patch(orient(P[i:i+7],lambda p:tuple((np.array(p)-c)*(1-abs(u)))),m,dens=6)
    for l,q in((ln_*.10,r),(ln_*.55,r)): L.tube([c+u*(l-ln_/2)+(v*math.sin(a)+w*math.cos(a))*(q+.05) for a in np.linspace(0,2*math.pi,25)[:-1]],.09,'oranger',seg=6,dens=4,closed=True)
    for l,s in((0,-1),(ln_,1)): q=pr_[0][0] if s<0 else pr_[-1][0]; L.patch(orient([[c+u*(l*.98+(.02*ln_ if s<0 else 0)-ln_/2),c+u*(l*.98+(.02*ln_ if s<0 else 0)-ln_/2)+(v*math.sin(a)+w*math.cos(a))*q] for a in np.linspace(0,2*math.pi,25)],lambda p:tuple(u*s)),'neon_o' if s>0 else 'schwarz',dens=4)
turbine((51.,BY+2.3,-40.) if False else (51.4,BY+2.1,-24.8),'z',1.9,5.6); turbine((-6.,BY+2.2,-50.6),'x',1.9,8.,'petrol'); saeule(-9.,-50.6,BY,BY+.8,.5,'stahl'); saeule(-3.,-50.6,BY,BY+.8,.5,'stahl'); saeule(51.4,-26.4,BY,BY+.8,.4,'stahl'); saeule(51.4,-23.2,BY,BY+.8,.4,'stahl')
sd('w_wind','s',-22.2,41.,BY+1.0,.7); sd('g4','s',BZ0,8.,BY+2.2,2.8); sd('g1','e',BX0,-30.,BY+3.,2.6); sd('m3','w',BX1,-52. if False else -51.,BY+1.8,2.4); sd('w_lift','n',BZ1,24.,BY+3.4,.6); sd('s_graph','n',BZ1,6.,BY+2.,2.2); sd('s_text','n',BZ1,12.,BY+2.,2.2); sd('w_keller','s',-20.4,0,0,.01) if False else None
konsole(8.,BY,-19.4,180,'s_graph'); konsole(-8.,BY,-19.4,180,'s_text')
for x in(-16.6,-14.6): saeule(x,-20.2,BY,CK,.3,'kupfer')
# ---------- Kuppel
Zn('Kuppel'); sd('g3','n',KP[2],0,0,.01) if False else sd('w_huelle','s',KP[3],-.9,RY+1.4,.4) if False else None
# ---------- Ring
Zn('Ring')
sd('w_ring2','s',-RB_,0.,FR+5.1,.55); sd('w_labor','n',RB_,45.,FR+5.1,.55); sd('g1','s',-RB_,-29.,FR+1.0,2.2); sd('s_orbit','n',RB_,-37.,FR+1.0,2.2); sd('pl2','n',RB_,14.,FR+.9,2.5) if False else None; sd('pl3','s',-RB_,47.6,FR+.8,2.6); sd('pl1','s',-RB_,-24.,FR+.8,2.6); sd('m1','n',RB_,39.6,FR+1.,2.2)
for x in np.arange(-60,62,7.5): bdr('pfeil',float(x),0.,1.0,2.0,math.pi/2,FR+.012,6) if abs(x+13.5)>8 and not 50<x<57 and not(-47<x<-37) else None
