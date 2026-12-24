_d=open('/home/claude/studio/deko_s.py').read(); exec(_d[:_d.index("Zn('Dach')\nwd('logo'")])
R=lambda *a:int(rng.integers(*a))
def leiste(a,b,e=70,c=(.95,.97,1.),mat='neon_w'):   # Lichtleiste unter einer Decke
    NEONL.append(dict(a=[round(float(v),2) for v in a],b=[round(float(v),2) for v in b],col=list(c),e=e,n=[0,-1,0])); L.beam(np.array(a,float)+[0,.02,0],np.array(b,float)+[0,.02,0],.22,.06,mat,solid=False,light=False,dens=2)
WARM=(1.,.82,.58); KALT=(.80,.92,1.); ORA=(1.,.58,.26); TUR=(.35,1.,.92)
# ---------- Reaktorhalle
Zn('Kern')
for y in(4.,9.,14.,19.):
    for a in range(0,360,90): lampe(3.6*math.cos(math.radians(a+45)),y,3.6*math.sin(math.radians(a+45)),110,(.35,.85,1.))
for s in(-1,1):
    for x0,x1 in((-14.,-7.5),(7.5,14.)): leiste((x0,GY-.42,s*18.3),(x1,GY-.42,s*18.3),60,WARM,'neon_warm'); leiste((s*18.3,GY-.42,x0),(s*18.3,GY-.42,x1),60,WARM,'neon_warm'); leiste((x0,RY-.42,s*18.5),(x1,RY-.42,s*18.5),60,WARM,'neon_warm'); leiste((s*18.5,RY-.42,x0),(s*18.5,RY-.42,x1),60,WARM,'neon_warm')
    for q in(-1,1): leiste((q*11.,AD-.1,s*16.),(q*17.,AD-.1,s*16.),120,KALT)
# ---------- Module
Zn('Fracht'); [leiste((x,CE-.1,z),(x+7.,CE-.1,z),150,KALT) for x in(-54.,-43.,-31.) for z in(-4.,6.)]; [leiste((x,GY-.36,-13.5),(x+5.,GY-.36,-13.5),55,WARM,'neon_warm') for x in(-55.,-42.,-29.)]; [lampe(x,CE-1.2,-13.,70,ORA) for x in(-50.,-30.)]
Zn('Hangar'); [leiste((x,CE-.1,z),(x+7.,CE-.1,z),150,KALT) for x in(28.,39.) for z in(-9.,0.,9.)]; [leiste((22.6,GY-.36,z),(22.6,GY-.36,z+5.),55,WARM,'neon_warm') for z in(-14.,9.)]
Zn('Labor'); [leiste((x,CE-.1,z),(x+6.,CE-.1,z),135,KALT) for x in(-13.,-3.,7.) for z in(-26.,-33.,-42.,-50.)]; [leiste((x,GY-.36,z),(x+5.,GY-.36,z),70,(.85,.97,1.)) for x in(-14.,-2.5,9.) for z in(-42.,-50.)]
[lampe(*p,38,TUR) for p in TANKL]
Zn('Prom'); [leiste((x,CE-.1,z),(x+5.,CE-.1,z),130,WARM,'neon_warm') for x in(-12.,-2.,12.4) for z in(24.,31.,38.)]; [leiste((x,CE-.1,49.),(x+5.,CE-.1,49.),110,WARM,'neon_warm') for x in(-13.,-3.,12.4)]; [leiste((x,GY-.36,z),(x+5.,GY-.36,z),65,WARM,'neon_warm') for x in(-14.,-2.5,9.) for z in(44.5,51.)]
Zn('Keller'); [leiste((x,CK-.1,z),(x+5.,CK-.1,z),95,ORA if (i+j)%3==0 else KALT,'neon_o' if (i+j)%3==0 else 'neon_w') for i,x in enumerate((-15.,-4.,5.,16.,27.,37.,48.)) for j,z in enumerate((-51.,-43.,-35.,-27.,-20.5)) if not(x>42 and -48<z<-28) and not(x<-9 and -46<z<-26)]
for z in(-52.,-40.,-24.): lampe(51.,BY+3.,z,60,ORA)
Zn('Ring')
_nl=len(NEONL); _ll=len(LAMPL)
for i in range(18): x=-H2+RC*(i+.5)/18; [leiste((x-1.7,FR+RH-.1,z),(x+1.7,FR+RH-.1,z),62,WARM if i%3 else KALT,'neon_warm' if i%3 else 'neon_w') for z in(-4.6,4.6)]
for n in NEONL[_nl:]+[]:   # Lampen über die Naht hinweg für die Lichtberechnung
    m=(n['a'][0]+n['b'][0])/2
    if abs(m)>H2-9: d=-math.copysign(RC,m); NEONL.append({**n,'a':[round(n['a'][0]+d,2),*n['a'][1:]],'b':[round(n['b'][0]+d,2),*n['b'][1:]]})
