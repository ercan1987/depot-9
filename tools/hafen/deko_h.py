# ================= Schriften, Requisiten, Pflanzen und Lampen des Hafens
Zn('Dock'); bdr('dock3',-24.,3.4,9.,3.7,0.,DB+.006,10); bdr('pfeil',-10.,-13.,1.6,3.2,0,DB+.006) if False else None
wd('krake',(TX-.02,-7.),(TX-.02,3.),DB+e3+.1,4.6,9) if False else None
wd('krake',(px0+.02,-41.),(px0+.02,-45.6),DB+.35,4.6,9); wd('g3',(tx1-.02,-28.5),(tx1-.02,-21.),DB+.7,3.2,8); wd('verbot',(tx0+.02,-27.),(tx0+.02,-33.),DB+1.2,2.,8); wd('g1',(-20.,pz0+.02),(-14.,pz0+.02),DB+.9,2.6,8)
for x in(-46.,-2.,14.): bdr('pegel',x,0,.0,.0,0) if False else None
Zn('Kai'); bdr('langsam',-20.,-19.,5.,1.5,0.); bdr('pfeil',19.,-20.,1.1,2.2,math.pi/2); bdr('pfeil',-46.,-19.,1.1,2.2,-math.pi/2); bdr('dock3',-56.,-8.,7.,2.9,math.pi/2)
for x in(-52.,-44.,-36.,-28.,-20.,-12.,-4.,4.,12.): bdr('strich',x,-22.8,4.,.16,0.); 
for x in np.arange(-56,20,8.): bdr('strich',float(x),16.9,4.,.14,0.)
bdr('hub',-55.4,8.,5.4,5.4,0.)
wd('verbot',(4.,KZ0+.02),(11.,KZ0+.02),.6,2.3,8) if False else None
for i,x in enumerate((-42.,-14.,22.,36.)): wd('g%d'%(i%4+1),(x,KZ0+.02),(x+6.4,KZ0+.02),.35,2.75,8)
wd('g2',(EX1-.0,-26.),(EX1-.0,-33.),.4,2.,8) if False else None
# Kleinkram
Zn('Kai')
for x,z,k in((-46.,-24.,'r'),(-45.2,-24.5,'b'),(-45.6,-23.5,'r'),(17.6,-22.8,'b'),(18.3,-23.3,'r'),(-52.8,16.4,'b'),(-52.,16.9,'r'),(20.4,16.4,'r'),(30.6,-43.,'b'),(31.4,-43.5,'r'),(31.,-42.4,'b')): pr('barrel_'+k,x,0,z,rng.integers(360))
for x,z in((-49.6,-27.),(-49.4,-26.2),(24.8,-23.),(25.8,-23.4),(25.2,-22.3)): pr('wcrate',x,0,z,rng.integers(-14,14),1.25)
pr('wcrate',25.3,1.05,-23.0,20,1.2); pr('gen',-54.4,0,-24.,90,1.1); pr('gen',32.4,0,-24.6,0,1.1); pr('ubox',-55.6,0,-27.,90,1.2); pr('ubox',20.4,0,-19.0,0,1.1) if False else None
for x,z in((-47.,16.6),(-46.4,17.1),(-46.6,16.9),(15.2,16.8),(16.,17.0)): pr('tyre',x,.10,z,rng.integers(360),1.1,90)
for x,z in((-24.,-20.),(26.,-20.),(-54.,-14.),(-54.,12.),(-30.,16.9),(4.,16.9)): pr('laterne',x,0,z,rng.choice([0,90,180,270]),1.2)
for x,z in((-50.4,-50.),(-39.,-50.8),(-17.,-50.6),(10.,-50.8),(30.6,-50.6)): pr('laterne',x,0,z,0,1.2)
for z in(-24.,-30.): pr('wand',tx0+.12,DB+2.6,z,90) if False else None
pr('barrel_r',-20.8,DB,-42.,30); pr('barrel_b',-20.,DB,-41.2,80); pr('mcrate',-1.,DB,-41.4,12,1.15); pr('mcrate',.6,DB,-41.8,-20,1.15); pr('pbox',-9.,DB+1.5,pz0+.1,0,1.3)
for x,z in((-39.,2.6),(-38.,3.2),(12.,-7.6),(13.1,-7.2)): pr('wcrate',x,DB,z,rng.integers(360),1.2)
pr('tyre',-25.,DB+.1,-6.,0,1.2,90); pr('tyre',-24.2,DB+.1,-5.6,40,1.2,90); pr('barrel_r',-31.,DB,3.6,0,1,90); pr('ring',UX-.4,UY+UR+.55,UZ+.62,0,1.)
# Schiff
Zn('Schiff')
for x,z in((-43.,21.2) if False else (-26.,37.0),(-25.2,36.6),(1.6,21.),(2.4,21.4)): pr('barrel_b' if x<0 else 'barrel_r',x,SD,z,rng.integers(360))
for x,z,y in((-59.0,29.,A1+1.),(-45.98,24.,SD+1.2),(-45.98,34.,SD+1.2)): pr('ring',x,y,z,90,1.05)
pr('ring',-50.55,A1+1.3,28.,90,1.05); pr('ring',-50.55,A1+1.3,31.,90,1.05)
pr('wein',9.6,FD,22.9,0,1.1); pr('wein',10.5,FD,23.0,40,1.1); pr('wein',10.,FD+.9,22.95,0,1.1) if False else None; pr('tyre',14.6,FD+.1,32.4,20,1.2,90); pr('mcrate',9.4,FD,35.4,8,1.1)
for x,z in((-45.,36.6),(-44.,36.8),(-29.,21.4),(-28.,21.2)): pr('wcrate',x,0,z,rng.integers(-14,14),1.3)
pr('wein',-31.,0,35.8,0,1.2); pr('wein',-30.,0,36.4,30,1.2); pr('wein',-29.,0,35.7,60,1.2); pr('barrel_r',-28.,0,33.,0); pr('propan',-45.2,0,22.4,0,1.2)
# Osten
Zn('Ost')
for x in(37.4,43.,48.6):
    for j in range(3): pr('pcrate',x-1.2+j*1.1,.92,-16.75,rng.integers(-9,9),1.)
    pr('pcrate',x+.4,.92,-18.7,5,1.); pr('korb',x-1.,.92,-18.65,0,1.) if False else None
