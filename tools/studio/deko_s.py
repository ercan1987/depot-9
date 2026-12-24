# ================= Schriften, Requisiten, Lampen des Filmstudios
SPOT=[]
def spot(p,t,e,c=(1.,.86,.66),w=60,mast=True): SPOT.append([*[round(float(v),2) for v in p],*[round(float(v),2) for v in t],e,*c,w])
def lampe(x,y,z,e=60,c=(1.,.62,.30)): LAMPL.append([round(float(x),2),round(float(y),2),round(float(z),2),e,*c])
def schild(n,a,b,y,h,beide=True,hang=None,dens=8,mat='schwarz'):
    a=np.array(a,float);b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); m=np.array([-d[1],d[0]])*.05; wd(n,tuple(a+m),tuple(b+m),y,h,dens); beide and wd(n,tuple(b-m),tuple(a-m),y,h,dens); x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1])); L.box(x0-.04,x1+.04,y-.05,y+h+.05,z0-.04,z1+.04,mat,dens=5,solid=False)
    if hang: [L.tube([(p[0],y+h,p[1]),(p[0],hang,p[1])],.025,'stahl',seg=5,dens=4) for p in(a+d*.4,b-d*.4)]
FLUT=[]
def scheinwerfer(x,y,z,a,k=1.,h=2.0):   # Fresnel-Scheinwerfer auf Stativ, blickt in Richtung a (Grad um y)
    d=np.array([math.sin(math.radians(a)),0,math.cos(math.radians(a))]); r=np.array([d[2],0,-d[0]]); o=np.array([x,y,z],float); H=h*k; c=o+[0,H,0]
    for q in(90,210,330): e=o+k*.62*np.array([math.cos(math.radians(q)),0,math.sin(math.radians(q))]); L.tube([tuple(e),tuple(o+[0,H*.45,0])],.022*k,'schwarz',seg=5,dens=4)
    L.tube([tuple(o+[0,.12,0]),tuple(o+[0,H-.34*k,0])],.03*k,'schwarz',seg=6,dens=4); t=nrm(d-np.array([0,.12,0]))
    for s in(-1,1): L.beam(tuple(o+[0,H-.34*k,0]+r*s*.0),tuple(c+r*s*.36*k+np.array([0,-.30*k,0])),.04,.05,'schwarz',dens=4); L.beam(tuple(c+r*s*.36*k-[0,.32*k,0]),tuple(c+r*s*.36*k+[0,.04,0]),.04,.05,'schwarz',dens=4)
    P=lambda u,R,n=13:[tuple(c+t*u*k+R*k*(r*math.cos(w)+np.cross(t,r)*math.sin(w))) for w in np.linspace(0,2*math.pi,n)]
    A,B_,C_=P(-.30,.24),P(-.22,.31),P(.26,.31); L.patch(orient([[p,q,v] for p,q,v in zip(A,B_,C_)],lambda p:tuple(np.array(p)-c)),'fgrau',dens=8); D_=P(.27,.27); L.patch(orient([[tuple(c+t*.29*k),p] for p in D_],lambda p:tuple(t)),'neon_w',dens=4,solid=False,light=False); L.patch(orient([[tuple(c-t*.30*k),p] for p in A],lambda p:tuple(-t)),'fgrau',dens=6)
    for s,q in((1,r),(-1,-r),(1,np.cross(t,r)),(-1,-np.cross(t,r))): m=np.cross(t,q); f=c+t*.27*k+q*.31*k; g=f+(t*.26+q*.22)*k; K.q(tuple(f-m*.24*k),tuple(f+m*.24*k),tuple(g+m*.30*k),tuple(g-m*.30*k),tuple(-q),'schwarz',dens=5,solid=False); K.q(tuple(f-m*.24*k),tuple(f+m*.24*k),tuple(g+m*.30*k),tuple(g-m*.30*k),tuple(q),'schwarz',dens=5,solid=False)
