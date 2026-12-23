V=[]     # Trampoline / Schleudern
def tramp(name,p,to,top,v=6.,style='tramp'): V.append(dict(name=name,p=[round(float(c),2) for c in p],to=[round(float(c),2) for c in to],top=top,v=v,style=style))
# ================= Boden mit Löchern
POOL=(18.6,41.4,-12.4,2.4); FOU=(-8.6,8.6,-.6,16.6); ERA=(42.,45.4,8.,26.); GRA=(-44.,-30.,10.9,13.9); GH_=(-48.,-28.,-8.,14.)
Zn('Platz'); G=[POOL,FOU,ERA]; FD=9
K.floor(-18,18,-14,34,0,'pflaster',G,dens=FD,split=14)
for r in((-18,18,-44,-14),(18,58,-44,44),(-58,-18,-44,-8.0),(-58,-48,-8,14),(-28,-18,-8,14),(-58,-18,14,44),(-18,18,34,44)):
    x0,x1,z0,z1=r; e=2.2   # Rasenstreifen am Rand
    a0,a1,b0,b1=max(x0,-BX+e),min(x1,BX-e),max(z0,-BZ+e),min(z1,BZ-e); K.floor(a0,a1,b0,b1,0,'weg',G,dens=FD,split=14)
for r in((-BX,BX,-BZ,-BZ+2.2),(-BX,BX,BZ-2.2,BZ),(-BX,-BX+2.2,-BZ+2.2,BZ-2.2),(BX-2.2,BX,-BZ+2.2,BZ-2.2)): K.floor(*r,0,'gras',dens=6,split=16)
# Außenmauer
for a,b,n in(((-BX,-BZ),(BX,-BZ),(0,1)),((-BX,BZ),(BX,BZ),(0,-1)),((-BX,-BZ),(-BX,BZ),(1,0)),((BX,-BZ),(BX,BZ),(-1,0))):
    K.wall(a,b,0,3.3,n,'brick',dens=7,split=15); a=np.array(a);b=np.array(b); o=-np.array(n)*.4
    K.q((a[0],3.3,a[1]),(b[0],3.3,b[1]),(b[0]+o[0],3.3,b[1]+o[1]),(a[0]+o[0],3.3,a[1]+o[1]),(0,1,0),'concwall',dens=4)
for k in range(-6,7):
    for z,s in((-BZ,1),(BZ,-1)): L.box(k*9-.25,k*9+.25,0,3.55,*sorted((z,z+s*.16)),'brick',skip='b',dens=5,top='concwall')
for k in range(-4,5):
    for x,s in((-BX,1),(BX,-1)): L.box(*sorted((x,x+s*.16)),0,3.55,k*9.6-.25,k*9.6+.25,'brick',skip='b',dens=5,top='concwall')
# ================= Brunnen (Mitte) mit Abfluss in den Maschinenraum
FC=(0,0,8.); FD_=1.15
prof=[(7.0,.0)]+[(7.0-1.9*math.sin(a)/math.sin(1.0),-FD_*(1-math.cos(a-1.0))/(1-math.cos(1.0))-0 if False else 0) for a in()]
R0=2.05; m_=math.acos(1-FD_/R0); bank=[(7.0-R0*math.sin(m_)+R0*math.sin(a),-FD_+R0*(1-math.cos(a))) for a in np.linspace(m_,0,9)]
lathe(FC,bank,'pool',lambda p:(-p[0],1,8-p[2]),seg=64,dens=12,surf='ramp_concrete')
lathe(FC,[(bank[-1][0],-FD_),(1.3,-FD_)],'pool',UP,seg=48,dens=10,uvs=3.); lathe(FC,[(1.3,-FD_),(1.3,CC)],'tiles',lambda p:(-p[0],0,8-p[2]),seg=24,dens=10)
lathe(FC,[(1.3,-FD_+.005),(1.52,-FD_+.005)],'steel',UP,seg=32,dens=10,solid=False)
ring_sq(FC,7.5,8.6,'pflaster',UP,seg=64,uvs=4.,dens=FD); lathe(FC,[(7.0,.0),(7.5,.0)],'concwall',UP,seg=64,dens=9)
for q in range(4):
    a0,a1=q*90+18,q*90+72; lathe(FC,[(7.02,0),(7.02,.36),(7.5,.36),(7.5,0)],'concwall',lambda p:((p[0])*(1 if math.hypot(p[0],p[2]-8)>7.3 else -1)*(p[1]<.3),1 if p[1]>.3 else 0,(p[2]-8)*(1 if math.hypot(p[0],p[2]-8)>7.3 else -1)*(p[1]<.3)),seg=64,a0=a0,a1=a1,parts=1,dens=9) if False else None
    for pr,rf in(([(7.02,0),(7.02,.36)],lambda p:(-p[0],0,8-p[2])),([(7.02,.36),(7.5,.36)],UP),([(7.5,.36),(7.5,0)],lambda p:(p[0],0,p[2]-8))): lathe(FC,pr,'concwall',rf,seg=64,a0=a0,a1=a1,parts=1,dens=9)
    for a in(a0,a1):
        c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); g=1 if a==a1 else -1; K.q((7.02*c,0,8+7.02*s),(7.5*c,0,8+7.5*s),(7.5*c,.36,8+7.5*s),(7.02*c,.36,8+7.02*s),(-s*g,0,c*g),'concwall',dens=8)
    for r in(7.05,7.47): pts=[(r*math.cos(t),.375,8+r*math.sin(t)) for t in np.radians(np.linspace(a0,a1,10))]; L.tube(pts,.026,'steel',seg=6,dens=6); L.rail('Brunnenrand',pts,'ledge',group='Brunnenrand')
