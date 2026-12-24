# ================= Zwei Studiohallen (y 0 bis 15,4), Galerien y 8, Fundus im Keller y -8, Dächer y 16, Gasse dazwischen
GY,RY,BY,CE=8.,16.,-8.,15.4; KX0,KX1,KZ0,KZ1=-62.,62.,-52.,60.
M0,M1,Q0,Q1,HZ0,HZ1=-56.,-14.,-2.,42.,-50.,-18.   # Mondhalle x M0..M1, Monsterhalle x Q0..Q1
KA=(-39.,-33.); KAR=6.6; KB=(-27.6,-35.6); KBR=4.2     # Krater
HATCH=(-22.,-16.4,-45.6,-40.4); SKY=(4.,14.,-32.,-24.); COH=(7.6,17.8,-41.4,-33.6)   # Luke über der Rakete, Oberlicht, Loch für den Express
RUT=(-4.,3.4,-13.5,-10.5); GRA=(-24.,-10.,-15.0,-11.0); CUT=(36.,43.,-6.,16.); SHA=(24.4,28.2,-11.2,-7.4); LSH=(42.95,45.55,-22.3,-19.7)
BX0,BX1,BZ0,BZ1=-10.,46.,-46.,-6.
def lochrand(h,y0,y1,mat='concwall',o=(1,1,1,1)):
    for on,a,b,n in zip(o,((h[0],h[2]),(h[0],h[3]),(h[0],h[2]),(h[1],h[2])),((h[1],h[2]),(h[1],h[3]),(h[0],h[3]),(h[1],h[3])),((0,1),(0,-1),(1,0),(-1,0))):
        if on: K.wall(a,b,y0,y1,n,mat,dens=6)
def ramprail(p0,p1,w,b,name,h=.95,mat='stahl',r=.035,s_=(-1,1)):
    p0=np.array(p0,float);p1=np.array(p1,float); H=p1-p0; H[1]=0; d=H/np.linalg.norm(H); q=np.array([-d[2],0,d[0]])*w/2; T=np.linspace(0,1,15)
    for s in s_:
        e=[p0+H*t+np.array([0,(p1[1]-p0[1])*(t*(1-b)+t*t*(3-2*t)*b)+h,0])+q*s*.97 for t in T]; L.tube(e,r,mat,seg=8,dens=7); L.rail(name,[tuple(p+[0,r,0]) for p in e],'metal',group=name+'%+d'%s); [L.tube([p-[0,h,0],p],.022,mat,seg=5,dens=5) for p in e[::2]]
def tor(x0,x1,z,h,t=.4,ax='x',mat='gelb'):   # Laibung einer Türöffnung, z..z+t
    if ax=='x':
        K.wall((x0,z),(x0,z+t),0,h,(1,0),mat,dens=6); K.wall((x1,z),(x1,z+t),0,h,(-1,0),mat,dens=6); K.floor(x0,x1,z,z+t,h,mat,up=False,dens=6); K.floor(x0,x1,z,z+t,0,'vorfeld',dens=6)
    else:
        K.wall((z,x0),(z+t,x0),0,h,(0,1),mat,dens=6); K.wall((z,x1),(z+t,x1),0,h,(0,-1),mat,dens=6); K.floor(z,z+t,x0,x1,h,mat,up=False,dens=6); K.floor(z,z+t,x0,x1,0,'vorfeld',dens=6)
def truss(a,b,y,mat='schwarz',h=.7,w=.5):   # Gitterträger unter der Decke
    a=np.array([a[0],y,a[1]],float);b=np.array([b[0],y,b[1]],float); d=(b-a)/np.linalg.norm(b-a); s=np.array([-d[2],0,d[0]])*w/2; n=max(2,int(np.linalg.norm(b-a)/2.2))
    for o in(s,-s,np.array([0,-h,0])): L.tube([a+o,b+o],.05,mat,seg=5,dens=2.5)
    for i in range(n): p,q=a+(b-a)*i/n,a+(b-a)*(i+1)/n; m=(p+q)/2-[0,h,0]; [L.tube([u,m],.028,mat,seg=4,dens=2) for u in(p+s,p-s,q+s,q-s)]
