# ================= Schriften, Requisiten, Pflanzen, Lampen des Flughafens
def rumpfbild(n,x0,x1,a0,a1,s,k=1.004):   # Schrift auf dem Rumpf, s=+1 Süd
    X_=np.linspace(x0,x1,max(3,int(abs(x1-x0)/1.2)+1)); X_=X_ if s>0 else X_[::-1]; A_=np.linspace(a1,a0,5)*s; P=[[JP(x,a,k) if abs(hump(x))<1e-6 else tuple(np.array([0,0,JZ])+(np.array(JP(x,a))-[0,0,JZ])*[1,1.,1.004]+[0,.012*math.cos(a),.012*math.sin(a)]) for a in A_] for x in X_]
    L.patch(P,'decal_'+n,uv=np.array([[(i/(len(X_)-1),j/4) for j in range(5)] for i in range(len(X_))]),solid=False,dens=6)
Zn('Jumbo'); d2=math.radians
for s in(-1,1):
    rumpfbild('luftikus',-27.,-15.2,d2(28),d2(63),s); rumpfbild('jumboname',9.6,14.2,d2(74),d2(86),s)
    for a,b in((-28.4,-22.),(-21.4,-14.2),(-9.8,-3.8),(-.2,6.2)): rumpfbild('fenster_a',a,b,d2(68),d2(84),s)
    wd('gans',(-43.6,JZ+.22*s) if s>0 else (-37.4,JZ+.22*s),(-37.4,JZ+.22*s) if s>0 else (-43.6,JZ+.22*s),10.,6.,6)
    for a,b in((-27.4,-14.4),(-9.4,-4.),(-.2,6.4)):   # innen leuchtende Fenster
        xa,xb=(b,a) if s>0 else (a,b); q=np.array([ip(xa,s*d2(72)),ip(xa,s*d2(92))]); X_=np.linspace(xa,xb,3); L.patch([[tuple(np.array(ip(x,s*t))*[1,1,1]-np.array([0,0,s*.012])) for t in(d2(90),d2(80),d2(70))] for x in X_],'decal_fenster_i',uv=np.array([[(i/2*(2 if b-a>10 else 1),j/2) for j in range(3)] for i in range(3)]),solid=False,dens=7)
X_=[JP(15.2,a) for a in(-.9,.9)]; L.patch(orient([[tuple(np.array(JP(x,a,1.))+[.02,.02,0]) for x in(14.6,15.6,16.6)] for a in np.linspace(-.95,.95,9)],lambda p:(1,1,0))[::1],'decal_cockpit',uv=np.array([[(i/8,1-j/2) for j in range(3)] for i in range(9)]),solid=False,dens=8)
Zn('Halle')
for i in range(5): x=-51.+i*7.4; wd(f'check{i+1}',(x+.8,-43.6),(x+4.4,-43.6),3.3,1.05,8); L.box(x+.8,x+4.4,3.25,4.4,-43.68,-43.61,'schwarz',dens=5,solid=False); [L.tube([(x+q,4.4,-43.64),(x+q,GY-.45,-43.64)],.02,'stahl',seg=5,dens=4) for q in(1.2,4.)]
for i,x in enumerate((-50.,-39.4,-28.,-18.)): wd('plakat%d'%(i%3+1),(x,TZ0+.02),(x+2.6,TZ0+.02),.8,3.6,7)
wd('g1',(TX0+.02,-38.4),(TX0+.02,-44.6),.9,2.7,7) if False else None
def schild(n,a,b,y,h,beide=True,hang=None,dens=8):   # hängendes Schild mit Kasten
    a=np.array(a,float);b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); m=np.array([-d[1],d[0]])*.05; wd(n,tuple(a+m),tuple(b+m),y,h,dens); beide and wd(n,tuple(b-m),tuple(a-m),y,h,dens); x0,x1=sorted((a[0],b[0])); z0,z1=sorted((a[1],b[1])); L.box(x0-.04,x1+.04,y-.05,y+h+.05,z0-.04,z1+.04,'schwarz',dens=5,solid=False)
    if hang: [L.tube([(p[0],y+h,p[1]),(p[0],hang,p[1])],.025,'stahl',seg=5,dens=4) for p in(a+d*.4,b-d*.4)]
