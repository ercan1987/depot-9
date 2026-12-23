# ================= Geisterbahn: Gebäude mit zwei Geschossen und begehbarem Dach
gx0,gx1,gz0,gz1=GH_; D1=(1.,7.,0.,4.); D2=(-3.9,-.1,SY,8.4); CO=(-47.4,-41.6,3.0,8.7); BD=(-6.4,-2.4,0,3.)
def wandloch(ax,c,a0,a1,y0,y1,hs,n,mat,**k):
    """Wand mit Rechteckausschnitten; ax='x': Wand bei x=c längs z"""
    for a,b,u,v in holes(a0,a1,y0,y1,hs):
        m=max(1,math.ceil((b-a)/12))
        for i in range(m):
            p,q=a+(b-a)*i/m,a+(b-a)*(i+1)/m
            if ax=='x': K.q((c,u,p),(c,u,q),(c,v,q),(c,v,p),(n,0,0),mat,**k)
            else: K.q((p,u,c),(q,u,c),(q,v,c),(p,v,c),(0,0,n),mat,**k)
def leibung(ax,c0,c1,h,mat):
    a0,a1,y0,y1=h; f=(lambda c,a,y:(c,y,a)) if ax=='x' else (lambda c,a,y:(a,y,c)); na=(lambda s:(0,0,s)) if ax=='x' else (lambda s:(s,0,0))
    K.q(f(c0,a0,y0),f(c1,a0,y0),f(c1,a0,y1),f(c0,a0,y1),na(1),mat,dens=6); K.q(f(c0,a1,y0),f(c1,a1,y0),f(c1,a1,y1),f(c0,a1,y1),na(-1),mat,dens=6); K.q(f(c0,a0,y1),f(c1,a0,y1),f(c1,a1,y1),f(c0,a1,y1),(0,-1,0),mat,dens=5)
    if y0>.1: K.q(f(c0,a0,y0),f(c1,a0,y0),f(c1,a1,y0),f(c0,a1,y0),(0,1,0),mat,dens=6)
W_=.35
for ax,c,a0,a1,hs,n in(('x',gx1,gz0,gz1,[D1,D2],1),('x',gx0,gz0,gz1,[BD],-1),('z',gz0,gx0,gx1,[CO],-1),('z',gz1,gx0,gx1,[CO],1)):
    Zn('Haus'); wandloch(ax,c,a0,a1,0,GH+.5,hs,n,'lila' if n>0 and ax=='x' else 'schwarz',dens=7)
    Zn('Geist'); wandloch(ax,c-n*W_,a0+W_,a1-W_,0,GH-.3,hs,-n,'schwarz',dens=6)
    for h in hs: leibung(ax,c-n*W_,c,h,'rot' if h is D1 else 'schwarz')
Zn('Haus'); SKY=(-35.6,-32.4,7.4,10.6); K.floor(gx0,gx1,gz0,gz1,GH,'roof',[SKY],dens=9,split=12)
for x0,x1,z0,z1,ax,e in((gx1-.35,gx1,gz0,gz1,'z',(0,1)),(gx0,gx0+.35,gz0,gz1,'z',(0,1)),(gx0+.35,gx1-.35,gz0,gz0+.35,'x',(0,1)),(gx0+.35,gx1-.35,gz1-.35,gz1,'x',(0,1))): ledge(x0,x1,z0,z1,GH,GH+.5,'Attika','lila',ax=ax,dens=8,skip='be' if x1==gx1 else 'b',edges=e)
for a,b,n in(((SKY[0],SKY[2]),(SKY[1],SKY[2]),(0,1)),((SKY[0],SKY[3]),(SKY[1],SKY[3]),(0,-1)),((SKY[0],SKY[2]),(SKY[0],SKY[3]),(1,0)),((SKY[1],SKY[2]),(SKY[1],SKY[3]),(-1,0))): K.wall(a,b,GH-.3,GH+.001,n,'creme',dens=6)
K.ramp((-44.6,GH,-4.4),(-40.6,GH+1.3,-4.4),4.,'plywood',b=.7,base=GH,side='planks',dens=11); L.box(-40.6,-38.4,GH,GH+1.3,-6.4,-2.4,'planks',skip='b',dens=9); L.rail('Dachpodest',[(-38.4,GH+1.33,-6.4),(-38.4,GH+1.33,-2.4)],'wood')
# Teufelshörner und Türmchen
for z in(gz0+1.2,gz1-1.2): lathe((gx1-1.2,GH,z),[(1.0,0),(1.0,2.2),(1.35,2.2),(.01,4.6)],'lila',lambda p,z=z:(p[0]-gx1+1.2,.4,p[2]-z),seg=12,parts=3,dens=6)
for s in(-1,1):
    c=np.array([(gx1+.05,GH+.4+3.2*u-.2*u*u,4.+s*(4.1+1.9*math.sin(u*2.2))) for u in np.linspace(0,1,10)]); T=tang(c,False)
    for a,b,r in zip(c[:-1],c[1:],np.linspace(.42,.05,9)): L.tube([tuple(a),tuple(b)],r,'creme',seg=8,dens=6)
