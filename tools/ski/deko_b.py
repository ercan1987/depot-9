# ================= Flutlicht, Laternen, Schilder, Netze, Boost-Streifen, Bäume, Requisiten
def spot(p,t,e,c=(1.,.95,.86),w=70): SPOT.append([*[round(float(v),2) for v in p],*[round(float(v),2) for v in t],e,*c,w])
def lampe(x,y,z,e=60,c=(1.,.66,.34)): LAMPL.append([round(float(x),2),round(float(y),2),round(float(z),2),e,*c])
HALO=[]
WS_=(1.,.94,.84); CY_=(.35,.85,1.); MG_=(1.,.35,.95); WA_=(1.,.70,.40)
def mast(x,z,tx,tz,e=5200,c=WS_,h=9.,w=78,zone='Park',ty=None):
    Zn(zone); g=hh(x,z); L.tube([(x,g-.4,z),(x,g+h,z)],.11,'stahl',seg=8,dens=4,solid=True); L.box(x-.32,x+.32,g-.3,g+1.5,z-.32,z+.32,'fblau',skip='b',dens=5)   # Schaumstoffpolster
    d=np.array([tx-x,0,tz-z],float); d/=np.linalg.norm(d); r=np.array([d[2],0,-d[0]]); L.beam(tuple(np.array([x,g+h,z])-r*.9),tuple(np.array([x,g+h,z])+r*.9),.1,.1,'stahl',dens=4,solid=False)
    n_='neon_'+('w' if c is WS_ or c is WA_ else ('k' if c is CY_ else 'p'))
    for s in(-.6,.6):
        q=np.array([x,g+h+.05,z])+r*s+d*.12; a=nrm(d-np.array([0,.8,0])); u=np.cross(a,r); L.beam(tuple(q-a*.16),tuple(q+a*.06),.5,.34,'schwarz',up=tuple(u),dens=4,solid=False,caps=True); f=q+a*.075; K.q(tuple(f-r*.21-u*.14),tuple(f+r*.21-u*.14),tuple(f+r*.21+u*.14),tuple(f-r*.21+u*.14),tuple(a),n_,dens=2,solid=False); HALO.append([*[round(float(v),2) for v in f+a*.05],{'neon_w':0,'neon_k':1,'neon_p':2}[n_]])
    spot((x+d[0]*.4,g+h-.1,z+d[2]*.4),(tx,hh(tx,tz) if ty is None else ty,tz),e,c,w)
for z,s in((-128.,1),(-104.,-1)): mast(24.6 if s>0 else -22.6,z,14. if s>0 else -10.,z+7.,6500,zone='Gletscher')
mast(25.6,-88.,16.,-80.,6000,zone='Alm'); mast(-23.2+2.,-60.5,-10.,-52.,6500); mast(24.6,-52.,12.,-44.,6500); mast(-22.4,-20.,-9.,-14.,6500); mast(24.8,-22.,12.,-15.,6500); mast(-8.6,-84.,-12.,-92.,3000,CY_,7.,80,'Alm'); mast(-16.2,-84.,-12.,-90.,3000,MG_,7.,80,'Alm')
for i,z in enumerate((-50.,-34.,-18.)):
    mast(33.2,z,46.,z+7.,5200,(CY_,MG_,CY_)[i],7.5,86,'Pipe',float(pf(z+7.))+1.5); mast(54.8,z+8.,42.,z+14.,5200,(MG_,CY_,MG_)[i],7.5,86,'Pipe',float(pf(min(z+14.,-3.)))+1.5)