schild('w_gates',(-24.8,-37.72),(-19.4,-37.72),4.3,.79,True,GY-.45); schild('w_koffer',(-29.6,-37.72),(-25.2,-37.72),4.4,.64,True,GY-.45); schild('w_sicher',(-7.2,-37.4),(-7.2,-29.4),2.75,1.15,True,GY-.45); schild('w_keller',(-14.9,-33.4),(-10.1,-33.4),2.7,.7,True) if False else None
wd('w_feld',(-3.6,TZ1-.02),(-7.2,TZ1-.02),4.75,.53,8) if False else None; wd('dutyfree',(TX1-.02,-48.6),(TX1-.02,-38.6),2.9,1.05,7) if False else None
wd('w_keller',(-9.6,TZ1+.42),(-9.6+.01,TZ1+.42),0,.01) if False else None
Zn('Gate'); wd('g2',(-12.,TZ0+.02),(-6.4,TZ0+.02),GY+.8,2.4,7); wd('dutyfree',(-46.,TZ0+.03),(-28.,TZ0+.03),GY+3.2,1.9,6); schild('w_dach',(1.6,-24.6),(1.6+.001,-19.8),GY+3.4,.7,False) if False else None; wd('w_dach',(TX1-.02,-20.6),(TX1-.02,-25.2),GY+3.2,.67,8) if False else None
for i,x in enumerate((-22.,-14.,-7.4)): wd(f'gate{i%3+1}',(x,TZ0+.025),(x+1.6,TZ0+.025),GY+4.4,1.6,8)
wd('g1',(TX0+.02,-38.6),(TX0+.02,-42.2),GY+3.,1.6,7) if False else None
Zn('Dach'); bdr('landeplatz',-50.,-32.,9.4,9.4,0.,RY+.02,9); bdr('g3',-8.,-28.,1,1,0) if False else None
wd('flughafen',(-7.4,TZ1+.42),(5.6,TZ1+.42),11.4,1.9,7); wd('flughafen',(-10.,TZ0-.42),(-50.,TZ0-.42),9.,5.8,3) if False else None; wd('flughafen',(TX0-.42,-49.),(TX0-.42,-21.),10.,4.1,4)
wd('gans',(TX1+.42,-21.),(TX1+.42,-31.),6.4,8.,5)
Zn('Keller'); wd('verbot',(BX1-.02,-18.),(BX1-.02,-24.),BY+1.8,2.,8) if False else None; wd('g4',(-24.,BZ0+.02),(-15.,BZ0+.02),BY+1.6,3.6,8); wd('g1',(BX0+.02,-14.),(BX0+.02,-22.),BY+1.4,3.4,8); wd('verbot',(-46.,BZ0+.02),(-39.,BZ0+.02),BY+3.2,2.3,8); wd('g2',(-36.,BZ1-.02),(-44.,BZ1-.02),BY+1.4,3.4,8); wd('w_koffer',(4.,BZ1-.02),(-2.,BZ1-.02),BY+4.2,.88,8)
Zn('Feld')
for z in(-13.,-26.) : pass
bdr('stand',8.,24.,4.6,4.6,0.); bdr('strahl',-32.,25.6,6.4,1.9,math.pi/2) if False else bdr('strahl',-27.,25.6,7.,2.1,0.); bdr('pfeil',-36.6,25.6,1.6,3.2,math.pi/2) if False else None
for x in(-22.,-34.): bdr('pfeil',float(x),22.6 if False else 28.6,1.1,2.2,-math.pi/2)
for x in np.arange(-56,60,10.): bdr('mitte',float(x),53.,5.,.42,0.,.006,8)
for z in(47.2,58.8): [bdr('taxi',float(x),z,10.,.62,0.,.006,7) for x in np.arange(-57,62,10.)]
bdr('schwelle',56.6,53.,9.6,4.6,math.pi/2,.007,8); bdr('schwelle',-56.6,53.,9.6,4.6,math.pi/2,.007,8); bdr('p27',49.6,53.,7.,4.6,math.pi/2,.007,8); bdr('p09',-49.6,53.,7.,4.6,-math.pi/2,.007,8)
for a,b in(((56.,20.),(56.,44.)),((-12.,40.),(12.,40.)),((8.,-4.),(8.,12.)) if False else ((-56.,29.),(-56.,43.))):
    a=np.array(a);b=np.array(b); n=int(np.linalg.norm(b-a)/6); r=math.atan2(b[1]-a[1],b[0]-a[0]); [bdr('taxi',*(a+(b-a)*(i+.5)/n),np.linalg.norm(b-a)/n,.36,r,.006,7) for i in range(n)]