for x,z in((52.4,-18.6),(52.9,-17.8),(35.4,-20.6),(36.2,-20.9)): pr('pcrate',x,0,z,rng.integers(360),1.4)
for x,z in((52.6,-16.4),(34.9,-15.8)): pr('wein',x,0,z,rng.integers(360),1.15)
for x,z,a in((38.6,9.8,180),(43.4,9.8,180),(55.6,-27.0,0) if False else (60.6,8.6,270),(46.,-46.4,0) if False else (60.4,-33.,270),(60.4,-37.,270)): pr('bank',x,TT_ if z<-30 else 0,z,a)
for x,z in((36.,9.6),(46.2,-28.),(61.,10.4),(61.,-31.),(35.2,-25.)): pr('trash',x,TT_ if z<-30 else 0,z,rng.integers(360),1.05)
for x,z in((35.2,-28.),(35.2,-12.),(35.2,10.8),(58.2,-26.),(60.6,6.4),(45.8,-31.),(61.,-49.) if False else (61.2,-41.),(46.,13.4),(56.,13.4),(43.,33.),(59.,33.),(43.,49.),(59.,49.)): pr('laterne',x,TT_ if z<-30 and x>44 else 0,z,rng.choice([0,90,180,270]),1.2)
pr('pinasse',39.6,0,-37.,28,.55) if False else pr('pinasse',53.,.35,-8.8,100,.5) if False else None
for x,z in((58.4,47.6),(57.6,48.3),(44.2,47.4)): pr('wcrate',x,0,z,rng.integers(360),1.2)
pr('tonne_s',39.4,.0,-34.6,0,.9); pr('tyre',42.7,.1,45.,0,1.2,90); pr('anker',41.5,.0,-2.) if False else None
# im Wasser: Seezeichen, Boote, Segler auf Reede
for x,z,a in((33.,30.,0),(33.,60.,40),(-46.,56.,80),(-64.,40.,10),(14.,56.,200),(66.,56.,20)): pr('boje',x,WY-.35,z,a,1.)
pr('seezeichen',70.,WY-.8,30.,0,1.6); pr('seezeichen',-72.,WY-.8,62.,0,1.6); pr('pinasse',29.,WY-.2,-10.,96,.62); pr('segler',-18.,WY-1.4,104.,82,1.); pr('segler',72.,WY-1.4,92.,-40,.9)
# Pflanzen: Unkraut an Mauern und Fugen, Büsche auf der Terrasse
def kr(n,x,z,s,y=0.,k='k'): CARDS.append([n,round(float(x),2),round(float(y),2),round(float(z),2),round(float(s),2),int(rng.integers(0,180)),k])
for i in range(46):
    x=rng.uniform(-55,33); kr(['kraut1','kraut2','gras1'][i%3],x,KZ0+rng.uniform(.25,.7),rng.uniform(.45,.95))
for i in range(26): kr(['kraut1','gras1'][i%2],rng.uniform(-61,-51),rng.choice([-28.8,17.2])+rng.uniform(-.4,.4),rng.uniform(.4,.8))
for i in range(22): kr(['kraut2','gras1'][i%2],rng.uniform(45.4,61.5),KZ0+rng.uniform(.3,.8) if i%2 else 11.3+rng.uniform(-.3,.3),rng.uniform(.45,.9),TT_ if i%2 else 0)
for x,z,s in((46.,-50.6,2.0),(45.4,-49.4,1.5),(60.9,-29.0,1.7),(45.2,-31.2,1.3),(43.2,-50.8,2.1),(42.,-51.,1.6),(35.4,-51.,1.8)): kr('busch1' if s>1.6 else 'strauch1',x,z,s,TT_ if x>44 and z<-30 else 0)
for x,z,s,n in((37.2,-49.6,6.4,'baum1'),(41.,-50.2,5.6,'baum2'),(-52.4,-50.4,6.6,'baum2'),(59.6,10.2,5.4,'baum1')): kr(n,x,z,s)
for i in range(16): t=rng.uniform(0,6.28); kr(['kraut1','gras1'][i%2],51+3.6*math.cos(t),MZ+3.6*math.sin(t),.5) if False else None
BORD=[[0,8,KZ0-.35,130,30,.6],[KX0-.35,8,-17.,.6,30,72],[EX1+.35,8,-20.,.6,30,66]]