Zn('Kuppel')
for a in range(0,360,45): lampe(KC[0]+13.6*math.cos(math.radians(a+20)),RY+2.6,KC[2]+13.6*math.sin(math.radians(a+20)),36,WARM)
lampe(KC[0],RY+9.5,KC[2],160,WARM)
Zn('Feld')
for x,z in((-60.,-18.),(-22.,-56.),(-60.,18.),(-22.,56.),(60.,-18.),(22.,-56.),(60.,56.),(22.,18.),(-60.,-56.),(60.,-56.),(-60.,56.)): lampe(x,3.2,z,55,ORA)
# ---------- Requisiten
def reihe(n,P,y,s=1.,a=None):
    for x,z in P: pr(n,x,y,z,R(360) if a is None else a,s*float(rng.uniform(.92,1.08)))
Zn('Fracht'); reihe('mcrate',[(-24.6,-6.4) if False else (-22.,8.),(-30.4,14.8),(-56.8,14.8),(-55.4,15.2)],0,1.3); reihe('regals',[(-24.,-15.4),(-26.4,-15.4)],0,.118,0); reihe('kiste2',[(-37.,13.8),(-35.8,14.4),(-47.6,14.8)],0,1.4); reihe('kiste3',[(-43.6,14.6),(-22.2,-8.)],0,1.4); reihe('tank',[(-57.2,-11.6),(-56.4,-11.4)],0,1.2); reihe('jerry',[(-31.4,-15.),(-32.2,-14.8)],0,1.2); reihe('mcrate',[(-49.,-14.9),(-26.,-15.)],GY,1.25)
Zn('Hangar'); reihe('gen',[(50.,-14.6)],0,1.2,0); reihe('jerry',[(23.8,-10.6),(24.2,-11.2),(23.8,12.)],0,1.2); reihe('tank',[(50.6,14.6),(49.6,14.8)],0,1.3); reihe('kiste2',[(23.6,-11.8) if False else (21.8,4.6 if False else 9.),(21.6,-9.)],0,1.4); reihe('ball',[(28.,8.)],0,1.3); reihe('pbox',[(51.6,-13.4)],1.,1.2,270)
Zn('Labor'); reihe('hocker',[(-5.6,-29.),(-2.,-28.9),(1.6,-36.6),(-4.6,-36.7)],0,1.); reihe('topf2',[(-17.2,-21.6),(17.,-21.6)],0,1.6); reihe('topf1',[(8.,-53.4)],0,1.4); reihe('trash',[(-17.2,-47.6)],0,1.1); reihe('pcrate',[(16.8,-33.),(16.6,-34.)],0,1.4); reihe('hocker',[(10.,-51.),(13.,-51.2)],GY,1.); reihe('topf4',[(-16.8,-39.4),(17.,-39.4)],GY,1.5); reihe('entekl',[(13.6,-52.7)],GY+.7,2.4)
Zn('Prom'); reihe('pachira',[(-17.,42.4),(17.,43.),(-5.4,24.),(2.8,24.) if False else (7.5,24.)],0,1.5); reihe('stuhl',[(-10.4,45.4),(-6.,48.6),(-2.6,48.),(.8,51.2)],0,1.05); reihe('hocker',[(-14.6,51.9),(-12.4,51.9),(-10.,51.9),(8.4,51.9),(11.,51.9),(13.6,51.9)],0,1.); reihe('topf1',[(-3.,24.),(1.,24.),(-9.2,38.)],.55,1.2); reihe('sofa',[(-14.6,52.6)],GY,1.2,180); reihe('ctisch',[(-14.6,50.6)],GY,1.2); reihe('topf4',[(-17.2,53.2),(17.2,53.2),(17.2,42.)],GY,1.6); reihe('uke',[(-12.8,53.4)],GY,1.4); reihe('kaffee',[(12.6,46.4)],GY,1.1,200); reihe('trash',[(17.2,46.8)],0,1.1)
Zn('Keller'); reihe('ubox',[(-17.2,-31.),(-17.2,-33.)],BY,1.4,90); reihe('gen',[(18.,-26.4)],BY,1.2); reihe('tank',[(53.2,-47.6),(53.,-48.6),(-10.,-20.)],BY,1.3); reihe('pcrate',[(-13.4,-52.8),(-12.4,-53.2),(52.8,-36.)],BY,1.4); reihe('ext',[(-.2,-18.3)],BY+.9,1.4,180); reihe('duct',[(30.,-21.) if False else (44.,-52.6)],BY,1.6,90); reihe('mcrate',[(44.6,-52.8) if False else (20.4,-52.9)],BY,1.2); reihe('koffer',[(-16.8,-47.4)],BY,1.4)
Zn('Kuppel')
for n,x,z,s,a in(('baumj',-14.2,25.4 if False else 28.,2.3,40),('baumj',13.6,46.6,2.2,200),('baumi',13.4,40.6 if False else 24.8+1.6,1.25,110),('baumi',-13.6 if False else -11.6,48.6,1.15,10),('baums',1.8,50.8 if False else 25.0,.9,70),('baums',9.6,48.4,.9,160)): pr(n,x,RY,z,a,s)
for i in range(46):
    a=rng.uniform(0,2*math.pi); d=rng.uniform(13.2,15.6); x,z=KC[0]+d*math.cos(a),KC[2]+d*math.sin(a)
    if 35.<z<39.8 or abs(x)<2.4 and z<24 or any(h[0]-1.<x<h[1]+1. and h[2]-1.<z<h[3]+1. for h in(KL,KP,(-6.8,-2.6,22.,52.6),(3.,8.,25.,27.),(3.,5.4,45.6,51.),(11.4,13.8,27.6,34.4))): continue
    pr(['busch2','busch4','topf2','fels7','fels9'][i%5],x,RY+(.02 if i%5<3 else .1),z,R(360),float(rng.uniform(.8,1.3))*(1. if i%5!=2 else 1.5))