mast(-38.4,-124.,-46.,-112.,7000,WS_,10.,80,'Gipfel'); mast(-37.5,-98.,-46.,-84.,8000,WS_,10.,84,'Gipfel'); mast(-36.6,-72.,-46.,-60.,6000,WA_,9.,84,'Gipfel'); mast(-38.,-30.,-49.,-24.,4500,WA_,8.,84,'Gipfel')
mast(-3.2,-139.6,6.,-134.,5000,zone='Gipfel'); mast(8.6,8.4,12.,-4.,4500,zone='Dorf'); mast(30.8,24.4,22.,30.,3500,WA_,7.,86,'Dorf')
# Bobbahn: Lichtband an der Kanalkante
Zn('Bob')
for k in range(4,len(C_)-4,14): c,u,r=C_[k],U_c[k],R_c[k]; s=1 if (k//14)%2 else -1; p=c+r*s*1.86+u*1.9; L.tube([tuple(c+r*s*1.86+u*1.3),tuple(p)],.03,'stahl',seg=5,dens=4); lampe(p[0],p[1]+.1,p[2],55,CY_ if s>0 else WA_); HALO.append([round(float(p[0]),2),round(float(p[1])+.1,2),round(float(p[2]),2),1 if s>0 else 3])
# Eistunnel: leuchtende Ringe; Höhle: Kristalllicht und Laternen
Zn('Tunnel')
for i,k in enumerate(range(8,len(TP)-4,11)):
    AN=np.radians(np.linspace(22,158,15)); q=[tuple(TP[k]+(TNR-.06)*(TPR[k]*math.cos(a)+TPU[k]*math.sin(a))) for a in AN]; L.tube(q,.05,'neon_'+'kp'[i%2],seg=6,dens=2,solid=False,light=False); lampe(*(TP[k]+TPU[k]*1.6),130,CY_ if i%2==0 else MG_)
Zn('Hoehle')
for x,y,z,k,c in KRI: lampe(x+(1.2 if x<-33 else -1.2)*(1 if abs(x+33)>20 else 0),y+1.,z+(1.4 if z<0 else (-1.4 if z>46 else 1.2)),260*k,CY_ if c=='k' else MG_)
for x,z in((-14.,48.),(-9.2,-2.),(-38.,46.6),(-30.,34.),(-46.,24.),(-19.,8.)): lampe(x,HY+4.6,z,330,(.72,.88,1.))
for x in(-2.,9.,18.): lampe(x,min(float(sty(x))+3.6,-.6),HA[2]+.4,90,WA_); HALO.append([x,round(min(float(sty(x))+3.6,-.6),2),HA[2]+.3,3])
# Dorf: Laternen, Buden, Fensterlicht
Zn('Dorf')
def later(x,y,z,a):
    L.tube([(x,y-.4,z),(x,y+2.45,z)],.055,'schwarz',seg=7,dens=4); L.tube([(x,y-.1,z),(x,y+.5,z)],.095,'schwarz',seg=8,dens=4); pr('laterne',x,y+2.75,z,a)
for x,z,a in((-12.4,44.,0),(14.6,24.,90),(27.4,34.6,200),(34.,46.6,180),(48.4,44.6,90),(-4.,54.4,0),(-30.4,34.6,40),(-30.,51.6,120),(33.,30.,90),(20.,54.4,0),(-54.,28.4,200),(62.,45.,0),(-15.,22.4,0)): later(x,hh(x,z),z,a); lampe(x,hh(x,z)+3.3,z,210,WA_); HALO.append([x,round(hh(x,z)+3.35,2),z,3]); solid(x-.12,x+.12,0,3.2,z-.12,z+.12,'metal')
for f in FENS:
    if rng.random()<.45: lampe(f[0],f[1],f[2],9*f[3],(1.,.66,.32))
for x,z in((-8.,-74.),(20.,-66.),(-18.,-66.)): later(x,AY,z,0); lampe(x,AY+3.3,z,230,WA_); HALO.append([x,AY+3.35,z,3]); solid(x-.12,x+.12,AY,AY+3.2,z-.12,z+.12,'metal')
lampe(26.,4.2,16.5,160,WA_); lampe(-24.,4.,20.,150,WA_); lampe(-24.,4.,27.,150,WA_); lampe(17.,GY+2.8,-144.,160,WA_); lampe(-46.,FT_+2.6,-153.,130,WS_); lampe(TRC[0],7.,TRC[1]+0.,0.01)
# ---------- Schilder
def schild(n,a,b,y,h,beide=True,hang=None,dens=8,mat='brett'):
    a=np.array(a,float);b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); m=np.array([-d[1],d[0]])*.05; wd(n,tuple(a+m),tuple(b+m),y,h,dens); beide and wd(n,tuple(b-m),tuple(a-m),y,h,dens); s_=m*.8; K.q((a[0]+s_[0],y,a[1]+s_[1]),(b[0]+s_[0],y,b[1]+s_[1]),(b[0]+s_[0],y+h,b[1]+s_[1]),(a[0]+s_[0],y+h,a[1]+s_[1]),(m[0],0,m[1]),mat,dens=4,solid=False); K.q((a[0]-s_[0],y,a[1]-s_[1]),(b[0]-s_[0],y,b[1]-s_[1]),(b[0]-s_[0],y+h,b[1]-s_[1]),(a[0]-s_[0],y+h,a[1]-s_[1]),(-m[0],0,-m[1]),mat,dens=4,solid=False); L.beam((a[0],y+h,a[1]),(b[0],y+h,b[1]),.12,.05,mat,dens=5,solid=False); L.beam((a[0],y,a[1]),(b[0],y,b[1]),.12,.05,mat,dens=5,solid=False)