# ---------- Außenhaut, Wände, Decken, Dächer
OPS=[(20.,30.,0,6.5)]; OPM=[(17.,27.6,0,6.5)]; DOE=(20.,26.,0,5.)
for x0,x1,zone,mi,op,west,ost in((M0,M1,'Mond','sterne',OPS,None,DOE),(Q0,Q1,'Monster','sterne',OPM,DOE,DOE)):
    Zn(zone); im=mi if zone=='Mond' else 'fgrau'
    wandl((x0,HZ0),(x1,HZ0),0,CE,(0,1),im,dens=5); wandl((x0,HZ1),(x1,HZ1),0,CE,(0,-1),im,op,dens=5); wandl((x0,HZ0),(x0,HZ1),0,CE,(1,0),im,[west] if west else [],dens=5); wandl((x1,HZ0),(x1,HZ1),0,CE,(-1,0),im,[ost] if ost else [],dens=5)
    Zn('Dach'); o=[(a+.4,b+.4,c,d) for a,b,c,d in op]; w2=[(west[0]+.4,west[1]+.4,0,5.)] if west else []; o2=[(ost[0]+.4,ost[1]+.4,0,5.)] if ost else []
    for a,b,n,h in(((x0-.4,HZ0-.4),(x1+.4,HZ0-.4),(0,-1),[]),((x0-.4,HZ1+.4),(x1+.4,HZ1+.4),(0,1),o),((x0-.4,HZ0-.4),(x0-.4,HZ1+.4),(-1,0),w2),((x1+.4,HZ0-.4),(x1+.4,HZ1+.4),(1,0),o2)):
        ln_=math.dist(a,b); t0=[(0.,ln_,2.4,2.41)] if 0 else []
        wandl(a,b,-.1,14.2,n,'ltweiss',h,dens=5); wandl(a,b,14.2,RY+.5,n,'frot',dens=5)
    Zn(zone); [tor(x0+a,x0+b,HZ1,d) for a,b,c,d in op]
    if west: tor(HZ0+20,HZ0+26,x0-.4,5.,ax='z')
    if ost: tor(HZ0+20,HZ0+26,x1,5.,ax='z')
    hs=[HATCH] if zone=='Mond' else [SKY,COH]
    K.floor(x0,x1,HZ0,HZ1,CE,'schwarz',hs,up=False,dens=3.2,split=14); Zn('Dach'); K.floor(x0,x1,HZ0,HZ1,RY,'asphalt',hs,dens=6.5,split=14)
    for h in hs: lochrand(h,CE,RY,'stahl')
    # Attika rundum: unten Kasten, oben grindbar; Lücken für Canyonrutsche, Kabelbrücken, Aufzug
    ls=dict(S=[(x0-.4,-54.),(-46.,x1+.4)] if zone=='Mond' else [(x0-.4,x1+.4)],N=[(x0-.4,x1+.4)],W=[(HZ0,HZ1)] if zone=='Mond' else [(HZ0,-40.2),(-37.3,-30.4),(-25.6,HZ1)],O=[(HZ0,-40.2),(-37.3,-30.4),(-25.6,HZ1)] if zone=='Mond' else [(HZ0,-36.6),(-33.4,-22.4),(-19.6,HZ1)])
    for z,k,sk in((HZ1+.2,'S','bs'),(HZ0-.2,'N','bn')):
        for a,b in ls[k]: L.box(a,b,RY,RY+.5,z-.2,z+.2,'concwall',skip=sk,dens=6); L.rail('Dachkante',[(a+.2,RY+.52,z),(b-.2,RY+.52,z)],'ledge',group='Dachkante%s%.0f%.0f'%(k,x0,a))
    for x,k,sk in((x0-.2,'W','bw'),(x1+.2,'O','be')):
        for a,b in ls[k]: L.box(x-.2,x+.2,RY,RY+.5,a,b,'concwall',skip=sk,dens=6); L.rail('Dachkante',[(x,RY+.52,a+.2),(x,RY+.52,b-.2)],'ledge',group='Dachkante%s%.0f%.0f'%(k,x0,a))
    for a,b in [(a,b) for a,b in((-54.,-46.),) if zone=='Mond']: L.box(a,b,RY-.02,RY,HZ1,HZ1+.4,'stahl',skip='b',dens=6)
    for k,x in(('W',x0-.2),('O',x1+.2)):
        g=ls[k]
        for p,q in zip(g[:-1],g[1:]): L.box(x-.2,x+.2,RY-.02,RY,p[1],q[0],'stahl',skip='b',dens=6)
    for x in np.linspace(x0+7,x1-7,4): truss((x,HZ0+.1),(x,HZ1-.1),CE-.1)
