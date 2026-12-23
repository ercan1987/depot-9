# ================= Schilder, Graffiti, Lichterketten, Pflanzen, Requisiten
PROPL=[];CARDS=[];LAMPL=[];NEONL=[]
def wd(name,a,b,y,h,off=.0,dens=11):
    """Wandbild von a=(x,z) nach b=(x,z), links->rechts aus Sicht des Betrachters"""
    a=np.array(a,float);b=np.array(b,float); L.quad((a[0],y,a[1]),(b[0],y,b[1]),(b[0],y+h,b[1]),(a[0],y+h,a[1]),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def bd(name,x0,x1,z0,z1,y=.005,dens=13): L.quad((x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def bdr(name,x,z,w,l,rot,y=.005):
    c,s=math.cos(rot),math.sin(rot); f=lambda u,v:(x+u*c-v*s,y,z+u*s+v*c); L.quad(f(-w/2,l/2),f(w/2,l/2),f(w/2,-l/2),f(-w/2,-l/2),'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=12)
def birnen(pts,r=.036,mat='birne'):
    for p in pts: p=np.array(p,float); L.box(p[0]-r,p[0]+r,p[1]-r*1.3,p[1]+r,p[2]-r,p[2]+r,mat,solid=False,light=False)
def kette(a,b,sag,n):
    a=np.array(a,float);b=np.array(b,float); t=np.linspace(0,1,n+1); P=a+(b-a)*t[:,None]; P[:,1]-=sag*4*t*(1-t); L.tube([tuple(p) for p in P],.012,'girder',seg=4,dens=2); birnen([p-np.array([0,.07,0]) for p in P[1:-1]]); 
def rahmen(a,b,y0,y1,n,off):   # Glühbirnen um ein Schild; off=(dx,dz)
    a=np.array(a,float)+off;b=np.array(b,float)+off
    for i in range(n+1): p=a+(b-a)*i/n; birnen([(p[0],y0,p[1]),(p[0],y1,p[1])],.045)
Zn('Haus')
# Geisterbahn-Fassade nach Osten: Fratze mit offenem Maul (Eingang z 1..7), Schild
wd('fratze',(-27.96,9.6),(-27.96,-1.6+.0),-.2,9.0,dens=12) if False else None
fz0,fz1,fy0,fy1=9.2,-1.2,0.,GH+.45; ow,oh=.5,.36
def fratz(z0,z1,y0,y1): f=lambda z:(z-9.2)/(-1.2-9.2); g=lambda y:y/9.45; L.quad((-27.965,y0,z0),(-27.965,y0,z1),(-27.965,y1,z1),(-27.965,y1,z0),'decal_fratze',uv=np.array([[(f(z0),g(y0)),(f(z0),g(y1))],[(f(z1),g(y0)),(f(z1),g(y1))]],float),solid=False,dens=11)
fratz(9.2,7.,0,9.45); fratz(1.,.0,0,9.45); fratz(7.,1.,4.,9.45); fratz(0.,-1.2,0.,5.45); fratz(0.,-1.2,8.45,9.45)
for i in range(7):   # Zähne aus Holz im Maul
    z=1.45+i*.85; l=.95 if i in(0,6) else .55; L.patch(orient(np.array([[(-27.8,4.02,z-.36),(-27.8,4.02-l,z)],[(-27.8,4.02,z+.36),(-27.8,4.02-l,z)]]),lambda p:(1,0,0)),'creme',dens=8,solid=False); L.patch(orient(np.array([[(-27.88,4.02,z-.36),(-27.88,4.02-l,z)],[(-27.88,4.02,z+.36),(-27.88,4.02-l,z)]]),lambda p:(-1,0,0)),'creme',dens=5,solid=False)
L.box(-27.98,-27.7,11.3,13.1,-1.3,9.3,'dblau',dens=6); wd('s_geist',(-27.68,9.2),(-27.68,-1.2),11.34,1.75); rahmen((-27.68,9.2),(-27.68,-1.2),11.32,13.08,20,(.03,0))
wd('g2',(-41.,-8.02),(-47.,-8.02),.6,2.4) ; wd('geist',(-27.965,13.4),(-27.965,11.2),1.4,2.9); wd('geist',(-27.965,-4.6),(-27.965,-6.8),1.0,2.9)
# Geisterbahn innen: Schwarzlichtfarbe
Zn('Geist'); xw=gx0+W_+.02; e=.02
wd('augen',(-37.6-e,5.2),(-37.6-e,.4) ,1.2,1.6) if False else None
wd('augen',(-41.,gz1-W_-e),(-28.6,gz1-W_-e),2.0,2.6) if False else None
wd('augen',(-37.28,5.2),(-37.28,.4),1.3,1.4); wd('geist',(-37.62,1.0),(-37.62,3.2),.9,3.0); wd('geist',(-32.68,.8),(-32.68,-1.4),.9,3.); wd('augen',(-33.02,-4.4),(-33.02,.9),1.6,1.5); wd('augen',(-28.8,gz1-W_-e),(-36.,gz1-W_-e),2.2,2.0); wd('fratze',(gx1-W_-e,-7.4),(gx1-W_-e,-4.3) ,.6,2.4)
wd('geist',(-36.28,3.),(-36.28,.8),SY+.3,2.6); wd('augen',(-36.62,-2.4),(-36.62,3.),SY+.7,1.4); wd('geist',(-33.4,gz1-W_-e),(-36.,gz1-W_-e),SY+.3,2.6); wd('g5',(gx1-W_-e,5.),(gx1-W_-e,12.),SY+.6,2.) if False else wd('augen',(gx1-W_-e,4.8),(gx1-W_-e,12.4),SY+.8,1.8); wd('fratze',(-30.6,gz0+W_+e),(-28.6,gz0+W_+e),SY+.4,1.7)
wd('g5',(-47.4,gz0+W_+e) if False else (xw,12.8),(xw,3.6),3.4,2.6)
# Neonröhren
def neon(a,b,col,e): NEONL.append(dict(a=[float(v) for v in a],b=[float(v) for v in b],col=col,e=e)); L.tube([a,b],.03,'neon_'+{(.55,.12,1):'v',(.2,1,.25):'g',(1,.12,.10):'r',(.8,.92,1):'w',(.1,.6,1):'b'}[col],seg=6,solid=False,light=False)
VI,GR_,RT_,WS,BL=(.55,.12,1),(.2,1,.25),(1,.12,.10),(.8,.92,1),(.1,.6,1)
neon((-30.4,5.05,-3.),(-30.4,5.05,-.8),GR_,30); neon((-35.,5.05,3.2),(-35.,5.05,5.4),VI,42); neon((-39.4,5.05,-2.8),(-39.4,5.05,-.8),VI,38); neon((-30.2,5.05,10.4),(-30.2,5.05,12.6),RT_,30); neon((-38.8,5.05,8.),(-38.8,5.05,10.),GR_,32); neon((-44.,2.7,13.4),(-46.4,2.7,13.4),RT_,30); neon((-44.,2.7,-7.4),(-46.4,2.7,-7.4),VI,34); neon((-42.4,8.4,3.),(-42.4,8.4,5.),VI,50)
neon((-30.,GH-.5,-6.6),(-32.,GH-.5,-6.6),RT_,30); neon((-32.2,GH-.5,3.4),(-32.2,GH-.5,5.4),GR_,34); neon((-38.8,GH-.5,-1.8),(-38.8,GH-.5,.2),VI,38); neon((-38.4,GH-.5,9.6),(-38.4,GH-.5,11.6),RT_,32); neon((-29.8,GH-.5,9.),(-29.8,GH-.5,11.),VI,34)
Zn('Tunnel')
for x,z,c,en in((-43.6,8.,WS,42),(-34.,8.,WS,42),(-25.,6.7,WS,30),(-15.,6.7,BL,30),(-5.,3.,WS,44),(8.5,3.,WS,44),(-5.,13.,BL,44),(8.5,13.,RT_,40),(2.,17.6,WS,30),(19.,5.7,WS,34),(28.,5.7,WS,34),(37.,5.7,BL,34),(43.7,5.7,WS,34)): neon((x-.75,CC-2.1,z),(x+.75,CC-2.1,z),c,en*1.7); [L.tube([(xx,CC-2.08,z),(xx,CC,z)],.012,'steel',seg=5,dens=3,solid=False) for xx in(x-.6,x+.6)]
wd('g1',(-7.,-2.98),(1.,-2.98),CY+2.3,.9) if False else None; wd('g4',(-28.4,4.52),(-21.,4.52),CY+.5,2.3); wd('g3',(34.,7.98),(26.,7.98),CY+.6,2.2); wd('g1',(-45.98,9.8) if False else (16.,3.52),(21.6,3.52),CY+1.1,1.9); wd('s_zu',(-30.02,2.3),(-30.02,4.3),CY+1.4,.6) if False else None
wd('stern',(-36.4,2.02),(-33.4,2.02),CY+.2,2.9); wd('s_lose',(-42.8,2.02),(-39.,2.02),CY+1.9,.9)
# ================= Platz: Schilder und Bilder
Zn('Platz'); wd('s_park',(6.1,41.03),(-6.1,41.03),7.4,1.5) ; wd('s_park',(-6.1,41.47),(6.1,41.47),7.4,1.5); rahmen((6.0,41.03),(-6.0,41.03),7.36,8.94,26,(0,-.03))
bd('stern',-3.2,3.2,-10.2,-3.8,MH+.006); bdr('winkel',0,23.8,2.6,1.4,-math.pi/2); bdr('winkel',-13.,-1.8,2.6,1.4,math.pi) ; bdr('winkel',33.,14.,2.8,1.5,math.pi); bdr('winkel',45.8,2.8,2.4,1.3,0) if False else None
wd('wandbild',(-16,-BZ+.02),(0,-BZ+.02),.1,3.1,dens=8); wd('g1',(12,-BZ+.02),(20,-BZ+.02),.4,2.7,dens=8); wd('g4',(BX-.02,-24.),(BX-.02,-16.),.5,2.5,dens=8); wd('wandbild',(BX-.02,2.),(BX-.02,18.),.1,3.1,dens=8); wd('g3',(-BX+.02,8.),(-BX+.02,-.0),.5,2.6,dens=8); wd('wandbild',(-28,BZ-.02),(-44,BZ-.02),.1,3.1,dens=8); wd('g2',(28,BZ-.02),(20,BZ-.02),.4,2.8,dens=8); wd('g5',(-BX+.02,-22.),(-BX+.02,-32.),.5,2.6,dens=8)
wd('messlatte',(47.37,9.6),(47.37,8.7),.1,.95) if False else None
Zn('Buden'); wd('s_auto',(AX1+.63,31.6),(AX1+.63,21.4),4.42,.62) if False else None
L.box(AX1+.55,AX1+.8,AH+.05,AH+1.5,21.6,31.4,'dblau',dens=6); wd('s_auto',(AX1+.82,31.3),(AX1+.82,21.7),AH+.12,1.3); rahmen((AX1+.82,31.3),(AX1+.82,21.7),AH+.08,AH+1.46,18,(.03,0)); wd('g3',(-26.,33.35) if False else (-36.,19.4-.02),(-36.,19.4-.02),0,.01) if False else None
for i in range(37): birnen([(AX0-.4+i*.5,AH-.25,AZ0-.63),(AX0-.4+i*.5,AH-.25,AZ1+.63)],.04)
for i in range(26): birnen([(AX1+.63,AH-.25,AZ0-.4+i*.54)],.04)
for x0,x1,zf,n,h,s in BUD:
    L.box(x0+.2,x1-.2,h+.1,h+1.0,*sorted((zf-n*.05,zf+n*.05)),'dblau',dens=6); a,b=((x1-.25,x0+.25) if n<0 else (x0+.25,x1-.25)); wd(s,(a,zf+n*.07),(b,zf+n*.07),h+.13,.86)
    for i in range(9): birnen([(x0+.2+(x1-x0-.4)*i/8,h+1.04,zf+n*.04)],.045)
# Bahnhofsschild, Turm, Rad, Schiff
L.box(47.0,47.15,4.9,6.3,9.,21.,'dblau',dens=6); wd('s_bahn',(46.98,9.2),(46.98,20.8),4.95,1.3); rahmen((46.98,9.2),(46.98,20.8),4.93,6.27,22,(-.03,0)); wd('messlatte',(47.75,4.99) if False else (47.38,7.2),(47.38,8.1),.02,1.05) 
Zn('Turm'); L.box(21.2,26.8,14.0,15.5,TZ1-.05,TZ1+.08,'dblau',dens=6); wd('s_rutsche',(21.3,TZ1+.1),(26.7,TZ1+.1),14.05,1.4); rahmen((21.3,TZ1+.1),(26.7,TZ1+.1),14.0,15.5,12,(0,.03))
Zn('Platz'); L.box(WC[0]-2.2,WC[0]+2.2,7.2,8.4,WC[2]+2.4,WC[2]+2.5,'dblau',dens=6); wd('s_rad',(WC[0]-2.1,WC[2]+2.52),(WC[0]+2.1,WC[2]+2.52),7.22,1.16); L.box(SHC[0]-2.1,SHC[0]+2.1,4.5,5.65,SHC[2]+2.42,SHC[2]+2.5,'dblau',dens=6); wd('s_schiff',(SHC[0]-2.,SHC[2]+2.52),(SHC[0]+2.,SHC[2]+2.52),4.52,1.1)
# Lichterketten über dem Platz: Masten + Bögen
Zn('Steg'); MA=[(-16.6,16.4),(-16.6,27.),(8.6,26.6),(8.8,-13.),(-6.2,-13.4),(8.8,17.6),(24.,24.2),(33.,24.2),(42.6 if False else 41.4,30.9 if False else 24.2)]
for x,z in MA: L.tube([(x,0,z),(x,6.2,z)],.07,'girder',seg=8,dens=5,solid=True); L.tube([(x,6.2,z),(x,6.5,z)],.03,'steel',seg=5,dens=4)
for i,j,n in((0,1,14),(1,2,30),(0,5,30),(5,2,12),(4,3,20),(5,3,34),(6,7,12),(7,8,11),(5,6,20)): a,b=MA[i],MA[j]; kette((a[0],6.3,a[1]),(b[0],6.3,b[1]),.9 if n>16 else .55,n)
kette((-16.6,6.3,16.4),(-20.,7.6 if False else 6.4,13.),.3,6); kette((8.8,6.3,-13.),(20.6,8.,-16.),.6,14)
for i in range(14): birnen([(TX0+.2+(TX1-TX0-.4)*i/13,TY-.05,TZ1+.06)],.045)
# Lampen (fürs Lichtbacken): Ort, Leistung, Farbe
W1=(1.,.62,.30)
for x,y,z,e in((16,5.6,20,60),(-3,5.5,26,60),(-14,5.6,20,45),(26.7,2.7,28.2,55),(33.3,2.7,28.2,55),(39.4,2.7,28.2,55),(-14.5,2.7,20.,55),(-34.,4.2,23.,80),(-25.,4.2,23.,80),(-34.,4.2,30.,80),(-25.,4.2,30.,80),(49.6,4.6,9.,70),(49.6,4.6,20.,70),(24.,11.2,-19.5,70),(24.,4.9,-19.5,50),(0,5.6,-13.,50),(20.,5.5,24.,40)): LAMPL.append([x,y,z,e,*W1])
# ================= Requisiten: Name, x,y,z, Drehung, Größe
r_=np.random.default_rng(8); a=lambda n,x,y,z,ry=0,s=1.,rx=0,rz=0:PROPL.append([n,x,y,z,float(ry),s,rx,rz])
for x,z in((-16.9,3.6),(11.6,-4.6),(-13.,31.6),(44.4,30.4 if False else 29.),(-24.6,-13.),(18.8,-14.6)): a('laterne',x,0,z,r_.integers(360),1.25)
for x,z,ry in((-15.6,11.6,90),(-15.6,24.8,90),(9.2,8.2,-90),(9.2,12.2,-90),(29.8,11.2,180),(26.,17.6,0)): a('bank',x,0,z,ry,1.15); 
for x,z,ry in((30.,33.4,12),(35.8,33.0,-8),(41.2,33.8,80)): a('picknick',x,0,z,ry,1.); 
for x,z in((-17.2,27.6),(8.,21.4 if False else -10.4),(29.9,25.6),(36.6,25.6),(-23.4,16.),(46.6,28.)): a('trash',x,0,z,r_.integers(360),1.)
for x,z,k in((-50.4,12.8,'r'),(-51.2,13.2,'b'),(56.4,-3.,'b'),(56.6,-2.1,'r'),(17.6,-42.8,'b'),(-56.6,-38.,'r')): a('barrel_'+k,x,0,z,r_.integers(360))
for x,z,h in((-56.4,40.8,3),(-55.4,41.6,2),(56.,41.2,4)):
    for k in range(h): a('tyre',x,.09+k*.165,z,r_.integers(360),1.,90)
a('wagen',34.6,0,31.9 if False else 22.,-35,1.); a('wagen',-13.9,.03,20.4 if False else 26.6,120,1.) ; a('carton',26.,.03,29.6,20,1.3); a('carton',39.2,.03,29.8,60,1.3); a('pcrate',32.4,.03,29.8,10,1.2); a('spray',46.2,0,3.4,0,1.2) if False else None
for x,y,z,s in((-29.6,GF,-6.9 if False else 13.2,1.) ,): a('mcrate',x,y,z,8,1.1) if False else None
for x,z in((-45.2,2.8),(-44.4,2.7),(-31.4,2.9)): a('mcrate',x,CY,z,r_.integers(-14,14),1.15)
a('mcrate',-44.8,CY+.29*1.15*1.0,2.75,20,1.15)
for x,z,k in((-9.3,-2.3,'r'),(-8.6,-2.4,'b'),(13.2,18.3,'b'),(12.6,17.9,'r'),(16.,7.5,'b')): a('barrel_'+k,x,CY,z,r_.integers(360))
a('ubox',-9.6,CY,17.6 if False else 1.2,90,1.2); a('pbox',13.7,CY+1.2,1.6,-90,1.3); a('pbox',-20.,CY+1.4,8.95,180,1.3); a('ubox',-27.4,0,-7.4,90,1.15) if False else None; a('ext',-41.6 if False else -28.8,GF,.4,90,1.1); a('trash',-30.2,GF,-4.2,0,1.)
for x,z in((-47.0,-1.6),(-47.1,9.4)): a('wcrate',x,GF,z,r_.integers(-10,10),.95)
a('ubox',47.0 if False else 54.6,BY,22.6,0,1.2); a('pbox',55.3 if False else 57.8,1.2,0,-90,1.3); a('lionhead',-3.9 if False else 0,0,0) if False else None
for x,z,ry in((-9.6,-2.6,0),): pass
a('gothic',-29.2,SY,-4.4 if False else 13.0,200,.9); a('gothic',-40.2,SY,12.9,140,.9); a('gothic',-29.0,GF,8.2 if False else -1.8 ,250,.95); a('loewe',(-6.1),SH*0+9.2*0+0,40.0 if False else 33.,0,1.) if False else None
# ================= Pflanzen: Name, x,y,z, Breite, Drehung, Art (k=gekreuzt, w=an Wand)
c_=lambda n,x,y,z,s,ry=0,t='k':CARDS.append([n,round(float(x),2),round(float(y),2),round(float(z),2),round(float(s),2),float(ry),t])
for k in range(46):   # Bäume außerhalb der Mauer
    u=k/46*4; s=int(u); f=(u-s)*2-1; o=r_.uniform(3.5,9.); x,z=[(f*(BX+8),-(BZ+o)),(BX+o,f*(BZ+6)),(-f*(BX+8),BZ+o),(-(BX+o),-f*(BZ+6))][s]
    if s==3 and abs(z)>99: continue
    n=['baum1','baum2','baum3'][r_.choice(3,p=[.4,.33,.27])]; c_(n,x,-.2,z,r_.uniform(9,13) if n=='baum1' else r_.uniform(13,18),r_.integers(180))
for x,z,n,s in((-14.6,8.,'baum1',6.2),(9.6,19.4,'baum1',5.6),(-10.4,29.6,'baum1',5.4),(-54.8,17.2,'baum3',10),(55.2,-38.5 if False else 34.5,'baum2',10),(21.5,-41.6 if False else -31.,'baum3',9.5),(-13.5,-42.2,'baum2',9)): c_(n,x,.5 if n=='baum1' else 0,z,s,r_.integers(90))
for k in range(210):   # Gras und Büsche am Rand
    u=r_.random()*4; s=int(u); f=(u-s)*2-1; o=r_.uniform(.35,1.9); x,z=[(f*(BX-1),-BZ+o),(BX-o,f*(BZ-1)),(-f*(BX-1),BZ-o),(-BX+o,-f*(BZ-1))][s]; q=r_.random()
    if q<.70: c_('gras1',x,-.03,z,r_.uniform(1.,2.),r_.integers(180))
    else: c_(['busch1','strauch1','strauch2'][r_.integers(3)],x,-.05,z,r_.uniform(1.3,2.4),r_.integers(180))
for x,z in((-14.6,8.),(9.6,19.4),(-10.4,29.6)):
    for k in range(5): c_('gras1',x+r_.uniform(-.7,.7),.5,z+r_.uniform(-.7,.7),r_.uniform(.7,1.2),r_.integers(180))
for x,z in((-18.8,-12.),(-47.6,-9.),(-27.,15.),(-19.4,34.6),(-19.2,17.2),(18.2,-13.2),(18.,3.),(42.,-12.8),(46.6,3.),(23.8,31.2),(-8.,-13.2),(28.4,-24.4),(20.,-24.),(-49.,-6.8),(-49.,15.4),(41.6,28.),(46.8,26.6),(-39.2,18.9),(-39.4,34.6)):
    for k in range(3): c_('gras1',x+r_.uniform(-.8,.8),-.03,z+r_.uniform(-.8,.8),r_.uniform(.8,1.5),r_.integers(180))
def efeu(a,b,y,n,smin=2.2,smax=3.6,nrm_=(0,1)):
    for k in range(n): f=r_.random(); s=r_.uniform(smin,smax); x,z=a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f; CARDS.append(['efeu',round(x+nrm_[0]*.05,2),round(y-s+.15,2),round(z+nrm_[1]*.05,2),round(s,2),math.degrees(math.atan2(nrm_[0],nrm_[1])),'w'])
efeu((-40,-BZ),(-20,-BZ),3.5,7); efeu((22,-BZ),(54,-BZ),3.5,9); efeu((-BX,-16),(-BX,-3),3.5,5,nrm_=(1,0)); efeu((-BX,10),(-BX,34),3.5,7,nrm_=(1,0)); efeu((BX,-40),(BX,-26),3.5,5,nrm_=(-1,0)); efeu((BX,20),(BX,38),3.5,6,nrm_=(-1,0)); efeu((-18,BZ),(-8,BZ),3.5,4,nrm_=(0,-1)); efeu((30,BZ),(54,BZ),3.5,7,nrm_=(0,-1))
efeu((-34,-8.),(-28.4,-8.),GH+.6,4,2.6,4.2,(0,-1)); efeu((gx1,11.),(gx1,13.6),GH+.6,2,2.6,4.,(1,0)); efeu((-28.6,gz1),(-40,gz1),GH+.6,6,2.6,4.6,(0,1)); efeu((gx0,-2),(gx0,12),GH+.6,5,2.6,4.4,(-1,0))
for x in(-19.,-12.,-5.,8.,13.): CARDS.append(['efeu',x,SY-1.9,-20.78,2.,180.,'w'])
