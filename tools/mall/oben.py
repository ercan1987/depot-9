# ================= Obergeschoss 2, Technik, Dach
# ---------------------------------------------------------------- Kino (NW, zwei Etagen hoch)
Zn('OG2'); kx0,kx1,kz0,kz1=-47.6,-14.2,-27.8,-11.3; KH=TE+ST-1.6; KB=O2+2.9   # Oberkante der Sitzschräge hinten
sx=lambda x:O2+(KB-O2)*np.clip((x+37.)/20.,0,1)
K.floor(kx0,-37.,kz0,kz1,O2,'kinot',dens=8); L.patch(orient([[(x,sx(x),kz0),(x,sx(x),kz1)] for x in np.linspace(-37,-17,9)],UP),'kinot',dens=8,surf='wood'); K.floor(-17.,kx1,kz0,kz1,KB,'kinot',dens=8); decke(kx0,kx1,kz0,kz1,KH,'schwarz',dens=3)
K.wall((kx0,kz0),(kx1,kz0),O2,KH,(0,1),'nacht',dens=5); K.wall((kx1,kz0),(kx1,-21.4),KB,KH,(-1,0),'nacht',dens=5); K.wall((kx1,-17.6),(kx1,kz1),KB,KH,(-1,0),'nacht',dens=5); K.wall((kx1,-21.4),(kx1,-17.6),KB,TE,(-1,0),'nacht',dens=5); K.wall((kx1,-21.4),(kx1,-17.6),TE+2.8,KH,(-1,0),'nacht',dens=5)
K.wall((kx0,kz0),(kx0,kz1),O2,KH,(1,0),'schwarz',dens=4); K.wall((-41.5,kz1),(kx1,kz1),O2,KH,(0,-1),'nacht',dens=5); K.wall((kx0,kz1),(-41.5,kz1),O2+3.1,KH,(0,-1),'nacht',dens=5)
Zn('OG2'); K.wall((-41.5,-11.),(-13.6,-11.),O2,O2+CH,(0,1),'petrol',dens=7); K.wall((-48.,-11.),(-41.5,-11.),O2+3.1,O2+CH,(0,1),'schwarz',dens=7); K.wall((-14.,-28.),(-14.,-11.),O2,O2+CH,(1,0),'petrol',dens=5) if False else None
K.wall((-41.5,-11.),(-41.5,-11.3),O2,O2+3.1,(-1,0),'messing',dens=8); K.floor(-48.,-41.5,-11.3,-11.,O2+3.1,'messing',up=False,dens=6); K.floor(-48.,-41.5,-11.3,-11.,O2,'kinot',dens=9)
schildl('kino',-34.,12.,-1,O2,'r',h=.86,e=30,zf=11.); schildl('jetzt',-20.4,8.,-1,O2,'y',h=.8,e=16,zf=11.)
for i,n in enumerate((1,2,3)): x=-38.+i*3.4; sq('plakat%d'%n,(x-.75,-10.985),(x+.75,-10.985),O2+.65,O2+2.75,9); licht(x,O2+1.8,-10.3,7,(1,.8,.6))
sq('film',(-47.56,-12.6),(-47.56,-26.6),O2+4.6,O2+9.6,9); NEONL.append(dict(a=[-47.4,O2+7.1,-13.4],b=[-47.4,O2+7.1,-25.8],col=[.72,.80,1],e=290,n=[1,-.25,0],w=4.2))
L.quarter((-44.9,O2,-26.4),(-44.9,O2,-15.4),(-1,0,0),2.4,2.3,.35,'kinot',name='Leinwand-Quarter',dmat='schwarz',side_mat='schwarz',dens=11)
for i in range(9):   # Sitzreihen: Rückenlehnen als Kanten
    x=-34.6+i*2.05; y=sx(x)
    for z0,z1 in((-26.6,-20.6),(-18.4,-13.4)): L.box(x-.30,x+.30,y-.05,y+.40,z0,z1,'rot',skip='b',dens=8); L.box(x+.18,x+.36,y+.4,y+.92,z0,z1,'rot',skip='b',dens=9); L.rail('Kinoreihe',[(x+.27,y+.94,z0),(x+.27,y+.94,z1)],'wood',group='Kinoreihe %d'%(i%3))
    for z in(-20.5,-18.5): leucht([(x-.25,y+.06,z),(x+.25,y+.06,z)],'o',.02)
