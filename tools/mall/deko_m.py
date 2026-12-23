# ================= Aufdrucke, Pflanzen, Requisiten
Zn('EG'); bd('logo',-33.,-25.,-5.8,-1.4+3.2,y=.006) if False else bdr('logo',-24.8,0.,5.,5.,math.pi/2,y=.007)
bdr('winkel',0.,0.,2.6,1.4,math.pi/2) ; bdr('winkel',22.4,0.,2.4,1.3,math.pi/2); wd('g2',(-47.98,-16.6),(-47.98,-13.6),.4,2.6) if False else None
for z_,y,k,xs in(('UG',UG,0,((EX-.012,-5.6,-7.2),(EX-.012,7.2,5.6))),('EG',EG,1,((EX-.012,-5.6,-7.2),)),('OG1',O1,2,((EX-.012,-4.6,-6.0),)),('OG2',O2,3,((EX-.012,-4.5,-5.6),)),('TECH',TE,4,((EX-.012,-5.6,-7.2),))):
    Zn(z_)
    for x,a,b in xs: sq('etage%d'%k,(x,b),(x,a),y+1.3,y+2.9,10); licht(x-.8,y+2.1,(a+b)/2,10,[NC['p'],NC['c'],NC['y'],NC['g'],NC['o']][k])
Zn('TURM')
for k in range(5):   # Etagenziffern im Turm an der Mittelsäule
    y=DA-5*k-3.2; pass
Zn('UG'); 
for (x,z,rot) in((-10.,0.,math.pi/2),(4.,0.,math.pi/2),(-26.,-8.6,0.),(30.,-14.,-math.pi/2),(0.,-18.,-math.pi/2)): bdr('pfeil_b',x,z,1.3,2.6,rot,y=UG+.008)
wd('g3',(-47.0,27.98),(-39.,27.98),UG+.5,2.6) ; wd('g1',(24.,27.98),(16.,27.98),UG+.4,2.8); wd('g4',(24.,-27.98),(33.,-27.98),UG+.4,2.8); wd('g5',(EX-.02,-22.),(EX-.02,-13.),UG+.4,2.8); wd('g2',(EX-.02,12.),(EX-.02,21.),UG+.4,2.8); Zn('TURM'); bdr('ziel',49.4,0.,1.4,6.8,0.,y=UG+.009); Zn('UG')
Zn('EG'); wd('g4',(45.98,-16.4),(45.98,-9.),.5,2.6) if False else wd('g2',(45.98,8.),(45.98,15.),.5,2.6)
Zn('OG1'); wd('g5',(-47.98,16.8),(-47.98,13.4),O1+.6,2.2); Zn('OG2'); wd('g1',(-47.98,14.),(-47.98,6.),O2+.5,2.8); wd('s_wagen',(45.98,-12.),(45.98,-9.4),O2+2.4,1.3) if False else None
Zn('TECH'); wd('g3',(-20.,27.98),(-30.,27.98),TE+.3,2.1); wd('g4',(EX-.02,-20.),(EX-.02,-11.),TE+.5,2.8); wd('g2',(WX+.02,22.),(WX+.02,13.),TE+.5,2.8)
Zn('DACH')
for x in range(-40,44,8):
    for z0,z1 in((-20.6,-16.4),(16.4,20.6)):
        if 24<x<31 and z0<0: continue
        L.flat(x-.06,x+.06,z0,z1,DA+.006,'weiss',dens=5,solid=False)
bdr('pfeil_b',34.,1.2 if False else 5.4,1.3,2.6,-math.pi/2 if False else math.pi/2,y=DA+.008); bdr('winkel',14.,18.4,2.6,1.4,math.pi,y=DA+.008); bdr('ziel',42.8,0.,1.4,7.6,0.,y=DA+.009); wd('g1',(-24.,-27.98) if False else (24.,-27.98),(33.,-27.98) if False else (32.,-27.98),DA+.08,.9)
# Pflanzen (Karten): (Bild, x,y,z, Größe, Drehung, Art)
def karte(n,x,y,z,s,ry=0,t='k'): CARDS.append([n,round(float(x),2),round(float(y),2),round(float(z),2),s,ry,t])
for (x0,x1,z0,z1,y,pal) in((-8.6,-4.,-7.6,-6.,EG,2),(-8.6,-4.,6.,7.6,EG,2),(-33.4,-28.6,-1.,1.,EG,2),(36.,41.,9.,10.6,EG,2),(36.,41.,-10.6,-9.,EG,2),(-37.4,-35.6,-4.,3.,O1,2),(26.,32.,6.,7.6,O1,2),(26.6,33.6,-1.,.6,O2,2),(-17.6,-9.6,15.3,16.6,O2,2)):
    lx=x1-x0>z1-z0
    for i in range(pal): u=(i+.5)/pal; x,z=(x0+(x1-x0)*u,(z0+z1)/2) if lx else ((x0+x1)/2,z0+(z1-z0)*u); karte('palme',x,y+.44,z,3.5,rng.integers(0,90))
    n=int((x1-x0)*(z1-z0)*1.1)
    for i in range(n): karte('farn',rng.uniform(x0+.5,x1-.5),y+.42,rng.uniform(z0+.5,z1-.5),rng.uniform(1.0,1.5),rng.integers(0,90))