# ================= Zirkus-Podest („Manege“)
MC=(0,0,-7.); MH=1.15; lathe(MC,[(6.3,0),(5.2,.32),(4.1,.78),(3.3,MH)],'concrete',lambda p:(p[0],4,p[2]+7),seg=64,dens=13,surf='concrete'); lathe(MC,[(3.3,MH),(0.01,MH)],'planks',UP,seg=48,dens=12,uvs=2.2)
tramp('Hau den Lukas',(0,MH,-7),(0.,SY,-19.),10.,6.,'lukas')
# ================= Eingang: Startrampe und Quarterpipes Süd
SH=4.3; t=np.linspace(0,1,24); yy=SH*(1-(t*t*(3-2*t))); zz=34.2-9.4*t
Zn('Platz'); L.patch(orient([[(5,y,z),(-5,y,z)] for y,z in zip(yy,zz)],UP),'plywood',dens=13,uvrot=True); L.flat(-5,5,34.2,40.6,SH,'planks',dens=10)
for s in(-1,1):
    L.patch(orient([[(5*s,0,z),(5*s,y,z)] for y,z in zip(yy,zz)],lambda p:(s,0,0)),'planks',dens=7); K.q((5*s,0,34.2),(5*s,0,40.6),(5*s,SH,40.6),(5*s,SH,34.2),(s,0,0),'planks',dens=7)
    gelaender((s*4.95,34.4),(s*4.95,40.5),SH,'Startgeländer',mat='rot',rail=False)
K.q((-5,0,40.6),(5,0,40.6),(5,SH,40.6),(-5,SH,40.6),(0,0,1),'planks',dens=6); L.rail('Startkante',[(-5,SH+.03,34.2),(5,SH+.03,34.2)],'wood',out=[0,1])
for x0,x1 in((-19.,-5.02),(5.02,19.)): L.quarter((x0,0,34.0),(x1,0,34.0),(0,0,1),2.7,3.0,1.8,'plywood',sides=(x0<-6,x0>0),name='Quarter Süd',dmat='planks',side_mat='planks',back=True,dens=13)
# Torbogen über dem Start
for s in(-1,1): L.box(s*6.1-.35,s*6.1+.35,0,9.2,40.9,41.6,'rot',skip='b',dens=5); lathe((s*6.1,9.2,41.25),[(.75,0),(.01,1.5)],'markise',lambda p,s=s:(p[0]-s*6.1,.6,p[2]-41.25),seg=16,parts=2,dens=5,solid=False)
L.box(-6.1,6.1,7.3,9.0,41.05,41.45,'dblau',dens=6)
# ================= Große Halfpipe Ost
HX,HZ0,HZ1=16.,22.6,30.6; L.flat(HX-3,HX+3,HZ0,HZ1,.012,'plywood',dens=14)
for s in(-1,1):
    L.quarter((HX+s*3,0,HZ0),(HX+s*3,0,HZ1),(s,0,0),2.6,2.9,1.7,'plywood',name='Halfpipe',dmat='planks',side_mat='blau',back=True,dens=14); x=HX+s*7.2
    if s<0: gelaender((x,HZ0+.1),(x,HZ1-.1),2.9,'x',mat='gelb',rail=False)
# ================= Schwimmbecken
pcx,pcz,phx,phz,prc,pR,pDp=30.,-5.,10.4,6.4,4.2,2.3,2.6
def outline(off,cs=12,ss=6):
    ix,iz=phx-prc,phz-prc; r=prc-off; pts=[]; crn=[(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]
    for i,(sx_,sz_,a0) in enumerate(crn):
        c=(pcx+sx_*ix,pcz+sz_*iz)
        for k in range(cs+1): a=math.radians(a0+90*k/cs); d=(math.cos(a),math.sin(a)); pts.append((c[0]+d[0]*r,c[1]+d[1]*r))
        n_=crn[(i+1)%4]; c2=(pcx+n_[0]*ix,pcz+n_[1]*iz)
        for k in range(1,ss): pts.append((c[0]+(c2[0]-c[0])*k/ss+d[0]*r,c[1]+(c2[1]-c[1])*k/ss+d[1]*r))
    pts.append(pts[0]); return np.array(pts)
pr_=[(0,0),(0,-(pDp-pR))]+[(pR*(1-math.cos(p)),-(pDp-pR)-pR*math.sin(p)) for p in np.linspace(0,math.pi/2,14)[1:]]; ols=[outline(o) for o,_ in pr_]; N=len(ols[0]); q_=(N-1)//4
inn=lambda p:(pcx-p[0],.2,pcz-p[2])
def seg_(rows,mat,**k):
    P=np.array([[(ols[j][i][0],pr_[j][1],ols[j][i][1]) for j in rows] for i in range(N)])
    for a in range(4): L.patch(orient(P[a*q_:(a+1)*q_+1],inn),mat,**k)
seg_([0,1],'tiles',dens=13,surf='ramp_concrete'); seg_(range(1,len(pr_)),'pool',dens=11,surf='ramp_concrete')
fl_=ols[-1]; P=np.array([[(pcx+max(-(phx-phz),min(phx-phz,p[0]-pcx)),-pDp,pcz),(p[0],-pDp,p[1])] for p in fl_]); L.patch(orient(P,UP),'pool',dens=8); L.p[-1]['uv']=np.stack([L.p[-1]['P'][...,0]/3,L.p[-1]['P'][...,2]/3],2)
o0,o1=ols[0],outline(-.4); P=np.array([[(a[0],0,a[1]),(b[0],0,b[1])] for a,b in zip(o0,o1)])
for a in range(4): L.patch(orient(P[a*q_:(a+1)*q_+1],UP),'concwall',dens=11)
ring=[]; hh=(POOL[1]-pcx,POOL[3]-pcz)
for p in o1: d=np.array([p[0]-pcx,p[1]-pcz]); k=1/max(abs(d[0])/hh[0],abs(d[1])/hh[1]); ring.append((pcx+d[0]*k,pcz+d[1]*k))
# Ecken exakt treffen
ring=np.array(ring); P=np.array([[(a[0],0,a[1]),(b[0],0,b[1])] for a,b in zip(o1,ring)])
for a in range(4): L.patch(orient(P[a*q_:(a+1)*q_+1],UP),'weg',dens=8); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/5,Q[...,2]/5],2)
for sx,sz in((1,1),(-1,1),(-1,-1),(1,-1)):   # Restzwickel an den Ecken
    c=np.array([pcx+sx*hh[0],pcz+sz*hh[1]]); near=ring[np.argsort(np.abs(ring-c).sum(1))]; e1=[p for p in near if abs(p[0]-c[0])<1e-6 and abs(p[1]-c[1])>1e-6]; e2=[p for p in near if abs(p[1]-c[1])<1e-6 and abs(p[0]-c[0])>1e-6]
    if np.abs(near[0]-c).sum()>1e-6 and e1 and e2: a,b=e1[0],e2[0]; m=(a+b)/2; K.q((c[0],0,c[1]),(a[0],0,a[1]),(m[0],0,m[1]),(b[0],0,b[1]),(0,1,0),'weg',dens=6)