for i in range(4): x=-36.+i*6.; [licht(x,O2+7.6,z,16,(1,.45,.25)) for z in(-27.3,-11.8)]; [L.box(x-.12,x+.12,O2+7.3,O2+7.9,*z,'messing',dens=7,solid=False) for z in((-27.8,-27.6),(-11.5,-11.3))]
# ---------------------------------------------------------------- Casino
laden('OG2',O2,-13.6,22.6,-1,'kinot','rot',[('o',-10.,-2.),('w',-2.,6.),('o',6.,16.),('r',16.,22.3)],'schwarz',ce='schwarz'); schildl('casino',4.,12.,-1,O2,'y',e=30); K.wall((-13.6,-11.),(-13.6,-17.),O2,O2+CH,(1,0),'petrol',dens=7); L.box(-13.95,-13.6,O2,O2+CH,-11.3,-11.,'marmor',skip='tb',dens=7)
ROU=(11.,O2,-22.6); lathe(ROU,[(2.1,0),(2.1,.82)],'bahn',lambda p:(p[0]-ROU[0],0,p[2]-ROU[2]),seg=40,dens=10); lathe(ROU,[(2.1,.82),(1.7,.84),(1.5,.70)],'messing',UP,seg=40,dens=10); lathe(ROU,[(1.5,.70),(.01,.80)],'schach',UP,seg=40,dens=10,uvs=1.); L.rail('Roulette',[(ROU[0]+2.08*math.cos(a),O2+.84,ROU[2]+2.08*math.sin(a)) for a in np.radians(np.arange(0,360,12))],'wood',closed=True)
for x in(-8.,-2.6,3.): pult(x-1.7,x+1.7,-23.4,-21.6,O2,.80,'Kartentisch','bahn','gruen')
for i in range(16): automat(-12.6+i*.86,O2,-27.5,0,i%4+1,['rot','gelb','schwarz'][i%3])
for i in range(8): automat(2.6+i*.86,O2,-27.5,0,(i+1)%4+1,['gelb','rot','schwarz'][i%3])
for x,z,c in((-8.,-20.,'y'),(-2.6,-24.4,'r'),(3.,-20.,'y'),(11.,-20.,'y'),(11.,-25.2,'r'),(18.,-23.,'v'),(-11.,-25.,'v')): neon((x-1.,O2+CH-.04,z),(x+1.,O2+CH-.04,z),c,24)
L.quarter((19.6,O2,-27.2),(19.6,O2,-19.2),(1,0,0),2.2,2.0,.3,'bahn',name='Bank-Quarter',back=False,side_mat='rot',dens=10)
# ---------------------------------------------------------------- Imbissstände und Foodcourt
def stand(x0,x1,s,nm,col,fl,wl):
    laden('OG2',O2,x0,x1,s,fl,wl,[('o',x0+.3,x1-.3)],'schwarz'); schildl(nm,(x0+x1)/2,min(9.,x1-x0-1.),s,O2,col); a,b=sorted((s*18.4,s*19.3)); pult(x0+.6,x1-2.8,a,b,O2,.92,'Tresen','weissf','marmor'); L.box(x0+.4,x1-.4,O2,O2+.9,*sorted((s*27.2,s*28.)),'stahl',skip='b',dens=7)
    zz=s*27.96; p,q=((x0+1.,zz),(x1-1.,zz)) if s<0 else ((x1-1.,zz),(x0+1.,zz)); sq('menu_'+nm,p,q,O2+1.7,O2+3.5,8); NEONL.append(dict(a=[x0+1.5,O2+2.6,s*27.8],b=[x1-1.5,O2+2.6,s*27.8],col=[1,.8,.55],e=34,n=[0,-.2,-s],w=1.4)); neon(((x0+x1)/2-1.,O2+CH-.04,s*22.),((x0+x1)/2+1.,O2+CH-.04,s*22.),col,26)
stand(23.,34.2,-1,'pizza','r','schach','creme'); stand(34.6,45.6,-1,'burger','y','schach','rot'); stand(24.,34.2,1,'eis','p','karo2','mint'); stand(34.6,45.6,1,'asia','c','schwarz','petrol')
L.box(40.,43.,O2,O2+.9,-25.4,-22.6,'stahl',skip='b',dens=8); L.box(28.,31.,O2,O2+.9,22.6,25.4,'stahl',skip='b',dens=8)
Zn('OG2')
for x,z in((29.6,6.2),(34.4,8.8),(30.2,12.),(38.6,5.4),(39.6,11.6),(33.6,-6.8),(38.6,-5.6),(39.2,-11.4)):
    K.cyl((x,O2,z),.10,.72,'stahl',seg=10,dens=7); K.cyl((x,O2,z),.42,.05,'stahl',seg=16,top='stahl',dens=7); lathe((x,O2,z),[(.85,.72),(.85,.79)],'messing',lambda p,x=x,z=z:(p[0]-x,0,p[2]-z),seg=24,dens=9); K.disc((x,O2+.79,z),.85,'pink' if (x+z)%2<1 else 'gelb',1,24,dens=12); K.disc((x,O2+.72,z),.85,'weiss',-1,24,dens=6)
    L.rail('Bistrotisch',[(x+.83*math.cos(a),O2+.81,z+.83*math.sin(a)) for a in np.radians(np.arange(0,360,30))],'wood',closed=True,group='Bistrotisch')