for i in range(16): karte('kraut1',rng.uniform(-46,-15),DA,rng.uniform(-26.5,-25.8) if i%2 else rng.uniform(26.2,27.6),rng.uniform(.4,.8),rng.integers(0,90))
# Requisiten: (Name, x,y,z, Drehung)
for x,z,a in((-46.6,-16.,0),(-46.6,16.,40),(24.6,-16.,80),(44.8,-15.8,10),(44.8,15.8,60)): pr('pflanze1' if x<0 else 'pflanze2',x,EG,z,a,1.5)
for x,y,z,a,n in((-46.8,O1,-16.,0,'pachira'),(-46.8,O1,16.,50,'pflanze4'),(24.8,O1,-16.,0,'pflanze2'),(24.8,O1,16.,0,'pflanze1'),(-46.6,O2,16.,0,'pflanze2'),(-16.,O2,-10.2,30,'pflanze4'),(22.6,O2,-16.,0,'pachira'),(-14.6,O1,16.2,0,'pachira')): pr(n,x,y,z,a,1.5)
pr('ente',14.,.45,0.,-90,9.) if False else None
# Supermarkt, Elektronik, Zoo
for x,z,a in((-45.,-18.4,10),(-19.4,-26.2,80)): pr('kiste2',x,0,z,a,1.2)
pr('wagen',-29.4,0,-26.,90,1.); pr('nass',-35.,0,-18.8,30,1.1); pr('nass',10.,0,-12.2,70,1.1); pr('trash',-26.4,0,-12.6,0); pr('trash',22.9,0,12.6,0); pr('trash',-26.,O1,12.4,0); pr('trash',24.6,O2,12.8,0)
for x,z,s,n in((-7.4,-23.,.36,'katze'),(-4.4,-23.,.7,'bueste')): pr(n,x,EG+.70,z,20 if n=='katze' else 0,1.3 if n=='katze' else 1.5)
for x,z,a in((24.4,-18.6,0),(25.6,-18.5,20)): pr('zwerg',x,0,z,a,2.2)
# Möbelhaus
pr('sofa1',-45.8,0,18.8,0,1.); pr('sofa2',-39.4,0,18.9,0,1.); pr('lounge',-24.6,0,20.4,200,1.); pr('sessel',-21.4,0,20.2,160,1.); pr('ctisch',-23.,0,20.9,0,1.); pr('vase',-23.6,.78,23.5,0,1.4); pr('vase',-21.4,.78,23.6,40,1.1); pr('kissen',-43.,.46,27.0,180,1.) ; pr('kissen',-36.4,.46,27.0,180,1.); pr('kissen',-29.8,.46,27.0,180,1.); pr('konsole',-19.2,0,25.,-90,1.)
for x in(-26.,): pr('vitrine',x,0,27.4,180,1.1)
# Platten, Baumarkt
pr('ukulele',8.4,.75,27.4,200,1.6,-12); pr('ukulele',9.6,.75,27.4,160,1.6,-12)
for x,z in((24.2,18.6),(24.9,18.9)): pr('barrel_b',x,0,z,0)
for i,(x,yy) in enumerate(((38.6,.2),(39.6,.2),(41.8,.2),(43.,.2),(38.8,1.3),(40.2,1.3),(42.2,1.3),(39.,2.4),(42.8,2.4))): pr(['carton','kiste2','wcrate','ubox'][i%4],x,yy,27.4,i*13,.9 if i%4!=3 else .8)
pr('handk',44.4,0,24.6,200,1.)
# Sport, Friseur, Kinderland, Bowling, Mode, Fitness
for i,(x,z) in enumerate(((-45.6,-27.),(-44.9,-27.2),(-45.4,-26.4),(-20.6,-27.2),(-21.2,-26.9))): pr('ball',x,O1,z,i*40,1.)
for i in range(4): pr('friseur',-12.9+i*3.3,O1,-25.5,0,1.)
pr('pflanze4',1.2,O1,-18.4,0,1.3); pr('ente',35.5,O1+.35,-26.,20,7.5); pr('zwerg',12.6,O1,-27.2,0,2.6)
for z in(19.4,27.): pr('sitz',-15.6,O1,z,-90,1.) if z<20 else None
for x,z,a in((-12.8,22.8,90),(12.9,22.8,-90)): pr('bueste',x,O1,z,a,2.2)
pr('sessel',11.8,O1,24.6,200,1.)
# Kino, Casino, Foodcourt
for x in(-15.6,): pr('fass',x,KB,-26.6,0,1.); pr('fass',x+.2,KB,-25.6,0,1.)
for x,z in((-9.9,-20.6),(-6.6,-20.6),(-4.4,-20.6),(-.9,-20.6),(1.4,-20.6),(4.6,-20.6)): pr('hocker',x,O2,z,0,1.)
for tx,tz in((29.6,6.2),(34.4,8.8),(30.2,12.),(38.6,5.4),(39.6,11.6),(33.6,-6.8),(38.6,-5.6),(39.2,-11.4)):
    for q in range(2): a=rng.uniform(0,6.28) if q==0 else a+math.pi+rng.normal(0,.5); pr('mono',tx+1.35*math.cos(a),O2,tz+1.35*math.sin(a),-math.degrees(a)-90,1.)
