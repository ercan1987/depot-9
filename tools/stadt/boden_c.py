LOCH=unary_union([affinity.scale(sg.Point(0,0).buffer(1),1,1)]) if False else unary_union(LOECHER)
# Fahrbahnen, Markierungen, Gehwege mit Bordstein, Hinterhöfe, Ufer
Sb=lambda g:g.intersection(INSEL)
ALLES=INSEL.difference(unary_union([b['gw'] for b in BL if b['v']!='ufer']))
def kacheln(g,y,lay,sc,st=64.,**k):   # große Flächen in Stücke schneiden (Kachelgrenzen, Genauigkeit)
    x0,z0,x1,z1=g.bounds
    for i in range(int(x0//st),int(x1//st)+1):
        for j in range(int(z0//st),int(z1//st)+1):
            q=g.intersection(sg.box(i*st,j*st,(i+1)*st,(j+1)*st))
            if not q.is_empty: M.poly(q,y,lay,sc,**k)
strb=INSEL.difference(unary_union([b['gw'] for b in BL])).buffer(.004); kacheln(strb,0.,'asphalt',8.,solid='asphalt')
ufer=[b for b in BL if b['v']=='ufer']
for b in BL:
    g=b['gw']; b['stein']=g
    if b['v']=='park': continue
    k=.30; inn=g.buffer(-k); kacheln(g.difference(inn),GY,'granit',3.); 
    hof=unary_union([h['p'] for h in P_.HAUS if g.contains(h['p'].representative_point())]) if b['v']!='ufer' and not b['s'] else None
    kacheln((inn.difference(hof) if hof is not None and not hof.is_empty else inn).difference(LOCH),GY,'gehweg' if b['v']!='ufer' else 'pflaster',6. if b['v']!='ufer' else 5.)
    for ring in [g.exterior,*g.interiors]:
        q=np.array(ring.coords)
        if b['v']=='ufer' and ring is g.exterior: continue   # Kaimauer kommt extra
        for a,c in zip(q[:-1],q[1:]):
            if np.linalg.norm(c-a)<.02: continue
            n=aussen(a,c,g); leer(a,c,0.,GY,'granit',n,3.)
        for i in range(0,len(q)-1,40): M.rail('Bordstein',[(p[0],GY+.02,p[1]) for p in q[i:i+41]],'ledge')
# Kaimauer und Wasserkante
Q=np.array(INSEL.exterior.coords); WAS=-2.6
for a,c in zip(Q[:-1],Q[1:]): n=aussen(a,c,INSEL); leer(a,c,WAS-6,GY,'beton',n,5.)
DURCH=unary_union([sg.box(450,20.6,454,35.4),sg.box(450,-59.7,454,-54.3)])   # offene Stellen an Seebrücke und Anleger
RING=INSEL.difference(INSEL.buffer(-.7)).difference(DURCH)
for g_ in getattr(RING,'geoms',[RING]):
    M.poly(g_,GY+.55,'granit',3.)
    for ring in [g_.exterior,*g_.interiors]:
        Q=np.array(ring.coords)
        for a,c in zip(Q[:-1],Q[1:]): n=aussen(a,c,g_); leer(a,c,GY,GY+.55,'granit',n,3.)
kl=sg.LineString(INSEL.buffer(-.35).exterior.coords).difference(DURCH)
for l_ in getattr(kl,'geoms',[kl]):
    Q=np.array(l_.coords); [M.rail('Kaimauer',[(p[0],GY+.57,p[1]) for p in Q[i:i+13]],'ledge') for i in range(0,len(Q)-1,12)]
# Markierungen: Mittellinien, Spuren, Haltelinien, Zebrastreifen
def strich(a,b,w,lay,y=.012): a,b=np.array(a,float),np.array(b,float); u=(b-a)/np.linalg.norm(b-a); n=np.array([-u[1],u[0]])*w/2; q=[a-n,b-n,b+n,a+n]; M.quad(*[(p[0],y,p[1]) for p in q],lay,n=(0,1,0),sc=3.,solid=None)
kreuz=[(x,z) for x in AV for z in ST if STR.contains(sg.Point(x,z)) and not PARK.contains(sg.Point(x,z))]; KRZ=set(kreuz); BRWB=BRW.buffer(BB/2+3.)
def frei_(a,b): return not sg.LineString([a,b]).intersects(BRWB)
for x in AV:
    for z0,z1 in zip(ST[:-1],ST[1:]):
        a,b=z0+SB/2+5.2,z1-SB/2-5.2
        if not STR.contains(sg.Point(x,(z0+z1)/2)): continue
        for s in(-.14,.14): frei_((x,a),(x,b)) and strich((x+s,a),(x+s,b),.12,'gelb')
        for o in(-AB/4,AB/4):
            z=a+1
            while z<b-2: frei_((x+o,z),(x+o,z+2.4)) and strich((x+o,z),(x+o,z+2.4),.12,'farbe'); z+=6.
for z in ST:
    for x0,x1 in zip(AV[:-1],AV[1:]):
        a,b=x0+AB/2+5.2,x1-AB/2-5.2
        if not STR.contains(sg.Point((x0+x1)/2,z)): continue
        x=a+1
        while x<b-2: frei_((x,z),(x+2.4,z)) and strich((x,z),(x+2.4,z),.12,'gelb'); x+=5.
for x,z in kreuz:
    for s in(-1,1):
        if (x,z+0) and STR.contains(sg.Point(x,z+s*(SB/2+6))) and frei_((x-8,z+s*(SB/2+2)),(x+8,z+s*(SB/2+2))):
            for k in np.arange(-AB/2+.8,AB/2-.3,1.1): strich((x+k,z+s*(SB/2+.7)),(x+k,z+s*(SB/2+3.7)),.5,'farbe')
            strich((x+(0 if s>0 else -AB/2),z+s*(SB/2+4.6)),(x+(AB/2 if s>0 else 0),z+s*(SB/2+4.6)),.35,'farbe')
        if STR.contains(sg.Point(x+s*(AB/2+6),z)) and frei_((x+s*(AB/2+2),z-5),(x+s*(AB/2+2),z+5)):
            for k in np.arange(-SB/2+.8,SB/2-.3,1.1): strich((x+s*(AB/2+.7),z+k),(x+s*(AB/2+3.7),z+k),.5,'farbe')
            strich((x+s*(AB/2+4.6),z+(-SB/2 if s>0 else 0)),(x+s*(AB/2+4.6),z+(0 if s>0 else SB/2)),.35,'farbe')
u=np.array([240.,300.])/math.hypot(240,300); l=BRW.length; t=4.
while t<l-4:   # Breitweg
    p=np.array([60.,-60.])+u*t; q=p+u*2.6
    if not any(math.hypot(p[0]-x,p[1]-z)<17 for x,z in kreuz) and STR.contains(sg.Point(*p)): strich(p,q,.14,'gelb')
    t+=5.5
