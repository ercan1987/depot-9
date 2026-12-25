# ================= Zimmerboden: Spielteppich mit Straßen, Planschbecken, Bauklotzburg, Rampen
Zn('Boden'); ty=.16
K.floor(TX0+.9,TX1-.9,TZ0+.9,TZ1-.9,ty,'teppich',dens=6.4,split=12)
for a,b,n in(((TX0,TZ0),(TX1,TZ0),(0,1)),((TX0,TZ1),(TX1,TZ1),(0,-1)),((TX0,TZ0),(TX0,TZ1),(1,0)),((TX1,TZ0),(TX1,TZ1),(-1,0))):
    f=lambda p,k,y,e:(p[0]+n[0]*k+e[0],y,p[1]+n[1]*k+e[1]); d=(np.array(b,float)-a)/np.linalg.norm(np.array(b,float)-a); K.q(f(a,0,0.,(0,0)),f(b,0,0.,(0,0)),f(b,.9,ty,-d*.9),f(a,.9,ty,d*.9),(0,1,0),'rand',dens=6)
# Straßen als aufgedruckte Bahnen: Ring mit runden Ecken
SX_,SZ_=(-22.,12.),(-14.,28.); SR,SW=6.5,5.
def strg(x0,x1,z0,z1,ax):   # gerades Stück
    n=max(1,round((x1-x0 if ax=='x' else z1-z0)/SW)); 
    for i in range(n):
        if ax=='x': l=(x1-x0)/n; bdr('strasse',x0+l*(i+.5),(z0+z1)/2,SW,l,math.pi/2,ty+.012,dens=6)
        else: l=(z1-z0)/n; bdr('strasse',(x0+x1)/2,z0+l*(i+.5),SW,l,0,ty+.012,dens=6)
for z in SZ_: strg(SX_[0]+SR,SX_[1]-SR,z-SW/2,z+SW/2,'x')
for x in SX_: strg(x-SW/2,x+SW/2,SZ_[0]+SR,SZ_[1]-SR,'z')
for x,sx in((SX_[0],-1),(SX_[1],1)):
    for z,sz in((SZ_[0],-1),(SZ_[1],1)):
        c=(x-sx*SR,z-sz*SR); w0={(1,1):0,(-1,1):90,(-1,-1):180,(1,-1):270}[(sx,sz)]; A=np.radians(np.linspace(w0,w0+90,13)); P=np.array([[(c[0]+r*math.cos(a),ty+.012,c[1]+r*math.sin(a)) for r in(SR-SW/2,SR+SW/2)] for a in A]); uv=np.array([[(0,i/4),(1,i/4)] for i in range(13)])
        if np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]<0: P=P[::-1]; uv=uv[::-1]
        L.patch(P,'decal_strasse',uv=uv%1.0001 if False else uv,solid=False,dens=6)
bdr('zebra',-5.,-14.,5.,5.,math.pi/2,ty+.02,dens=6); bdr('zebra',-22.,8.,5.,5.,0,ty+.02,dens=6); bdr('start',12.,2.,5.,5.,0,ty+.02,dens=6); bdr('teich',14.6 if False else -5.,31.6 if False else 21.6,0.01,.01,0,ty+.01,dens=1) if False else None
# Planschbecken auf Schaumstoffklötzen
BA=(-16.,6.,-2.,18.); bh=2.5; bR=2.6; bw=(-10.4,.4,3.4,12.6); be=bR*math.sin(math.acos(1-(bh-ty)/bR)); BAO=(bw[0]-be,bw[1]+be,bw[2]-be,bw[3]+be)
K.floor(*BA,bh,'nopb',[BAO],dens=7,split=11); wanne(*bw,ty,bR,bh-ty,'blau','Planschbecken',dens=9,fuell='nopb',fmat='tuerk',cop='gelb')
for a,b,n,hs in(((BA[0],BA[2]),(BA[1],BA[2]),(0,-1),[(8.,14.,0,bh)]),((BA[0],BA[3]),(BA[1],BA[3]),(0,1),[(8.,14.,0,bh)]),((BA[0],BA[2]),(BA[0],BA[3]),(-1,0),[]),((BA[1],BA[2]),(BA[1],BA[3]),(1,0),[])): wandl(a,b,ty,bh,n,'gelb',hs,dens=6)
for s,z0,z1 in((-1,-9.6,-2.),(1,25.4,18.)): K.ramp((-5.,ty,z0),(-5.,bh,z1),6.,'rot',b=.5,base=ty,side='gelb',dens=9)
for a,b in(((BA[0],BA[2]),(-8.2,BA[2])),((-1.8,BA[2]),(BA[1],BA[2])),((BA[0],BA[3]),(-8.2,BA[3])),((-1.8,BA[3]),(BA[1],BA[3])),((BA[0],BA[2]),(BA[0],BA[3])),((BA[1],BA[2]),(BA[1],BA[3]))): kante((a[0],bh,a[1]),(b[0],bh,b[1]),'Schaumstoffkante','rot',.08)
# Bauklotzburg östlich vom Teppich
klotz(20.6,24.6,9.,13.,0,7.4,'klr','Klotzturm'); klotz(30.4,34.4 if False else 33.6,9.,13.,0,7.4,'klb','Klotzturm'); klotz(20.2,34.,9.4,12.6,7.4,1.6,'klg','Torbogen','ns')
for x,s in((24.6,1),(30.4,-1)): L.patch(orient([[(x+s*2.9*(1-math.cos(t)),7.4-2.9+2.9*math.sin(t) if False else 4.5+2.9*math.sin(t),z) for z in(9.,13.)] for t in np.linspace(0,math.pi/2,8)],lambda p:(s,-1,0)),'klg',dens=5)
for z,nz in((9.,-1),(13.,1)):
    for x,s in((24.6,1),(30.4,-1)): L.patch(orient([[(x+s*2.9*(1-math.cos(t)),4.5+2.9*math.sin(t),z),(x+s*2.9*(1-math.cos(t)),7.4,z)] for t in np.linspace(0,math.pi/2,8)],lambda p:(0,0,nz)),'klg',dens=5)