L.rail('Becken',[(p[0],.03,p[1]) for p in o0[:-1]],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=[pcx,pcz]
# ================= Quarterpipes am Rand
L.quarter((44,0,-26),(44,0,-19.9),(1,0,0),2.6,2.9,1.7,'concrete',name='Quarter Ost',back=True,dens=11); L.quarter((44,0,-11),(44,0,2),(1,0,0),2.6,2.9,1.7,'concrete',name='Quarter Ost',back=True,dens=11)
L.quarter((-43,0,-26.2),(-23,0,-26.2),(0,0,-1),2.5,2.6,1.7,'concrete',name='Quarter am Rad',back=True,dens=11)
L.quarter((-20,0,-36.6+4),(-20,0,-24.6),(-1,0,0),2.4,2.2,0.,'concrete',name='Quarter Bremse',back=True,dens=9) if False else None
# ================= Rampe und Treppe auf den Hochsteg
K.ramp((14,0,-15.75),(-8,SY,-15.75),3.1,'steg',b=.5,base=0,side='blau',n=24,dens=11,surf='wood')
treppe((-18,SY,-7),(1,0),9.8,5.,SY,22)
ST0=(-18,SY,-7); q=lambda x:SY*(1-(x+18)/9.8)
for z,n in((-9.35,'Hubba Nord'),(-4.65,'Hubba Süd')):   # schräge Wangen als Ledge
    pr=[(-18.6,SY+.42),(-18,SY+.42),(-8.2,.42),(-7.4,.42)]
    for a,b in zip(pr[:-1],pr[1:]):
        K.q((a[0],a[1],z-.2),(b[0],b[1],z-.2),(b[0],b[1],z+.2),(a[0],a[1],z+.2),(0,1,0),'concwall',dens=12)
        for g in(-1,1): lo=lambda x:max(0,q(max(x,-18))-.02) if x>-18 else SY; K.q((a[0],lo(a[0]),z+g*.2),(b[0],lo(b[0]),z+g*.2),(b[0],b[1],z+g*.2),(a[0],a[1],z+g*.2),(0,0,g),'concwall',dens=9)
    K.q((-7.4,0,z-.2),(-7.4,0,z+.2),(-7.4,.42,z+.2),(-7.4,.42,z-.2),(1,0,0),'concwall',dens=9)
    for g in(-1,1): e=[(x,y+.02,z+g*.2) for x,y in pr]; [L.beam(a,b,.05,.05,'steel',solid=False,dens=7) for a,b in zip(e[:-1],e[1:])]; L.rail(n,[(x,y+.02,c) for x,y,c in e],'ledge',group=n)
handrail([(-18.8,SY+.8,-7),(-17.9,SY+.8,-7),(-8.1,.8,-7),(-7.2,.8,-7)],'Treppengeländer',[((-18.4,SY+.8,-7),SY),((-14.6,SY*.65+.85,-7),q(-14.6)-.1),((-11.3,SY*.32+.80,-7),q(-11.3)-.1),((-7.6,.8,-7),0)])
# ================= Hochsteg
Zn('Steg')
def steg(x0,x1,z0,z1,hs=(),y=SY,ax='x'):
    K.slab(x0,x1,z0,z1,y,'steg','planks',th=.16,hs=hs,edge='rust',dens=9,ud=4)
    n=max(1,int((x1-x0 if ax=='x' else z1-z0)/2.8))
    for i in range(n+1):
        if ax=='x': x=x0+.15+(x1-x0-.3)*i/n; L.beam((x,y-.28,z0),(x,y-.28,z1),.12,.22,'girder',solid=False,dens=3)
        else: z=z0+.15+(z1-z0-.3)*i/n; L.beam((x0,y-.28,z),(x1,y-.28,z),.12,.22,'girder',solid=False,dens=3)
def bock(x,z,y=SY,w=.11): L.tube([(x,0,z),(x,y-.3,z)],w,'girder',seg=8,dens=4,solid=True)
SA=(-21.4,20.5,-20.7,-17.3); SB=(-21.4,-18.,-17.3,13.); SC_=(-28.,-21.4,-3.9,-.1); SPL=(-18.,-8.,-17.3,-14.2)
GAP=(2.6,5.4)   # herausgebrochenes Stück
steg(SA[0],GAP[0],SA[2],SA[3]); steg(GAP[1],SA[1],SA[2],SA[3]); steg(*SB,ax='z'); steg(*SC_); steg(*SPL)
for x in(-20.,-13.,-6.,1.,7.,14.,19.5): bock(x,-20.3); 
for x in(-20.,1.,7.,19.5): bock(x,-17.6)
for z in(-1.,4.5,12.6):
    for x in(-21.,-18.4): bock(x,z)
for z in(-13.5,-11.): bock(-21.,z)
bock(-8.4,-14.6); bock(-13,-14.6)
gelaender((-21.3,-20.6),(2.4,-20.6),SY,'Steggeländer Nord'); gelaender((5.6,-20.6),(14.,-20.6),SY,'Steggeländer Nord'); gelaender((5.6,-17.4),(20.3,-17.4),SY,'Steggeländer Mitte'); gelaender((-7.8,-17.4),(-2.6,-17.4),SY,'Steggeländer Mitte'); gelaender((-21.3,-20.4),(-21.3,-4.1),SY,'Steggeländer West'); gelaender((-21.3,.1),(-21.3,12.8),SY,'Steggeländer West'); gelaender((-18.1,-4.2),(-18.1,8.4),SY,'Steggeländer Ost'); gelaender((-27.8,-3.8),(-21.5,-3.8),SY,'Brückengeländer'); gelaender((-27.8,-.2),(-21.5,-.2),SY,'Brückengeländer')
ledge(-13.6,-10.2,-16.9,-16.2,SY,SY+.42,'Stegbank','steg',dens=9); kicker((-19.7,SY,8.8),(0,1),2.6,2.4,.75,curve=.5)
# ================= Rutschenturm
Zn('Turm'); TX0,TX1,TZ0,TZ1=20.5,27.5,-23.,-16.; TH=(21.,23.5,-22.5,-20.)
steg(TX0,TX1,TZ0,TZ1); K.slab(TX0,TX1,TZ0,TZ1,TY,'steg','planks',th=.2,hs=[TH],edge='tuerkis',dens=9,ud=4)
for x in(TX0+.15,TX1-.15):
    for z in(TZ0+.15,TZ1-.15): L.box(x-.14,x+.14,0,16.4,z-.14,z+.14,'tuerkis',skip='tb',dens=5)
for y in(2.7,8.7):
    for a,b in(((TX0+.15,TZ0+.15),(TX1-.15,TZ0+.15)),((TX0+.15,TZ0+.15),(TX0+.15,TZ1-.15)),((TX1-.15,TZ0+.15),(TX1-.15,TZ1-.15))):
        L.beam((a[0],y-2.5,a[1]),(b[0],y+2.4,b[1]),.09,.09,'tuerkis',solid=False,dens=3); L.beam((a[0],y+2.4,a[1]),(b[0],y-2.5,b[1]),.09,.09,'tuerkis',solid=False,dens=3)
cx_,cz_=(TX0+TX1)/2,(TZ0+TZ1)/2; A=[math.pi/4+k*math.pi/2 for k in range(5)]; ap=(cx_,19.6,cz_)
for k in range(4):
    a=(cx_+5.6*math.cos(A[k]),16.2,cz_+5.6*math.sin(A[k])); b=(cx_+5.6*math.cos(A[k+1]),16.2,cz_+5.6*math.sin(A[k+1])); u=np.linspace(0,1,9)
    P=np.array([[np.array(a)*(1-i)+np.array(b)*i,(np.array(a)*(1-i)+np.array(b)*i)*(1-.55)+np.array(ap)*.55-np.array([0,.25,0]),ap] for i in u]); n_=lambda p:(p[0]-cx_,2,p[2]-cz_); L.patch(orient(P,n_),'markise2',dens=6,uvrot=False); L.patch(orient(P-np.array([0,.04,0]),lambda p:(cx_-p[0],-2,cz_-p[2])),'markise2',dens=4,solid=False)
L.tube([(cx_,19.5,cz_),(cx_,21.6,cz_)],.05,'steel',seg=6,dens=4)
gelaender((TX0+.1,TZ0+.1),(TX1-.1,TZ0+.1),TY,'Turmgeländer',mat='rot'); gelaender((TX0+.1,TZ0+.1),(TX0+.1,TZ1-.1),TY,'Turmgeländer',mat='rot'); gelaender((TX1-.1,-19.9),(TX1-.1,TZ1-.1),TY,'Turmgeländer',mat='rot'); gelaender((TX0+.1,TZ0+.1),(TX1-.1,TZ0+.1),SY,'Turmgeländer unten',mat='rot')
tramp('Turmsprung',(22.2,SY,-21.2),(25.4,TY,-18.2),14.6,4.)
# Kurvenrutsche (rot) ins Becken
def rutsche(P,R,W,mat,name,oben=True):
    C=crv(P,.5,False,1.0); T=tang(C,False); k=np.gradient(T,axis=0)/.5; k[:,1]=0; k=gsm(k,3,False); U=nrm(np.array([0,1.,0])+k*2.4); U=nrm(U-(U*T).sum(1)[:,None]*T); U=nrm(gsm(U,4,False)); U=nrm(U-(U*T).sum(1)[:,None]*T); Rr=np.cross(T,U)
    an=np.linspace(-math.radians(W),math.radians(W),15); pi=[(R*math.sin(a),R*(1-math.cos(a))) for a in an]; po=[((R+.05)*math.sin(a),R-(R+.05)*math.cos(a)) for a in an]
    sweep(C,T,U,pi,mat,ref=lambda i,j:U[i],step=24,dens=9,surf='ramp_concrete'); sweep(C,T,U,po,mat,ref=lambda i,j:-U[i],step=24,dens=4,solid=False)
    for s in(-1,1):
        e=C+Rr*s*(R*math.sin(an[-1]))+U*pi[-1][1]; rohr(e,T,U,.05,(0,0),'creme',7); L.rail(name,[tuple(p) for p in(e+U*.05)[::2]],'metal',group=name+('L' if s<0 else 'R'))
    return C,T,U
RC,RT,RU=rutsche([(22.4,TY-.02,-16.),(22.3,11.75,-13.6),(21.0,10.9,-10.4),(17.4,9.7,-6.8),(13.6,8.3,-3.4),(12.2,6.9,.6),(14.2,5.5,3.8),(17.6,4.1,4.4),(19.6,2.7,2.0),(20.2,1.3,-1.6),(20.7,.45,-4.4)],1.45,82,'rutsche2','Kurvenrutsche')
for i in range(12,len(RC)-8,14):
    c=RC[i]; 
    if not(18.6<c[0]<41 and -12.4<c[2]<2.4) and math.hypot(c[0],c[2]-8)>7.8: L.tube([(c[0],0,c[2]),(c[0],c[1]-.06,c[2])],.10,'tuerkis',seg=7,dens=4,solid=True); L.tube([tuple(c-RU[i]*.0+np.cross(RT[i],RU[i])*1.3+RU[i]*.6),(c[0],c[1]-1.0,c[2])],.06,'tuerkis',seg=6,dens=3); L.tube([tuple(c-np.cross(RT[i],RU[i])*1.3+RU[i]*.6),(c[0],c[1]-1.0,c[2])],.06,'tuerkis',seg=6,dens=3)
# Wellenrutsche (blau) nach Osten: breite Bahn mit zwei Buckeln
wx=np.linspace(0,1,44); wy=TY*(1-wx)-1.0*np.sin(wx*math.pi*4)*np.sin(wx*math.pi)*.9; s_=wx*wx*(3-2*wx); wy=TY*(1-(wx*.55+s_*.45))+.55*np.sin(wx*math.pi*4)*np.sin(wx*math.pi); wy[-1]=0; wX=27.5+15.*wx; wz0,wz1=-22.9,-20.3
L.patch(orient([[(x,max(y,0.005),wz0),(x,max(y,.005),wz1)] for x,y in zip(wX,wy)],UP),'rutsche',dens=11,surf='wood',uvrot=True); L.patch(orient([[(x,max(y-.12,0),wz0),(x,max(y-.12,0),wz1)] for x,y in zip(wX,wy)],DN),'rutsche',dens=4,solid=False)
for z,g in((wz0,-1),(wz1,1)):
    e=[(x,max(y,0)+.34,z) for x,y in zip(wX,wy)]; L.patch(orient([[(x,max(y-.12,0),z),(x,max(y,0)+.34,z)] for x,y in zip(wX,wy)],lambda p,g=g:(0,0,-g)),'creme',dens=6); L.patch(orient([[(x,max(y-.12,0),z+g*.03),(x,max(y,0)+.34,z+g*.03)] for x,y in zip(wX,wy)],lambda p,g=g:(0,0,g)),'creme',dens=4,solid=False); L.tube(e,.045,'creme',seg=6,dens=5); L.rail('Wellenrutsche',[(a,b+.045,c) for a,b,c in e[::2]],'metal',group='Wellenrutsche')
for k in(10,20,30):
    for z in(wz0,wz1): L.tube([(wX[k],0,z),(wX[k],wy[k]-.1,z)],.08,'tuerkis',seg=7,dens=4,solid=True)
# Oststeg, Aussichtsplattform, Gipfel
Zn('Steg'); steg(27.5,43.,-19.6,-16.2); steg(43.,49.4,-19.6,-11.8)
for x in(33.,38.5): bock(x,-19.2); bock(x,-16.6)
for x,z in((43.4,-19.2),(49.,-19.2),(49.,-12.2),(43.4,-12.2)): bock(x,z)
gelaender((27.8,-16.3),(42.9,-16.3),SY,'Steggeländer Turm'); gelaender((27.8,-19.5),(43.,-19.5),SY,'Steggeländer Turm'); gelaender((43.1,-11.9),(49.2,-11.9),SY,'Aussichtsgeländer'); gelaender((49.3,-19.5),(49.3,-12.),SY,'Aussichtsgeländer')
Zn('Bahn'); GX0,GX1,GZ0,GZ1=43.4,50.6,-35.,-29.; K.slab(GX0,GX1,GZ0,GZ1,GI,'steg','planks',th=.2,edge='rot',dens=9,ud=4)
for x in(GX0+.4,GX1-.4):
    for z in(GZ0+.4,GZ1-.4): L.tube([(x,0,z),(x,GI-.2,z)],.16,'creme',seg=9,dens=3,solid=True)
for y in(4,12,20):
    for a,b in(((GX0+.4,GZ0+.4),(GX1-.4,GZ0+.4)),((GX0+.4,GZ0+.4),(GX0+.4,GZ1-.4)),((GX1-.4,GZ0+.4),(GX1-.4,GZ1-.4)),((GX0+.4,GZ1-.4),(GX1-.4,GZ1-.4))): L.beam((a[0],y-3.8,a[1]),(b[0],y+3.8,b[1]),.08,.08,'creme',solid=False,dens=2); L.beam((a[0],y+3.8,a[1]),(b[0],y-3.8,b[1]),.08,.08,'creme',solid=False,dens=2)
gelaender((GX0+.1,GZ0+.1),(GX1-.1,GZ0+.1),GI,'Gipfelgeländer',mat='rot'); gelaender((GX0+.1,-31.2),(GX0+.1,GZ0+.1),GI,'Gipfelgeländer',mat='rot'); kicker((46.4,GI,-31.6),(-.45,1),2.5,2.6,.7,curve=.5)
tramp('Gipfelstürmer',(46.2,SY,-14.6),(47.2,GI,-33.2),28.2,4.)
# Wartungstreppe neben dem Lifthügel, daneben der Riesenhandlauf
cw0,cw1=(50.35,GI,-29.),(50.35,1.1,.6); cwx=(49.75,50.95); m_=30
for i in range(m_*2):
    f=(i+.5)/(m_*2); y=GI+(1.1-GI)*f; z=-29+29.6*f; L.box(*cwx,y-.03,y+.0,z-.13,z+.13,'steel',skip='',dens=3,solid=False)
K.q((cwx[0],GI,-29),(cwx[1],GI,-29),(cwx[1],1.1,.6),(cwx[0],1.1,.6),(0,1,0),'steel',vis=False,light=False,surf='metal')
for x in cwx: L.beam((x,GI-.1,-29),(x,1.0,.6),.06,.2,'steel',solid=False,dens=3)
for x,nm in((49.72,'Riesenhandlauf'),(50.98,'')):
    pts=[(x,GI+.95,-30.4),(x,GI+.95,-29.2),(x,2.05,.5),(x,2.05,1.8)]; L.tube(pts[:2]+[tuple(np.array(pts[1])+(np.array(pts[2])-np.array(pts[1]))*k/8) for k in range(1,9)]+pts[3:],.04,'gelb',seg=8,dens=5)
    for k in range(1,16): f=k/16; L.tube([(x,GI+(1.1-GI)*f,-29+29.6*f),(x,GI+(1.1-GI)*f+.93,-29+29.6*f)],.018,'gelb',seg=5,dens=3)
    if nm: L.rail(nm,[(a,b+.04,c) for a,b,c in pts],'metal')
# ================= Bahnhof
Zn('Buden'); BY=1.1
L.flat(47.4,51.1,.6,25.,BY,'planks',dens=10); K.wall((47.4,.6),(47.4,25.),0,BY,(-1,0),'weiss',dens=8); K.wall((51.1,.6),(51.1,25.),0,BY,(1,0),'concwall',dens=5); K.wall((47.4,.6),(51.1,.6),0,BY,(0,-1),'weiss',dens=6)
K.ramp((49.25,0,30.4),(49.25,BY,25.),3.7,'planks',b=.6,base=0,side='weiss',dens=10,surf='wood')
L.beam((47.4,BY,.6),(47.4,BY,25.),.06,.06,'steel',solid=False,dens=7); L.rail('Bahnsteigkante',[(47.38,BY+.03,.6),(47.38,BY+.03,25.)],'ledge'); L.beam((51.1,BY,.6),(51.1,BY,25.),.08,.05,'gelb',solid=False,dens=6)
L.flat(53.1,55.6,4,24,BY,'planks',dens=6); K.wall((53.1,4),(53.1,24),0,BY,(-1,0),'concwall',dens=4); K.wall((55.6,4),(55.6,24),0,BY,(1,0),'weiss',dens=5)
for z in(6.5,12.,17.5,23.): 
    for x in(47.8,55.2): L.box(x-.1,x+.1,BY,4.7,z-.1,z+.1,'rot',skip='tb',dens=6)
u=np.linspace(-1,1,13); arc_=[(51.5+4.6*k,4.7+1.5*(1-k*k)) for k in u]; n_=lambda p:((p[0]-51.5)*.4,1,0); P=np.array([[(x,y,z) for x,y in arc_] for z in np.linspace(5.6,24.,5)]); L.patch(orient(P,n_),'markise',dens=7,surf='metal'); L.patch(orient(P-np.array([0,.05,0]),lambda p:(0,-1,0)),'markise',dens=6,solid=False)
for z in(5.6,24.): L.tube([(x,y,z) for x,y in arc_],.05,'gelb',seg=6,dens=5)
L.rail('Bahnhofsdach',[(51.5,6.24,5.6),(51.5,6.24,24.)],'metal')
for x in(46.95,56.05): L.tube([(x,4.68,5.6),(x,4.68,24.)],.04,'gelb',seg=6,dens=5)
tramp('Bahnhofshüpfer',(46.4,0,4.),(51.,6.0,15.),8.6,5.)
# ================= Autoscooter
AX0,AX1,AZ0,AZ1,AH=-38.,-20.,20.,33.,4.9
L.flat(AX0,AX1,AZ0,AZ1,.02,'steel',dens=9,surf='metal')
for x0,x1,z0,z1,ax in((AX0,AX1,AZ0-.3,AZ0,'x'),(AX0,AX1,AZ1,AZ1+.3,'x'),(AX0-.3,AX0,AZ0,AZ1,'z')): ledge(x0,x1,z0,z1,0,.34,'Bande','rot',ax=ax,dens=9)
for z0,z1 in((AZ0,24.2),(28.8,AZ1)): ledge(AX1,AX1+.3,z0,z1,0,.34,'Bande','rot',ax='z',dens=9)
K.slab(AX0-.6,AX1+.6,AZ0-.6,AZ1+.6,AH,'roof','creme',th=.5,edge='tuerkis',dens=9,ud=7)
for x in(AX0,(AX0+AX1)/2,AX1):
    for z in(AZ0,AZ1): L.box(x-.14,x+.14,0,AH-.5,z-.14,z+.14,'gelb',skip='tb',dens=6)
L.quarter((AX0+2.6,AH,AZ0+1.),(AX0+2.6,AH,AZ1-1.),(-1,0,0),1.9,1.6,.9,'plywood',name='Dachquarter',dmat='planks',side_mat='planks',back=True,dens=11); ledge(-27.5,-23.5,25.8,27.2,AH,AH+.5,'Lüftungskasten','creme',dens=9); 
for a,b in(((AX0-.6,AZ0-.6),(AX1+.6,AZ0-.6)),((AX0-.6,AZ1+.6),(AX1+.6,AZ1+.6))): L.beam((a[0],AH+.02,a[1]),(b[0],AH+.02,b[1]),.08,.08,'steel',solid=False,dens=5); L.rail('Scooterdach',[(a[0],AH+.07,a[1]),(b[0],AH+.07,b[1])],'metal')
tramp('Scootersprung',(-17.2,0,18.4),(-24.,AH,30.2),8.6,5.); tramp('Dachwechsel',(-34.4,AH,21.4),(-36.,GH,10.),GH+3.2,4.)
# ================= Budengasse
def bude(x0,x1,z0,z1,h,wand,mark,sign,tone='rot',flip=1):
    zf,zb=(z0,z1) if flip>0 else (z1,z0); n=-flip   # Front zeigt nach -z (flip=1)
    for a,b,nn in(((x0,zb),(x1,zb),(0,-n)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): K.wall(a,b,0,h,nn,wand,dens=8)
    for a,b,nn in(((x0+.06,zb+n*.06),(x1-.06,zb+n*.06),(0,n)),((x0+.06,z0),(x0+.06,z1),(1,0)),((x1-.06,z0),(x1-.06,z1),(-1,0))): K.wall(a,b,0,h,nn,'schwarz',dens=4,solid=False)
    K.wall((x0,zf),(x1,zf),0,.98,(0,n),wand,dens=9); K.wall((x0,zf),(x1,zf),2.45,h,(0,n),wand,dens=8); K.floor(x0,x1,z0,z1,h,'roof',dens=8); K.floor(x0,x1,z0,z1,h-.12,'planks',up=False,dens=3,solid=False); K.floor(x0,x1,z0,z1,.03,'planks',dens=4,solid=False)
    zc=zf+n*.42; L.box(x0,x1,.98,1.06,*sorted((zf-n*.2,zc)),'steg',dens=10); L.beam((x0,1.06,zc),(x1,1.06,zc),.05,.05,'steel',solid=False,dens=6); L.rail('Tresen',[(x0,1.09,zc),(x1,1.09,zc)],'ledge',group='Tresen'+sign)
    solid(x0,x1,1.06,2.45,*sorted((zf-n*.25,zf-n*.35)),'wood')
    P=np.array([[(x,2.95,zf),(x,2.72,zf+n*.75),(x,2.38,zf+n*1.45)] for x in np.linspace(x0-.15,x1+.15,5)]); L.patch(orient(P,lambda p:(0,1,n*.3)),mark,dens=8,solid=False,uvrot=True); L.patch(orient(P-np.array([0,.02,0]),DN),mark,dens=5,solid=False,uvrot=True)
    e=[(x,2.38+(-.16 if i%2 else 0),zf+n*1.45) for i,x in enumerate(np.linspace(x0-.15,x1+.15,17))]; L.patch(orient([[(a,2.39,c),(a,b-.02,c)] for a,b,c in e],lambda p:(0,0,n)),mark,dens=8,solid=False,uvrot=True); L.patch(orient([[(a,2.39,c-n*.01),(a,b-.02,c-n*.01)] for a,b,c in e],lambda p:(0,0,-n)),mark,dens=4,solid=False,uvrot=True)
    for x in(x0,x1): L.box(x-.07,x+.07,0,h+.5,zf-.07,zf+.07,tone,skip='b',dens=6)
    BUD.append((x0,x1,zf,n,h,sign))
    for z in(z0,z1): L.beam((x0,h+.02,z),(x1,h+.02,z),.07,.07,'steel',solid=False,dens=6); L.rail('Budendach',[(x0,h+.06,z),(x1,h+.06,z)],'metal',group='Budendach')
BUD=[]
bude(24.6,28.8,27,30.6,3.0,'blau','markise','s_schiess'); bude(31.2,35.4,27,30.6,3.0,'weiss','markise2','s_zucker','gelb'); bude(37.8,41.,27,30.6,3.0,'blau','markise3','s_pommes'); bude(-16.6,-12.4,18.8,22.4,3.0,'weiss','markise','s_lose','tuerkis')
# Riesenlutscher als Slalom, Bänke, Blumenkästen, Rails
Zn('Platz')
for x0,x1,z0,z1 in((-12.6,-8.8,24.2,25.),(9.6,13.2,2.2,3.0) if False else (-4,-.6,-.0,-.0) if False else (9.4,12.9,-12.6,-11.8),): ledge(x0,x1,z0,z1,0,.5,'Parkbank','concwall')
for x,z in((-14.6,8.),(11.4,20.) if False else (9.6,19.4),(-10.4,29.6)): ledge(x-1.15,x+1.15,z-1.15,z+1.15,0,.52,'Blumenkasten','concwall'); L.flat(x-.95,x+.95,z-.95,z+.95,.53,'gras',dens=8,solid=False)
handrail([(-9.2,.5,17.8),(-9.2,.5,24.6)],'Flatbar West',[((-9.2,.5,18.1),0),((-9.2,.5,21.2),0),((-9.2,.5,24.3),0)]); handrail([(7.4,.55,18.4),(7.4,.55,22.),(7.4,.28,25.4)],'Kinkrail',[((7.4,.55,18.7),0),((7.4,.55,22.),0),((7.4,.3,25.1),0)])
ledge(-3.2,3.2,20.2,22.2,0,.30,'Manual Pad','plywood'); handrail([(4.6,.6,-24.4),(13.6,.6,-24.4)],'Hafenrail',[((4.9,.6,-24.4),0),((9.1,.6,-24.4),0),((13.3,.6,-24.4),0)])
ledge(20.6,28.4,4.6,5.4,0,.45,'Beckenbank'); ledge(33.,39.8,4.6,5.4,0,.45,'Beckenbank'); ledge(24.8,40.4,35.4,36.3,0,.5,'Gassenbank','steg'); kicker((20.6,0,33.),(1,0),0.01,0.01,0.01) if False else None
kicker((46.2,0,20.5),(0,-1),2.8,2.2,.8) if False else None; kicker((36.,0,14.),(-1,0),3.2,3.,1.1,curve=.4); ledge(27.6,31.4,12.6,15.4,0,.9,'Bühne','planks',dens=11)
# Oben-Kante der Tunnelausfahrt Ost
Zn('Platz'); ex0,ex1,ez0,ez1=ERA
for x,n in((ex0,1),(ex1,-1)): K.wall((x,ez0),(x,ez1),CY,0,(n,0),'concwall',dens=7); L.box(*sorted((x,x-n*.22)),0,.42,ez0,ez1,'concwall',skip='b',dens=7); L.beam((x-n*.0,.42,ez0),(x,.42,ez1),.05,.05,'steel',solid=False,dens=5); L.rail('Tunnelkante',[(x,.45,ez0),(x,.45,ez1)],'ledge',group='Tunnelkante')
K.wall((ex0,ez0),(ex1,ez0),CC,0,(0,1),'concwall',dens=6); L.box(ex0,ex1,0,.42,ez0-.22,ez0,'concwall',skip='b',dens=6)
K.ramp((43.7,CY,ez0),(43.7,0,ez1),ex1-ex0,'cfloor',b=.55,base=CY-.1,side='concwall',n=24,dens=10,surf='concrete')
# ================= Karussell und Schiffschaukel: feste Teile
CA=(18.,0,14.); lathe(CA,[(7.3,0),(6.15,.27)],'steel',lambda p:(p[0]-18,5,p[2]-14),seg=48,dens=9,surf='metal'); lathe(CA,[(6.15,.27),(6.05,.27),(6.05,0)],'steel',UP,seg=48,dens=4,solid=False)
SHC=(-3.,9.4,-27.7); 
for s in(-1,1):
    for g in(-1,1): L.tube([(SHC[0]+g*5.,0,SHC[2]+s*2.5),(SHC[0],SHC[1],SHC[2]+s*2.1)],.17,'dblau',seg=9,dens=5,solid=True); lathe((SHC[0]+g*5.,0,SHC[2]+s*2.5),[(.5,0),(.45,.25),(.01,.25)],'concrete',lambda p,g=g,s=s:(p[0]-SHC[0]-g*5,.5,p[2]-SHC[2]-s*2.5),seg=12,parts=1,dens=5)
    L.beam((SHC[0]-2.6,4.5,SHC[2]+s*2.31),(SHC[0]+2.6,4.5,SHC[2]+s*2.31),.12,.16,'dblau',solid=False,dens=5)
L.tube([(SHC[0],SHC[1],SHC[2]-2.3),(SHC[0],SHC[1],SHC[2]+2.3)],.16,'gelb',seg=10,dens=5)
# ================= Riesenrad: Ständer
WC=(-33.,14.7,-22.); WR=12.
for s in(-1,1):
    for g in(-1,1): L.tube([(WC[0]+g*6.4,0,WC[2]+s*2.5),(WC[0],WC[1],WC[2]+s*1.7)],.22,'gelb',seg=10,dens=4,solid=True); lathe((WC[0]+g*6.4,0,WC[2]+s*2.5),[(.65,0),(.6,.3),(.01,.3)],'concrete',lambda p,g=g,s=s:(p[0]-WC[0]-g*6.4,.5,p[2]-WC[2]-s*2.5),seg=12,parts=1,dens=5)
    L.beam((WC[0]-3.6,6.4,WC[2]+s*2.13),(WC[0]+3.6,6.4,WC[2]+s*2.13),.16,.2,'gelb',solid=False,dens=4)
L.tube([(WC[0],WC[1],WC[2]-1.95),(WC[0],WC[1],WC[2]+1.95)],.32,'rot',seg=14,dens=5)
for s in(-1,1): K.ramp((-33.+s*5.2,0,-22.),(-33.+s*1.34,.50,-22.),2.6,'planks',b=.3,base=0,side='planks',n=8,dens=9,surf='wood'); L.beam((-33.+s*1.36,.47,-23.3),(-33.+s*1.36,.47,-20.7),.05,.05,'gelb',solid=False,dens=6)
# Hafenmole neben der Schiffschaukel
K.ramp((-15.6,0,-24.75),(-7.,2.3,-24.75),2.3,'schiff',b=.5,base=0,side='planks',n=12,dens=11,surf='wood'); K.slab(-7.,1.6,-25.95,-23.6,2.3,'schiff','planks',th=.2,edge='rust',dens=11,ud=4)
for x in(-6.6,-2.7,1.2):
    for z in(-25.7,-23.85): L.tube([(x,0,z),(x,2.1,z)],.09,'planks',seg=8,dens=5,solid=True)
gelaender((-6.8,-23.7),(1.5,-23.7),2.3,'Molengeländer',mat='dblau')
# Schattenspender für bewegte Teile (nur beim Lichtbacken)
L.bakeonly=True
lathe((18,4.5,14),[(6.5,0),(.1,2.)],'rot',UP,seg=24,parts=1,vis=False,light=False,solid=False)
for r in(11.6,12.2): L.tube([(WC[0]+r*math.cos(a),WC[1]+r*math.sin(a),WC[2]+s) for a in np.linspace(0,2*math.pi,33)] if False else [(WC[0]+r*math.cos(a),WC[1]+r*math.sin(a),WC[2]) for a in np.linspace(0,2*math.pi,33)],.16,'rot',vis=False,light=False)
L.bakeonly=False