for x,z,a in((-41.6,27.2,150),(-26.,27.,200),(-6.6,27.2,170),(6.4,20.2,0)): pr('zwerg',x,O2,z,a,2.4)
# Technik und Dach
for x,z,a in((-43.,24.8,0),(-21.,17.4,90),(10.,-19.,0),(38.,16.,30)): pr('pbox' if x<-30 else 'ubox',x,TE,z,a,1.2)
for x,z in((-46.8,13.),(-46.2,13.8),(44.6,-26.6),(43.8,-27.)): pr('barrel_b',x,TE,z,0)
for x,z in((-24.,25.),(8.,-26.8),(31.,25.8)): pr('mcrate',x,TE+(.62 if False else 0),z,10,1.)
for x,z,a in((-26.8,-14.4,0),(-23.4,-14.4,180),(29.2,13.2,0),(32.8,13.2,0)): pr('klima',x,DA+1.1,z,a,1.1)
for x,z,a in((-38.,-20.,3),(-14.,19.2,182),(20.,-19.4,-4)): pr('auto',x,DA,z,a+90 if False else a+90,1.)
pr('laterne',40.,DA,-26.4,0,1.2); pr('trash',-19.,DA,26.6,0); pr('sofa1',-41.6,DA,24.6,140,1.); pr('ctisch',-40.,DA,22.8,0,1.); pr('mono',-38.6,DA,24.6,220,1.)
# Garage
for x,z,a in((-4.,-20.2,2),(12.,-20.,181),(20.,20.2,0),(-4.,20.,178),(4.,20.,-3),(28.,20.,2)): pr('auto',x,UG,z,a+90,1.)
for i in range(5): pr('barrier',-46.4+0,UG,18.+i*1.55,90,1.)
for x,z,h in((44.6,-26.6,4),(43.8,-27.,2),(-47.2,-26.8,5)):
    for k in range(h): pr('tyre',x,UG+.09+k*.165,z,k*33,1.,90)
for x,z in((44.9,24.4),(44.4,25.2)): pr('barrel_b',x,UG,z,0)
pr('trash',9.,UG,-8.9,0); pr('bag',9.9,UG,-8.7,0,1.2); pr('ext',-7.5,UG+.9,-9.0,0,1.); pr('nass',-14.,UG,8.,30,1.1)
for x,y,z in((-21.8,3.6,-16.9),(4.4,O1+3.7,16.9),(-13.,O2+3.6,-10.9)): pr('kamera',x,y,z,0 if z<0 else 180,1.4)
# Umgebung: dunkle Straße rund ums Haus (nur Blickfang)
Zn('DACH')
for r in((-120.,-48.6,-80.,80.),(46.6,120.,-80.,-14.),(46.6,120.,14.,80.),(72.,120.,-14.,14.),(-48.6,46.6,-80.,-28.6),(-48.6,46.6,28.6,80.)): K.floor(*r,-.05,'asphalt',dens=.5,split=80,solid=False)
# Wandbilder
N_=-27.98; S_=27.98; WL=lambda n,x0,x1,z,y,h,sch=False: (sq(n,(x0,z),(x1,z),y,y+h,6) if sch else wd(n,(x0,z),(x1,z),y,h,dens=7)) if z<0 else (sq(n,(x1,z),(x0,z),y,y+h,6) if sch else wd(n,(x1,z),(x0,z),y,h,dens=7))
Zn('OG2'); WL('wand1',-34.,-22.,S_,O2+.9,2.5,True); WL('wand2',-16.,-4.,S_,O2+.9,2.5,True); WL('wand1',2.,14.,S_,O2+.9,2.5,True)
Zn('OG1'); WL('streifen2',-22.,-8. if False else -16.4,N_,O1+1.1,1.) if False else None; WL('streifen1',16.,34.,S_,O1+.9,2.6); WL('wolken',4.4,21.,N_,O1+1.0,2.6); WL('wolken',27.,43.6,N_,O1+1.0,2.6); WL('streifen2',-40.,-22.4,S_,O1+.9,2.5)
Zn('EG'); WL('cover_wand',5.2,17.,S_,1.6,2.2); WL('wolken',10.4,22.,N_,1.0,2.2); WL('wand3',-16.6,-5.,S_,2.1,1.6,True); WL('streifen1',-46.,-30.,S_,1.8,2.1)
Zn('OG1'); WL('streifen2',-46.,-37. if False else -30.,N_,O1+4.0 if False else O1+1.6,2.2)

# Kino: Stufenlichter und Schein der Leinwand
for x in(-44.,-38.,-32.,-26.,-20.): licht(x,O2+3.1,-15.2,34,(.55,.62,1.)); licht(x,O2+3.1,-24.,34,(1.,.45,.38))
licht(-44.6,O2+2.6,-19.6,60,(.55,.66,1.))