beet(26.6,33.6,-1.,.6,O2,'Foodcourt-Beet'); pult(36.,41.,-.9,.1,O2,.46,'Foodcourt-Bank','pink','marmor'); L.quarter((43.4,O2,-16.4),(43.4,O2,-5.6),(1,0,0),2.2,2.1,.3,'concrete',name='Foodcourt-Quarter',back=False,side_mat='rot',dens=10); L.quarter((43.4,O2,5.6),(43.4,O2,16.4),(1,0,0),2.2,2.1,.3,'concrete',name='Foodcourt-Quarter',back=False,side_mat='rot',dens=10)
for x in(28.,35.,42.):
    for z in(-9.,0.,9.): neon((x-.9,O2+CH-.03,z),(x+.9,O2+CH-.03,z),'w' if (z and x!=35) else 'y',22)
for x in(-45.,-36.,-28.,-20.):
    for z in(-7.,2.,14.): (x<-40 and z==2.) or neon((x-.8,O2+CH-.03,z),(x+.8,O2+CH-.03,z),'w' if (x+z)%2 else 'c',19)
for x in(-8.,3.,16.):
    for z in(-14.,14.): neon((x-.8,O2+CH-.03,z),(x+.8,O2+CH-.03,z),'w',17)
pult(-36.,-29.,-4.6,-3.8,O2,.45,'Kinobank','pink','marmor'); pult(-24.,-17.,6.,6.8,O2,.45,'Kinobank','pink','marmor'); handrail([(-34.,O2+.5,3.),(-24.,O2+.5,3.)],'Kinorail',[((-33.8,O2+.5,3),O2),((-29.,O2+.5,3),O2),((-24.2,O2+.5,3),O2)],mat='messing'); kicker((-25.4,O2,-7.),(1,0),2.2,2.4,.62,'bahn','petrol'); kicker((5.8,O2,13.9),(0,-1),1.7,3.,.5,'bahn','petrol')
beet(-17.6,-9.6,15.3,16.6,O2,'Ringbeet'); 
# ---------------------------------------------------------------- Schwarzlicht-Minigolf
laden('OG2',O2,-47.6,23.6,1,'gruen','nacht',[('w',-47.3,-30.),('o',-30.,-20.),('w',-20.,-6.),('o',-6.,4.),('w',4.,10.),('o',10.,18.),('w',18.,23.3)],'nacht',ce='schwarz'); schildl('minigolf',-13.,14.,1,O2,'g',e=30)
def golf(x0,x1,z0,z1,c):   # Bande mit Leuchtkante
    for a,b in(((x0,z0),(x1,z0)),((x0,z1),(x1,z1)),((x0,z0),(x0,z1)),((x1,z0),(x1,z1))): leucht([(a[0],O2+.025,a[1]),(b[0],O2+.025,b[1])],c,.03)
def huegel(cx,cz,r,h,mat): lathe((cx,O2,cz),[(r,0)]+[(r*(1-t),h*(t*t*(3-2*t))) for t in np.linspace(.14,1,7)[:-1]]+[(.01,h)],mat,lambda p:(p[0]-cx,3,p[2]-cz),seg=40,dens=10,surf='concrete')
huegel(-38.,22.8,3.6,1.15,'pink'); huegel(-22.4,23.4,2.8,.9,'blau'); huegel(14.,22.8,3.2,1.05,'gelb'); golf(-45.,-31.4,18.6,27.,'p'); golf(-28.,-16.6,19.6,27.,'c'); golf(8.4,20.6,18.8,27.,'y'); golf(-13.4,5.8,19.6,27.,'v')
L.box(-5.4,-2.4,O2,O2+.85,21.6,25.2,'pink',skip='bew',dens=10); kicker((-8.8,O2,23.4),(1,0),3.4,3.6,.85,'blau','pink'); kicker((1.,O2,23.4),(-1,0),3.4,3.6,.85,'blau','pink')
W_=(-10.8,O2,25.4); lathe(W_,[(1.25,0),(.85,2.9)],'weiss',lambda p:(p[0]-W_[0],0,p[2]-W_[2]),seg=16,dens=8); lathe(W_,[(1.05,2.9),(.01,3.9)],'rot',lambda p:(p[0]-W_[0],1,p[2]-W_[2]),seg=16,dens=8)
pts=[(-29.6,.36,20.4),(-25.,.36,18.9),(-20.,.36,20.2),(-16.,.36,18.9),(-11.,.36,20.2),(-7.,.36,18.9)]; C=crv([(x,O2+y,z) for x,y,z in pts],.6); L.tube([tuple(p) for p in C],.06,'gelb',seg=8,dens=8); L.rail('Neonschlange',[(p[0],p[1]+.06,p[2]) for p in C[::2]],'metal'); [L.tube([(C[i][0],O2,C[i][2]),tuple(C[i])],.03,'gelb',seg=6,dens=6) for i in range(2,len(C),6)]; leucht([(p[0],p[1]-.09,p[2]) for p in C],'g',.022)
L.quarter((-46.6+1.4,O2,18.6),(-46.6+1.4,O2,27.),(-1,0,0),2.0,1.9,.3,'pink',name='Golf-Quarter',back=False,side_mat='blau',dens=10)
for i in range(13):
    x=-44.+i*5.3; z=20.4 if i%2 else 25.6; neon((x-1.,O2+CH-.04,z),(x+1.,O2+CH-.04,z),'vvpvcvvgvpvcv'[i],22)
