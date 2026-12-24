# ================= Wohnring: flach gebaut, vom Grafikteil zum Rad gebogen. Umlauf 40·pi m, Naht bei x = ±RC/2
Zn('Ring'); RR=20.; RC=2*math.pi*RR; H2=RC/2; RB_=9.; RH=8.6
_i0=len(L.p); _c0=len(L.col)
N_=[(-H2,-37.),(-21.,-6.),(6.,33.),(51.,H2)]; S_R=[(-H2,-49.),(-34.,9.),(24.,37.),(53.,H2)]   # Abschnitte mit runder Bande
RQR,RQH=2.7,2.4; rqo=RQR*math.sin(math.acos(1-RQH/RQR)); ZF=RB_-.0-1.7-rqo   # Fuß der Bande
def bogenx(P,m=1.6):   # Raster in x fein genug für die Krümmung
    P=np.asarray(P,float); d=np.abs(np.diff(P[...,0],axis=0)).max() if len(P)>1 else 0; e=np.abs(np.diff(P[...,0],axis=1)).max() if P.shape[1]>1 else 0
    return max(1,math.ceil(d/m)),max(1,math.ceil(e/m))
# Boden in Streifen: Laufbahn in der Mitte, Parkett und Teppich an den Seiten
for x0,x1 in[(-H2+RC*k/10,-H2+RC*(k+1)/10) for k in range(10)]:
    L.flat(x0,x1,-ZF,-2.2,FR,'parkett',dens=8); L.flat(x0,x1,-2.2,2.2,FR,'schalet',dens=8); L.flat(x0,x1,2.2,ZF,FR,'parkett',dens=8); L.flat(x0,x1,-RB_,RB_,FR+RH,'wandd0',up=False,dens=3)
def lueck(S): return [(a[1],b[0]) for a,b in zip(S[:-1],S[1:])]
for s,S in((-1,N_),(1,S_R)):
    for a,b in S:
        L.quarter((a,FR,s*ZF),(b,FR,s*ZF),(0,0,s),RQR,RQH,1.7,'schale',sides=(a>-H2+.1,b<H2-.1),name='Ring-Bande',side_mat='oranger',dmat='hex',dens=8); L.rails[-1]['group']='Ring-Bande%d%.0f'%(s,a)
    for a,b in lueck(S): K.floor(a,b,*sorted((s*ZF,s*RB_)),FR,'teppichr' if a<-20 or 8<a<10 else 'hex',dens=8,split=13)
# Seitenwände mit Fensterbändern zum All
FY0,FY1=FR+3.6,FR+7.4
for s in(-1,1):
    hs=[]; x=-H2+3.2
    while x+6.4<H2: hs.append((x+H2,x+H2+6.4,FY0,FY1)); x+=RC/14
    if s<0: hs=[h for h in hs if not(h[0]<H2+4 and h[1]>H2-4)]
    else: hs=[h for h in hs if not(h[0]<H2+49 and h[1]>H2+41)]
    tuer=[(H2-3.,H2+3.,FR,FR+4.6)] if s<0 else [(H2+42.,H2+48.,FR,FR+4.6)]
    wandl((-H2,s*RB_),(H2,s*RB_),FR,FR+RH,(0,-s),'wand',hs+tuer,dens=5.5,split=9)
    for a,b,c,d in hs:
        x0,x1=a-H2,b-H2; o=s*(RB_+.35); K.floor(x0,x1,*sorted((s*RB_,o)),c,'oranger',dens=5); K.floor(x0,x1,*sorted((s*RB_,o)),d,'oranger',up=False,dens=5); [K.wall((q,s*RB_),(q,o),c,d,(n,0),'oranger',dens=5) for q,n in((x0,1),(x1,-1))]
        for k in range(4): u,v=x0+(x1-x0)*k/4,x0+(x1-x0)*(k+1)/4; glas((u,c,o),(v,c,o),(v,d,o),(u,d,o))
        for u in(x0+(x1-x0)/2,): L.beam((u,c,o),(u,d,o),.12,.12,'stahl',dens=4)