def weg(n,x,z,a,g=None,w=2.0):   # Wegweiser an zwei Pfosten, a = Blickrichtung der Vorderseite (Grad um y, 0 = +z)
    g=hh(x,z) if g is None else g; r=np.array([math.cos(math.radians(a)),-math.sin(math.radians(a))]); p,q=np.array([x,z])-r*w/2,np.array([x,z])+r*w/2; schild(n,tuple(p),tuple(q),g+1.5,w/4,True); [L.tube([(e[0],g-.3,e[1]),(e[0],g+1.55+w/4,e[1])],.05,'brett',seg=6,dens=4,solid=True) for e in(p,q)]
Zn('Gipfel'); weg('w_wald',-32.,-146.,180.); weg('w_schanze',-38.,-150.4,150.); weg('w_dorf',4.,-140.,180.); weg('w_bob',50.6,-142.6,200.) if False else None
wd('h_berg',(37.,-142.54),(45.,-142.54),GY+2.95,1.2,8); schild('start',(13.8,-141.3),(20.2,-141.3),GY+2.6,1.1,True); weg('lawine',-9.6,-137.6,180.,None,1.6) if False else schild('lawine',(-11.2,-137.),(-9.8,-137.),hh(-10.5,-137.)+.9,1.4,True); [L.tube([(x,hh(x,-137.)-.3,-137.),(x,hh(x,-137.)+2.3,-137.)],.04,'stahl',seg=5,dens=4) for x in(-11.2,-9.8)]
Zn('Gletscher'); weg('w_spalte',-15.6,-119.6,180.); weg('w_pipe',26.4,-90.,180.)
Zn('Alm'); wd('h_alm',(7.,AH[3]+.03),(15.,AH[3]+.03),AY+2.9-.2,1.0 if False else 1.2,8) if False else schild('h_alm',(7.,AH[3]+1.25),(15.,AH[3]+1.25),AY+2.15,1.35,True); weg('w_pipe',33.4,-64.4,200.); weg('w_gipfel',-9.,-66.,0.,AY)
for x in(BA-3.6,BA+3.6): L.tube([(x,hh(x,-86.6)-.3,-86.6),(x,hh(x,-86.6)+6.4,-86.6)],.07,'stahl',seg=6,dens=4,solid=True) if False else None
Zn('Park'); 
def torbogen(n,x0,x1,z,h,hb,zone='Park',mat='fblau'):
    Zn(zone); [L.box(x-.22,x+.22,hh(x,z)-.4,max(hh(x0,z),hh(x1,z))+h+hb,z-.22,z+.22,mat,skip='b',dens=5) for x in(x0,x1)]; y=max(hh(x0,z),hh(x1,z))+h; schild(n,(x0,z),(x1,z),y,hb,True,dens=6,mat=mat); L.rail('Torbogen',[(x0,y+hb+.05,z),(x1,y+hb+.05,z)],'ledge',group='Torbogen%.0f%.0f'%(x0,z))