for i,(x,z,c) in enumerate(((-33.,26.9,'g'),(-14.,26.8,'p'),(7.,26.6,'c'),(21.8,26.,'y'))):   # Leuchtpilze
    lathe((x,O2,z),[(.22,0),(.16,.9)],'weiss',lambda p,x=x,z=z:(p[0]-x,0,p[2]-z),seg=12,dens=7); lathe((x,O2,z),[(.75,.85),(.62,1.15),(.34,1.38),(.01,1.45)],'neon_'+c,lambda p,x=x,z=z:(p[0]-x,1,p[2]-z),seg=18,dens=5,light=False,solid=False); licht(x,O2+.6,z-.9,26,NC[c])
# ================= Technikgeschoss
Zn('TECH'); TH_=ST-.45; TV=(-13.,24.,-11.,11.); FAN=[(-30.,20.),(33.,-20.)]
boden(WX,EX,-TZ,TZ,TE,'concrete',[TV,SHF,(-48.,-14.,-28.,-11.)],dens=6.5,split=15); decke(WX,EX,-TZ,TZ,TE+TH_,'concwall',[TV,SHF,(-48.,-14.,-28.,-11.)]+[(x-1.,x+1.,z-1.,z+1.) for x,z in FAN],dens=3.4)
for a,b,n in(((WX,TZ),(EX,TZ),(0,-1)),((-14.,-TZ),(EX,-TZ),(0,1)),((WX,-11.),(WX,TZ),(1,0))): K.wall(a,b,TE,TE+TH_,n,'concwall',dens=5.5,split=14)
flurwand(TE,EX,-1,'concwall',OP,-TZ,TZ); K.wall((EX,-TZ),(EX,TZ),TE+CH,TE+TH_,(-1,0),'concwall',dens=5)
K.wall((-48.,-11.),(-14.,-11.),TE,TE+TH_,(0,1),'concwall',dens=5.5); 
for a,b in((-28.,-21.4),(-17.6,-11.)): K.wall((-14.,a),(-14.,b),TE,TE+TH_,(1,0),'concwall',dens=5.5)
K.wall((-14.,-21.4),(-14.,-17.6),TE+2.8,TE+TH_,(1,0),'concwall',dens=5.5); K.floor(-14.2,-14.,-21.4,-17.6,TE,'steel',dens=8); K.floor(-14.2,-14.,-21.4,-17.6,TE+2.8,'steel',up=False,dens=5)
for z in(-21.4,-17.6): K.wall((-14.2,z),(-14.,z),TE,TE+2.8,(0,1 if z<-19 else -1),'steel',dens=8)
kante(TV,TE,O2+CH,'petrol','v',neonl=False)
def gb_(a,b,nm): gelaender(a,b,TE,nm,h=.95,mat='gelb')
gb_((-12.9,-11.1),(18.6,-11.1),'Technikgeländer Nord'); gb_((-12.9,11.1),(-7.,11.1),'Technikgeländer Süd'); gb_((-3.4,11.1),(18.6,11.1),'Technikgeländer Süd'); gb_((-13.1,-10.8),(-13.1,10.8),'Technikgeländer West'); gb_((24.1,-10.8),(24.1,-2.),'Technikgeländer Ost'); gb_((24.1,2.),(24.1,10.8),'Technikgeländer Ost')
def laufsteg(x0,x1,z0,z1,nm):
    K.slab(x0,x1,z0,z1,TE,'gitter','girder',th=.10,edge='rust',dens=9,ud=5)
    for g,x in((-1,x0+.06),(1,x1-.06)): L.beam((x,TE-.22,z0),(x,TE-.22,z1),.10,.24,'girder',solid=False,dens=4)
laufsteg(-6.6,-3.8,-11.,11.,'Steg West'); laufsteg(19.,21.8,-11.,-1.6,'Steg Ost'); laufsteg(19.,21.8,1.6,11.,'Steg Ost')
gelaender((-6.5,-10.8),(-6.5,10.8),TE,'Steg-Handlauf West',h=.95,mat='gelb'); gelaender((21.7,-10.8),(21.7,-1.8),TE,'Steg-Handlauf Ost',h=.95,mat='gelb'); gelaender((21.7,1.8),(21.7,10.8),TE,'Steg-Handlauf Ost',h=.95,mat='gelb')
for x in(-6.5,-3.9,19.1,21.7):
    for z in(-7.,0.,7.): (x>0 and z==0.) or L.tube([(x,TE,z),(x,DA+1.2,z)],.02,'steel',seg=5,dens=3)