# --- innen
Zn('Geist'); GF=0.012
K.floor(gx0+W_,gx1,gz0+W_,gz1-W_,GF,'attic',[(GRA[0],GRA[1],GRA[2],GRA[3])],dens=9,split=12)
UX0=-41.; HR=(-41.,-30.6,gz0+W_,-4.9); HA=(-36.2,-31.8,6.8,11.2)
K.slab(UX0,gx1-W_,gz0+W_,gz1-W_,SY,'attic','schwarz',th=.25,hs=[HR,HA],edge='rot',dens=9,ud=6); K.floor(gx0+W_,gx1-W_,gz0+W_,gz1-W_,GH-.3,'schwarz',[SKY],up=False,dens=5,split=12)
K.ramp((-42.,GF,-6.28),(-30.6,SY,-6.28),2.7,'attic',b=.45,base=GF,side='schwarz',n=20,dens=10,surf='wood')
gelaender((-40.8,-4.8),(-30.8,-4.8),SY,'Spukgeländer',mat='rot'); gelaender((UX0+.1,-4.6),(UX0+.1,gz1-.6),SY,'Spukgeländer',mat='rot'); gelaender((-36.2,6.7),(-31.8,6.7),SY,'Spukgeländer',mat='rot')
for x0,x1,z0,z1,y0,y1 in((-37.6,-37.3,.2,5.4,GF,SY-.25),(-33.,-32.7,-4.6,1.2,GF,SY-.25),(-41.3,-41.,4.2,9.6,GF,SY-.25),(-36.6,-36.3,-2.6,3.2,SY,GH-.3)): L.box(x0,x1,y0,y1,z0,z1,'schwarz',skip='tb',dens=7)
L.quarter((-45.2,GF,-.6),(-45.2,GF,8.6),(-1,0,0),2.2,2.3,.25,'attic',name='Gruselquarter',dens=11,dmat='planks',side_mat='schwarz')
def sarg(x,z,y,ry=0): 
    ax='x' if ry==0 else 'z'; a,b=(1.15,.42) if ry==0 else (.42,1.15); ledge(x-a,x+a,z-b,z+b,y,y+.55,'Sarg','planks',ax=ax,dens=9,top='attic')
sarg(-35.2,-1.4,GF,1); sarg(-30.4,9.2,GF,1) if False else None; sarg(-39.4,1.6,GF,1); sarg(-31.2,1.8,SY,1); sarg(-39.2,3.6,SY,0); sarg(-34.,12.6,SY,0)
handrail([(-39.8,SY+.5,12.5),(-37.,SY+.5,12.5)],'x',[],rail=False) if False else None
tramp('Geisterschleuder',(-34.,GF,9.),(-30.6,GH,2.4),GH+3.4,4.)
# ================= Wartungstunnel
Zn('Tunnel'); TA=(-46.,-30.,2.,14.2); T1=(-30.,-10.,4.5,9.); TB=(-10.,14.,-3.,19.); T2=(14.,45.4,3.5,8.)
def raum(r,fl='cfloor',wd='cbrick',ce='concrete',op=(),fh=(),ch=(),wh=1.1):
    x0,x1,z0,z1=r; K.floor(x0,x1,z0,z1,CY,fl,fh,dens=8,split=12); K.floor(x0,x1,z0,z1,CC,ce,ch,up=False,dens=5,split=12)
    for ax,c,a0,a1,n in(('x',x0,z0,z1,1),('x',x1,z0,z1,-1),('z',z0,x0,x1,1),('z',z1,x0,x1,-1)):
        hs=[(o[1],o[2],CY,CC+.01) for o in op if o[0]==ax+('0' if c in(x0,z0) else '1')]
        wandloch(ax,c,a0,a1,CY,CC,hs,n,wd,dens=7)
