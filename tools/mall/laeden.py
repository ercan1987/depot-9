# ================= Läden im Erdgeschoss und auf der ersten Galerie
def sq(name,p0,p1,y0,y1,dens=9,light=True,mat=None):
    """Leuchtbild von p0=(x,z) nach p1=(x,z), links nach rechts aus Betrachtersicht"""
    L.quad((p0[0],y0,p0[1]),(p1[0],y0,p1[1]),(p1[0],y1,p1[1]),(p0[0],y1,p0[1]),mat or 'schirm_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens,light=False)
def schildl(name,xc,w,s,y,col,h=.82,e=26,zf=KZ):
    """Leuchtkasten über dem Ladeneingang samt Lichtschein"""
    z=s*(zf-.10); a,b=(xc+w/2,xc-w/2) if s>0 else (xc-w/2,xc+w/2); L.box(min(a,b)-.05,max(a,b)+.05,y+3.12,y+3.18+h+.04,*sorted((z,s*zf)),'schwarz',dens=5,solid=False); sq('s_'+name,(a,z-s*.012),(b,z-s*.012),y+3.16,y+3.16+h)
    NEONL.append(dict(a=[a,y+3.5,z-s*.05],b=[b,y+3.5,z-s*.05],col=list(NC[col]),e=e,n=[0,-.35,-s],w=h*.8))
def laden(zone,y,x0,x1,s,fl,wl,front,kopf='nacht',ce='decke',tief=TZ,fdens=8,wdens=6,hs=(),glasdecke=None):
    Zn(zone); zf,zb=s*KZ,s*tief; za,zz=sorted((zf,zb)); boden(x0-.2,x1+.2,za,zz,y,fl,hs,dens=fdens); decke(x0-.2,x1+.2,za,zz,y+CH,ce,hs,dens=4)
    K.wall((x0,zb),(x1,zb),y,y+CH,(0,-s),wl,dens=wdens,split=12); K.wall((x0,zf),(x0,zb),y,y+CH,(1,0),wl,dens=wdens); K.wall((x1,zf),(x1,zb),y,y+CH,(-1,0),wl,dens=wdens)
    zi=s*(KZ+.35); a,b=sorted((zf,zi)); L.box(x0-.4,x0+.3,y,y+CH,a,b,'marmor',skip='tb',dens=7); L.box(x1-.3,x1+.001,y,y+CH,a,b,'marmor',skip='tb',dens=7); L.box(x0+.3,x1-.3,y+3.05,y+CH,a,b,kopf,skip='tew',dens=6)
    for k,p,q in front:
        zm=s*(KZ+.17)
        if k=='g':
            m=max(1,int(round((q-p)/2.6)))
            for i in range(m): u,v=p+(q-p)*i/m,p+(q-p)*(i+1)/m; PANES.append(dict(p=[round((u+v)/2,3),y,round(zm,3)],w=round(v-u-.08,3),h=3.0)); L.box(v-.04,v+.04,y,y+3.05,zm-.05,zm+.05,'messing',skip='tb',dens=5)
            L.beam((p,y+.05,zm),(q,y+.05,zm),.12,.10,'messing',solid=False,dens=5)
        elif k=='r': K.wall((p,zm),(q,zm),y,y+3.05,(0,-s),'rollo',dens=7); K.wall((p,zm+s*.02),(q,zm+s*.02),y,y+3.05,(0,s),'rollo',dens=4)
        elif k=='w': L.box(p,q,y,y+3.05,a,b,kopf,skip='tb',dens=7)
def reihe(x0,x1,z,y,col,e,n=None,h=CH-.03,ln=1.4):
    n=n or max(1,int(round((x1-x0)/4.5)))
    for i in range(n): x=x0+(x1-x0)*(i+.5)/n; neon((x-ln/2,y+h,z),(x+ln/2,y+h,z),col,e)
def pr(n,x,y,z,ry=0,s=1.,rx=0,rz=0): PROPL.append([n,round(x,3),round(y,3),round(z,3),ry,s,rx,rz])
def pult(x0,x1,z0,z1,y0,h,name,mat='weiss',top='schwarz',ax='x',edges=(0,1),dens=11): ledge(x0,x1,z0,z1,y0,y0+h,name,mat,ax=ax,dens=dens,top=top,edges=edges)
# ---------------------------------------------------------------- Supermarkt
laden('EG',EG,-47.6,-16.2,-1,'weissf','creme',[('g',-47.3,-41.),('o',-41.,-23.),('g',-23.,-16.5)],'rot'); schildl('markt',-32.,11.,-1,EG,'y'); reihe(-46,-18,-20.4,EG,'w',20); reihe(-46,-18,-25.,EG,'w',18)
for z,nm in((-21.2,'Regal Süßwaren'),(-23.9,'Regal Konserven')):
    pult(-43.,-31.4,z-.45,z+.45,EG,1.12,nm,'stahl','stahl',dens=9); 
    for g in(-1,1): sq('waren1' if z<-22 else 'waren2',(-43.+.05,z+g*.462) if g>0 else (-31.45,z+g*.462),(-31.45,z+g*.462) if g>0 else (-43.+.05,z+g*.462),.10,1.02,10,mat='decal_waren1' if z<-22 else 'decal_waren2') if False else L.quad(*[(x,yy,z+g*.462) for x,yy in(((-43.,.1),(-31.4,.1),(-31.4,1.04),(-43.,1.04)) if g>0 else ((-31.4,.1),(-43.,.1),(-43.,1.04),(-31.4,1.04)))],'decal_waren1' if z<-22 else 'decal_waren2',uv=np.array([[(0,0),(0,1)],[(4,0),(4,1)]],float),solid=False,dens=9)
    kicker((-28.9,0,z),(-1,0),2.5,1.0,1.08,'bahn','stahl',curve=.45); kicker((-45.3,0,z),(1,0),2.3,1.0,1.08,'bahn','stahl',curve=.45)
for i,x in enumerate((-27.2,-24.6,-22.)):   # Kassen mit laufendem Band
    pult(x-.42,x+.42,-22.6,-18.9,EG,.86,'Kassenband','creme','stahl',ax='z'); BELTS.append(dict(a=[x,.875,-22.5],b=[x,.875,-19.8],w=.62,v=1.2,style='kasse')); L.box(x-.4,x+.1,.86,1.25,-19.4,-19.05,'schwarz',skip='b',dens=9); L.tube([(x+.3,.86,-19.),(x+.3,2.3,-19.)],.02,'stahl',seg=6,dens=5); L.box(x+.12,x+.48,2.3,2.62,-19.06,-18.94,'gelb',dens=8,solid=False)
L.box(-47.3,-18.,0,2.2,-27.9,-27.1,'stahl',skip='bn',dens=7)   # Kühlwand
for i in range(9): x=-47.+i*3.2; sq('kuehl',(x,-27.08),(x+3.0,-27.08),.35,2.05,8)
for i in range(3): NEONL.append(dict(a=[-46.+i*9.6,1.3,-27.04],b=[-37.4+i*9.6,1.3,-27.04],col=[.7,.92,1],e=26,n=[0,0,1],w=1.2))
for x in(-20.2,-18.2): handrail([(x,.62,-24.6),(x,.62,-19.6)],'Wagenbügel',[((x,.62,-24.6),0),((x,.62,-22.),0),((x,.62,-19.6),0)],mat='messing')
# ---------------------------------------------------------------- Elektronik
laden('EG',EG,-15.8,4.2,-1,'schwarz','nacht',[('g',-15.5,-9.),('o',-9.,-2.),('g',-2.,3.9)],'schwarz',ce='schwarz'); schildl('tele',-5.8,10.,-1,EG,'c')
for r in range(3):
    for c in range(9): x=-14.6+c*2.02; L.box(x,x+1.9,.55+r*1.12,.55+r*1.12+1.04,-28.,-27.6,'schwarz',skip='n',dens=4,solid=False); sq('tv%d'%((c*5+r*3)%4+1),(x+.10,-27.585),(x+1.80,-27.585),.63+r*1.12,1.5+r*1.12,6)
L.box(-14.8,3.8,0,.5,-28.,-27.3,'pink',skip='bn',dens=8); solid(-14.8,3.8,.5,3.9,-28,-27.6)
for i in range(4): NEONL.append(dict(a=[-14.+i*4.7,2.2,-27.5],b=[-10.4+i*4.7,2.2,-27.5],col=[[.35,.7,1],[1,.35,.75],[.5,1,.85],[1,.75,.4]][i],e=30,n=[0,0,1],w=2.4))
L.box(-10.6,-1.,0,.34,-25.4,-20.6,'pink',skip='b',dens=11,top='schwarz'); pult(-8.8,-2.8,-24.2,-21.8,EG+.34,.36,'Vorführpodest','pink','schwarz'); 
for z,n in((-25.4,-1),(-20.6,1)): L.beam((-10.6,.34,z),(-1.,.34,z),.05,.05,'stahl',solid=False,caps=True); L.rail('Podestkante',[(-10.6,.36,z),(-1.,.36,z)],'ledge',group='Podestkante')
leucht([(-10.62,.12,-20.58),(-.98,.12,-20.58)],'p'); leucht([(-8.8,.52,-21.78),(-2.8,.52,-21.78)],'c'); neon((-12.,EG+CH-.04,-19.4),(-8.,EG+CH-.04,-19.4),'v',26); neon((-3.,EG+CH-.04,-19.4),(1.,EG+CH-.04,-19.4),'c',26); neon((-7.5,EG+CH-.04,-23.),(-4.,EG+CH-.04,-23.),'p',26)
for x in(-13.6,2.2): L.box(x-.6,x+.6,0,2.4,-26.4,-25.4,'schwarz',skip='b',dens=8); [K.disc((x,yy,-25.385),r_,'stahl',1,20,'z',dens=7,solid=False) for yy,r_ in((.62,.42),(1.42,.30),(2.0,.16))]
# ---------------------------------------------------------------- Spielwaren
laden('EG',EG,4.6,22.4,-1,'schach','gelb',[('g',4.9,8.),('o',8.,19.),('g',19.,22.1)],'pink'); schildl('spielzeug',13.5,9.,-1,EG,'p'); reihe(6,21,-19.6,EG,'y',24,3); reihe(6,21,-24.6,EG,'w',20,3)
def klotz(x0,x1,z0,z1,y0,h,mat,n=None): L.box(x0,x1,y0,y0+h,z0,z1,mat,skip='b' if y0<EG+.01 else '',dens=11); n and [wd('b%d'%n,(x0+.12,z1+.012),(x1-.12,z1+.012),y0+.12,h-.24,dens=12)]
klotz(5.2,8.0,-27.8,-24.4,0,1.8,'blau',1); klotz(5.2,8.0,-24.4,-22.6,0,1.2,'rot',2); klotz(5.2,8.0,-22.6,-20.8,0,.6,'gruen',3); klotz(8.0,10.4,-27.8,-25.4,0,1.2,'pink',4); klotz(5.4,7.,-27.6,-26.,1.8,1.1,'gelb',5)
for x0,x1,z,yy,n in((5.2,8.,-24.4,1.8,'Bauklotz'),(5.2,8.,-22.6,1.2,'Bauklotz'),(5.2,8.,-20.8,.6,'Bauklotz')): L.rail(n,[(x0,yy+.02,z),(x1,yy+.02,z)],'wood',group='Bauklötze'); 
kicker((13.6,0,-26.6),(-1,0),3.0,2.0,1.15,'blau','rot',curve=.4)
A=[(x,z) for x,z in [(17.+2.9*math.cos(a)+(1.0 if math.cos(a)>0 else -1.0)*0,-22.4+2.2*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]]]
for dr in(-.12,.12): L.tube([(17+(2.9+dr)*math.cos(a),.42,-22.4+(2.2+dr)*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],.03,'stahl',seg=6,dens=6,closed=True)
L.tube([(17+2.9*math.cos(a),.33,-22.4+2.2*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],.10,'rot',seg=6,dens=6,closed=True); L.rail('Spielzeugeisenbahn',[(17+2.9*math.cos(a),.46,-22.4+2.2*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],'metal',closed=True)
for a in np.linspace(0,2*math.pi,9)[:-1]: L.tube([(17+2.9*math.cos(a),0,-22.4+2.2*math.sin(a)),(17+2.9*math.cos(a),.33,-22.4+2.2*math.sin(a))],.05,'gelb',seg=6,dens=5)
# ---------------------------------------------------------------- Zoohandlung
laden('EG',EG,22.8,45.6,-1,'karo','petrol',[('g',23.1,28.),('o',28.,41.),('g',41.,45.3)],'petrol',ce='schwarz'); schildl('aqua',34.,9.,-1,EG,'c')
L.quarter((26.,0,-25.2),(42.4,0,-25.2),(0,0,-1),2.1,2.0,.75,'pool',name='Haifischbecken',dmat='tiles',side_mat='petrol',dens=13)
for i in range(5): x=23.6+i*4.4; sq('aqua',(x,-27.97),(x+4.1,-27.97),2.15,3.9,8); 
for i in range(3): NEONL.append(dict(a=[24.+i*7.2,3.0,-27.9],b=[30.6+i*7.2,3.0,-27.9],col=[.10,.62,1],e=54,n=[0,-.2,1],w=1.6))
for x,z in((26.,-20.6),(43.,-21.)):
    L.box(x-1.,x+1.,0,.5,z-.6,z+.6,'schwarz',skip='b',dens=9); L.box(x-1.,x+1.,1.5,1.62,z-.6,z+.6,'schwarz',dens=7); solid(x-1,x+1,.5,1.5,z-.6,z+.6)
    for a,b in(((x-1,z+.6),(x+1,z+.6)),((x+1,z-.6),(x-1,z-.6)),((x+1,z+.6),(x+1,z-.6)),((x-1,z-.6),(x-1,z+.6))): sq('aqua',a,b,.5,1.5,6)
    licht(x,1.0,z+1.0,14,NC['b']); L.rail('Aquarienkante',[(x-1,1.64,z+.6),(x+1,1.64,z+.6)],'ledge',group='Aquarienkante')
pult(30.,38.6,-21.9,-21.1,EG,.42,'Futterbank','weissf','marmor'); neon((32.,EG+CH-.04,-19.),(37.,EG+CH-.04,-19.),'b',34)
# ---------------------------------------------------------------- Möbelhaus
laden('EG',EG,-47.6,-18.2,1,'parkett','creme',[('g',-47.3,-40.),('o',-40.,-26.),('g',-26.,-18.5)],'petrol'); schildl('moebel',-33.,10.,1,EG,'o'); reihe(-46,-20,20.,EG,'y',16); reihe(-46,-20,25.,EG,'o',12)
for i,(x,c) in enumerate(((-43.,'blau'),(-36.4,'pink'),(-29.8,'gruen'))):   # Betten = Trampoline
    L.box(x-1.3,x+1.3,0,.34,24.2,27.4,'bahn',skip='b',dens=9); L.box(x-1.3,x+1.3,0,1.35,27.4,27.6,'parkett',skip='b',dens=8); L.box(x-1.2,x+1.2,.34,.46,24.3,27.3,c,skip='b',dens=9)
tramp('Matratzensprung',(-43.,.46,25.6),(-38.,O1,14.),O1+2.4,5.); tramp('Bettgeflüster',(-36.4,.46,25.6),(-29.8,.46,25.6),3.6,2.5) ; tramp('Daunenflug',(-29.8,.46,25.6),(-27.,O1,14.),O1+2.4,5.)
pult(-25.4,-20.,23.,24.1,EG,.78,'Esstisch','parkett','parkett'); pult(-46.6,-41.,20.2,20.9,EG,.46,'Couchtisch','parkett','parkett'); kicker((-35.8,0,20.6),(1,0),2.2,2.0,.62,'parkett','bahn')
for x in(-23.4,-21.2): L.box(x-.5,x+.5,0,2.2,27.3,27.95,'parkett',skip='bs',dens=7)
# ---------------------------------------------------------------- Spielhalle
laden('EG',EG,-17.8,4.2,1,'teppich','nacht',[('w',-17.5,-13.),('o',-13.,-1.),('w',-1.,3.9)],'schwarz',ce='schwarz'); schildl('spielhalle',-7.,10.5,1,EG,'p')
def automat(x,y,z,ry,k,mat):
    """Spielautomat: Seitenprofil mit Bildschirm; ry in Grad, Front zeigt für ry=0 nach +z"""
    c,s=math.cos(math.radians(ry)),math.sin(math.radians(ry)); f=lambda u,v,w:(x+u*c+w*s,y+v,z-u*s+w*c); w=.37; pr=[(.36,0),(.36,.82),(.44,.95),(.16,1.08),(.02,1.62),(.30,1.72),(.30,1.98),(-.36,1.98),(-.36,0)]
    for i in range(len(pr)-1):
        a,b=pr[i],pr[i+1]; Q=np.array([[f(-w,a[1],a[0]),f(-w,b[1],b[0])],[f(w,a[1],a[0]),f(w,b[1],b[0])]]); n=(b[1]-a[1],-(b[0]-a[0])); N_=np.array(f(0,n[1],n[0]))-np.array(f(0,0,0)); m='schirm_spiel%d'%k if i==3 else ('schirm_kopf%d'%(k%2+1) if i==5 else ('schwarz' if i in(2,4,6,7) else mat)); L.patch(orient(Q,lambda _:N_),m,dens=9,solid=False,light=m[:3]!='sch' or m=='schwarz',uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float) if m.startswith('schirm') else None)
    for g in(-1,1):
        P=[(q[0],q[1]) for q in pr[:-1]]; top=[(.36,0),(.36,.82),(.44,.95),(.16,1.08),(.02,1.62),(.30,1.72),(.30,1.98)]; L.patch(orient([[f(g*w,v,-.36),f(g*w,v,u)] for u,v in top],lambda _:np.array(f(g,0,0))-np.array(f(0,0,0))),mat,dens=9,solid=False)
    e=(.42 if ry%180==0 else .40); a=(w,.40) if ry%180==0 else (.40,w); solid(x-a[0],x+a[0],y,y+1.98,z-a[1],z+a[1],'wood'); p=f(0,1.4,.75); licht(p[0],p[1],p[2],3.2,[NC['c'],NC['p'],NC['y'],NC['g']][k%4])
k_=0; M4=['pink','blau','gelb','rot','gruen']
for i in range(11): automat(-16.8+i*.80 if i<5 else -16.8+i*.80,0,27.5,180,k_%4+1,M4[k_%5]); k_+=1
for i in range(7): automat(-6.6+i*.80,0,27.5,180,k_%4+1,M4[(k_+2)%5]); k_+=1
for i in range(8): automat(-17.3,0,19.0+i*.84,90,k_%4+1,M4[(k_+1)%5]); k_+=1
for i in range(6):
    for g in(0,180): automat(-12.4+i*.80,0,22.7+(.36 if g==0 else -.36),g,k_%4+1,M4[k_%5]); k_+=1
L.box(-12.9,-8.0,1.98,2.02,21.95,23.45,'schwarz',dens=5); L.rail('Automatenreihe',[(-12.9,2.04,21.95),(-8.,2.04,21.95)],'ledge'); L.rail('Automatenreihe',[(-12.9,2.04,23.45),(-8.,2.04,23.45)],'ledge')
pult(-3.8,-.2,21.8,23.4,EG,.80,'Airhockey','blau','weiss',ax='x'); pult(2.,3.6,20.,26.,EG,.42,'Neonbank','pink','schwarz',ax='z',edges=(0,)); leucht([(1.98,.2,20.),(1.98,.2,26.)],'c')
for x,z,c in((-15.,20.4,'v'),(-10.,20.,'p'),(-4.,20.,'c'),(1.,23.,'v'),(-6.,25.4,'v'),(-14.6,25.,'c')): neon((x-1.,EG+CH-.04,z),(x+1.,EG+CH-.04,z),c,20)
kicker((1.6,0,18.9),(-1,0),2.0,1.4,.55,'pink','schwarz')
# ---------------------------------------------------------------- Plattenladen mit Riesen-Plattenspieler
laden('EG',EG,4.6,22.4,1,'parkett','petrol',[('g',4.9,8.6),('o',8.6,18.4),('g',18.4,22.1)],'nacht'); schildl('platten',13.5,9.,1,EG,'v')
PLT=(17.6,.44,23.4); L.box(14.2,21.6,0,.40,20.6,27.6,'schwarz',skip='b',dens=10,top='bahn'); lathe((PLT[0],0,PLT[2]),[(2.75,.405),(2.6,.405)],'messing',UP,seg=48,dens=8,solid=False)
for z,g in((20.6,-1),): L.beam((14.2,.40,z),(21.6,.40,z),.05,.05,'stahl',solid=False,caps=True); L.rail('Plattenspieler',[(14.2,.42,z),(21.6,.42,z)],'ledge')
K.ramp((12.4,0,24.),(14.2,.40,24.),3.4,'bahn',b=.2,base=0,side='schwarz',n=5,dens=9); L.tube([(21.,.4,26.9),(21.,1.05,26.9),(19.9,1.0,24.9),(18.9,.62,23.9)],.06,'stahl',seg=8,dens=7,solid=True)
for z in(19.8,22.4): pult(5.6,10.6,z,z+.9,EG,.82,'Plattenkiste','bahn','schwarz'); [L.quad((5.7,.86+.0,z+.12+.0),(10.5,.86,z+.12),(10.5,.86+.012,z+.78),(5.7,.86+.012,z+.78),'decal_cover',uv=np.array([[(0,0),(0,1)],[(5,0),(5,1)]],float),solid=False,dens=11)]
L.box(5.,12.6,0,.75,26.2,28.,'schwarz',skip='bs',dens=9,top='parkett'); L.rail('Bühnenkante',[(5.,.77,26.2),(12.6,.77,26.2)],'wood'); 
for x in(5.7,11.9): L.box(x-.55,x+.55,.75,2.9,26.9,27.8,'schwarz',skip='b',dens=8); [K.disc((x,yy,26.885),r_,'stahl',-1,20,'z',dens=7,solid=False) for yy,r_ in((1.35,.40),(2.15,.34),(2.66,.14))]
reihe(6,21,19.4,EG,'v',26,3); reihe(6,21,24.6,EG,'o',22,3); neon((6.6,EG+CH-.04,26.8),(11.,EG+CH-.04,26.8),'p',26)
# ---------------------------------------------------------------- Baumarkt
laden('EG',EG,22.8,45.6,1,'garage','gelb',[('g',23.1,27.),('o',27.,42.),('r',42.,45.3)],'schwarz'); schildl('bau',34.,9.,1,EG,'o'); reihe(24,45,20.,EG,'w',24,4); reihe(24,45,25.4,EG,'w',20,4)
L.quarter((24.,0,25.4),(37.,0,25.4),(0,0,1),2.0,1.9,.7,'plywood',name='Holzabteilung',dmat='planks',side_mat='planks',dens=13)
L.box(33.,36.6,0,.75,20.2,22.4,'plywood',skip='bew',dens=12); kicker((30.4,0,21.3),(1,0),2.6,2.2,.75,'plywood','planks'); kicker((39.2,0,21.3),(-1,0),2.6,2.2,.75,'plywood','planks'); handrail([(32.6,1.16,21.3),(37.,1.16,21.3)],'Stahlrohr',[((33.2,1.16,21.3),.75),((36.4,1.16,21.3),.75)],mat='rot')
for x in(39.4,42.4):
    for yy in(.1,1.2,2.3): L.box(x-1.3,x+1.3,yy,yy+.10,26.9,27.9,'girder',skip='s',dens=5)
    for dx in(-1.3,1.24): L.box(x+dx,x+dx+.06,0,3.3,26.9,27.0,'girder',skip='tb',dens=5)
    solid(x-1.3,x+1.3,0,3.3,26.9,28.)
# ================= Obergeschoss 1
laden('OG1',O1,-47.6,-16.2,-1,'bahn','weiss',[('g',-47.3,-43.),('o',-43.,-20.),('g',-20.,-16.5)],'blau'); schildl('sport',-31.5,10.,-1,O1,'b'); reihe(-46,-18,-19.4,O1,'w',22); reihe(-46,-18,-25.,O1,'w',22)
MHX,MZ0,MZ1=-31.6,-27.6,-18.8; L.flat(MHX-1.7,MHX+1.7,MZ0,MZ1,O1+.012,'plywood',dens=12)
for s in(-1,1): L.quarter((MHX+s*1.7,O1,MZ0),(MHX+s*1.7,O1,MZ1),(s,0,0),1.8,1.55,1.35,'plywood',name='Miniramp',dmat='planks',side_mat='blau',back=True,dens=13)
K.q((-47.55,O1,-27.9),(-47.55,O1,-18.),(-47.0,O1+CH,-18.),(-47.0,O1+CH,-27.9),(1,-.1,0),'kletter',dens=9); pult(-44.8,-43.9,-26.,-19.6,O1,.44,'Turnbank','bahn','bahn',ax='z'); pult(-22.6,-21.7,-27.,-20.,O1,.44,'Turnbank','bahn','bahn',ax='z')
handrail([(-19.6,O1+.95,-26.8),(-19.6,O1+.95,-20.2)],'Barren',[((-19.6,O1+.95,-26.6),O1),((-19.6,O1+.95,-23.5),O1),((-19.6,O1+.95,-20.4),O1)],mat='bahn'); handrail([(-18.9,O1+.95,-26.8),(-18.9,O1+.95,-20.2)],'Barren',[((-18.9,O1+.95,-26.6),O1),((-18.9,O1+.95,-23.5),O1),((-18.9,O1+.95,-20.4),O1)],mat='bahn')
kicker((-41.6,O1,-23.),(1,0),2.0,2.4,.6,'bahn','blau')
# ---------------------------------------------------------------- Friseur
laden('OG1',O1,-15.8,2.2,-1,'schach','rosa',[('g',-15.5,-10.),('o',-10.,-3.),('g',-3.,1.9)],'pink'); schildl('friseur',-6.8,9.,-1,O1,'p'); reihe(-14,1,-20.,O1,'w',22,3); reihe(-14,1,-25.,O1,'p',18,3)
L.box(-15.,1.4,O1,O1+.86,-28.,-27.3,'weissf',skip='bn',dens=9,top='marmor'); L.rail('Frisiertisch',[(-15.,O1+.88,-27.3),(1.4,O1+.88,-27.3)],'ledge')
for i in range(5): x=-13.4+i*3.3; sq('spiegel',(x-.75,-27.97),(x+.75,-27.97),O1+1.15,O1+2.75,8,mat='stahl') if False else L.quad((x-.75,O1+1.15,-27.96),(x+.75,O1+1.15,-27.96),(x+.75,O1+2.8,-27.96),(x-.75,O1+2.8,-27.96),'stahl',dens=8,solid=False); [birne_ for birne_ in ()]; [L.box(x+dx-.05,x+dx+.05,O1+yy-.05,O1+yy+.05,-27.96,-27.86,'birne',solid=False,light=False) for dx in(-.85,.85) for yy in(1.2,1.6,2.,2.4,2.8)]
pult(-9.6,-3.2,-22.6,-21.6,O1,.5,'Wartebank','pink','schwarz')
# ---------------------------------------------------------------- Kinderland
laden('OG1',O1,2.6,45.6,-1,'blau','mint',[('g',2.9,7.),('o',7.,24.),('g',24.,30.),('o',30.,41.),('g',41.,45.3)],'gelb'); schildl('kinder',18.,11.,-1,O1,'y'); reihe(4,44,-19.6,O1,'y',22,8); reihe(4,44,-25.4,O1,'w',18,8)
L.box(28.4,42.6,O1,O1+.62,-27.7,-27.2,'rot',skip='b',dens=9); L.box(28.4,42.6,O1,O1+.62,-20.7,-20.2,'gelb',skip='b',dens=9); L.box(28.4,28.9,O1,O1+.62,-27.2,-20.7,'gruen',skip='bns',dens=9); L.box(42.1,42.6,O1,O1+.62,-27.2,-20.7,'pink',skip='bns',dens=9)
for a,b in(((28.4,-20.2),(42.6,-20.2)),((28.4,-20.7),(42.6,-20.7))): L.rail('Bällebadkante',[(a[0],O1+.64,a[1]),(b[0],O1+.64,b[1])],'wood')
xs=np.linspace(28.9,42.1,17); zs=np.linspace(-27.2,-20.7,9); q=lambda u,v:O1+.50-.30*max(0,1-abs(u-35.5)/6.6)**.5*max(0,1-abs(v+23.95)/3.25)**.5+.03*math.sin(u*3)*math.cos(v*2.6); L.patch(orient([[(u,q(u,v),v) for v in zs] for u in xs],UP),'baelle',dens=10); L.p[-1]['uv']=L.p[-1]['P'][...,[0,2]]/1.9
tramp('Bällebad-Katapult',(35.5,O1+.22,-24.),(30.,O2,-14.),O2+2.4,5.)
L.box(21.6,26.4,O1+2.05,O1+2.25,-27.8,-23.4,'gelb',dens=10); [L.box(x-.12,x+.12,O1,O1+2.05,z-.12,z+.12,'rot',skip='tb',dens=7) for x in(21.8,26.2) for z in(-27.6,-23.6)]; gelaender((26.3,-27.6),(26.3,-23.6),O1+2.25,'Kletterturm',h=.8,mat='rot')
P_=[(x,O1+2.25*(1-t*t*(3-2*t)),0) for x,t in zip(np.linspace(21.6,15.8,18),np.linspace(0,1,18))]; L.patch(orient([[(x,y,-25.8),(x,y,-23.6)] for x,y,_ in P_],UP),'pink',dens=11,surf='wood'); 
for z in(-25.8,-23.6): L.tube([(x,y+.16,z) for x,y,_ in P_],.13,'gelb',seg=8,dens=7,solid=True); L.rail('Babyrutsche',[(x,y+.30,z) for x,y,_ in P_],'wood')
L.patch(orient([[(x,O1,-25.93),(x,y,-25.93)] for x,y,_ in P_],lambda _:(0,0,-1)),'blau',dens=6); L.patch(orient([[(x,O1,-23.47),(x,y,-23.47)] for x,y,_ in P_],lambda _:(0,0,1)),'blau',dens=6)
K.ramp((21.8,O1,-21.4),(26.2,O1+1.1,-21.4),1.9,'gruen',b=.3,base=O1,side='gelb',n=8,dens=10); klotz(26.2,28.2,-22.35,-20.45,O1,1.1,'rot',1)
for i,(x,m,h) in enumerate(((5.,'rot',.45),(7.4,'gelb',.9),(9.8,'gruen',1.35))): klotz(x,x+2.4,-27.8,-25.0,O1,h,m,i+2); L.rail('Softklötze',[(x,O1+h+.02,-25.),(x+2.4,O1+h+.02,-25.)],'wood')
# ---------------------------------------------------------------- Bowling
laden('OG1',O1,-47.6,-14.2,1,'bahn','nacht',[('w',-47.3,-29.),('o',-29.,-17.5),('w',-17.5,-14.5)],'nacht',ce='schwarz'); schildl('bowling',-23.4,10.,1,O1,'c')
PINS=[]
for i in range(5):
    z=18.75+i*1.85; L.flat(-45.2,-22.6,z-.62,z+.62,O1+.014,'bahn',dens=10,solid=False,uvrot=False); L.p[-1]['uv']=np.stack([L.p[-1]['P'][...,2]/2.6,L.p[-1]['P'][...,0]/2.6],2)[...,::-1]
    for g in(-1,1): L.flat(-45.2,-22.6,z+g*.70-.075,z+g*.70+.075,O1+.016,'schwarz',dens=7,solid=False)
    for r_ in range(4):
        for c in range(r_+1): PINS.append([round(-42.8-r_*.32,3),O1,round(z+(c-r_/2)*.36,3),i])
    leucht([(-44.6,O1+.03,z-.80),(-23.,O1+.03,z-.80)],'pc'[i%2],.014); bdr('pfeile',-29.,z,1.0,1.2,math.pi/2,y=O1+.022) if 'bdr' in globals() else None
L.box(-47.3,-45.2,O1+1.15,O1+CH,18.,27.9,'schwarz',skip='bwn',dens=6); sq('bowl',(-45.18,27.6),(-45.18,18.3),O1+1.2,O1+3.6,9); NEONL.append(dict(a=[-45.1,O1+2.4,27.],b=[-45.1,O1+2.4,18.8],col=[.9,.35,1],e=60,n=[1,-.3,0],w=2.2)); K.wall((-46.6,18.),(-46.6,27.9),O1,O1+1.2,(1,0),'schwarz',dens=5)
for z in(20.6,24.3): pult(-22.4,-19.8,z-.3,z+.3,O1,.62,'Kugelrücklauf','stahl','schwarz')
pult(-17.6,-16.7,19.6,26.8,O1,.46,'Bowlingbank','pink','kinot',ax='z')
for i,x in enumerate((-41.,-35.,-29.,-23.)): neon((x-1.4,O1+CH-.04,20.4),(x+1.4,O1+CH-.04,20.4),'vcvp'[i],20); neon((x-1.4,O1+CH-.04,25.4),(x+1.4,O1+CH-.04,25.4),'cpvv'[i],20)
neon((-43.6,O1+1.1,18.2),(-43.6,O1+1.1,27.4),'w',46); neon((-17.,O1+CH-.04,22.),(-17.,O1+CH-.04,25.),'o',22)
# ---------------------------------------------------------------- Mode
laden('OG1',O1,-13.8,14.2,1,'marmor','rosa',[('g',-13.5,-6.),('o',-6.,6.),('g',6.,13.9)],'weiss'); schildl('mode',0.2,10.,1,O1,'p'); reihe(-12,13,19.8,O1,'w',22,5); reihe(-12,13,25.6,O1,'p',18,5)
L.box(-9.,9.4,O1,O1+.55,21.6,23.8,'schwarz',skip='b',dens=11,top='kinot'); 
for z in(21.6,23.8): L.beam((-9.,O1+.55,z),(9.4,O1+.55,z),.05,.05,'messing',solid=False,caps=True); L.rail('Laufsteg',[(-9.,O1+.57,z),(9.4,O1+.57,z)],'ledge',group='Laufsteg'); [leucht([(-9.+i*3.1,O1+.28,z+(-.02 if z<22 else .02)),(-6.2+i*3.1,O1+.28,z+(-.02 if z<22 else .02))],'p',.02) for i in range(6)]
for x0,x1,z in((-12.4,-8.2,26.),(-6.,-1.,26.),(1.2,6.2,26.),(8.4,12.8,26.),(-12.4,-8.4,19.2),(8.6,12.8,19.2)):
    handrail([(x0,O1+1.28,z),(x1,O1+1.28,z)],'Kleiderstange',[((x0,O1+1.28,z),O1),((x1,O1+1.28,z),O1)],mat='messing',group='Kleiderstange')
    for g in(-1,1): L.quad(*[(x,yy,z+g*.10) for x,yy in(((x0+.1,O1+.25),(x1-.1,O1+.25),(x1-.1,O1+1.24),(x0+.1,O1+1.24)) if g>0 else ((x1-.1,O1+.25),(x0+.1,O1+.25),(x0+.1,O1+1.24),(x1-.1,O1+1.24)))],'decal_kleider',uv=np.array([[(0,0),(0,1)],[((x1-x0)/4,0),((x1-x0)/4,1)]],float),solid=False,dens=10)
# ---------------------------------------------------------------- Fitness
laden('OG1',O1,14.6,45.6,1,'parkett','petrol',[('g',14.9,22.),('o',22.,36.),('g',36.,45.3)],'schwarz'); schildl('fitness',29.,10.,1,O1,'g'); reihe(16,45,20.,O1,'w',22,6); reihe(16,45,25.6,O1,'c',20,6)
RX,RZ=23.,23.6; L.box(RX-3.1,RX+3.1,O1,O1+.72,RZ-3.1,RZ+3.1,'blau',skip='b',dens=10,top='weiss')
for x in(-3.,3.):
    for z in(-3.,3.): L.box(RX+x-.09,RX+x+.09,O1+.72,O1+2.0,RZ+z-.09,RZ+z+.09,'rot' if x*z>0 else 'blau',skip='b',dens=8)
for i,h in enumerate((1.05,1.42,1.80)):
    for a,b in(((-3,-3),(3,-3)),((-3,3),(3,3)),((3,-3),(3,3))): L.tube([(RX+a[0],O1+h,RZ+a[1]),(RX+b[0],O1+h,RZ+b[1])],.026,('rot','weiss','rot')[i],seg=6,dens=6)
for a,b in(((-3,-3),(3,-3)),((-3,3),(3,3)),((3,-3),(3,3))): L.rail('Ringseil',[(RX+a[0],O1+1.83,RZ+a[1]),(RX+b[0],O1+1.83,RZ+b[1])],'metal',group='Ringseil')
K.ramp((17.4,O1,RZ),(RX-3.1,O1+.72,RZ),2.4,'plywood',b=.3,base=O1,side='schwarz',n=6,dens=9); tramp('Seilfederung',(RX+.6,O1+.72,RZ),(33.,O2,13.6),O2+2.8,5.)
for i in range(4): x=30.2+i*1.9; L.box(x-.5,x+.5,O1,O1+.20,22.,24.6,'schwarz',skip='b',dens=9); BELTS.append(dict(a=[x,O1+.215,24.5],b=[x,O1+.215,22.1],w=.8,v=3.6,style='lauf')); L.tube([(x-.5,O1+.2,24.4),(x-.5,O1+1.15,24.5),(x+.5,O1+1.15,24.5),(x+.5,O1+.2,24.4)],.03,'stahl',seg=6,dens=6); L.box(x-.3,x+.3,O1+1.15,O1+1.5,24.45,24.55,'schwarz',dens=7,solid=False)
pult(38.6,44.6,26.,26.9,O1,.50,'Hantelbank','schwarz','stahl'); handrail([(38.6,O1+.9,20.2),(44.4,O1+.9,20.2)],'Ballettstange',[((38.8,O1+.9,20.2),O1),((44.2,O1+.9,20.2),O1)],mat='bahn')
# ================= Flure: Bänke, Beete, Rampen
def beet(x0,x1,z0,z1,y,name,h=.52,mat='marmor',ax='x'): ledge(x0,x1,z0,z1,y,y+h,name,mat,ax=ax,dens=9,top='marmor',skip='bt'); K.floor(x0+.28,x1-.28,z0+.28,z1-.28,y+h-.05,'cfloor',dens=5); K.floor(x0,x1,z0,z1,y+h,'marmor',[(x0+.28,x1-.28,z0+.28,z1-.28)],dens=9); solid(x0+.2,x1-.2,y+h-.04,y+h-.01,z0+.2,z1-.2)
Zn('EG'); beet(-8.6,-4.,-7.6,-6.,EG,'Palmenbeet'); beet(-8.6,-4.,6.,7.6,EG,'Palmenbeet'); beet(-33.4,-28.6,-1.,1.,EG,'Palmenbeet West'); beet(36.,41.,9.,10.6,EG,'Palmenbeet Ost'); beet(36.,41.,-10.6,-9.,EG,'Palmenbeet Ost')
L.quarter((-45.3,0,-12.6),(-45.3,0,-3.),(-1,0,0),2.2,2.1,.3,'concrete',name='Eingangs-Quarter',back=True,side_mat='petrol',dens=11) ; L.quarter((-45.3,0,3.),(-45.3,0,12.6),(-1,0,0),2.2,2.1,.3,'concrete',name='Eingangs-Quarter',back=True,side_mat='petrol',dens=11)
L.box(-38.6,-36.,0,.7,4.4,7.,'bahn',skip='bew',dens=11,top='bahn'); kicker((-41.2,0,5.7),(1,0),2.6,2.6,.7,'bahn','petrol'); kicker((-33.4,0,5.7),(-1,0),2.6,2.6,.7,'bahn','petrol')
handrail([(-39.6,.55,-6.),(-32.,.55,-6.)],'Eingangsrail',[((-39.4,.55,-6),0),((-35.8,.55,-6),0),((-32.2,.55,-6),0)],mat='messing')
pult(-27.4,-24.2,-7.2,-6.2,EG,.45,'Marmorbank','marmor','marmor'); pult(-27.4,-24.2,6.2,7.2,EG,.45,'Marmorbank','marmor','marmor'); pult(26.,33.,13.6,14.4,EG,.45,'Marmorbank Ost','marmor','marmor'); handrail([(26.,.5,-9.6),(33.6,.5,-9.6)],'Ostrail',[((26.2,.5,-9.6),0),((29.8,.5,-9.6),0),((33.4,.5,-9.6),0)],mat='messing')
Zn('OG1'); beet(-37.4,-35.6,-4.,3.,O1,'Galeriebeet',ax='z'); beet(26.,32.,6.,7.6,O1,'Galeriebeet Ost'); pult(-31.,-26.,-13.2,-12.4,O1,.45,'Galeriebank','marmor','marmor'); pult(9.,14.,13.,13.8,O1,.45,'Galeriebank','marmor','marmor'); handrail([(28.,O1+.5,0),(38.,O1+.5,0)],'Galerierail',[((28.4,O1+.5,0),O1),((33.,O1+.5,0),O1),((37.6,O1+.5,0),O1)],mat='messing'); kicker((-27.6,O1,9.8),(1,0),2.2,2.2,.6,'bahn','petrol')
L.quarter((43.4,O1,-16.),(43.4,O1,-6.),(1,0,0),2.2,2.1,.3,'concrete',name='Ostwand OG1',back=False,side_mat='petrol',dens=10); L.quarter((43.4,O1,6.),(43.4,O1,16.),(1,0,0),2.2,2.1,.3,'concrete',name='Ostwand OG1',back=False,side_mat='petrol',dens=10)
# Flurlicht
Zn('EG')
for x in(-44.,-37.,-30.):
    for z in(-9.,0.,9.): neon((x-.8,CH-.03,z),(x+.8,CH-.03,z),'w' if (x+z)%2 else 'y',22)
for x in(-20.,-9.,2.,14.): 
    for z in(-13.4,13.4): neon((x-.8,CH-.03,z),(x+.8,CH-.03,z),'w',18)
for x in(27.,35.,43.):
    for z in(-13.,-6.,6.,13.): neon((x-.8,CH-.03,z),(x+.8,CH-.03,z),'w' if z*x>0 else 'c',19)
Zn('OG1')
for x in(-45.,-36.,-28.):
    for z in(-9.,0.,9.): neon((x-.8,O1+CH-.03,z),(x+.8,O1+CH-.03,z),'w' if (x+z)%2 else 'p',20)
for x in(-18.,-7.,4.,15.):
    for z in(-13.6,13.6): neon((x-.8,O1+CH-.03,z),(x+.8,O1+CH-.03,z),'w',17)
for x in(27.6,36.,43.):
    for z in(-9.,0.,9.): neon((x-.8,O1+CH-.03,z),(x+.8,O1+CH-.03,z),'w' if z else 'p',20)