# ---------- Mondhalle: graue Ebene mit zwei Kratern, Schwerkraft wie auf dem Mond
Zn('Mond'); QA=(KA[0]-7.4,KA[0]+7.4,KA[1]-7.4,KA[1]+7.4); QB=(KB[0]-4.,KB[0]+4.8,KB[1]-4.8,KB[1]+4.8)
def krater(c,R,T,hx,hz,nm,cx=0.):   # Schale: flacher Grund, Bogen, Kante mit kleinem Wulst
    r_=3.0; f=math.acos(max(-1,1-T/r_)); o=r_*math.sin(f); pr=[(R-o)*k for k in(0.,.55,1.)]; P=[(q,-T) for q in pr]+[(R-o+r_*math.sin(t),-T+r_*(1-math.cos(t))) for t in np.linspace(0,f,12)[1:]]
    lathe((c[0],0,c[1]),P,'mond',lambda p:(c[0]-p[0],2.,c[1]-p[2]),seg=48,parts=6,dens=9,uvs=6.,surf='ramp_concrete')
    pts=[(c[0]+(R+.02)*math.cos(a),.02,c[1]+(R+.02)*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]]; L.tube(pts,.05,'steel',seg=8,dens=5,closed=True); L.rail(nm,[(x,y+.05,z) for x,y,z in pts],'coping',lip=True,closed=True,out='pool'); L.rails[-1]['c']=[c[0],c[1]]
krater(KA,KAR,2.85,0,0,'Großer Krater'); krater(KB,KBR,2.0,0,0,'Kleiner Krater')
def loch(q,c,R):   # Quadrat minus Kreis
    A=[]; seg=48
    for a in np.linspace(0,2*math.pi,seg+1):
        d=np.array([math.cos(a),math.sin(a)]); k=min([(q[1]-c[0])/d[0] if d[0]>1e-9 else 1e9,(q[0]-c[0])/d[0] if d[0]<-1e-9 else 1e9,(q[3]-c[1])/d[1] if d[1]>1e-9 else 1e9,(q[2]-c[1])/d[1] if d[1]<-1e-9 else 1e9]); A.append([(c[0]+d[0]*R,0,c[1]+d[1]*R),(c[0]+d[0]*k,0,c[1]+d[1]*k)])
    A=np.array(A)
    for i in range(0,seg,8): L.patch(orient(A[i:i+9],UP),'mond',dens=8); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/6.,Q[...,2]/6.],2)
    # Ecken: der Strahl trifft die Ecke nur genähert
    for cx in q[:2]:
        for cz in q[2:]:
            ang=math.atan2(cz-c[1],cx-c[0])%(2*math.pi); i=int(ang/(2*math.pi)*seg); L.patch(orient([[A[i][1],(cx,0,cz)],[A[(i+1)%seg][1],(cx,0,cz)]],UP),'mond',dens=8)
loch(QA,KA,KAR); loch(QB,KB,KBR)
K.floor(M0,M1,HZ0,HZ1,0,'mond',[QA,QB],dens=7.5,split=12)
L.quarter((-46.,0,-47.2),(-27.,0,-47.2),(0,0,-1),2.6,2.6,.2,'mond',name='Mond-Quarter',dmat='mond',side_mat='fels',dens=10)
# Mondfähre: hängt als Landeziel über dem großen Krater
FAE=(KA[0],8.6,KA[1])
lathe(FAE,[(2.3,-1.0),(2.6,-.6),(2.6,.0),(2.45,.1)],'folie',lambda p:(p[0]-FAE[0],0,p[2]-FAE[2]),seg=8,parts=8,dens=9); K.disc((FAE[0],FAE[1]+.1,FAE[2]),2.45,'folie',1,8,dens=10); K.disc((FAE[0],FAE[1]-1.,FAE[2]),2.3,'folie',-1,8,dens=5); L.rail('Mondfähre',[(FAE[0]+2.45*math.cos(a),FAE[1]+.14,FAE[2]+2.45*math.sin(a)) for a in np.linspace(0,2*math.pi,9)[:-1]],'ledge',closed=True)
for a in np.radians((45,135,225,315)):
    c_,s_=math.cos(a),math.sin(a); L.tube([(FAE[0]+2.2*c_,FAE[1]-.3,FAE[2]+2.2*s_),(FAE[0]+3.5*c_,FAE[1]-2.2,FAE[2]+3.5*s_)],.07,'weissm',seg=6,dens=5,solid=True); K.disc((FAE[0]+3.5*c_,FAE[1]-2.2,FAE[2]+3.5*s_),.45,'folie',1,12,dens=6); K.disc((FAE[0]+3.5*c_,FAE[1]-2.24,FAE[2]+3.5*s_),.45,'folie',-1,12,dens=4); L.tube([(FAE[0]+2.2*c_,FAE[1]+.1,FAE[2]+2.2*s_),(FAE[0]+2.2*c_,CE,FAE[2]+2.2*s_)],.018,'schwarz',seg=4,dens=2)