raum(TA,op=[('x1',4.5,9.),('x1',10.9,13.9)] if False else [('x1',4.5,9.)],ch=[GRA]); raum(T1,op=[('x0',4.5,9.),('x1',4.5,9.)]); raum(TB,op=[('x0',4.5,9.),('x1',3.5,8.)],ch=[(-1.6,1.6,6.4,9.6)],fl='floor'); raum(T2,op=[('x0',3.5,8.),('z1',42.,45.4)])
ring_sq((0,CC,8),1.3,1.6,'concrete',DN,seg=24,dens=6)
# Rampe von der Geisterbahn: Schachtwände
K.ramp((-30.,GF,12.4),(-44.,CY,12.4),3.,'cfloor',b=.55,base=CY-.1,side='cbrick',n=22,dens=10,surf='concrete')
for a,b,n in(((GRA[0],GRA[2]),(GRA[1],GRA[2]),(0,1)),((GRA[0],GRA[3]),(GRA[1],GRA[3]),(0,-1)),((GRA[0],GRA[2]),(GRA[0],GRA[3]),(1,0))): K.wall(a,b,CC,GF,n,'cbrick',dens=7)
L.beam((GRA[0],GF+.03,GRA[2]),(GRA[1],GF+.03,GRA[2]),.08,.08,'steel',solid=False,dens=6)
L.quarter((-7.4,CY,-3.+3.),(11.4,CY,0.),(0,0,-1),2.1,2.0,.8,'concrete',name='Kesselquarter Nord',dens=11,sides=(True,True)); L.quarter((-7.4,CY,16.),(11.4,CY,16.),(0,0,1),2.1,2.0,.8,'concrete',name='Kesselquarter Süd',dens=11,sides=(True,True))
for x in(-6.4,10.6):
    for z in(3.2,12.8): L.box(x-.3,x+.3,CY,CC,z-.3,z+.3,'concwall',skip='tb',dens=7)
def leitung(pts,name,r=.10,mat='rust',rail=True):
    L.tube(pts,r,mat,seg=10,dens=6)
    if rail: L.rail(name,[(p[0],p[1]+r,p[2]) for p in pts],'metal')
leitung([(-28.5,CY+.75,8.55),(-11.5,CY+.75,8.55)],'Heizungsrohr'); leitung([(16.,CY+.8,4.0),(40.5,CY+.8,4.0)],'Abwasserrohr'); leitung([(-5.2,CY+1.0,5.2),(9.4,CY+1.0,5.2)],'Kesselleitung'); leitung([(-5.2,CY+1.,10.8),(9.4,CY+1.,10.8)],'Kesselleitung Süd')
for a,b,z in((-28,-12,8.55),(17,40,4.0)):
    for x in np.arange(a,b,3.6): L.tube([(x,CY,z),(x,CY+.68,z)],.035,'steel',seg=6,dens=5)
for x in(-4.6,2.,8.8):
    for z in(5.2,10.8): L.tube([(x,CY,z),(x,CY+.92,z)],.04,'steel',seg=6,dens=5)
for z,y in((4.75,CC-.25),(8.7,CC-.4)): L.tube([(-30,y,z),(-10,y,z)],.12,'rust',seg=8,dens=3)
for z,y in((3.8,CC-.25),(7.7,CC-.35)): L.tube([(14,y,z),(45,y,z)],.12,'rust',seg=8,dens=3)
ledge(-41.,-36.,3.,3.9,CY,CY+.5,'Kistenstapel','planks',dens=9); ledge(24.,30.,6.6,7.3,CY,CY+.45,'Tunnelbank',dens=9); kicker((20.5,CY,5.9),(1,0),2.4,2.2,.7); kicker((-15.2,CY,6.7),(-1,0),2.4,2.2,.7)
# Zahnräder des Riesenrad-Antriebs (nur Deko)
def zahn(c,r,n,w,mat):
    for s in(-1,1):
        a=np.linspace(0,2*math.pi,n*4+1); R=[r*(1.09 if (k//2)%2 else .95) for k in range(n*4+1)]; P=np.array([[(c[0]+s*w,c[1]+.28*r*math.sin(q),c[2]+.28*r*math.cos(q)),(c[0]+s*w,c[1]+rr*math.sin(q),c[2]+rr*math.cos(q))] for q,rr in zip(a,R)]); L.patch(orient(P,lambda p:(s,0,0)),mat,dens=7,solid=False)
    P=np.array([[(c[0]-w,c[1]+rr*math.sin(q),c[2]+rr*math.cos(q)),(c[0]+w,c[1]+rr*math.sin(q),c[2]+rr*math.cos(q))] for q,rr in zip(a,R)]); L.patch(orient(P,lambda p:(0,p[1]-c[1],p[2]-c[2])),mat,dens=6,solid=False)
zahn((-45.7,CY+1.6,9.),1.25,14,.12,'rust'); zahn((-45.6,CY+2.3,6.9),.75,9,.12,'steel'); zahn((13.6,CY+1.7,12.4),1.3,14,.14,'rust'); zahn((13.6,CY+2.3,10.1),.8,9,.12,'steel')
tramp('Fontäne',(0,CY,8),(0,0,18.6),5.2,6.,'fontaene')