torbogen('park',-20.,-8.,-60.4,4.6,1.8); torbogen('pipe',38.4,49.6,-59.4,4.6,1.7,'Pipe'); torbogen('ziel',5.,20.,10.6,4.8,1.9,'Dorf','frot')
def hdec(name,x,z,w,l,off=.03,dens=9,zone='Park'):
    Zn(zone); U=np.linspace(0,1,max(2,int(w)+1)); V_=np.linspace(0,1,max(2,int(l)+1)); P=[[(x-w/2+w*u,hh(x-w/2+w*u,z+l/2-l*v)+off,z+l/2-l*v) for v in V_] for u in U]; L.patch(P,'decal_'+name,uv=np.array([[(u,v) for v in V_] for u in U]),solid=False,dens=dens)
hdec('karo',12.5,10.6,14.4,1.4,zone='Dorf')
for x,s in((-9.,1),(-14.6,1)): pass
for i,m in enumerate((30,40,50,60)): z=FZT+(m-3.)*.93; hdec('k%d'%m,FX,z,13.,1.6,zone='Gipfel')
BOO=[(BA,-101.5),(17.4,-100.),(-6.,-49.),(6.,-49.),(FX,-72.),(22.,-60.) if False else (18.,-34.),(-49.+4.6*math.sin(-40/12.5),-40.)]; [hdec('boost',x,z,2.0,4.,.035,zone='Park') for x,z in BOO]
Zn('Alm'); schild('bigair',(-15.4,-85.6),(-8.6,-85.6),YK-1.75,1.35,False,dens=8,mat='fblau') if False else wd('bigair',(BA-3.2,-84.9),(BA+3.2,-84.9),AY+.7,1.3,8) if False else None
Zn('Dorf'); schild('h_tal',(23.6,20.3),(32.4,20.3),4.9,1.75,True); schild('h_bob',(-28.,31.4),(-20.,31.4),4.5,1.6,True); schild('h_hotel',(42.,50.92),(33.4,50.92),3.0-.0+.35 if False else 5.62,1.6,True) if False else wd('h_hotel',(43.,50.93),(33.,50.93),6.9-.4,1.7,8) if False else wd('h_hotel',(42.4,50.95),(34.6,50.95),3.25,1.5,8); wd('h_verleih',(-12.6,55.56),(-21.4,55.56),2.05,1.0,8) if False else schild('h_verleih',(-12.6,54.5),(-21.4,54.5),2.35,1.5,True); wd('logo',(59.6,19.66),(48.4,19.66) if False else (48.4,19.66),3.4,.01) if False else None
for (x,z,a),n in zip(BUD,('m1','m2','m3','m4','m5','m6')): c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); q=lambda u,v:(x+u*c+v*s,z-u*s+v*c); wd(n,q(-1.45,1.9),q(1.45,1.9),2.3,.5,10) if False else schild(n,q(-1.4,1.35),q(1.4,1.35),2.58,.48,True,dens=10)
weg('w_lift',19.4,22.6,180.) if False else None; weg('w_hoehle',29.8,45.6,270.,0.) if False else None
schild('logo',(9.4,63.2),(-9.4,63.2),4.2,4.3,False,dens=7,mat='schwarz'); [L.box(x-.14,x+.14,-.3,4.3,63.1,63.4,'stahl',skip='tb',dens=4) for x in(-8.,0.,8.)]
Zn('Hoehle'); wd('noyeti',(HX1-.12,16.) if False else (-15.,HZ0_+.02),(-13.,HZ0_+.02),HY+3.4,2.,8) if False else None
# Werbebanden und Fangnetze am Pistenrand
def netz(P,h=1.6,zone='Park',ban=None):
    Zn(zone)
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])):
        a=np.array(a,float);b=np.array(b,float); n=max(1,round(np.linalg.norm(b-a)/4)); d=(b-a)/n; m=np.array([-d[1],d[0]]); m/=np.linalg.norm(m)
        for j in range(n):
            p,q=a+d*j,a+d*(j+1); yp,yq=hh(*p),hh(*q); L.tube([(p[0],yp-.3,p[1]),(p[0],yp+h+.05,p[1])],.035,'gelb',seg=5,dens=4,solid=True)
            for s in(-1,1):
                nm_='netz' if not ban or j%3 else ban[(i+j)%len(ban)]; hb=h if nm_=='netz' else .62; y0=.0 if nm_=='netz' else .45; o=m*s*.012; u,v=(p,q) if s>0 else (q,p); yu,yv=(yp,yq) if s>0 else (yq,yp); L.quad((u[0]+o[0],yu+y0,u[1]+o[1]),(v[0]+o[0],yv+y0,v[1]+o[1]),(v[0]+o[0],yv+y0+hb,v[1]+o[1]),(u[0]+o[0],yu+y0+hb,u[1]+o[1]),'decal_'+nm_,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=5)
            L.quad((p[0],yp-.1,p[1]),(q[0],yq-.1,q[1]),(q[0],yq+h,q[1]),(p[0],yp+h,p[1]),'concrete',vis=False,light=False,surf='netz'); L.quad((q[0],yq-.1,q[1]),(p[0],yp-.1,p[1]),(p[0],yp+h,p[1]),(q[0],yq+h,q[1]),'concrete',vis=False,light=False,surf='netz')
        e=b; L.tube([(e[0],hh(*e)-.3,e[1]),(e[0],hh(*e)+h+.05,e[1])],.035,'gelb',seg=5,dens=4)