wd('verbot',(29.6,CUT[2]+.02),(29.61,CUT[2]+.02),0,.01) if False else None; wd('w_keller',(CUT[0]+.02,-7.1),(CUT[0]+.02,-12.9),-.62+.0,.6,8)
Zn('Tower'); wd('g3',(11.4,-29.98),(12.3,-29.98),0,.01) if False else None; wd('g3',(23.02,-31.),(23.02,-40.),.7,2.7,7); wd('g4',(10.98,-40.),(10.98,-31.),.7,2.7,7)
Zn('Hangar'); wd('hangar5',(36.,GZ1+.03),(52.,GZ1+.03),11.3,2.0,6); wd('g2',(GX0-.02,-37.),(GX0-.02,-49.) if False else (GX0-.02,-49.),1.4,3.6,5); wd('gans',(GX1-.32,-20.),(GX1-.32,-22.99),1.,2.99,7); wd('g3',(GX0+.32,-48.6),(GX0+.32,-37.6),2.,3.4,6)
# ---------- Requisiten
R=lambda *a:int(rng.integers(*a))
Zn('Feld')
for x,z in((-10.,6.6),(-6.6,33.),(11.6,14.6),(12.6,14.9),(-46.,44.6),(-20.,34.6),(24.6,24.),(56.,24.6),(37.,33.6),(26.6,-17.),(9.8,-22.)): pr('koffer',x,0,z,R(360),1.35)
for x,z,a in((-8.6,4.6,20),(12.8,8.4,100),(24.,-24.,0),(-58.,33.,80),(8.6,-46.,10)): pr('wagen',x,0,z,a,1.25)
for x,z,a in((44.,36.2,0),(41.6,36.2,2),(39.2,36.2,-3),(-59.,40.,90),(-59.,42.4,88),(36.6,-16.,0) if False else (26.4,-20.,90)): pr('barr2',x,0,z,a,1.)
for x,z in((26.,-24.6),(26.8,-25.2),(26.2,-25.8),(60.9,-15.),(61.,-14.1),(18.6,43.6),(-60.8,26.),(-60.6,27.)): pr('barrel_r' if R(2) else 'barrel_b',x,0,z,R(360))
for x,z in((-13.,2.6),(8.8,-28.4),(61.,17.)): pr('gen',x,0,z,R(360),1.1)
for x,z in((9.6,12.2),(10.3,20.)): pr('tyre',x,.1,z,R(360),1.3,90)
pr('propan',26.4,0,-47.8,0,1.2); pr('ubox',7.2,0,-40.,90,1.3); pr('ubox',7.2,0,-44.,90,1.3); pr('auto',-59.4,0,-40.,90,1.); pr('auto',-59.4,0,-33.,90,1.); pr('auto',9.,0,-48.4,0,1.) if False else None
for x,z,a in((-60.6,-16.,45),(61.,-17.,-45),(-61.,32.,120),(61.,42.,-120),(7.4,-51.,20)): pr('flut',x,0,z,a,1.5)