Zn('Dach')
wd('logo',(LOG[0]+.2,LOG[2]+.27),(LOG[1]-.2,LOG[2]+.27),LOG[3]+.02,4.95,8); wd('logo',(LOG[1]-.2,LOG[2]-.27),(LOG[0]+.2,LOG[2]-.27),LOG[3]+.02,4.95,8)
wd('h1',(-24.6,HZ1+.43),(-19.6,HZ1+.43),2.6,7.5,5); wd('h2',(32.,HZ1+.43),(37.,HZ1+.43),2.6,7.5,5); wd('h1',(M1+.43,-33.2),(M1+.43,-37.2),6.4,6.,5) ; wd('h2',(Q0-.43,-37.2),(Q0-.43,-33.2),6.4,6.,5); wd('h1',(M0-.43,-40.),(M0-.43,-35.),4.,7.5,4)
wd('w_mond',(-35.4,HZ1+.43),(-26.6,HZ1+.43),6.9,1.28,8); wd('w_monster',(15.6,HZ1+.43),(25.,HZ1+.43),6.9,1.36,8); wd('film2',(-19.0,HZ1+.43),(-15.4,HZ1+.43),2.2,5.1,7); wd('film1',(8.4,HZ1+.43),(12.,HZ1+.43),2.2,5.1,7); wd('film3',(-44.6,HZ1+.43),(-41.,HZ1+.43),2.2,5.1,7); wd('film4',(27.6,HZ1+.43),(31.2,HZ1+.43),2.2,5.1,7)
Zn('Mond'); wd('erde',(-27.,HZ0+.03),(-20.,HZ0+.03),7.4,7.,8) if False else wd('erde',(-37.,HZ0+.03),(-29.,HZ0+.03),6.4,8.,8); wd('w_schwer',(-35.6,HZ1-.03),(-26.4,HZ1-.03),6.55,1.2,8) if False else None
schild('w_schwer',(-35.,-22.7),(-27.,-22.7),6.3,1.1,True); schild('w_ruhe',(M1-.35,-23.6),(M1-.35,-30.4),5.3,.95,False) if False else wd('w_ruhe',(M1-.03,-23.8),(M1-.03,-30.2),5.2,.94,8)
# amerikanische Flaggen gibt es hier nicht: eine Mopsfahne steht am großen Krater
L.tube([(-46.4,0,-39.),(-46.4,2.9,-39.)],.035,'stahl',seg=6,dens=5,solid=True); wd('turmlogo',(-46.38,-39.),(-45.1,-39.),1.6,1.28,8); wd('turmlogo',(-45.1,-39.02),(-46.38,-39.02),1.6,1.28,8)
Zn('Monster'); wd('skyline',(Q0+.1,HZ0+.03),(Q1-.1,HZ0+.03),1.6,13.2,5); wd('skyline',(Q0+.03,-32.),(Q0+.03,-49.9),6.,5.4,5) if False else None; wd('skyline',(Q1-.03,HZ0+.1),(Q1-.03,HZ1-.1),5.2,9.6,5) if False else None
wd('film1',(Q1-.03,-20.4),(Q1-.03,-17.99-.4) if False else (Q1-.03,-23.6),.6,4.5,7) if False else None; wd('w_ruhe',(Q0+.03,-23.8),(Q0+.03,-30.2),5.2,.94,8) if False else wd('w_ruhe',(Q0+.03,-23.8),(Q0+.03,-30.2),5.2,.94,8)
wd('g2',(12.,HZ1-.03),(3.,HZ1-.03),2.7,3.9,7) if False else wd('g2',(8.6,HZ1-.03),(.4,HZ1-.03),GY+1.3,3.5,7)
for x in np.arange(-.5,21.,6.): bdr('mitte',float(x)+2,-28.,4.4,.34,0.,.006,8)
Zn('Keller'); wd('g1',(8.,BZ0+.02),(18.,BZ0+.02),BY+2.9,4.2,8); wd('g3',(BX0+.02,-18.6),(BX0+.02,-29.),BY+2.9,4.2,8) if False else None; wd('g3',(BX1-.02,-32.),(BX1-.02,-22.),BY+1.6,4.2,8); wd('g4',(12.,BZ1-.02),(3.,BZ1-.02),BY+1.4,3.9,8); wd('w_archiv',(35.98,-39.2),(35.98,-43.0),BY+3.35,.6,8) if False else wd('w_archiv',(35.98,-43.2),(35.98,-39.),BY+3.35,.62,8)
for i,x in enumerate((38.2,40.6,43.)): wd('film%d'%(i%4+1),(x,-36.32) if False else (x+1.8,-36.32),(x,-36.32) if True else 0,BY+3.4,2.5,7)
Zn('West')
f_=WNT+.22+.02; g_=WSU-.22-.02
wd('saloon',(-41.2,f_),(-32.8,f_),6.0,2.46,8); wd('sheriff',(-19.6,f_),(-13.4,f_),5.9,1.7,8); wd('laden',(-22.6,g_),(-29.4,g_),5.0,1.86,8); wd('hotel',(-13.4,g_),(-19.6,g_),6.6,1.7,8); wd('scheune',(SMX+3.6,17.98),(SMX-3.6,17.98),7.4,1.34,8); wd('scheune',(SMX-3.6,28.02),(SMX+3.6,28.02),7.4,1.34,8)
for a in((-41.4,.5),(-34.,.5)): wd('fenster_w',(a[0],f_),(a[0]+1.5,f_),1.1,1.9,8)
for x in(-40.6,-37.8,-35.): wd('fenster_w',(x,f_),(x+1.4,f_),3.9,1.75,8)
for x in(-19.2,-15.6): wd('fenster_w',(x,f_),(x+1.5,f_),1.1,1.9,8); wd('fenster_w',(x+1.5,g_),(x,g_),1.1,1.9,8); wd('fenster_w',(x+1.5,g_),(x,g_),4.2,1.9,8)
for x in(-29.2,-24.6): wd('fenster_w',(x+1.7,g_),(x,g_),1.0,2.0,8)
wd('wanted',(-17.4,f_),(-16.,f_),1.2,1.75,9); wd('wanted',(-32.02,1.) if False else (-46.0,17.98),(-46.,17.98),0,.01) if False else None
wd('tresor',(-27.7,WNT-.58),(-24.3,WNT-.58),.3,3.4,9); wd('bahnhof',(-53.36,28.4),(-53.36,19.6),4.75,1.5,7) if False else schild('bahnhof',(-53.3,29.),(-53.3,20.6),4.9,1.64,True,None,7,'brett')
wd('g4',(-13.,WN+.0) if False else (-22.3,WN-.02),(-29.7,WN-.02),1.2,3.1,7)
Zn('Feld')
wd('horizont',(-15.2,HOZ-.02),(-52.8,HOZ-.02),2.9,9.6,6); wd('tor',(38.,TZ_-.52) if False else (37.4,TZ_-.52),(26.6,TZ_-.52),8.35,1.5,8) if False else None
schild('tor',(37.6,TZ_-.1),(26.4,TZ_-.1),9.6,1.6,True,None,8,'frot')
for i,(a,b) in enumerate((((61.4,46.),(61.4,42.4)),((61.4,36.),(61.4,32.4)),((61.98,-40.),(61.98,-43.6)))): pass
for i,x in enumerate((-8.,3.4,46.,53.)): wd('film%d'%(i%4+1),(x+3.2,KZ1-.03),(x,KZ1-.03),.4,4.5,6)
for i,z in enumerate((-46.,-30.,-3.,46.)): wd('film%d'%((i+2)%4+1),(KX1-.03,z) if True else 0,(KX1-.03,z+3.2),.4,4.5,6)
for i,z in enumerate((-44.,-8.,44.)): wd('film%d'%((i+1)%4+1),(KX0+.03,z+3.2),(KX0+.03,z),.4,4.5,6)
wd('g1',(Q0-.42,-22.6) if False else (M1+.42,-19.),(M1+.42,-23.4),1.2,1.9,7); wd('w_fundus',(CUT[0]+.6,CUT[2]+.02),(CUT[1]-.6,CUT[2]+.02),-.6+.02,.0+.55,8)
bdr('stunt',5.,STZ,8.,2.6,0.,.006,8); [bdr('pfeil',x,STZ,1.3,2.8,math.pi/2,.006,8) for x in(9.8,11.6)]; bdr('kreuz',26.2,-2.4,2.6,2.6,0.,.006,8); bdr('p_regie',9.5,41.2,3.4,1.7,0.,.006,8); bdr('p_diva',14.,41.2,3.4,1.7,0.,.006,8); bdr('p_mops',18.5,41.2,3.4,1.7,0.,.006,8)
for x in np.arange(-10.,60,9.):
    if not 27<x<37: bdr('mitte',float(x),50.6,4.8,.4,0.,.006,7)