# Raketenrampe
RAK=(-19.2,0.,-43.); K.cyl(RAK,2.7,.3,'stahl',seg=24,top='tread',dens=8); lathe(RAK,[(3.5,0.),(2.7,.3)],'zebra',lambda p:(p[0]-RAK[0],3.,p[2]-RAK[2]),seg=24,parts=4,dens=8); L.box(-14.9,-14.3,0,11.5,-43.6,-42.4,'frot',skip='b',dens=5); [L.box(-16.4,-14.9,y,y+.18,-43.4,-42.6,'gelb',dens=5) for y in(4.2,8.6)]
# Galerie: Westen und Süden, Auffahrt an der Westseite
K.slab(M0,-51.2,HZ0,HZ1,GY,'tread','schwarz',th=.25,dens=9); K.slab(-51.2,M1,-22.8,HZ1,GY,'tread','schwarz',th=.25,dens=9)
K.ramp((-49.7,0,-45.6),(-49.7,GY,-22.8),2.9,'planks',b=.3,und='schwarz',side='schwarz',th=.25,dens=10,surf='wood'); ramprail((-49.7,0,-45.6),(-49.7,GY,-22.8),2.9,.3,'Beleuchtertreppe',s_=(1,) if True else (-1,))
gelaender((-48.1,-22.7),(-39.,-22.7),GY,'Beleuchtergeländer'); gelaender((-34.,-22.7),(-14.3,-22.7),GY,'Beleuchtergeländer'); gelaender((-51.3,HZ0+.3),(-51.3,-34.),GY,'Beleuchtergeländer')
for x,z in((-48.,-20.),(-38.6,-20.),(-24.,-20.),(-15.,-20.),(-53.6,-46.),(-53.6,-34.)): L.box(x-.16,x+.16,0,GY-.25,z-.16,z+.16,'schwarz',skip='tb',dens=4)
pult(-50.,-44.,-18.9,-18.1,GY,.5,'Kabelkiste','schwarz','stahl'); pult(-30.,-22.,-18.9,-18.1,GY,.5,'Kabelkiste','schwarz','stahl'); kicker((M0+2.2,GY,-26.),(0,-1),2.6,2.4,.7,'plywood','planks')
tramp('Sauerstofftank',(-52.5,0,-24.8),(-53.6,GY,-31.),12.,4.,'duese')
# ---------- Monsterhalle: Miniaturstadt, Quakor, Galerie
Zn('Monster'); K.floor(Q0,Q1,HZ0,HZ1,0,'strasse2',dens=7.5,split=11)
def haus(x0,x1,z0,z1,h,mat,nm='Minihaus',ed='nsow',y0=0.,dach='asphalt'):
    L.box(x0,x1,y0,h,z0,z1,mat,skip='b',top=dach,dens=8.5)
    for k,a,b in(('n',(x0,z0),(x1,z0)),('s',(x0,z1),(x1,z1)),('w',(x0,z0),(x0,z1)),('o',(x1,z0),(x1,z1))):
        L.beam((a[0],h+.02,a[1]),(b[0],h+.02,b[1]),.12,.10,'concwall',dens=6,solid=False)
        if k in ed: L.rail(nm,[(a[0],h+.08,a[1]),(b[0],h+.08,b[1])],'ledge',group='%s%.0f%.0f%s'%(nm,x0,z0,k))