def kanal(x0,x1,z0,z1,y0,h,name,ax='x'): ledge(x0,x1,z0,z1,TE+y0,TE+y0+h,name,'stahl',ax=ax,dens=7,skip='' if y0>0 else 'b'); n=max(2,int((x1-x0 if ax=='x' else z1-z0)/2.4)); [L.box(*((x0+(x1-x0)*i/n-.04,x0+(x1-x0)*i/n+.04) if ax=='x' else (x0-.03,x1+.03)),TE+y0-.02,TE+y0+h+.015,*((z0-.03,z1+.03) if ax=='x' else (z0+(z1-z0)*i/n-.04,z0+(z1-z0)*i/n+.04)),'steel',dens=6,solid=False) for i in range(1,n)]
kanal(-10.,16.,-25.4,-23.6,0,.62,'Lüftungskanal Nord'); kanal(-44.,-20.,24.,25.8,0,.62,'Lüftungskanal Süd'); kanal(-14.,8.,16.6,18.2,0,.62,'Lüftungskanal Mitte'); kanal(28.,42.,22.4,24.2,0,.62,'Lüftungskanal Ost'); kanal(-34.,-32.4,-6.,10.,0,.62,'Lüftungskanal West',ax='z')
for z,x0,x1 in((-26.9,-13.,44.),(26.9,-47.,44.)):   # Rohre an der Wand
    for i,(y,r_,m) in enumerate(((3.6,.22,'rot'),(3.05,.16,'blau'),(2.65,.10,'gelb'))): L.tube([(x0,TE+y,z),(x1,TE+y,z)],r_,m,seg=8,dens=3.5)
L.quarter((-45.05,TE,-8.),(-45.05,TE,8.),(-1,0,0),2.4,2.2,.5,'concrete',name='Technik-Quarter',back=False,side_mat='concwall',dens=8); L.quarter((-46.,TE,25.4),(-46.,TE,25.41),(0,0,1),1,1,0,'concrete') if False else None
kicker((-22.,TE,-3.),(-1,0),2.8,3.,.8,'plywood','steel'); L.box(-29.6,-27.2,TE,TE+.8,-4.5,-1.5,'plywood',skip='be',dens=9) if False else None
handrail([(-28.,TE+.5,6.),(-18.,TE+.5,6.)],'Rohrleitung',[((-27.6,TE+.5,6),TE),((-23.,TE+.5,6),TE),((-18.4,TE+.5,6),TE)],r=.05,mat='rot'); handrail([(27.,TE+.5,8.),(40.,TE+.5,8.)],'Rohrleitung Ost',[((27.4,TE+.5,8),TE),((33.5,TE+.5,8),TE),((39.6,TE+.5,8),TE)],r=.05,mat='rot'); kicker((26.4,TE,-7.),(1,0),2.6,3.,.75,'plywood','steel'); kicker((36.4,TE,-7.),(-1,0),2.6,3.,.75,'plywood','steel'); L.box(29.,33.8,TE,TE+.75,-8.5,-5.5,'plywood',skip='bew',dens=9)
for x,y,z in((-41.,TE,17.),(-36.,TE,17.),(-26.,TE,14.8),(14.,TE,23.4),(19.,TE,23.4),(24.,TE,-21.),(40.,TE,-22.)): L.box(x-1.3,x+1.3,y,y+1.7,z-1.1,z+1.1,'stahl',skip='b',dens=6); K.disc((x,y+1.705,z),.8,'schwarz',1,20,dens=6,solid=False); L.box(x-1.32,x-1.0,y+.3,y+1.4,z+1.1,z+1.13,'gelb',dens=6,solid=False)
for x,z in FAN: tramp('Großer Lüfter',(x,TE,z),(x+(4. if x<0 else -4.),DA,z-(3. if z>0 else -3.)),DA+3.6,4.,'luefter'); lathe((x,TE,z),[(1.0,.004),(1.25,.004)],'gelb',UP,seg=32,dens=8,solid=False)
for x in(-40.,-30.,-20.): neon((x-.9,TE+TH_-.05,0.),(x+.9,TE+TH_-.05,0.),'w' if x!=-30 else 'o',26); neon((x-.9,TE+TH_-.05,14.),(x+.9,TE+TH_-.05,14.),'w',22); neon((x-.9,TE+TH_-.05,24.),(x+.9,TE+TH_-.05,24.),'c' if x==-30 else 'w',20)
for x in(-8.,2.,12.,22.): neon((x-.9,TE+TH_-.05,-17.),(x+.9,TE+TH_-.05,-17.),'w' if x!=2 else 'g',22); neon((x-.9,TE+TH_-.05,17.),(x+.9,TE+TH_-.05,17.),'w' if x!=12 else 'o',22); neon((x-.9,TE+TH_-.05,-25.),(x+.9,TE+TH_-.05,-25.),'w',14)
for x in(30.,40.):
    for z in(-18.,-7.,5.,16.): neon((x-.9,TE+TH_-.05,z),(x+.9,TE+TH_-.05,z),'w' if z!=5 else 'r',22)