for x in(-40.,-28.,8.,34.,47.): bdr('mitte',x,-16.2,4.8,.4,0.,.006,7) if False else None
Zn('Turm')
for k,a0 in enumerate((90,210,330)):   # Wappen auf dem Tank
    A_=np.radians(np.linspace(a0+22,a0-22,9)); L.patch(orient([[(TC_[0]+(KW+.05)*math.cos(a),y,TC_[2]+(KW+.05)*math.sin(a)) for y in(TY+1.6,TY+3.1,TY+4.6)] for a in A_],T_),'decal_turmlogo',uv=np.array([[(i/8,j/2) for j in range(3)] for i in range(9)]) if orient([[(TC_[0]+(KW+.05)*math.cos(a),y,TC_[2]+(KW+.05)*math.sin(a)) for y in(TY+1.6,TY+4.6)] for a in A_],T_)[0,0,0]==TC_[0]+(KW+.05)*math.cos(A_[0]) else np.array([[(1-i/8,j/2) for j in range(3)] for i in range(9)]),solid=False,dens=8)
# ---------- Requisiten
R=lambda *a:int(rng.integers(*a))
Zn('Keller')
for n,x,z,a,s in(('gothic',12.4,-40.4,180,1.),('pferd',30.6,-41.,200,8.),('bueste',2.6,-24.95,170,1.5),('bueste',-.2,-25.,190,1.4),('loewe',5.6,-25.,180,2.),('sofa',30.,-11.6,200,1.3),('bett',38.,-31.,90,1.3),('truhe',44.6,-41.4,270,1.6),('entekl',41.4,-26.4,40,4.2),('zwerg',38.6,-26.4,160,2.),('uke',34.6,-19.6,20,1.6),('wal',40.8,-19.6,90,1.2),('katze',36.6,-26.4,190,3.2),('uhrw',7.,-25.,180,1.6),('schiff',9.6,-20.15,90,.13)): pr(n,x,BY+(0 if n in('gothic','pferd','sofa','bett','truhe') else (.5 if n=='schiff' else 1.7 if n in('bueste','loewe','uhrw','entekl') else .5)),z,a,s)
for x,z in((-8.6,-44.6),(-7.4,-44.8),(44.6,-9.),(44.4,-10.4),(30.6,-44.8),(32.,-45.),(1.4,-44.6)): pr('mcrate',x,BY,z,R(-20,20),1.35)
for x,z in((-8.8,-8.2),(-8.6,-9.4),(33.4,-37.),(12.,-26.4)): pr('wfass',x,BY,z,R(360),1.1)
for x,z,a in((44.8,-30.,270),(44.8,-14.,270),(-1.,-20.,0) if False else (28.6,-8.,0)): pr('regalw',x,BY,z,a,1.2)
for x,z in((27.8,-36.6),(35.,-13.6)): pr('kleid',x,BY,z,R(360),1.) if False else pr('korb',x,BY,z,R(360),1.6)
pr('stuhl',42.6,BY,-41.6,90,1.2); pr('projektor',40.6,BY+.5,-45.2,180,1.) if False else None
for x in(8.,30.): pr('luester',x,BY+5.4 if False else -2.1,-30.,0,1.6) if False else None
Zn('Mond')
for x,z in((-54.6,-48.6),(-53.4,-48.8),(-15.,-31.6),(-15.2,-32.6)): pr('mcrate',x,0,z,R(-10,10),1.3)
pr('gen',-54.4,0,-20.,90,1.2); scheinwerfer(-54.6,GY,-48.6,135,1.8); scheinwerfer(-15.4,GY,-19.4,235,1.8); scheinwerfer(-41.,GY,-19.,180,1.6); pr('klappst',-17.,0,-22.6,200,1.1); pr('klappst',-18.4,0,-22.2,170,1.1); pr('cam',-15.2,0,-37.6,270,1.6) if False else None
Zn('Monster')
for i,(x,z) in enumerate(((2.2,-42.),(5.4,-46.4),(12.,-41.8),(18.,-30.2),(4.4,-29.6),(14.6,-34.6),(1.6,-25.4),(10.4,-24.2))): pr('auto',x,0,z,R(360),.42)
scheinwerfer(Q0+1.2,GY,-19.4,130,1.8); scheinwerfer(40.6,GY,-19.4,225,1.8); scheinwerfer(18.4,GY,-49.,30,1.6); pr('gen',38.,0,-19.4,0,1.1) if False else None; pr('klappst',24.6,0,-23.6,200,1.1); pr('klappst',26.,0,-23.8,160,1.1); pr('mcrate',36.6,0,-30.4,20,1.3); pr('mcrate',35.4,0,-31.6,-10,1.3)
Zn('West')
for x,z in((-41.4,3.4),(-33.,3.6),(-19.4,16.6),(-13.6,16.4),(-31.,17.4),(-31.2,16.4),(-21.,17.6)): pr('wfass',x,.16 if abs(x+37)<5 or abs(x+16.5)<4 else 0,z,R(360),1.)
for x,z in((-46.,28.6),(-31.4,-2.),(-31.2,0.),(-21.2,.6),(-31.2,26.),(-12.4,24.4),(-12.2,26.)): pr('wcrate',x,0,z,R(-14,14),1.3)
for x,z,a in((-34.6,-5.6,0),(-34.,.2,40)): pr('tisch',x,.02,z,a,1.15) if False else None
for x,z in((-35.4,-2.6),(-34.4,-4.8),(-32.9,.2)): pr('hocker',x,.02,z,R(360),1.)
for x,z in((-44.6,19.6),(-44.4,26.6),(-32.8,20.),(-32.7,27.2)): pr('wfass',x,2.6 if True else 0,z,R(360),.9)
pr('luester',-36.6,5.1,-2.6,0,1.) if False else None
Zn('Feld')
for i,(x,z,a) in enumerate(((-59.8,55.2,90),(-59.6,-49.,45),(60.,58.,250))): pr('auto',x,0,z,a,1.)
for x,z in((8.6,-49.),): pass
for x,z,a in((48.8,-19.,20),(49.6,-20.6,60),(58.,-22.,100),(57.,-23.4,30),(-58.6,-46.,90),(-10.4,58.6,0),(24.,58.4,0),(-13.2,-20.4,90)): pr('mcrate',x,0,z,a,1.4)
for x,z,a in((44.,28.8,0),(41.6,28.8,2),(46.4,28.8,-3),(15.6,28.6,0),(18.,28.6,0),(20.4,28.6,2),(13.8,39.4,0),(16.2,39.4,0),(18.6,39.4,-2)): pr('barr2',x,0,z,a,1.)
for x,z in((26.6,-16.6),(27.4,-16.9),(-8.,-51.),(60.8,-1.4),(61.,-.4),(60.,29.4),(60.7,30.2)): pr('barrel_r' if R(2) else 'barrel_b',x,0,z,R(360))
for x,z,a in((14.4,-50.8,0),(2.,-50.8,0),(47.,-15.4,80),(-19.,31.6,0)): pr('gen',x,0,z,a,1.2)
for x,z in((55.,43.),(55.8,43.6),(55.2,44.2),(20.8,39.6)): pr('tyre',x,.1,z,0,1.3,90)
for x,z,a in((26.6,41.6,20),(8.6,41.8,170),(20.6,41.6,200)): pr('klappst',x,0,z,a,1.15)
for x,z in((27.,56.4),(37.,56.4),(27.,50.),(37.,50.)): pr('palme',x,0,z,R(360),6.5)
for x,z in((22.6,-19.6),): pass
for x,z in((-60.8,10.) if False else (60.9,44.),(-22.6,55.6),(4.,-19.) if False else (29.,-16.9)): pr('trash',x,0,z,R(360),1.05)
for x,z,a in((-24.,52.,270),(-52.8,37.8,60),(3.,24.,300),(50.8,28.4,200),(29.,26.4,90),(20.4,24.,45) if False else (24.4,27.2,90)): scheinwerfer(x,0,z,a,1.9)
pr('ubox',44.6,0,-26.6,270,1.3); pr('ubox',44.6,0,-30.,270,1.3) if False else None; pr('kaffee',22.6,0,20.6,30,1.); pr('stuhl',RTX+.6,RTY,RTZ-1.2,20,1.15); scheinwerfer(RTX-1.6,RTY,RTZ-1.6,200,1.3)
Zn('Dach')
for x,z,a in((-53.8,-20.,135),(-16.,-20.,225),(.6,-20.,135),(39.6,-24.6,225),(.6,-32.,60)): scheinwerfer(x,RY,z,a,1.6)
for x,z in((-24.6,-24.),(12.,-47.4),(32.,-29.6)): pr('klima',x,RY,z,0,1.4)
pr('mcrate',-30.4,RY,-46.2,10,1.3) if False else None; pr('mcrate',34.,RY,-22.6,10,1.3); pr('ubox',-17.,RY,-33.6,0,1.1)
Zn('Turm'); pr('gen',56.4,TY,-39.8,200,1.); pr('lifeb',49.4,TY+.02,-39.4,0,1.) if False else None
def kr(n,x,z,s,y=0.,k='k'): CARDS.append([n,round(float(x),2),round(float(y),2),round(float(z),2),round(float(s),2),int(rng.integers(0,180)),k])
for i in range(46): x=rng.uniform(-61,61); kr(['kraut1','kraut2','gras1'][i%3],x,KZ1-rng.uniform(.45,.8),rng.uniform(.4,.9)) if not 23<x<41 else None
for i in range(40): s=rng.choice([-1,1]); kr(['kraut1','gras1'][i%2],s*rng.uniform(61.,61.5),rng.uniform(-50,58),rng.uniform(.4,.9))
for x,z in((-45.4,17.2),(-31.3,17.8),(-46.2,5.),(-12.4,1.4),(-21.2,18.6),(-45.3,-6.4),(-31.2,-6.2),(-12.6,19.),(-45.6,29.2),(-32.,29.)): kr('kraut1',x,z,rng.uniform(.6,1.)); kr('gras1',x+.4,z+.2,rng.uniform(.6,.9))
for i in range(34):
    a=rng.uniform(0,2*math.pi); d=rng.uniform(80,96); x,z=d*1.05*math.cos(a),4+d*math.sin(a)
    if abs(x)<66 and z<82 and z>-60: continue
    kr(['baum1','baum2'][i%2],x,z,rng.uniform(8,13),-.2)