haus(.4,4.6,-48.4,-43.4,4.2,'haus1'); haus(6.4,10.6,-48.4,-44.,4.6,'haus2','Minihaus','nwo'); haus(12.6,16.2,-48.4,-43.2,3.4,'haus3')
haus(.4,10.8,-38.4,-32.6,2.6,'haus2','Minihaus','nw'); K.ramp((8.5,2.6,-38.3),(8.5,4.6,-44.),3.,'planks',b=.3,und='schwarz',side='frot',th=.2,dens=10,surf='wood')
haus(13.4,16.4,-39.6,-36.6,1.1,'haus1'); 
# Hochstraße: Auffahrt von Osten, läuft auf die Dachterrasse
K.ramp((20.6,0,-33.9),(10.8,2.6,-33.9),2.6,'strasse2',b=.35,base=0,side='concwall',dens=10); ramprail((20.6,0,-33.9),(10.8,2.6,-33.9),2.6,.35,'Hochstraße',h=.42,mat='gelb',s_=(-1,1))
for x0,x1,z0,z1,h,m in((3.,5.,-31.0,-30.2,.45,'haus3'),): haus(x0,x1,z0,z1,h,m,'Kleinstadt')
K.slab(19.8,22.2,-44.2,-40.2,GY,'tread','schwarz',th=.25,dens=9); kicker((20.0,GY,-42.2),(1,0),2.2,3.0,.75,'plywood','planks')
# Quarters unter der Südgalerie
L.quarter((-1.4,0,-20.9),(11.6,0,-20.9),(0,0,1),2.2,2.3,.6,'plywood',name='Studio-Quarter',dmat='planks',side_mat='fblau',dens=11); L.quarter((26.6,0,-20.9),(37.,0,-20.9),(0,0,1),2.2,2.3,.6,'plywood',name='Studio-Quarter',dmat='planks',side_mat='fblau',dens=11)
K.slab(Q0,Q1,-22.4,HZ1,GY,'tread','schwarz',th=.25,dens=9); K.slab(17.2,19.8,HZ0,-22.4,GY,'tread','schwarz',th=.25,dens=9)
K.ramp((40.4,0,-46.6),(40.4,GY,-22.4),2.8,'planks',b=.3,und='schwarz',side='schwarz',th=.25,dens=10,surf='wood'); ramprail((40.4,0,-46.6),(40.4,GY,-22.4),2.8,.3,'Beleuchtertreppe',s_=(-1,))
gelaender((Q0+.3,-22.3),(17.1,-22.3),GY,'Beleuchtergeländer'); gelaender((19.9,-22.3),(27.,-22.3),GY,'Beleuchtergeländer'); gelaender((33.,-22.3),(38.8,-22.3),GY,'Beleuchtergeländer'); gelaender((17.3,HZ0+.3),(17.3,-22.7),GY,'Kamerabrücke'); gelaender((19.7,-36.),(19.7,-22.7),GY,'Kamerabrücke')
for x,z in((-1.,-19.8),(12.6,-19.8),(26.,-19.8),(41.,-19.),(18.5,-49.),(18.5,-41.)): L.box(x-.16,x+.16,0,GY-.25,z-.16,z+.16,'schwarz',skip='tb',dens=4)
pult(2.,9.,-18.9,-18.1,GY,.5,'Kabelkiste','schwarz','stahl')
# Quakor, der Riesenfrosch: Drehkörper mit offenem Maul nach Süden
FR=(30.,0.,-42.6); FY0,FY1=2.2,6.3; FA=math.radians(50)
def fr(y):   # Halbmesser je Höhe
    t=(y-3.4)/(6.6 if y>3.4 else 7.5); return 7.0*max(0.,1-abs(t)**2.6)**.5
def fp(a,y,k=1.): r=fr(y)*k; return (FR[0]+r*1.04*math.sin(a),y,FR[2]+r*.93*math.cos(a))
FN=lambda p:(p[0]-FR[0],(p[1]-3.4)*.9,p[2]-FR[2])
def band_(a0,a1,ys,mat,k=1.,ref=FN,na=None,**q):
    n=na or max(2,int(abs(a1-a0)/math.radians(7.5))); A=np.linspace(a0,a1,n+1)
    for i in range(0,n,12): L.patch(orient([[fp(a,y,k) for y in ys] for a in A[i:i+13]],ref),mat,**{**dict(dens=8),**q})