B5=('b1','b2','b3','b4','b5')
netz([(30.6,-136.),(36.,-128.),(38.,-120.)],1.6,'Gipfel',B5); netz([(26.6,-84.),(26.6,-68.)],1.5,'Alm',B5) if False else netz([(25.8,-60.),(26.4,-44.)],1.5,'Park',B5); netz([(26.4,-36.),(26.2,-16.)],1.5,'Park',B5); netz([(-58.4,-134.),(-59.,-118.)],1.6,'Gipfel',B5); netz([(-34.6,-118.),(-34.,-98.)],1.6,'Gipfel',B5); netz([(-28.,62.6),(-30.6,53.)],1.4,'Dorf',B5) if False else None; netz([(25.,60.6),(28.6,58.8)],1.4,'Dorf',B5) if False else None
# ---------- Bäume: Wald um die Rinne, Hänge, Dorfrand
BAUM=[]; gb_=np.random.default_rng(12)
FREI=[(-27.2,25.8,-160,13),(25,33,-160,22),(33,57.6,-68,4),(-57.5,-34.5,-160,-66),(-20,34,9,64),(-30.5,-18,9,38),(28,62.5,12.5,64),(-57,-27,28,52),(-26,-9,52,64),(-66,-56,37,48),(-56,-46,-13,8),(-56,-30,52,64),(30,57.5,-160,-128)]
def platz(x,z,d=2.7):
    if any(a<x<b and c<z<e for a,b,c,e in FREI): return False
    if np.min(np.hypot(BOBP[:,0]-x,BOBP[:,2]-z))<4.6 or np.min(np.hypot(TC[::4,0]-x,TC[::4,2]-z))<3.2: return False
    if -68<z<8 and abs(x-(-49+4.6*math.sin(z/12.5)))<3.6: return False
    if abs(x)>69 or z>63 or z<-157: return False
    return all((x-b[0])**2+(z-b[2])**2>d*d for b in BAUM)
def baum(x,z,h): BAUM.append([round(float(x),2),round(hh(x,z)-.35,2),round(float(z),2),round(float(h),2),round(float(gb_.uniform(0,6.28)),2)]); solid(x-.28,x+.28,hh(x,z)-.4,hh(x,z)+2.6,z-.28,z+.28,'wood')
for n_,x0,x1,z0,z1,hm in((150,-68,-29,-64,10,(6,11.5)),(46,54,69,-90,12,(5.5,10)),(16,-69,-58,-134,-66,(5,8.5)),(26,26,58,-126,-66,(4,7.5)),(16,56,69,12,62,(6,10)),(18,-69,-56,8,62,(6,10))):
    k=0
    for _ in range(6000):
        x,z=gb_.uniform(x0,x1),gb_.uniform(z0,z1)
        if platz(x,z): baum(x,z,gb_.uniform(*hm)); k+=1
        if k>=n_: break