# ---------- Licht
Zn('Mond'); spot((-17.,13.6,-22.5),(-38.,0,-36.),36000,(1.,.95,.86),95); spot((-53.,13.,-21.),(-30.,0,-40.),14000,(.55,.70,1.),90); spot((-24.,13.,-48.6),(-19.2,4.,-43.),2600,(1.,.55,.3),70)
for x in(-46.,-24.): neon((x-1.4,CE-.9,-33.),(x+1.4,CE-.9,-33.),(.60,.74,1.),170)
for x in(-46.,-32.,-20.): neon((x-1.,GY-.34,-20.4),(x+1.,GY-.34,-20.4),(.66,.80,1.),40)
Zn('Monster'); spot((8.,GY+1.4,-19.6),(29.,5.5,-40.),42000,(1.,.80,.58),75); spot((35.4,.8,-28.6),(30.,8.,-40.),6500,(1.,.22,.10),90); spot((22.4,.7,-32.4),(29.,7.,-41.),4500,(.35,1.,.35),90); spot((18.5,GY+3.4,-48.4),(8.,2.,-40.),21000,(1.,.62,.34),95); spot((40.6,13.6,-21.),(18.,0,-34.),34000,(.62,.70,1.),100)
for x in(4.,31.): neon((x-1.,GY-.34,-20.2),(x+1.,GY-.34,-20.2),(1.,.80,.55),90)
neon((36.,CE-.9,-28.),(38.4,CE-.9,-28.),(1.,.74,.5),300); neon((2.,CE-.9,-44.),(4.4,CE-.9,-44.),(1.,.6,.4),300)
Zn('West')
for x,z in((-39.,3.2),(-34.,3.2),(-18.4,3.2),(-14.6,3.2),(-28.6,16.9),(-23.4,16.9),(-18.4,16.9),(-14.6,16.9)): L.box(x-.10,x+.10,VY-.62,VY-.30,z-.10,z+.10,'neon_w',dens=5,solid=False,light=False); L.tube([(x,VY-.30,z),(x,VY-.14,z)],.02,'schwarz',seg=4,dens=4); lampe(x,VY-.75,z,55)
for x,z in((-39.4,-3.6),(-35.,-.6)): L.box(x-.12,x+.12,4.4,4.7,z-.12,z+.12,'neon_w',dens=5,solid=False,light=False); L.tube([(x,4.7,z),(x,HN-.3,z)],.02,'schwarz',seg=4,dens=4); lampe(x,4.2,z,240)
for z in(20.4,25.8): L.box(SMX-.14,SMX+.14,7.2,7.5,z-.14,z+.14,'neon_w',dens=5,solid=False,light=False); L.tube([(SMX,7.5,z),(SMX,10.6,z)],.02,'schwarz',seg=4,dens=4); lampe(SMX,7.,z,420)
for z in(21.,27.): neon((-55.2,4.36,z-.5),(-55.2,4.36,z+.5),(1.,.76,.46),40)
lampe(-26.,2.4,3.4,120,(1.,.7,.36))
Zn('Feld')
spot((-24.,1.7,52.),(-34.,7.,57.),3600,(1.,.84,.6),110); spot((-46.,1.,52.6),(-42.,8.,57.),2200,(1.,.84,.6),110) if False else None
for x,z,t in((24.4,27.2,(33.4,5.,34.)),(50.8,28.4,(44.,2.,34.)),(3.,24.,(12.,1.,33.))): spot((x,2.1,z),t,5200,(1.,.88,.68),75)
for x,z in((57.,-1.),(57.,31.)):   # Lichtmasten an der Tribüne
    L.tube([(x+3.6,0,z),(x+3.6,11.,z)],.14,'stahl',seg=8,dens=4,solid=True); L.box(x+2.9,x+4.3,11.,12.1,z-1.1,z+1.1,'schwarz',dens=5); [L.box(x+2.82,x+2.88,11.1+.5*j,11.5+.5*j,z-1.+.72*i,z-.42+.72*i,'neon_w',dens=4,solid=False,light=False) for i in range(3) for j in range(2)]; spot((x+2.6,11.5,z),(x-22.,0,z-8. if z<10 else z+2.),15000,(1.,.90,.74),95)