# ================= Dach
Zn('DACH'); GV=TV; boden(WX,EX,-TZ,TZ,DA,'asphalt',[GV,SHF]+[(x-1.,x+1.,z-1.,z+1.) for x,z in FAN],dens=6.5,split=15)
for x,z in FAN:
    for a,b,n in(((x-1,z-1),(x+1,z-1),(0,1)),((x-1,z+1),(x+1,z+1),(0,-1)),((x-1,z-1),(x-1,z+1),(1,0)),((x+1,z-1),(x+1,z+1),(-1,0))): K.wall(a,b,TE+TH_,DA,n,'steel',dens=7)
    for i in range(9): u=-.88+i*.22; L.beam((x+u,DA-.02,z-1),(x+u,DA-.02,z+1),.03,.05,'steel',solid=False,dens=4)
    solid(x-1,x+1,DA-.3,DA-.002,z-1,z+1,'metal')
PH_=1.05
for a,b,n in(((WX,-TZ),(EX,-TZ),(0,1)),((WX,TZ),(EX,TZ),(0,-1)),((WX,-TZ),(WX,TZ),(1,0)),((EX,-TZ),(EX,-4.2),(-1,0)),((EX,4.),(EX,TZ),(-1,0))):
    K.wall(a,b,DA,DA+PH_,n,'concwall',dens=6,split=14); a=np.array(a,float);b=np.array(b,float); o=-np.array(n)*.35; K.q((a[0],DA+PH_,a[1]),(b[0],DA+PH_,b[1]),(b[0]+o[0],DA+PH_,b[1]+o[1]),(a[0]+o[0],DA+PH_,a[1]+o[1]),(0,1,0),'stahl',dens=6); o=np.array(n)*.02; L.rail('Dachkante',[(a[0]+o[0],DA+PH_+.02,a[1]+o[1]),(b[0]+o[0],DA+PH_+.02,b[1]+o[1])],'ledge',group='Dachkante%+d%+d'%n)
BORD+= [[-1,DA+10,-TZ-.65,98,22,.6],[-1,DA+10,TZ+.65,98,22,.6],[WX-.65,DA+10,0,.6,22,58],[EX+.65,DA+10,-16.3,.6,22,24.2],[EX+.65,DA+10,16.2,.6,22,24.4]]
# Glasgewölbe über dem Atrium
GR=2.7; gy=lambda z:DA+.35+GR*math.sqrt(max(0,1-(z/11.)**2*.9999))**1.0*(1 if True else 0)
Zs=[-11.*math.cos(t) for t in np.linspace(0,math.pi,19)]; HO=(0.,6.,-3.4,3.4); XS=[-13.+37*i/12 for i in range(13)]
XS=[-13.,-10.,-7.,-3.5,0.,6.,10.,14.,19.,24.]; ins=lambda x,z:HO[0]-.01<x<HO[1]+.01 and abs(z)<3.4
for i in range(len(XS)-1):
    x0,x1=XS[i],XS[i+1]
    for j in range(18):
        z0,z1=Zs[j],Zs[j+1]; m=((x0+x1)/2,(z0+z1)/2)
        if HO[0]<=x0 and x1<=HO[1] and abs(m[1])<3.3: continue
        a,b,c,d=(x0,gy(z0),z0),(x1,gy(z0),z0),(x1,gy(z1),z1),(x0,gy(z1),z1); L.patch(orient(np.array([[a,d],[b,c]]),UP),'concrete',vis=False,light=False,surf='glass'); L.patch(orient(np.array([[a,d],[b,c]])-[0,.05,0],DN),'concrete',vis=False,light=False,surf='glass'); glas(a,b,c,d,2)
for x in XS: 
    P=[(x,gy(z)+.02,z) for z in Zs if not(HO[0]<x<HO[1] and abs(z)<3.3)]; L.tube(P,.055,'stahl',seg=6,dens=4)
for j in range(0,19,2):
    z=Zs[j]
    for x0,x1 in(((-13.,0.),(6.,24.)) if abs(z)<3.3 else ((-13.,24.),)): L.tube([(x0,gy(z)+.02,z),(x1,gy(z)+.02,z)],.04,'stahl',seg=6,dens=4)
L.rail('Glasdach-First',[(-13.,gy(0)+.08,0),(0.,gy(0)+.08,0)],'metal',group='Glasdach-First'); L.rail('Glasdach-First',[(6.,gy(0)+.08,0),(24.,gy(0)+.08,0)],'metal',group='Glasdach-First')
for a,b,n in(((GV[0],GV[2]),(GV[1],GV[2]),(0,-1)),((GV[0],GV[3]),(GV[1],GV[3]),(0,1))): K.wall(a,b,DA,DA+.36,n,'stahl',dens=7); K.wall(a,b,TE+TH_,DA+.36,(0,-n[1]),'concwall',dens=5)
for x,n in((GV[0],-1),(GV[1],1)):   # Giebel aus Glas
    L.patch(orient([[(x,DA,z),(x,gy(z),z)] for z in Zs],lambda _:(n,0,0)),'concrete',vis=False,light=False,surf='glass'); [glas((x,DA+.05,Zs[j]),(x,DA+.05,Zs[j+1]),(x,gy(Zs[j+1]),Zs[j+1]),(x,gy(Zs[j]),Zs[j]),2) for j in range(18)]; K.wall((x,GV[2]),(x,GV[3]),TE+TH_,DA+.06,(-n,0),'concwall',dens=5)
