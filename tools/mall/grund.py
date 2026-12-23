# ================= Rohbau
V1A=(-22.,-3.,-9.,9.); V1B=(4.,22.,-9.,9.); V2=(-13.,24.,-11.,11.); SHF=(26.3,28.9,-15.3,-12.7); TRV=(24.,43.,-3.2,3.2); FNT=(8.,20.,-6.,6.); WRP=(-44.4,-39.6,-6.,12.); KINO=(-48.,-14.,-28.,-11.)
def boden(x0,x1,z0,z1,y,mat,hs=(),dens=8,split=14): K.floor(x0,x1,z0,z1,y,mat,hs,dens=dens,split=split)
def decke(x0,x1,z0,z1,y,mat='decke',hs=(),dens=4.2,split=16): K.floor(x0,x1,z0,z1,y,mat,hs,up=False,dens=dens,split=split)
def kante(h,y,y0,mat='weiss',col='p',sides='nswe',neonl=True):
    """Deckenkante rund um eine Öffnung h=(x0,x1,z0,z1), mit Leuchtband"""
    x0,x1,z0,z1=h
    for s,a,b,n in(('n',(x0,z0),(x1,z0),(0,1)),('s',(x0,z1),(x1,z1),(0,-1)),('w',(x0,z0),(x0,z1),(1,0)),('e',(x1,z0),(x1,z1),(-1,0))):
        if s not in sides: continue
        K.wall(a,b,y0,y,n,mat,dens=7,split=14); o=np.array(n)*.04; a=np.array(a,float)+o;b=np.array(b,float)+o; d=(b-a)/np.linalg.norm(b-a); L.beam((a[0],y-.03,a[1]),(b[0],y-.03,b[1]),.10,.07,'messing',solid=False,dens=4)
        if neonl:
            m=max(1,int(np.linalg.norm(b-a)/6)); 
            for i in range(m): p=a+(b-a)*(i+.06)/m; q=a+(b-a)*(i+.94)/m; ym=(y+y0)/2-.05; NEONL.append(dict(a=[p[0],ym,p[1]],b=[q[0],ym,q[1]],col=list(NC[col]),e=9,n=[n[0],0,n[1]])); L.tube([(p[0],ym,p[1]),(q[0],ym,q[1])],.035,'neon_'+col,seg=6,solid=False,light=False)
# --- Außenhülle innen (Flure)
def flurwand(y,x,n,mat,off=(),z0=-KZ,z1=KZ):
    """Stirnwand des Flurs bei x mit Öffnungen off=[(za,zb,hoehe)]"""
    zs=sorted({z0,z1,*[v for o in off for v in o[:2]]})
    for a,b in zip(zs[:-1],zs[1:]):
        o=[q for q in off if q[0]<(a+b)/2<q[1]]; K.wall((x,a),(x,b),y+(o[0][2] if o else 0),y+CH,(n,0),mat,dens=7,split=12)