band_(-math.radians(75),math.radians(75),np.linspace(0,FY0,5),'bauch'); band_(math.radians(75),math.radians(285),np.linspace(0,FY0,5),'frosch'); band_(FA,2*math.pi-FA,np.linspace(FY0,FY1,7),'frosch'); band_(0,2*math.pi,[6.3,7.,7.7,8.4,9.,9.4],'frosch'); 
ht=9.4; A_=np.linspace(0,2*math.pi,37); L.patch(orient([[(FR[0],ht+.12,FR[2]),fp(a,ht,.5),fp(a,ht)] for a in A_],UP),'frosch',dens=9)
rim=[fp(a,FY0) for a in np.linspace(-FA,FA,17)]+[fp(a,FY1) for a in np.linspace(FA,-FA,17)]; L.tube([tuple(np.array(p)+[0,0,.05]) for p in rim],.20,'frosch',seg=8,dens=7,closed=True,solid=False)
lip=[tuple(np.array(fp(a,FY0))+[0,.0,0]) for a in np.linspace(-FA,FA,17)]
# Maulhöhle: Zungenboden, Gaumen, Wände
mb=[(FR[0]+3.4,-44.4),(FR[0]-3.4,-44.4)]; rl,rr=fp(-FA,FY0),fp(FA,FY0)
fl=[(p[0],p[2]) for p in lip]; back=[(FR[0]-3.4+6.8*i/16,-44.4) for i in range(17)]
L.patch(orient([[(b[0],FY0,b[1]),((b[0]+f[0])/2,FY0-.12,(b[1]+f[1])/2),(f[0],FY0+.02,f[1])] for b,f in zip(back,fl)],UP),'zunge',dens=10); fu=[(p[0],p[2]) for p in [fp(a,FY1) for a in np.linspace(-FA,FA,17)]]; L.patch(orient([[(b[0],FY1-1.,b[1]),((b[0]+f[0])/2,FY1+.3,(b[1]+f[1])/2),(f[0],FY1,f[1])] for b,f in zip(back,fu)],DN),'zunge',dens=6)
K.wall((FR[0]-3.4,-44.4),(FR[0]+3.4,-44.4),FY0,FY1-1.,(0,1),'zunge',dens=7)
for s in(-1,1):
    b0=np.array([FR[0]+s*3.4,-44.4]); f0=fp(s*FA,FY0); f1=fp(s*FA,FY1); Q_=[]
    for t,lo,hi in((0.,FY0,FY1-1.),(.5,FY0-.12,FY1+.3),(1.,FY0+.02,FY1)):
        row=[]
        for i in range(7): u=i/6; e=np.array([f0[0]+(f1[0]-f0[0])*u,f0[2]+(f1[2]-f0[2])*u]) if t<1 else np.array(fp(s*FA,FY0+(FY1-FY0)*u))[[0,2]]; p=b0+(e-b0)*t; row.append((p[0],lo+(hi-lo)*u,p[1]))
        Q_.append(row)
    L.patch(orient(Q_,lambda p:(-s,0,0)),'zunge',dens=7)