for x,z in((11.,-3.),(17.,-1.4),(13.4,3.3),(15.6,-3.3)): L.tube([(x,gy(z),z),(x+(.5 if x<14 else -.6),gy(z)-.5,z*.86)],.03,'stahl',seg=5,dens=4)
kicker((14.,DA,14.6),(0,-1),3.4,4.4,.62,'plywood','steel',curve=.2); kicker((-3.,DA,-14.6),(0,1),3.4,4.4,.62,'plywood','steel',curve=.2)
# Aufzugshaus, Technikhäuschen, Quarterpipes
sx0,sx1,sz0,sz1=SHF; 
for a,b,n in(((sx0-.2,sz0-.2),(sx1+.2,sz0-.2),(0,-1)),((sx0-.2,sz0-.2),(sx0-.2,sz1+.2),(-1,0)),((sx1+.2,sz0-.2),(sx1+.2,sz1+.2),(1,0))): K.wall(a,b,DA,DA+3.2,n,'petrol',dens=7); K.wall(a,b,DA,DA+3.2,(-n[0],-n[1]),'petrol',dens=5)
K.slab(sx0-.5,sx1+.5,sz0-.5,sz1+.5,DA+3.4,'roof','concwall',th=.2,dens=7); licht((sx0+sx1)/2,DA+2.8,(sz0+sz1)/2,40)
L.quarter((-40.,DA,-24.4),(-20.,DA,-24.4),(0,0,-1),2.7,3.0,.8,'concrete',name='Dach-Quarter Nord',dmat='concrete',side_mat='concwall',back=True,dens=9); L.quarter((-6.,DA,24.2),(10.,DA,24.2),(0,0,1),2.7,3.0,.8,'plywood',name='Dach-Quarter Süd',dmat='planks',side_mat='planks',back=True,dens=9); L.quarter((42.4,DA,8.),(42.4,DA,24.),(1,0,0),2.7,3.0,.6,'concrete',name='Dach-Quarter Ost',dmat='concrete',side_mat='concwall',back=True,dens=9)
# Werbetafeln
for x0,x1,z,s,nm in((-18.,-6.,-26.6,1,'werb1'),(16.,28.,26.6,-1,'werb2')):
    L.box(x0,x1,DA+1.6,DA+6.4,z-.15,z+.15,'schwarz',dens=5); [L.tube([(x,DA,z),(x,DA+1.7,z)],.12,'girder',seg=8,dens=5,solid=True) for x in(x0+1,(x0+x1)/2,x1-1)]; zz=z+s*.17; a,b=(x0+.2,x1-.2) if s>0 else (x1-.2,x0+.2); sq(nm,(a,zz),(b,zz),DA+1.8,DA+6.2,9); NEONL.append(dict(a=[x0+1,DA+4,zz],b=[x1-1,DA+4,zz],col=[1,.45,.75] if nm=='werb1' else [.45,.85,1],e=150,n=[0,-.35,s],w=3.6))
# Leuchtschrift MIRAMAR auf der Westseite, von innen lesbar (Blick nach Westen)
STR=dict(M=[[(0,0),(0,1),(.4,.45),(.8,1),(.8,0)]],I=[[(.2,0),(.2,1)]],R=[[(0,0),(0,1),(.55,1),(.7,.85),(.7,.62),(.55,.5),(0,.5)],[(.35,.5),(.72,0)]],A=[[(0,0),(.38,1),(.76,0)],[(.15,.36),(.61,.36)]]); WI=dict(M=.8,I=.4,R=.72,A=.76); hs_=3.8; tot=sum(WI[c]*hs_ for c in 'MIRAMAR')+6*.75; zc=tot/2
L.box(-46.9,-46.3,DA+1.35,DA+1.65,-tot/2-.6,tot/2+.6,'stahl',dens=7); [L.tube([(-46.6,DA,z),(-46.6,DA+1.4,z)],.10,'girder',seg=8,dens=5,solid=True) for z in np.linspace(-tot/2,tot/2,6)]; L.rail('Leuchtschrift',[(-46.3,DA+1.67,-tot/2-.5),(-46.3,DA+1.67,tot/2+.5)],'ledge')
for i,c in enumerate('MIRAMAR'):
    for st in STR[c]:
        P=[(-46.6,DA+1.8+v*hs_,zc-u*hs_) for u,v in st]
        for a,b in zip(P[:-1],P[1:]): L.beam(a,b,.34,.30,'schwarz',caps=True,solid=False,dens=5); d=np.array([.20,0,0]); leucht([tuple(np.array(a)+d),tuple(np.array(b)+d)],'p' if i%2==0 else 'c',.06); leucht([tuple(np.array(a)-d),tuple(np.array(b)-d)],'p' if i%2==0 else 'c',.06)
    NEONL.append(dict(a=[-46.2,DA+3.6,zc-.1*hs_],b=[-46.2,DA+3.6,zc-WI[c]*hs_+.1],col=list(NC['p' if i%2==0 else 'c']),e=95,n=[1,-.35,0],w=3.2)); zc-=WI[c]*hs_+.75