OP=[(-4.,4.,CH)]
Zn('EG'); boden(WX,EX,-KZ,KZ,EG,'terrazzo',[TRV,FNT,SHF,(-24.,7.,-9.5,9.5)],dens=9); boden(-24.,7.,-9.5,9.5,EG,'karo',dens=9)
decke(WX,EX,-KZ,KZ,EG+CH,hs=[(V1A[0],V1A[1],V1A[2],V1A[3]),V1B,SHF]); flurwand(EG,EX,-1,'mint',OP)
Zn('OG1'); boden(WX,EX,-KZ,KZ,O1,'terrazzo',[V1A,V1B,SHF],dens=9); decke(WX,EX,-KZ,KZ,O1+CH,hs=[V2,SHF,WRP]); flurwand(O1,EX,-1,'rosa',OP); kante(V1A,O1,EG+CH,'weiss','p','nse'); kante(V1B,O1,EG+CH,'weiss','p'); kante((V1A[0],V1A[1],V1A[2],V1A[3]),O1,EG+CH,'weiss','p','w',False)
Zn('OG2'); boden(WX,EX,-KZ,KZ,O2,'karo2',[V2,SHF,WRP,KINO,(24.,EX,-KZ,KZ)],dens=8); boden(24.,EX,-KZ,KZ,O2,'schach',[SHF],dens=8); decke(WX,EX,-KZ,KZ,O2+CH,hs=[V2,SHF,KINO]); flurwand(O2,EX,-1,'creme',OP); flurwand(O2,WX,1,'creme',z0=-11.); kante(V2,O2,O1+CH,'weiss','c'); kante(WRP,O2,O1+CH,'weiss','c',neonl=False)
Zn('OG1'); flurwand(O1,WX,1,'rosa',[(-13.,13.,CH)])
Zn('EG'); flurwand(EG,WX,1,'mint',[(-13.,13.,CH)])
# --- Westfassade: zwei Geschosse Glas mit Pfosten
for y,z_ in((EG,'EG'),(O1,'OG1')):
    Zn(z_)
    for i in range(7): z=-13+i*26/6; L.box(WX-.16,WX+.10,y,y+CH,z-.09,z+.09,'stahl',skip='tb',dens=5)
    for h in(.12,2.7,CH-.08): L.beam((WX,y+h,-13),(WX,y+h,13),.12,.12,'stahl',solid=False,dens=4)
    for i in range(6): a=-13+i*26/6+.09;b=a+26/6-.18; glas((WX,y+.18,a),(WX,y+.18,b),(WX,y+CH-.14,b),(WX,y+CH-.14,a),1)
    solid(WX-.5,WX-.02,y,y+CH,-13.2,13.2,'glass')
# --- Säulen im Atrium
for y,z_,hs in((EG,'EG',V1B),(O1,'OG1',V1B)):
    Zn(z_)
    for x in(-34.,-25.,-1.,7.5,23.6,36.):
        for z in(-13.,13.):
            if abs(x-27.6)<2.4 and z<0: continue
            if y==O1 and x==7.5: continue
            pfeiler(x,z,y)
Zn('OG2')
for x in(-34.,-25.,-1.,11.,36.):
    for z in(-14.2,14.2):
        if x<-14 and z<0: continue
        pfeiler(x,z,O2,mat='marmor')