for x in(2.,-8.,22.): pass
for x in(26.4,37.6): lampe(x,7.,55.6,240,(1.,.74,.42))
for x in(-4.,7.,18.): L.box(x-.1,x+.1,2.5,2.7,43.2,43.34,'neon_w',dens=5,solid=False,light=False); lampe(x,2.5,42.7,80,(1.,.78,.5))
lampe(GX,8.,-41.,420,(.62,.76,1.)); lampe(GX,5.,-20.,150,(1.,.72,.42)); L.box(GX-.3,GX+.3,8.3,8.5,-41.3,-40.7,'neon_w',dens=5,solid=False,light=False); L.tube([(M1+.4,8.7,-41.),(Q0-.4,8.7,-41.)],.03,'schwarz',seg=4,dens=3)
for x in(-30.6,20.,-44.) : lampe(x,7.6 if x!=-44. else 4.,-16.6,170,(1.,.72,.42))
lampe(47.,4.,-40.,220,(1.,.74,.45)); lampe(52.,5.,-20.,220,(1.,.80,.55))
Zn('Turm')
for a in(30,150,270): p=G_(math.radians(a),TY+.5); spot(p,tuple(TC_+[1.5*math.cos(math.radians(a)),TY+4.4,1.5*math.sin(math.radians(a))]),650,(1.,.80,.55),110)
Zn('Dach')
for x in(-36.,-24.): spot((x,RY+.5,-15.9+0. if False else -18.3),(x+1.,LOG[3]+3.,LOG[2]),700,(1.,.86,.62),120); spot((x,RY+.5,-22.6),(x+1.,LOG[3]+2.,LOG[2]),700,(1.,.86,.62),120)
for a,b,n in((SE1,26,'k'),): pass
KETTE=[[[round(float(v),2) for v in SE1[i]],[1,2,3][i%3]] for i in range(1,39)]
# Windmaschine am Ostende des Boulevards
FAN=(59.2,2.1,51.1); L.box(58.4,60.6,0,.5,50.1,52.1,'gelb',skip='b',dens=7); [L.box(59.2,59.9,.5,2.1,51.1+s*1.86-.1,51.1+s*1.86+.1,'gelb',dens=6) for s in(-1,1)]
for r0,r1,ref in((1.62,1.62,-1),(1.76,1.76,1)): L.patch(orient([[(x,FAN[1]+r0*math.sin(a),FAN[2]+r0*math.cos(a)) for x in(58.7,59.7)] for a in np.linspace(0,2*math.pi,33)],lambda p:(0,ref*(p[1]-FAN[1]),ref*(p[2]-FAN[2]))),'orange',dens=7)
for x,s in((58.7,-1),(59.7,1)): L.patch(orient([[(x,FAN[1]+r*math.sin(a),FAN[2]+r*math.cos(a)) for r in(1.62,1.76)] for a in np.linspace(0,2*math.pi,33)],lambda p:(s,0,0)),'gelb',dens=7)
for r in(.5,1.05): L.tube([(58.72,FAN[1]+r*math.sin(a),FAN[2]+r*math.cos(a)) for a in np.linspace(0,2*math.pi,25)[:-1]],.018,'stahl',seg=5,dens=4,closed=True)
solid(58.7,59.7,.5,3.8,49.4,52.8,'metal')