kegel((22.6,9.,11.),(22.6,13.,11.),2.3,.05,'klr',seg=16); kegel((32.,9.,11.),(32.,13.,11.),1.9 if False else 2.,.05,'klr',seg=16)
kicker((24.4,0,-19.6),(0,1),4.4,4.2,1.7,'klg','klr'); klotz(22.2,26.6,-9.6,-8.4,0,1.5,'klb','Bauklotz'); L.patch(orient([[(x,1.6*(1-t),-7.2+4.4*t) for x in(22.2,26.6)] for t in np.linspace(0,1,8)],UP),'klr',dens=8,surf='ramp_wood')
for x,n in((22.2,-1),(26.6,1)): L.patch(orient([[(x,0,-7.2+4.4*t),(x,1.6*(1-t),-7.2+4.4*t)] for t in(0,.5,1)],lambda p:(n,0,0)),'klr',dens=5)
K.q((22.2,0,-7.2),(26.6,0,-7.2),(26.6,1.6,-7.2),(22.2,1.6,-7.2),(0,0,-1),'klr',dens=5)
klotz(20.4,22.,-4.,4.,0,.9,'klg','Bauklotzbalken','we'); klotz(24.6 if False else 25.4,30.4,3.6,5.,0,.8,'klr','Bauklotzbalken','ns')
# Nordosten: Quarter am Rollcontainer, Zahlenklötze
L.quarter((39.2,0,-44.6),(39.2,0,-29.),(1,0,0),2.6,2.4,.35,'lila',name='Container-Quarter',dmat='buche',side_mat='lila',dens=9,cop='gelb')
klotz(17.,20.4,-50.,-46.6,0,3.4,'klg','ABC-Klotz'); klotz(20.8,24.2,-50.4,-47.,0,3.4,'klb','ABC-Klotz'); klotz(18.8,22.2,-50.2,-46.8,3.4,3.4,'klr','ABC-Klotz')
for n,x0,y,z in(('abc_a',17.,0.,-46.58),('abc_b',20.8,0.,-46.98),('abc_c',18.8,3.4,-46.78)): wd(n,(x0+.3,z),(x0+3.1,z),y+.3,2.8,dens=6)
# Südwesten: Schuhkarton als Rampe, Turnschuh, Kreidestücke
K.ramp((-40.,0,18.6),(-40.,0,18.7),.01,'pappe') if False else None
klotz(-34.,-30.,26.,33.,0,1.5,'pappe','Schuhkarton','we'); K.ramp((-32.,0,21.6),(-32.,1.5,26.),4.,'pappe',b=.4,base=0,side='pappe',dens=8)
stift((-26.,.34,40.2),(-20.,.34,40.4 if False else 40.2),.34,'rot','Wachsmalstift')
stift((16.,.42,41.),(16.,.42,49.),.42,'gruen','Wachsmalstift'); stift((-58.,.4,22.),(-56.6,.4,35.),.4,'lila','Wachsmalstift')
# Astloch mit Bretterrand
lochrand(AST,CK,0,'balken'); gel((AST[0],AST[2]),(AST[1],AST[2]),0,'Astloch-Geländer','gelb')