# ================= Brüstungen
Zn('OG1')
brust((-20.6,-9),(-3,-9),O1,'Galerie Nord West'); brust((-20.6,9),(-3,9),O1,'Galerie Süd West'); brust((4,-9),(12.4,-9),O1,'Galerie Nord'); brust((15.6,-9),(22,-9),O1,'Galerie Nord'); brust((4,9),(12.4,9),O1,'Galerie Süd'); brust((15.6,9),(22,9),O1,'Galerie Süd'); brust((22,-8.8),(22,-2.),O1,'Galerie Ost'); brust((22,2.),(22,8.8),O1,'Galerie Ost'); brust((4,-8.8),(4,8.8),O1,'Brücke Ost')
brust((-3,-8.8),(-3,-3.6),O1,'Brücke West'); brust((-3,3.6),(-3,8.8),O1,'Brücke West'); brust((-22,-8.8),(-22,-3.6),O1,'Galerie West'); brust((-22,3.6),(-22,8.8),O1,'Galerie West')
Zn('OG2')
brust((-12.8,-11),(9.4,-11),O2,'Ring Nord'); brust((13.,-11),(24,-11),O2,'Ring Nord Ost'); brust((-12.8,11),(4.,11),O2,'Ring Süd'); brust((7.6,11),(24,11),O2,'Ring Süd Ost'); brust((24,-10.8),(24,-1.8),O2,'Ring Ost'); brust((24,1.8),(24,10.8),O2,'Ring Ost'); brust((-13,-10.8),(-13,-3.6),O2,'Ring West'); brust((-13,3.6),(-13,10.8),O2,'Ring West')
brust((-44.4,-5.8),(-44.4,11.),O2,'Rampengeländer'); brust((-39.6,-5.8),(-39.6,11.),O2,'Rampengeländer'); brust((-44.2,12),(-39.8,12),O2,'Rampengeländer Süd')
# Rampe OG2 -> OG1 (West)
Zn('OG1'); K.ramp((-42.,O1,12.),(-42.,O2,-6.),4.5,'noppen',b=.55,side='petrol',und='petrol',th=.22,n=22,dens=9,surf='metal')
for s in(-1,1): e=[(-42+s*2.2,O1+ST*(t*.45+(t*t*(3-2*t))*.55)+.10,12-18*t) for t in np.linspace(0,1,23)]; L.tube(e,.06,'stahl',seg=8,dens=6); L.rail('Rampenkante',[(a,b+.06,c) for a,b,c in e],'metal',group='Rampenkante'+('W' if s<0 else 'O'))
# ================= Rolltreppen
def rolltreppe(x0,y0,x1,y1,zc,name,v=1.5,band=False,unter=True):
    """Zwei Spuren (ab/auf) und in der Mitte eine Edelstahlrampe; Fuß x0,y0, Kopf x1,y1"""
    d=1 if x1>x0 else -1; w=1.8; f=lambda x:y0+(y1-y0)*(x-x0)/(x1-x0); n=lambda p:(0,1,0)
    for zz,dirn in((zc-2.4,-1),(zc+2.4,1)):
        a,b=((x0,y0),(x1,y1)) if dirn>0 else ((x1,y1),(x0,y0)); BELTS.append(dict(a=[a[0],a[1],zz],b=[b[0],b[1],zz],w=w,v=v,style='band' if band else 'stufen'))
        L.patch(orient([[(x0,y0-.10,zz-w/2),(x0,y0-.10,zz+w/2)],[(x1,y1-.10,zz-w/2),(x1,y1-.10,zz+w/2)]],n),'steel',dens=8,solid=False)
        for g in(-1,1):   # Wangen mit Gummihandlauf
            z=zz+g*(w/2+.09); pr=[(x0-d*.9,y0+.92),(x0-d*.2,y0+.98),(x0+d*.8,f(x0+d*.8)+.94),(x1-d*.8,f(x1-d*.8)+.94),(x1+d*.2,y1+.98),(x1+d*.9,y1+.92)]
            for i in range(len(pr)-1):
                p,q=pr[i],pr[i+1]; lo=lambda x:min(max(f(x),min(y0,y1)),max(y0,y1))-(.0 if not(min(x0,x1)<x<max(x0,x1)) else .16)
                for h in(-1,1): L.patch(orient([[(p[0],lo(p[0]),z+h*.07),(p[0],p[1]-.05,z+h*.07)],[(q[0],lo(q[0]),z+h*.07),(q[0],q[1]-.05,z+h*.07)]],lambda _:(0,0,h)),'stahl',dens=7)
            L.tube([(a,b,z) for a,b in pr],.055,'gummi',seg=8,dens=6); L.rail(name,[(a,b+.055,z) for a,b in pr],'metal',group=name+'%+d%+d'%(dirn,g))
            for h in(-1,1): leucht([(x0+d*.6,f(x0+d*.6)+.10,z+h*.08),(x1-d*.6,f(x1-d*.6)+.10,z+h*.08)],'c' if not band else 'g',.018)
        for x,y in((x0,y0),(x1,y1)): L.flat(x-.35,x+.35,zz-w/2,zz+w/2,y+.006,'stahl',dens=9,solid=False)
    # Mittelrampe
    hw=1.32; L.patch(orient([[(x,f(x),zc-hw),(x,f(x),zc+hw)] for x in np.linspace(x0,x1,7)],n),'stahl',dens=11,surf='metal')
    if unter:
        for z0,z1 in((zc-3.48,zc+3.48),): L.patch(orient([[(x0,y0-.55 if y0>UG+.5 else y0,z0),(x0,y0-.55 if y0>UG+.5 else y0,z1)],[(x1,y1-.95,z0),(x1,y1-.95,z1)]],lambda _:(0,-1,0)),'weiss',dens=5)
        for z,g in((zc-3.48,-1),(zc+3.48,1)): L.patch(orient([[(x0,y0-(.55 if y0>.5 else 0),z),(x0,y0+.02,z)],[(x1,y1-.95,z),(x1,y1+.02,z)]],lambda _:(0,0,g)),'weiss',dens=7)