for x,z in((-34.,-6.),(-34.,4.),(34.,-18.),(34.,18.),(4.,-18.),(4.,17.),(-20.,20.)): L.tube([(x,DA,z),(x,DA+5.4,z)],.07,'girder',seg=8,dens=4,solid=True); L.box(x-.9,x+.9,DA+5.4,DA+5.5,z-.16,z+.16,'steel',dens=4); neon((x-.8,DA+5.38,z),(x+.8,DA+5.38,z),'o' if x>0 else 'w',95)
for x0,x1,z0,z1,h,nm in((-28.,-22.,-15.6,-13.2,1.1,'Klimagerät'),(28.,34.,12.,14.4,1.1,'Klimagerät'),(-44.,-42.,-20.,-14.,.55,'Lüftungsschacht'),(30.,40.,-9.4,-8.4,.45,'Dachbordstein'),(-34.,-24.,9.4,10.4,.45,'Dachbordstein')): pult(x0,x1,z0,z1,DA,h,nm,'stahl' if h>.5 else 'concrete','stahl' if h>.5 else 'concrete',ax='x' if x1-x0>z1-z0 else 'z',dens=8)
handrail([(-30.,DA+.5,3.),(-19.,DA+.5,3.)],'Dachrail',[((-29.6,DA+.5,3),DA),((-24.5,DA+.5,3),DA),((-19.4,DA+.5,3),DA)],r=.045,mat='gelb'); kicker((-24.,DA,-6.),(1,0),2.8,3.2,.8,'plywood','steel'); kicker((28.,DA,-2.),(1,0),2.6,3.2,.7,'plywood','steel'); L.box(30.6,35.,DA,DA+.7,-3.6,-.4,'plywood',skip='bew',dens=9); kicker((37.6,DA,-2.),(-1,0),2.6,3.2,.7,'plywood','steel')
WT=(-30.,DA,23.) ; 
# ================= Garage: Einrichtung
Zn('UG'); L.quarter((-44.95,UG,-20.),(-44.95,UG,16.),(-1,0,0),2.4,2.2,.65,'concrete',name='Garagen-Quarter West',side_mat='concwall',dens=9); L.quarter((-30.,UG,25.1),(6.,UG,25.1),(0,0,1),2.4,2.2,.5,'concrete',name='Garagen-Quarter Süd',side_mat='concwall',dens=9); L.quarter((-20.,UG,-25.1),(14.,UG,-25.1),(0,0,-1),2.4,2.2,.5,'concrete',name='Garagen-Quarter Nord',side_mat='concwall',dens=9)
for x0,x1,z in((-32.,-26.,-14.6),(-12.,-6.,14.6),(2.,8.,-14.6)): L.box(x0+2.,x1-2.+0,UG,UG+.8,z-1.6,z+1.6,'plywood',skip='bew',dens=9); kicker((x0-1.,UG,z),(1,0),3.0,3.2,.8,'plywood','planks'); kicker((x1+1.,UG,z),(-1,0),3.0,3.2,.8,'plywood','planks')
pult(-22.,-12.,-4.4,-3.5,UG,.45,'Bordstein','concwall','concrete'); pult(-12.,-2.,3.5,4.4,UG,.45,'Bordstein','concwall','concrete'); handrail([(-36.,UG+.5,4.),(-26.,UG+.5,4.)],'Garagenrail',[((-35.6,UG+.5,4),UG),((-31.,UG+.5,4),UG),((-26.4,UG+.5,4),UG)],mat='gelb'); handrail([(10.,UG+.5,14.),(20.,UG+.5,14.)],'Garagenrail',[((10.4,UG+.5,14),UG),((15.,UG+.5,14),UG),((19.6,UG+.5,14),UG)],mat='gelb')
huegel2=lathe((-36.,UG,-14.),[(4.2,0),(3.4,.22),(2.4,.75),(1.6,1.05),(.01,1.15)],'concrete',lambda p:(p[0]+36,4,p[2]+14),seg=40,dens=9,surf='concrete')
for x in range(-44,46,10):
    for z in(-24.,-14.5,-4.6,4.6,14.5,24.):
        if 22<x<45 and abs(z)<7: continue
        neon((x-.75,UG+CH-.05,z),(x+.75,UG+CH-.05,z),'w' if (x*7+int(z)*3)%5 else ('o' if x<0 else 'r'),24)
for x in(-8.,0.,8.,16.,24.):   # Parkbuchten
    for z0,z1 in((-22.6,-17.6),(17.6,22.6)): L.flat(x-.06,x+.06,z0,z1,UG+.006,'weiss',dens=6,solid=False)