portal('ring_n',0.,FR,-RB_,1); portal('ring_s',45.,FR,RB_,-1); nische(0.,FR,-RB_,1,6.,4.6); nische(45.,FR,RB_,-1,6.,4.6)
# Aufbauten auf der Laufbahn
for s,x in((-1,-20.),(1,-7.)): K.ramp((x,FR,0),(x-s*4.4 if s<0 else x-4.4,FR+1.3,0),4.4,'oranger',b=.5,base=FR,side='wandd',dens=10,surf='ramp_concrete')
for x,n in((-15.6,1),(-11.4,-1)): K.q((x,FR,-2.2),(x,FR,2.2),(x,FR+1.3,2.2),(x,FR+1.3,-2.2),(n,0,0),'wandd',dens=6)
for x0,x1,z,h in((10.,17.,-1.4,.5),(12.,19.,1.4,.7),(-46.,-38.,0.,.6)): kiste(x0,x1,z-.45,z+.45,FR,FR+h,'weissr','Ringbank','ns')
for x0,x1,z in((26.,34.,0.),(-58.,-50.,1.2)): handrail([(x0,FR+.75,z),(x1,FR+.75,z)],'Ringstange',[((x,FR+.75,z),FR) for x in np.linspace(x0+.3,x1-.3,5)],r=.04,mat='gelb',group='Ringstange%.0f'%x0)
K.ramp((56.,FR,0),(51.6,FR+1.1,0),3.6,'petrol',b=.5,base=FR,side='wandd',dens=10,surf='ramp_concrete'); K.q((51.6,FR,-1.8),(51.6,FR,1.8),(51.6,FR+1.1,1.8),(51.6,FR+1.1,-1.8),(-1,0,0),'wandd',dens=6)
# Endlosschiene unter der Decke: läuft ganz herum
xs=np.linspace(-H2,H2,81); [L.tube([(x,FR+3.5,0) for x in xs[i:i+9]],.07,'gelb',seg=8,dens=6,solid=True) for i in range(0,80,8)]; L.rail('Endlosschiene',[(x,FR+3.57,0) for x in np.linspace(-H2-8,H2+8,90)],'metal')
for x in xs[:-1:5]: L.tube([(x,FR+3.5,.0),(x,FR+RH,.0)],.035,'stahl',seg=6,dens=4,solid=True)
# Wohnnischen: Trennwände, Küche, Garten, Sport
for s,S in((-1,N_),(1,S_R)):
    for a,b in lueck(S):
        for q,n in((a,1),(b,-1)): L.box(*sorted((q,q-n*.02)),FR,FR+.01,*sorted((s*ZF,s*RB_)),'stahl',skip='bnswe',dens=3)
kiste(-47.,-40.,7.6,8.9,FR,FR+.95,'weissr','Küchenzeile','n'); kiste(-46.,-41.,5.2,6.,FR,FR+.8,'petrol','Küchentheke','ns'); kiste(11.,22.,7.4,8.9,FR,FR+.6,'petrol','Ringbeet','n'); K.floor(11.2,21.8,7.6,8.9,FR+.62,'erde',dens=7)
kiste(-35.,-32.,-8.9,-6.6,FR,FR+.55,'oranger','Bett','s') ; kiste(35.,37.,-8.8,-7.,FR,FR+.5,'oranger','Turnkasten','s'); kiste(38.,40.,-8.8,-7.,FR,FR+.8,'oranger','Turnkasten','s'); kiste(41.,43.,-8.8,-7.,FR,FR+1.1,'oranger','Turnkasten','s')
# Unterteilung: alle Ringflächen auf höchstens 1,6 m in x teilen, dann über die Naht hinaus fortsetzen (Kollision und Lichtberechnung)
for p in L.p[_i0:]:
    P=p['P']; nu,nv=bogenx(P); uv=p['uv']
    if nu>1 or nv>1:
        def ref(A,n,ax): 
            m=A.shape[ax]; t=np.linspace(0,m-1,(m-1)*n+1); i=np.minimum(t.astype(int),m-2); f=t-i; A=np.moveaxis(A,ax,0); R_=A[i]*(1-f).reshape(-1,*[1]*(A.ndim-1))+A[i+1]*f.reshape(-1,*[1]*(A.ndim-1)); return np.moveaxis(R_,0,ax)
        for k in('P','uv','U','W'): p[k]=ref(ref(np.asarray(p[k],float),nu,0),nv,1)
_ko=[(s,T) for s,T in L.col[_c0:]]
for s,T in _ko:
    for d in(-RC,RC):
        Q=T+np.array([d,0,0]); m=(Q[...,0].max(1)>-H2-18)&(Q[...,0].min(1)<H2+18); m.any() and L.col.append((s,Q[m]))
_n1=len(L.p); L.bakeonly=True
for p in list(L.p[_i0:_n1]):
    for d in(-RC,RC):
        P=p['P']+np.array([d,0,0])
        if P[...,0].max()>-H2-13 and P[...,0].min()<H2+13: _op(L,P,p['mat'],uv=p['uv'],solid=False,light=False,vis=False); L.p[-1]['zone']='Ring'; L.p[-1]['proxy']=True
L.bakeonly=False