Zn('Halle')
for x,z in((-49.6,-40.6),(-42.2,-40.8),(-27.4,-40.6),(-20.,-40.4),(-10.2,-47.4),(-30.,-26.8),(-23.,-31.4),(-40.,-48.),(-41.,-48.4)): pr('koffer',x,0 if z<-32 or z>-25 else (.36 if math.hypot(x+26,z+29)<4 else 0),z,R(360),1.3)
for x,z,a in((-46.,-48.6,0),(-34.6,-48.6,0),(-24.,-48.6,0),(3.6,-24.,270),(3.6,-28.,270) if False else (3.6,-46.,270)): pr('bank',x,0,z,a,1.)
for x,z in((-55.,-25.4),(-55.,-21.4),(4.6,-37.6),(-9.4,-48.8),(-54.8,-48.8)): pr('palme',x,0,z,R(360),1.5)
for x,z in((-47.6,-26.6),(-14.6,-41.),(4.8,-41.)): pr('trash',x,0,z,R(360),1.05)
pr('nass',-35.,0,-27.6,30,1.3); pr('karre',-9.,0,-28.6,60,1.2); pr('ext',-11.2,0,-38.7,180,1.2) if False else None
Zn('Gate')
for x,z in((-55.,-39.4),(5.,-49.) if False else (4.9,-40.4),(-24.6,-49.2),(-13.,-39.) if False else (-9.6,-49.2)): pr('palme2',x,GY,z,R(360),1.4)
for x,z in((-37.8,-48.),(-28.6,-47.8),(-7.,-23.)): pr('koffer',x,GY,z,R(360),1.25)
pr('trash',-19.4,GY,-49.2,0,1.05); pr('stuhl',-6.8,GY,-39.6,200,1.2); pr('stuhl',-5.2,GY,-39.8,170,1.2)
Zn('Keller')
for x,z in((-47.6,-10.),(-46.8,-9.2),(-45.,-8.),(-6.,-31.),(-7.,-30.2),(-6.2,-29.4),(-48.4,-20.),(5.6,-39.),(4.6,-39.2),(-10.,-28.),(-33.,-27.),(-33.6,-26.2),(6.4,-26.),(6.6,-24.6)): pr('koffer',x,BY,z,R(360),1.4)
for x,z,y in((-47.2,-9.6,.62),(-6.4,-30.4,.60)): pr('koffer',x,BY+y*.6,z,R(360),1.3,8)
for x,z in((-48.6,-16.),(-34.6,-20.4),(6.6,-31.)): pr('wagen',x,BY,z,R(360),1.2)
for x,z in((-49.,-24.8),(-4.6,-39.2),(-39.6,-9.6)): pr('barrel_b',x,BY,z,R(360))
pr('pbox',-32.,BY+1.5,BZ0+.1,0,1.3); pr('pbox',-10.,BY+1.5,BZ0+.1,0,1.3); pr('carton',-31.4,BY,-31.,20,1.4); pr('carton',-31.8,BY,-30.,70,1.4)
Zn('Dach')
for x,z in((-9.,-46.8),(-5.6,-46.8)): pr('klima',x,RY,z,0,1.4)
for x,z in((-46.8,-48.6),(-54.6,-44.),(-20.,-22.4)): pr('klima',x,RY,z,90,1.4)
pr('ubox',-15.4,RY,-26.,0,1.1); pr('flut',-55.,RY,-21.,45,1.3); pr('flut',5.,RY,-21.,-45,1.3)
Zn('Hangar')
for x,z in((29.2,-48.6),(29.3,-47.6),(58.8,-49.),(57.8,-49.1),(29.2,-22.),(29.4,-21.)): pr('barrel_r' if R(2) else 'barrel_b',x,0,z,R(360))
for x,z in((52.6,-32.6),(53.6,-33.2),(30.,-38.)): pr('wcrate',x,0,z,R(-14,14),1.3)
for x,z in((55.,-48.),(55.6,-47.2)): pr('tyre',x,.1,z,0,1.3,90)
pr('gen',52.,0,-21.,90,1.2); pr('kanister',49.,.5,-29.4,20,1.2); pr('kanister',49.1,.5,-28.6,60,1.2); pr('wagen',54.6,0,-37.,90,1.25); pr('karre',30.4,0,-24.,90,1.2); pr('pbox',GX0+.45,1.6,-46.,90,1.4)
Zn('Tower'); pr('klima',12.4,4.,-40.2,0,1.4); pr('klima',21.6,4.,-40.2,0,1.4); pr('stuhl',TC_[0]-4.9,TY,TC_[2]+1.,90,1.2); pr('gen',12.4,4.,-31.4,40,1.)
Zn('Jumbo'); pr('koffer',-25.6,JF,JZ+1.9,20,1.2); pr('koffer',10.4,JF,JZ-1.6,70,1.2); pr('koffer',10.9,JF,JZ+1.4,110,1.2); pr('pcrate',-19.8,JF+.5,JZ,0,1.)
# ---------- Unkraut in den Fugen, Büsche am Zaun
def kr(n,x,z,s,y=0.,k='k'): CARDS.append([n,round(float(x),2),round(float(y),2),round(float(z),2),round(float(s),2),int(rng.integers(0,180)),k])
for i in range(60): kr(['kraut1','kraut2','gras1'][i%3],rng.uniform(-61,61),KZ1-rng.uniform(.2,.6),rng.uniform(.4,.9))
for i in range(50): s=rng.choice([-1,1]); z=rng.uniform(14.6 if s>0 else 25,45); kr(['kraut1','gras1'][i%2],s*rng.uniform(61.2,61.8),z,rng.uniform(.4,.9))
for i in range(26): kr(['kraut2','gras1'][i%2],rng.uniform(6.6,28.),KZ0+rng.uniform(.2,.6),rng.uniform(.4,.9))
for i in range(60):   # Wiese vor dem Zaun
    a=rng.uniform(0,2*math.pi); x,z=rng.uniform(64,82)*math.cos(a)*1.15,4+rng.uniform(66,84)*math.sin(a); 
    if abs(x)<64 and -54<z<62 or 45<z<61: continue
    kr(['busch1','busch2','strauch1','strauch2','gras1'][i%5],x,z,rng.uniform(1.2,2.8),-.1)