for x,z,h in((-13.4,-15.,5.),(22.6,-8.,5.5),(-21.6,-8.,6.),(-6.4,-63.6,4.4) if False else (28.4,48.4,5.),(-16.6,39.6,5.),(47.8,62.,7.),(29.,62.2,6.5),(-3.6,62.4,6.) if False else (61.6,28.6,6.),(-36.,11.,7.),(-33.4,25.6,6.5),(34.,24.4,5.) if False else (-41.,12.6,8.)): baum(x,z,h)
# ---------- Requisiten
R=lambda *a:int(rng.integers(*a))
for n,x,z,a,s in(('fels1',-64.,-60.,20,1.6),('fels2',-31.,-52.,80,1.5),('fels3',-66.,-84.,10,1.7),('fels4',31.,-94.,40,1.6),('fels1',-3.6,-146.4,150,1.2),('fels2',14.,-152.4,20,1.3),('fels3',-60.,-28.,200,1.5),('fels4',-33.4,-36.,10,1.4),('fels1',64.6,-60.,0,1.7),('fels2',24.6,-116.,60,1.0),('fels3',-62.,14.,30,1.5),('stumpf',-39.6,-16.,0,1.3),('stumpf',-57.6,-46.,60,1.2),('stumpf',-36.,8.6,0,1.2)): Zn('Berg'); pr(n,x,hh(x,z)-.25*s,z,a,s)
for n,x,y,z,a,s in(('picknick',-4.6,AY+.05,-66.8,90,1.),('picknick',21.4,AY+.05,-67.,0,1.),('stuhl',-5.6,AY+.05,-64.,10,1.1),('stuhl',-3.6,AY+.05,-64.1,-12,1.1),('stuhl',-1.6,AY+.05,-64.,6,1.1),('fass',-20.8,AY,-79.2,0,1.),('fass',-20.8,AY,-78.4,30,1.),('fass',-14.8,AY,-80.6,0,1.),('korb',-17.,AY+1.12,-80.5,0,1.),('laternchen',-19.4,AY+1.12,-79.,0,1.3),('holz',19.,AY,-79.,10,1.),('holz',19.1,AY,-78.1,80,1.),('zwerg',19.4,AY,-69.8,150,1.4),
 ('bank',-3.,0,18.6,0,1.),('bank',12.,0,24.6,180,1.),('bank',24.,0,36.,90,1.),('bank',-14.6,0,36.4,-90,1.),('picknick',24.2,0,24.6,20,1.),('picknick',-12.6,0,48.,0,1.),('fass',-9.,0,31.8,0,1.),('fass',20.6,0,31.,0,1.),('fass',21.4,0,31.5,20,1.),('holz2',20.8,0,37.,10,1.),('holz2',-10.4,0,32.4,10,1.),('korb',19.9,1.03,29.6,0,.9),('eimer',-53.4,.23,41.,0,1.3),('eimer',-43.6,-.2,35.4,0,1.),('koffer',36.,2.95,50.4,0,1.),('koffer',37.,2.95,50.5,30,1.),('gen',47.2,0,18.,90,1.),('truhe',-12.,HY,49.4,180,1.4) if False else ('truhe',-58.4,HY,48.,120,1.5),('sofa',-10.4,HY,30.,-90,1.3),('oel',-11.4,HY,31.6,0,2.) if False else ('laternchen',-10.6,HY,32.2,0,1.6),('kissen',-10.2,HY+.5,29.6,-90,1.),('zwerg',-41.,HY,45.6,180,1.6),('zwerg',-43.,HY,46.,170,1.4),('zwerg',-42.,HY,47.,200,1.8),('holz',-27.,HY,49.6,0,1.),('stuhl',29.,GY,-140.6,0,1.1) if False else ('bank',31.6,GY,-141.2,0,1.),('bank',-8.,GY,-141.6,0,1.),('gen',49.4,GY,-149.,0,1.),('holz2',12.4,GY,-145.,0,1.),('holz2',12.5,GY,-144.,20,1.)): pr(n,x,y,z,a,s)
CARDS=[]; print('Bäume',len(BAUM),'Lichterkette',len(LICHT),'Spots',len(SPOT),'Lampen',len(LAMPL))