geo.TILE.update(gummi=1.0); geo.SURF.update(gummi='metal')
Zn('EG'); rolltreppe(-7.,EG,-22.,O1,0.,'Rolltreppe EG')
Zn('OG1'); rolltreppe(.6,O1,-13.,O2,0.,'Rolltreppe OG')
# Absprungkanten an den Enden der Mittelrampen
Zn('EG'); rolltreppe(43.,UG,24.,EG,0.,'Rollband',v=1.9,band=True,unter=False)
L.patch(orient([[(24.,EG-.4,-3.2),(24.,EG,-3.2)],[(24.,EG-.4,3.2),(24.,EG,3.2)]],lambda _:(1,0,0)),'weiss',dens=6)
for z,g in((-3.2,1),(3.2,-1)): K.wall((24.,z),(43.,z),UG+CH,EG,(0,g),'weiss',dens=6)
K.wall((43.,-3.2),(43.,3.2),UG+CH,EG,(-1,0),'weiss',dens=6)
brust((24.2,-3.4),(42.8,-3.4),EG,'Rollbandbrüstung'); brust((24.2,3.4),(42.8,3.4),EG,'Rollbandbrüstung'); brust((43.2,-3.2),(43.2,3.2),EG,'Rollbandkopf')
# ================= Brunnen (trocken, Bowl)
FC=(14.,0.,0.); FR=5.2; FD=1.15; R0=2.0; m_=math.acos(1-FD/R0); bank=[(FR-R0*math.sin(m_)+R0*math.sin(a),-FD+R0*(1-math.cos(a))) for a in np.linspace(m_,0,9)]
lathe(FC,bank,'rosaf',lambda p:(FC[0]-p[0],1,-p[2]),seg=56,dens=13,surf='ramp_concrete'); lathe(FC,[(bank[-1][0],-FD),(.95,-FD)],'rosaf',UP,seg=48,dens=11,uvs=2.); ring_sq(FC,FR+.55,6.0,'karo2',UP,seg=64,uvs=4.8,dens=9); lathe(FC,[(FR,0),(FR+.55,0)],'marmor',UP,seg=56,dens=10)
lathe(FC,[(.95,-FD),(.95,.35),(1.15,.45)],'marmor',lambda p:(p[0]-FC[0],0,p[2]),seg=24,dens=10); lathe(FC,[(1.15,.45),(.01,.45)],'marmor',UP,seg=24,dens=9)
A_=np.radians(np.arange(0,360,9)); L.tube([(FC[0]+FR*math.cos(a),.0,FR*math.sin(a)) for a in A_],.04,'messing',seg=8,dens=7,closed=True); L.rail('Brunnenrand',[(FC[0]+FR*math.cos(a),.045,FR*math.sin(a)) for a in A_],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=[FC[0],FC[2]]
for q in range(24): a=q*math.pi/12; b=a+math.pi/12*.9; leucht([(FC[0]+(FR-.03)*math.cos(t),-.12,(FR-.03)*math.sin(t)) for t in(a,(a+b)/2,b)],'c',.022)
for q in range(6): a=q*math.pi/3+.3; licht(FC[0]+3.6*math.cos(a),-.55,3.6*math.sin(a),26,NC['c'])
# ================= Schwebender Neonring
Zn('OG2'); RY=O2+2.0; RR=4.3; A_=np.radians(np.arange(0,360,7.5)); C_=np.array([(FC[0]+RR*math.cos(a),RY,RR*math.sin(a)) for a in A_]); L.tube([tuple(p) for p in C_],.09,'stahl',seg=8,dens=6,closed=True); L.rail('Neonring',[(p[0],RY+.09,p[2]) for p in C_],'metal',closed=True,group='Neonring')
for dr,c in((-.16,'p'),(.16,'c')):
    for q in range(12): t=np.linspace(q*math.pi/6+.03,(q+1)*math.pi/6-.03,5); leucht([(FC[0]+(RR+dr)*math.cos(a),RY-.03,(RR+dr)*math.sin(a)) for a in t],c,.03)
for q in range(8): a=q*math.pi/4; licht(FC[0]+RR*math.cos(a),RY-.35,RR*math.sin(a),38,NC['p' if q%2 else 'c'])
for q in range(6): a=q*math.pi/3; L.tube([(FC[0]+RR*math.cos(a),RY,RR*math.sin(a)),(FC[0]+RR*math.cos(a)*1.0,DA+1.4,RR*math.sin(a))],.014,'steel',seg=5,dens=2)
# ================= Tiefgarage
Zn('UG'); TW=(43.7,EX,-4.,4.); boden(WX,EX,-TZ,TZ,UG,'garage',dens=8,split=15); decke(WX,EX,-TZ,TZ,UG+CH,'concwall',[TRV,SHF,(8.6,19.4,-5.4,5.4)],dens=4)
for a,b,n in(((WX,-TZ),(EX,-TZ),(0,1)),((WX,TZ),(EX,TZ),(0,-1)),((WX,-TZ),(WX,TZ),(1,0))): K.wall(a,b,UG,UG+CH,n,'concwall',dens=7,split=14); a=np.array(a)+np.array(n)*.012;b=np.array(b)+np.array(n)*.012; K.wall(a,b,UG+.9,UG+1.5,n,'gelb',dens=4,split=20,solid=False)
flurwand(UG,EX,-1,'concwall',OP,-TZ,TZ)
K.box if False else None
L.box(8.4,19.6,UG+CH-.55,UG+CH,-5.6,5.6,'concwall',skip='t',dens=5)   # Unterseite des Brunnens
for x in range(-40,46,8):
    for z in(-20.,-9.,9.,20.):
        if 24<x<44 and abs(z)<8: continue
        L.box(x-.35,x+.35,UG,UG+CH,z-.35,z+.35,'concwall',skip='tb',dens=8); K_=.012; L.box(x-.36,x+.36,UG+.15,UG+1.15,z-.36,z+.36,'gelb' if (x//8)%2 else 'schwarz',skip='tb',dens=5,solid=False)
# ================= Parkhausspirale
Zn('TURM'); HC=np.array([59.,0.,0.]); r0,r1=6.6,11.5; TT=5; PH=lambda th:DA+(th-math.pi)*ST/(2*math.pi)   # Höhe zum Winkel (abwärts mit fallendem Winkel)
def hp_(r,th,y=None): return HC+np.array([r*math.cos(th),PH(th) if y is None else y,r*math.sin(th)])
dl=math.asin(4./r1); seg=8*TT; ths=np.linspace(math.pi,math.pi-2*math.pi*TT,seg*6+1)
for i in range(seg):
    T_=ths[i*6:i*6+7]; L.patch(orient([[hp_(r,t) for r in(r0,(r0+r1)/2,r1)] for t in T_],UP),'granit' if False else 'garage',dens=6.5,uv=None); L.patch(orient([[hp_(r,t)-[0,.35,0] for r in(r0-.25,r1+.25)] for t in T_],DN),'concwall',dens=3.5)
def ring_(r,ths_,h0,h1,ref,mat='concwall',dens=5,abs_=None):
    for i in range(0,len(ths_)-1,8):
        T_=ths_[i:i+9]
        if len(T_)>1: L.patch(orient([[hp_(r,t)+[0,h0,0],hp_(r,t)+[0,h1,0]] for t in T_],lambda p:(ref*(p[0]-HC[0]),0,ref*p[2])),mat,dens=dens)
def kappe(ra,rb,ths_,h,mat='stahl'):
    for i in range(0,len(ths_)-1,8):
        T_=ths_[i:i+9]
        if len(T_)>1: L.patch(orient([[hp_(ra,t)+[0,h,0],hp_(rb,t)+[0,h,0]] for t in T_],UP),mat,dens=6)
tin=ths[ths>math.pi-2*math.pi*TT+.9]; ring_(r0,tin,-.35,.92,1); ring_(r0-.25,tin,-.35,.92,-1); kappe(r0-.25,r0,tin,.92); L.rail('Spirale innen',[hp_(r0-.02,t)+[0,.94,0] for t in tin[::2]],'ledge',group='Spirale innen')
for k in range(TT):
    a,b=math.pi-2*math.pi*k-dl,math.pi-2*math.pi*(k+1)+dl; t=np.linspace(a,b,41); ring_(r1,t,0,.92,-1); ring_(r1+.25,t,-.35,.92,1); kappe(r1,r1+.25,t,.92); L.rail('Spirale außen',[hp_(r1+.02,q)+[0,.94,0] for q in t],'ledge',group='Spirale außen %d'%k)
    for q in(a,b): e=hp_(r1,q);f=hp_(r1+.25,q); K.q(e,f,f+[0,.92,0],e+[0,.92,0],(-math.sin(q)*(-1 if q==a else 1)*-1,0,math.cos(q)*(-1 if q==a else 1)*-1),'concwall',dens=6)
    for q in np.linspace(a-.25,b+.25,5):   # Leuchten an der Decke darüber
        c=hp_(9.1,q); 
        if c[1]<DA-ST*.68: p=hp_(8.5,q)+[0,ST-.45,0];r_=hp_(9.7,q)+[0,ST-.45,0]; neon(tuple(p),tuple(r_),'w' if int(q*7)%5 else 'o',17)
# Verbindungsstücke zu den Etagen, oben und unten eben auslaufend
for k in range(TT+1):
    y=DA-ST*k; Z_=np.linspace(-4,4,9); row=[]
    for z in Z_:
        th=math.pi-math.asin(z/r1); h=PH(th-2*math.pi*k); h=min(h,DA) if k==0 else (max(h,UG) if k==TT else h); xe=HC[0]+r1*math.cos(th); row.append([(EX,y,z),((EX+xe)/2,(y+h)/2,z),(xe,h,z)])
    L.patch(orient(np.array(row).transpose(1,0,2),UP),'garage',dens=8)
    if k: L.patch(orient(np.array([[ (p[0][0],y+CH+.0,p[0][2]),(p[2][0],p[2][1]+ST-.35 if k<=TT else 0,p[2][2])] for p in row]).transpose(1,0,2),DN),'concwall',dens=4)
    if k: 
        for z,g in((-4.,1),(4.,-1)): xe=HC[0]-math.sqrt(r1*r1-16); K.wall((EX,z),(xe+.1,z),y,y+CH+.6,(0,g),'concwall',dens=6)
        if k<TT: licht(47.2,y+CH-.5,0,60,(1,.9,.76))
for sgn,k,y in((1,0,DA),(-1,TT,UG)):   # flache Enden
    t=np.linspace(math.pi,math.pi+sgn*dl,6); L.patch(orient([[hp_(r,q,0)*[1,0,1]+[0,y,0] for r in(r0,r1)] for q in t],UP),'garage',dens=7); q=math.pi+sgn*dl; e,f=[hp_(r,q,0)*[1,0,1]+[0,y,0] for r in(r0,r1)]; K.q(e,f,f+[0,1.6 if sgn>0 else ST-.4,0],e+[0,1.6 if sgn>0 else ST-.4,0],(sgn*math.sin(q),0,-sgn*math.cos(q)),'concwall',dens=6)
K.disc((HC[0],UG,HC[2]),r0,'garage',1,40,dens=7); lathe(HC*[1,0,1]+[0,0,0],[(.9,UG),(.9,DA+2.2)],'concwall',lambda p:(p[0]-HC[0],0,p[2]),seg=20,dens=4)
L.patch(orient([[hp_(r1+.25,t,0)*[1,0,1]+[0,UG,0],hp_(r1+.25,t,0)*[1,0,1]+[0,.9,0]] for t in np.linspace(math.pi-dl,-math.pi+dl,41)],lambda p:(HC[0]-p[0],0,-p[2])),'concwall',dens=4)
for i in range(12):
    a=math.pi+math.pi/12+i*math.pi/6
    if abs(math.cos(a)+1)<.05: continue
    c=HC+[12.0*math.cos(a),0,12.0*math.sin(a)]; L.tube([(c[0],0,c[2]),(c[0],DA+.8,c[2])],.24,'concwall',seg=8,dens=3,solid=True)
# unsichtbare Hülle des Turms
L.patch(orient([[HC*[1,0,1]+[12.*math.cos(t),UG,12.*math.sin(t)],HC*[1,0,1]+[12.*math.cos(t),50,12.*math.sin(t)]] for t in np.linspace(math.pi-dl*.9,-math.pi+dl*.9,49)],lambda p:(HC[0]-p[0],0,-p[2])),'concrete',vis=False,light=False,surf='glass')
# Boden unter der letzten Windung der Spirale
Zn('TURM')
for q0 in np.linspace(math.pi,-math.pi,13)[:-1]: L.patch(orient([[(HC[0]+r*math.cos(t),UG-.012,r*math.sin(t)) for r in(6.3,8.2,10.,11.78)] for t in np.linspace(q0,q0-math.pi/6,5)],UP),'garage',dens=5)