for i in range(40):
    a=rng.uniform(0,2*math.pi); d=rng.uniform(120,170); x,z=d*math.cos(a),d*math.sin(a)
    if 34<z<72 or -94<z<14 and abs(x)>86 and abs(x)<152: continue
    kr(['baum1','baum2'][i%2],x,z,rng.uniform(7,12),-.2)
# ---------- Licht
Zn('Halle')
for x in(-48.,-40.,-32.,-24.,-16.): neon((x-1.2,GY-.5,-46.),(x+1.2,GY-.5,-46.),(1.,.90,.74),70); neon((x-1.2,GY-.5,-40.6),(x+1.2,GY-.5,-40.6),(1.,.90,.74),50)
for z in(-46.,-40.,-33.,-25.): neon((-1.4,GY-.5,z),(1.4,GY-.5,z),(1.,.90,.74),60)
for x in(-50.,-14.): 
    for z in(-34.,-25.): neon((x-1.2,CE-.1,z),(x+1.2,CE-.1,z),(1.,.88,.70),240)
Zn('Gate')
for x in(-48.,-38.,-28.,-18.,-8.): neon((x-1.2,CE-.1,-48.6),(x+1.2,CE-.1,-48.6),(1.,.90,.74),190)
for z in(-44.,-33.): neon((-5.4,CE-.1,z),(-3.,CE-.1,z),(1.,.90,.74),190)