for x,z in((4.3,47.2),(4.3,48.6),(4.3,50.),(12.6,29.2),(12.6,31.),(12.6,32.8),(4.4,26.),(6.4,26.)): pr(['busch4','topf4','busch2'][R(3)],x,RY+.6,z,R(360),.9)
reihe('zwerg',[(-12.4,46.8),(11.2,49.6)],RY,1.7); reihe('liege',[(12.8,41.6),(-14.,41.)],RY,1.2)
Zn('Ring'); pr('sofa',-28.6,FR,-7.9,0,1.25); pr('ctisch',-28.6,FR,-5.6,0,1.2); pr('stuhl',-25.4,FR,-6.8,250,1.1); pr('topf4',-23.4,FR,-8.4,20,1.7); pr('pachira',-36.,FR,-8.2,90,1.4) if False else pr('uhr',-31.4,FR+2.2,-8.94,0,1.6); pr('kissen',-34.6,FR+.55,-8.2,30,1.3); pr('topf1',12.,FR+.62,8.3,0,1.4); [pr(['busch2','busch4','topf2'][i%3],13.2+i*1.5,FR+.62,8.3,R(360),.9 if i%3<2 else 1.4) for i in range(6)]; [pr('hocker',x,FR,4.6,R(360),1.) for x in(-45.2,-43.6,-42.)]; pr('topf2',-36.,FR,8.2,0,1.6); pr('ball',36.2,FR,-6.,0,1.3); pr('ball',44.6,FR,-8.,0,1.3); pr('trash',-39.,FR,8.3,0,1.1); pr('liege',19.6,FR,6.,200,1.2); pr('kaffee',-37.8 if False else -36.4,FR,6.8 if False else 6.4,150,.01) if False else None
Zn('Feld'); reihe('mcrate',[(-60.8,-20.),(-24.,-54.),(59.6,20.4),(24.4,56.4)],0,1.3); reihe('aircon',[(-56.,-17.6),(23.,17.6) if False else (30.,17.7)],0,1.4,0); reihe('tank',[(60.4,-36.),(60.6,-37.2),(-19.6,25.)],0,1.3); reihe('ubox',[(-60.8,5.),(19.6,-46.)],0,1.4,90)
Zn('Dach'); reihe('aircon',[(-24.,14.4),(-22.4,14.4),(50.,-14.),(14.6,-23.4),(-16.,18.) if False else (24.4,-12.)],RY,1.5); reihe('ubox',[(-15.6,18.6),(18.6,-8.)],AR,1.4)
Zn('Turm'); reihe('mcrate',[(18.4,-17.4),(19.6,-16.8)],TY,1.2)