# Zunge als Auffahrt
TP=[(FR[0],.0,-29.6),(FR[0],.12,-30.4),(FR[0],.75,-32.4),(FR[0],1.6,-34.4),(FR[0],FY0,-36.3)]; TW=[1.3,1.6,1.6,1.7,2.0]
L.patch(orient([[(x+u*w,y+abs(u)**2*.10,z) for u in(-1,-.6,-.2,.2,.6,1)] for (x,y,z),w in zip(TP,TW)],UP),'zunge',dens=11,surf='ramp_wood')
for s in(-1,1): L.patch(orient([[(x+s*w,0,z),(x+s*w,y+.10,z)] for (x,y,z),w in zip(TP,TW)],lambda p:(s,0,0)),'zunge',dens=7)
def ell(c,r,mat,seg=20,rows=9,lo=-1.,**k):   # Ellipsoid ab Höhe lo
    A=np.linspace(0,2*math.pi,seg+1); Ph=np.linspace(math.asin(max(-1,lo)),math.pi/2-.02,rows)
    for i in range(0,seg,seg//2): L.patch(orient([[(c[0]+r[0]*math.cos(p)*math.cos(a),c[1]+r[1]*math.sin(p),c[2]+r[2]*math.cos(p)*math.sin(a)) for p in Ph] for a in A[i:i+seg//2+1]],lambda p:tuple((np.array(p)-c)/np.array(r))),mat,**{**dict(dens=7),**k})
AUG=[(FR[0]+s*3.5,9.5,FR[2]+2.4) for s in(-1,1)]
for s,e in zip((-1,1),AUG):
    ell((e[0],e[1]-.5,e[2]-.55),(1.75,1.9,1.7),'frosch')                                        # Augenhügel, die Augen selbst bewegen sich im Spiel
    ell((FR[0]+s*6.3,1.9,FR[2]-2.6),(2.6,3.4,3.6),'frosch',lo=-.56); ell((FR[0]+s*6.3,1.5,FR[2]+5.2),(1.25,2.3,1.25),'frosch',lo=-.65)
    for q in(-34,0,34): d=np.array([math.sin(math.radians(q)),0,math.cos(math.radians(q))]); c=np.array([FR[0]+s*6.3,.28,FR[2]+5.6]); L.tube([c,c+d*1.3,c+d*2.3],.24,'frosch',seg=8,dens=7,solid=True); ell(tuple(c+d*2.4),(.42,.36,.42),'bauch',12,6,lo=-.7)
# ---------- Gasse zwischen den Hallen: Halfpipe unter freiem Himmel
Zn('Feld'); GX=(M1+Q0)/2
for s in(-1,1): L.quarter((GX+s*2.4,0,-49.),(GX+s*2.4,0,-33.6),(s,0,0),3.0,3.1,.6-.0,'concrete',name='Gassen-Halfpipe',dmat='concrete',side_mat='backstein',dens=9)
L.box(M1+.4,Q0-.4,0,6.,-50.4,-50.,'backstein',skip='b',top='concwall',dens=6)
# ---------- Fundus
Zn('Keller'); K.floor(BX0,BX1,BZ0,BZ1,BY,'hboden',dens=7,split=14); K.floor(BX0,BX1,BZ0,BZ1,-.6,'concwall',[RUT,SHA,LSH],up=False,dens=3.6,split=14)
wandl((BX0,BZ0),(BX1,BZ0),BY,-.6,(0,1),'backstein',dens=5); wandl((BX0,BZ1),(BX1,BZ1),BY,-.6,(0,-1),'backstein',[(46.,53.,BY,-.6)],dens=5); wandl((BX0,BZ0),(BX0,BZ1),BY,-.6,(1,0),'backstein',[(31.,35.,BY,-.6)],dens=5); wandl((BX1,BZ0),(BX1,BZ1),BY,-.6,(-1,0),'backstein',dens=5)
for h in(RUT,SHA,LSH): lochrand(h,-.6,0,o=(1,1,1,1))
for x in(2.,16.,30.):
    for z in(-34.,-16.5):
      if (x,z)!=(2.,-16.5): L.box(x-.35,x+.35,BY,-.6,z-.35,z+.35,'concwall',skip='tb',dens=6); L.box(x-.37,x+.37,BY,BY+1.1,z-.37,z+.37,'zebra',skip='tb',dens=6,solid=False)
# Fundusrutsche von der Studiostraße, Graben der Bahn, Rampe vom Stuntgelände
K.ramp((-4.,0,-12.),(9.6,BY,-12.),3.0,'stahl',b=.35,und='stahl',side='gelb',th=.2,dens=10,surf='metal')
Zn('Feld')
def schacht(h,xa,xb,ya,yb,ax,mat='concrete'):   # schiefe Ebene im Einschnitt h, von a nach b
    f=lambda t:ya+(yb-ya)*t; T_=np.linspace(0,1,9)
    if ax=='x':
        X_=[xa+(xb-xa)*t for t in T_]; L.patch(orient([[(x,f(t),z) for z in h[2:]] for x,t in zip(X_,T_)],UP),mat,dens=8,surf='concrete')
        for z,s in((h[2],1),(h[3],-1)): L.patch(orient([[(x,f(t)-.01,z),(x,0,z)] for x,t in zip(X_,T_)],lambda p:(0,0,s)),'concwall',dens=7); L.beam((h[0],.06,z-s*.16),(h[1],.06,z-s*.16),.32,.14,'zebra',dens=7,solid=True); L.rail('Rampenmauer',[(h[0]+.2,.14,z-s*.16),(h[1]-.2,.14,z-s*.16)],'ledge',group='Rampenmauer%.0f%.0f'%(z,h[0]))
    else:
        Z_=[xa+(xb-xa)*t for t in T_]; L.patch(orient([[(x,f(t),z) for x in h[:2]] for z,t in zip(Z_,T_)],UP),mat,dens=8,surf='concrete')
        for x,s in((h[0],1),(h[1],-1)): L.patch(orient([[(x,f(t)-.01,z),(x,0,z)] for z,t in zip(Z_,T_)],lambda p:(s,0,0)),'concwall',dens=7); L.beam((x-s*.16,.06,h[2]),(x-s*.16,.06,h[3]),.32,.14,'zebra',dens=7,solid=True); L.rail('Rampenmauer',[(x-s*.16,.14,h[2]+.2),(x-s*.16,.14,h[3]-.2)],'ledge',group='Rampenmauer%.0f%.0f'%(x,h[2]))
schacht(GRA,-10.,-24.,BY,0.,'x'); schacht(CUT,-6.,16.,BY,0.,'z')
K.wall((GRA[1],GRA[2]),(GRA[1],GRA[3]),-.6,0,(-1,0),'concwall',dens=7); L.beam((GRA[1]+.16,.06,GRA[2]),(GRA[1]+.16,.06,GRA[3]),.32,.14,'zebra',dens=7,solid=True); K.wall((CUT[0],CUT[2]),(CUT[1],CUT[2]),-.6,0,(0,1),'concwall',dens=7); L.beam((CUT[0],.06,CUT[2]-.16),(CUT[1],.06,CUT[2]-.16),.32,.14,'zebra',dens=7,solid=True)
Zn('Keller')
L.quarter((-7.2,BY,-42.),(-7.2,BY,-19.),(-1,0,0),2.2,2.3,.6,'concrete',name='Fundus-Quarter',dmat='concrete',side_mat='concwall',dens=9); L.quarter((6.,BY,-43.2),(24.,BY,-43.2),(0,0,-1),2.2,2.3,.6,'concrete',name='Fundus-Quarter',dmat='concrete',side_mat='concwall',dens=9)
for s in(-1,1): L.quarter((23.+s*2.25,BY,-31.),(23.+s*2.25,BY,-20.),(-s,0,0),2.2,1.85,.0,'plywood',name='Kulissen-Spine',side_mat='planks',dens=11)
K.floor(22.9,23.1,-31.,-20.,BY+1.86,'steel',dens=6)
L.quarter((13.,BY,-8.6),(23.4,BY,-8.6),(0,0,1),2.2,2.3,.4,'concrete',name='Fundus-Quarter',dmat='concrete',side_mat='concwall',dens=9)
def regal(x0,x1,z0,z1,n=3,hs=(.5,1.7,2.9),ax='x'):   # Requisitenregal: unterster Boden als Kante
    for y in hs: L.box(x0,x1,BY+y-.08,BY+y,z0,z1,'planks',dens=8,solid=True)
    N=max(1,round((x1-x0 if ax=='x' else z1-z0)/2.4))
    for i in range(N+1):
        for q in(0,1): x,z=(x0+(x1-x0)*i/N,(z0,z1)[q]) if ax=='x' else ((x0,x1)[q],z0+(z1-z0)*i/N); L.tube([(x,BY,z),(x,BY+hs[-1]+.6,z)],.04,'frot',seg=6,dens=4,solid=True)
regal(-1.,8.,-25.6,-24.4); regal(33.,42.,-20.2,-19.); regal(33.,42.,-27.,-25.8)
pult(6.,13.,-20.6,-19.7,BY,.5,'Requisitenkiste','brett','planks'); kicker((-1.5,BY,-32.4),(1,0),3.,2.4,.7,'plywood','planks'); pult(4.2,11.6,-33.,-31.8,BY,.65,'Podest','plywood','planks')
# Filmarchiv im Nordosten
wandl((36.,BZ0),(36.,-36.),BY,-.6,(-1,0),'backstein',[(3.4,6.4,BY,BY+3.2)],dens=5); wandl((36.3,BZ0),(36.3,-36.),BY,-.6,(1,0),'brett',[(3.4,6.4,BY,BY+3.2)],dens=5); K.wall((36.,-36.),(BX1,-36.),BY,-.6,(0,1),'backstein',dens=5); K.wall((36.,-36.3),(BX1,-36.3),BY,-.6,(0,-1),'brett',dens=5)
for z,s in((-42.6,1),(-39.6,-1)): K.wall((36.,z),(36.3,z),BY,BY+3.2,(0,s),'gelb',dens=6)
K.floor(36.,36.3,-42.6,-39.6,BY+3.2,'gelb',up=False,dens=5); regal(39.,45.,-45.7,-44.8); regal(39.,45.,-37.4,-36.5)
tramp('Kulissenlift',(26.3,BY,-9.3),(26.2,0.,-2.6),4.6,5.,'duese')
for x in(-4.,9.,23.,37.):
    for z in(-40.,-28.,-11.5):
        if not(x==9. and z>-12) and not(x==23. and z>-12): neon((x-1.2,-.75,z),(x+1.2,-.75,z),(1.,.84,.58) if (x+z)%2<1 else (.80,.92,1.),120)
neon((41.,-.75,-41.),(43.,-.75,-41.),(1.,.72,.40),45)
