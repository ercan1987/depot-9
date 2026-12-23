# Propellerflugzeug, Gepäckzug, Kofferbahn, Karussell, Ringe, Fallschirm und Fundstücke des Flughafens (z oben, +y = Fahrtrichtung)
src=open('/home/claude/park/rides_p.py').read(); a=src.index("# ---------------- Riesenrad"); exec(src[:a])
wei=mat('Weiss',(.90,.90,.88),.3); dunk=mat('Dunkel',(.05,.05,.06),.4); glasm=mat('Scheibe',(.10,.17,.22),.08,.2); gummi=mat('Gummi2',(.045,.044,.045),.75); gelb=mat('GelbLack',(.95,.66,.08),.35); rotl=mat('RotLack',(.80,.05,.05),.3); ora=mat('Orange',(.95,.30,.04),.45); blau=mat('BlauLack',(.04,.18,.36),.3); holz=mat('Mahagoni',(.34,.13,.05),.35)
W_,R_,B_,G_,AL,GB,ZB,MK=[T(n,c) for n,c in(('fweiss',(.8,.8,.77)),('frot',(.7,.08,.05)),('fblau',(.03,.2,.36)),('fgrau',(.45,.47,.5)),('alu',(.6,.62,.64)),('gelb',(.9,.6,.08)),('zebra',(.6,.5,.1)),('markise',(.7,.1,.1)))]
def dreh(o,ang,ax='X',c=(0,0,0)): o.data.transform(o.matrix_basis); o.matrix_basis=Matrix.Identity(4); o.data.transform(Matrix.Translation(c)@Matrix.Rotation(ang,4,ax)@Matrix.Translation([-x for x in c])); return o
def lay(pr,m,seg=28,c=(0,0,0),s=2.6,q=(1,1)):   # Drehkörper um y
    A=np.linspace(0,2*math.pi,seg+1); return surf([[(c[0]+r*math.cos(a)*q[0],c[1]+y,c[2]+r*math.sin(a)*q[1]) for y,r in pr] for a in A],m,s=s)
def fix(o):   # Normalen nach außen
    bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); return o
def fluegel(x0,x1,y,z,ch,m,dz=0.,dick=.10,tip=.75):   # Tragfläche von x0 bis x1, y = Vorderkante
    P=[]; 
    for x,k in((x0,1.),((x0+x1)*.5,1.),(x0+(x1-x0)*.93,.97),(x1,tip)):
        t=(x-x0)/(x1-x0); q=[(0,0),(.05,.55),(.25,1.),(.6,.72),(1,.06),(.6,-.25),(.25,-.35),(.05,-.3),(0,0)]; P.append([(x,y-ch*(1-k)*.4-ch*k*u,z+dz*t+dick*v*(1 if k>.9 else .5)) for u,v in q])
    o=surf(P,m,s=2.2); fix(o); e=surf([[P[-1][i],P[-1][8-i]] for i in range(5)],m,s=2.2); return [o,e,two(e)]
# --- Doppeldecker „Hummel“: Räder auf z=0, Spannweite 6,8 m
P=[]; ZF=1.42; FU=[(2.05,.30),(2.0,.46),(1.7,.56),(1.0,.60),(.1,.58),(-.9,.50),(-2.2,.31),(-3.3,.14),(-3.45,.0)]
P.append(fix(lay(FU,R_,26,(0,0,ZF),2.4,(.92,1.08)))); P.append(fix(lay([(2.12,.0),(2.10,.24),(2.03,.42),(1.80,.575)],W_,26,(0,0,ZF),2.4,(.93,1.09)))); P.append(lay([(1.05,.612),(.93,.612)],wei,26,(0,0,ZF),2.4,(.93,1.09)))
for a in np.linspace(0,2*math.pi,8)[:-1]: P.append(rod((.33*math.cos(a),1.98,ZF+.36*math.sin(a)),(.47*math.cos(a),1.74,ZF+.52*math.sin(a)),.075,dunk,8))
for s in(-1,1):
    P+=fluegel(s*.35,s*3.25,1.05,1.12,1.10,R_,.12); P+=fluegel(s*0.,s*3.45,1.45,2.56,1.18,R_,.06)
    P+=[rod((s*2.5,1.0,1.26),(s*2.6,1.25,2.60),.035,wei,8),rod((s*2.5,.28,1.24),(s*2.6,.55,2.60),.035,wei,8),rod((s*.36,1.20,1.93),(s*.5,1.25,2.56),.03,wei,8),rod((s*.36,.70,1.93),(s*.5,.60,2.56),.03,wei,8),rod((s*.55,1.0,1.20),(s*2.58,1.22,2.55),.008,dunk,4),rod((s*2.5,.6,1.24),(s*.52,.9,2.56),.008,dunk,4)]
    P+=[rod((s*.42,1.25,1.0),(s*.78,1.30,.32),.045,wei,8),rod((s*.42,.55,1.0),(s*.78,1.20,.32),.035,wei,8),dreh(cyl(.30,.15,(s*.86,1.25,.30),gummi,'Z',22),math.pi/2,'Y',(s*.86,1.25,.30)),dreh(cyl(.15,.17,(s*.86,1.25,.30),wei,'Z',16),math.pi/2,'Y',(s*.86,1.25,.30)),dreh(sph(.33,(s*.86,1.25,.40),R_,14,(.45,1.25,.55)),0)]
    P+=fluegel(s*.05,s*1.35,-2.55,1.52,.80,W_,.0,.05,.7)+[sph(.055,(s*3.48,.95,2.63),mat('LichtG',(.25,1,.45),.4) if s>0 else mat('LichtP',(1,.3,.1),.4),8)]
    for x0 in(1.35,1.75,2.15): P.append(surf([[(s*x0,1.32,2.672),(s*x0,.42,2.655)],[(s*(x0+.2),1.32,2.675),(s*(x0+.2),.42,2.658)]][::s],wei)); 
fin=[(-2.35,ZF+.25),(-2.75,2.55),(-3.05,2.74),(-3.35,2.70),(-3.55,2.35),(-3.52,ZF+.05)]; o=surf([[(.03,y,z),(.03,-2.95,(ZF+2.0)/2+.3)] for y,z in fin+fin[:1]],W_); P+=[fix(o)]; q=surf([[(-.03,y,z),(-.03,-2.95,(ZF+2.0)/2+.3)] for y,z in fin+fin[:1]],W_); fix(q); q.data.flip_normals() if q.data.polygons[0].normal.x>0 else None; o.data.flip_normals() if o.data.polygons[0].normal.x<0 else None; P.append(q); P+=[surf([[(-.03,a[0],a[1]),(.03,a[0],a[1])] for a in fin],W_)]; P+=[two(P[-1])]; o=box(.07,.34,.7,(0,-3.32,2.0),R_,.01,1); P.append(o)
P+=[rod((0,-3.15,1.3),(0,-3.35,.62),.035,wei,8),dreh(cyl(.09,.07,(0,-3.38,.60),gummi,'Z',14),math.pi/2,'Y',(0,-3.38,.60))]
rk=[(.42*math.cos(a)*.9,-.62+.62*math.sin(a),ZF+.52+.05*math.cos(a)**2*-1) for a in np.linspace(0,2*math.pi,25)]; P.append(surf([[p,(0,-.62,ZF+.585)] for p in rk][::-1],dunk)); P+=[rod(rk[i],rk[i+1],.045,lea,8) for i in range(24)]
P.append(surf([[(x,.14-.35*abs(x)**1.5,ZF+.55-.10*abs(x)),(x*.8,-.04-.25*abs(x)**1.5,ZF+.98-.15*abs(x))] for x in np.linspace(-.40,.40,9)],glasm)); P.append(two(P[-1])); P+=[box(.60,.16,.55,(0,-1.02,ZF+.72),lea,.05,2)]
join(P,'Flieger')
P=[lay([(.30,.0),(.24,.09),(.05,.16),(-.05,.17)],GB,18)]
for s in(-1,1): o=surf([[(s*r,.06*q*(1-r/1.6),w*.5*(1 if q>0 else -1)) for q,w in((1,.18*(1-abs(r-.75)*.7)),(-1,.18*(1-abs(r-.75)*.7)))] for r in np.linspace(.10,1.18,8)],holz); P+=[o,two(o)]; o=surf([[(s*r,.06*q*(1-r/1.6),w*.5*(1 if q>0 else -1)) for q,w in((1,.12),(-1,.12))] for r in(1.0,1.19)],gelb); o.data.transform(Matrix.Translation((0,.006,0))); q=surf([[(s*r,.06*q*(1-r/1.6),w*.5*(1 if q>0 else -1)) for q,w in((1,.12),(-1,.12))] for r in(1.0,1.19)],gelb); q.data.transform(Matrix.Translation((0,-.006,0))); P+=[o,two(o),q,two(q)]
join(P,'Propeller')
# --- Gepäckschlepper: 2,5 m, offener Sitz
P=[box(1.36,2.5,.34,(0,0,.46),GB,.06,2),box(1.36,.95,.42,(0,.74,.82),GB,.08,2),box(1.38,.62,.36,(0,-.90,.78),GB,.05,2),box(1.02,.03,.24,(0,1.225,.84),dunk,.02,1),box(1.40,2.54,.12,(0,0,.30),dunk,.03,1),box(.92,.42,.13,(0,-.42,.74),lea,.04,2),box(.92,.11,.52,(0,-.62,1.04),lea,.04,2),box(1.3,.05,.5,(0,.36,.90),dunk,.02,1)]
for s in(-1,1):
    P+=[sph(.085,(s*.46,1.21,.84),wei,12),sph(.06,(s*.46,1.255,.84),bulb,10),sph(.05,(s*.52,-1.23,.80),mat('LichtP',(1,.3,.1),.4),8),rod((s*.60,-.62,.9),(s*.60,-.62,2.06),.03,dunk,8),rod((s*.60,.34,1.02),(s*.60,.22,2.06),.03,dunk,8)]
    for y in(-.78,.80): P+=[dreh(cyl(.29,.20,(s*.62,y,.29),gummi,'Z',22),math.pi/2,'Y',(s*.62,y,.29)),dreh(cyl(.14,.22,(s*.62,y,.29),wei,'Z',14),math.pi/2,'Y',(s*.62,y,.29))]
P+=[box(1.36,1.12,.06,(0,-.20,2.08),MK,.02,1),laz([(.0,.10),(.07,.09),(.085,.0)],bulb,14,c=(.0,-.30,2.12)),rod((0,.36,1.08),(0,.10,1.22),.025,dunk,8)]; q=ringz(.17,.018,(0,0,0),dunk,22,8); dreh(q,.95,'X'); q.data.transform(Matrix.Translation((0,.08,1.24))); P.append(q)
P+=[surf([[(-.66,y,z),(.66,y,z)] for y,z in((.335,1.06),(.335,.72))],ZB,s=1.)]; P.append(two(P[-1])); P.append(rod((0,-1.24,.42),(0,-1.44,.42),.04,dunk,8)); join(P,'Zugmaschine')
# --- Kofferkarren (Mitte = Ursprung, Kupplung ±1.25)
P=[box(1.30,2.1,.10,(0,0,.44),AL,.02,1),box(1.34,2.14,.06,(0,0,.37),dunk,.02,1),rod((0,1.05,.40),(0,1.42,.42),.035,dunk,8),ringz(.06,.02,(0,1.45,.42),dunk,14,6)]
for s in(-1,1):
    for y in(-.68,.68): P+=[dreh(cyl(.19,.12,(s*.54,y,.19),gummi,'Z',18),math.pi/2,'Y',(s*.54,y,.19)),dreh(cyl(.09,.13,(s*.54,y,.19),wei,'Z',12),math.pi/2,'Y',(s*.54,y,.19))]
    for z in(.62,.84): P.append(rod((s*.62,-1.0,z),(s*.62,1.0,z),.018,gelb,6))
    for y in(-1.,1.): P.append(rod((s*.62,y,.48),(s*.62,y,.86),.022,gelb,6))
join(P,'Karren')
# --- Koffer: 1.5 breit, .5 tief, 1.0 hoch, stehend; Aufkleber
stk=[mat('Aufkleber%d'%i,c,.4) for i,c in enumerate(((.95,.78,.15),(.92,.90,.84),(.85,.12,.10),(.10,.45,.50)))]
def koffer(n,m,w=1.5,d=.52,h=1.0,sd=1,ret=False):
    r=random.Random(sd); P=[box(w,d,h,(0,0,h/2+.06),m,.10,3)]
    for x in np.linspace(-w*.36,w*.36,6): P.append(box(.07,d+.03,h*.88,(x,0,h/2+.06),m,.02,1))
    P+=[box(w+.012,.03,h+.012,(0,0,h/2+.06),chrom,.01,1),rod((-.20,0,h+.13),(.20,0,h+.13),.035,dunk,8),rod((-.20,0,h+.05),(-.20,0,h+.13),.03,dunk,8),rod((.20,0,h+.05),(.20,0,h+.13),.03,dunk,8)]
    for sx in(-1,1):
        for sy in(-1,1): P.append(cyl(.06,.05,(sx*w*.4,sy*d*.36,.055),gummi,'X',12)); P.append(sph(.07,(sx*(w/2-.06),sy*(d/2-.05),h+.02),chrom,8))
    for s in(-1,1):
        for k in range(3): u,v=r.uniform(-w*.32,w*.32),r.uniform(.28,h*.85); o=cyl(r.uniform(.09,.15),.012,(u,s*(d/2+.020),v),stk[r.randrange(4)],'Y',18) if r.random()<.6 else box(r.uniform(.2,.34),.012,.16,(u,s*(d/2+.020),v),stk[r.randrange(4)],.0,1,(0,r.uniform(-.4,.4),0)); P.append(o)
    if ret: return P
    join(P,n)
KM=[R_,B_,GB,T('gruenk',(.10,.36,.22))]; KM[3]=mat('KofferGruen',(.06,.30,.20),.4)
for i,m in enumerate(KM): koffer('Koffer_%d'%(i+1),m,[1.5,1.3,1.6,1.4][i],.52,[1.0,1.15,.9,1.05][i],i+3)
# --- Kofferbahn: vorn ein aufgeklappter Riesenkoffer als Wagen, dahinter geschlossene Koffer (Schienenhöhe z=0)
def fahrwerk(L=1.05):
    P=[box(1.0,2*L,.08,(0,0,.16),G_,.02,1)]
    for s in(-1,1):
        for y in(-.75,.75): P+=[dreh(cyl(.13,.07,(s*.55,y,.10),gummi,'Z',14),math.pi/2,'Y',(s*.55,y,.10)),box(.10,.30,.16,(s*.60,y,.06),G_,.01,1)]
    return P
P=fahrwerk(); wn=lambda y,k=1.: .70*k*(1-max(0,(abs(y)-.95)/.40)**2*.35); Y=np.linspace(-1.2,1.2,15)
for s in(-1,1): o=surf([[(s*wn(y)*k,y,z) for k,z in((.90,.20),(1.0,.30),(1.0,.62),(.93,.66),(.90,.62),(.90,.26))] for y in Y],R_,s=2.); P+=[o,two(o)]
for s in(-1,1): o=surf([[(x,s*q,z) for q,z in((1.12,.20),(1.2,.30),(1.2,.62),(1.13,.66),(1.10,.62),(1.10,.26))] for x in np.linspace(-.62,.62,7)],R_,s=2.); P+=[o,two(o)]
P+=[box(1.24,2.2,.06,(0,0,.25),lea,.02,1)]+[rod((s*wn(a)*.965,a,.665),(s*wn(b)*.965,b,.665),.02,chrom,6) for s in(-1,1) for a,b in zip(Y[:-1],Y[1:])]+[rod((-.62,s*1.165,.665),(.62,s*1.165,.665),.02,chrom,6) for s in(-1,1)]
de=box(1.40,.24,1.05,(0,-1.36,1.16),R_,.09,3); dreh(de,1.22,'X',(0,-1.25,.66)); P.append(de); q=box(1.22,.04,.88,(0,-1.225,1.18),lea,.02,1); dreh(q,1.22,'X',(0,-1.25,.66)); P.append(q)
for x in(-.42,-.14,.14,.42): o=box(.07,.27,1.0,(x,-1.36,1.16),R_,.02,1); dreh(o,1.22,'X',(0,-1.25,.66)); P.append(o)
for i,(u,v) in enumerate(((-.38,1.45),(.30,1.30),(-.05,.95),(.45,.88))): o=cyl(.13 if i%2 else .16,.012,(u,-1.492,v),stk[i],'Y',20); dreh(o,1.22,'X',(0,-1.25,.66)); P.append(o)
P+=[box(1.08,.42,.13,(0,-.50,.34),stoff,.05,2),box(.5,.3,.16,(.30,.95,.36),mat('Hemd',(.12,.5,.55),.8),.05,2),box(.42,.28,.12,(-.34,.92,.34),mat('Socke',(.9,.45,.1),.8),.05,2),rod((-.55,.44,.62),(.55,.44,.62),.032,dunk,8),rod((-.55,.44,.30),(-.55,.44,.62),.025,chrom,7),rod((.55,.44,.30),(.55,.44,.62),.025,chrom,7),rod((-.2,1.25,.50),(.2,1.25,.50),.04,dunk,8),sph(.07,(-.45,1.22,.45),bulb,10),sph(.07,(.45,1.22,.45),bulb,10)]
join(P,'Bahn_1')
for n,sd,ms in(('Bahn_2',21,(B_,GB)),('Bahn_3',31,(KM[3],R_))):
    P=fahrwerk(); 
    for k,(m,w,d,h,z,a) in enumerate(((ms[0],1.9,.95,.46,.20,math.pi/2),(ms[1],1.2,.75,.34,.70,math.pi/2+.2))):
        o=box(d,w,h,(0,0,z+h/2),m,.08,3); dreh(o,a-math.pi/2,'Z'); P.append(o); o=box(d+.012,.03,h+.012,(0,.0,z+h/2),chrom,.01,1); dreh(o,a-math.pi/2,'Z'); P.append(o)
        for x in(-.3,.3): o=box(d+.02,.06,h+.02,(0,x*w,z+h/2),lea,.01,1); dreh(o,a-math.pi/2,'Z'); P.append(o)
        for j in range(4): u,v=random.uniform(-d*.32,d*.32),random.uniform(-w*.36,w*.36); o=cyl(random.uniform(.08,.14),.012,(u,v,z+h+.006),stk[j],'Z',18); dreh(o,a-math.pi/2,'Z'); P.append(o)
    join(P,n)
# --- Gepäckkarussell: überlappende Gummiplatten, Stahlkegel in der Mitte
P=[]; n=36
for i in range(n):
    a0,a1=2*math.pi*i/n,2*math.pi*(i+1)/n; q=[[(r*math.cos(a),r*math.sin(a),z) for a in(a0,(a0+a1)/2,a1+.02)] for r,z in((1.0,.0),(2.6,.0),(4.26,.0))]; q=np.array(q); q[:,0,2]+=.012; o=surf(q[::-1] if False else q,gummi if i%6 else GB,s=1.); P.append(o)
    if o.data.polygons[0].normal.z<0: o.data.flip_normals()
P+=[laz([(1.35,-.01),(1.05,.35),(.62,.62),(.58,.62)],AL,36),laz([(4.27,-.05),(4.27,.0),(4.20,.02)],AL,48)]; fix(P[-2]); join(P,'Karussell')
# --- Ring fürs Flugrennen (steht in der x/z-Ebene, Flugrichtung y), Radius 4
P=[]; n=16
for i in range(n):
    A=np.linspace(2*math.pi*i/n,2*math.pi*(i+1)/n,4); q=[[((4.+.20*math.cos(b))*math.cos(a),.20*math.sin(b),(4.+.20*math.cos(b))*math.sin(a)) for b in np.linspace(0,2*math.pi,9)] for a in A]; P.append(fix(surf(q,rotl if i%2 else wei))); P[-1].data.flip_normals() if False else None
    P.append(sph(.13,(3.72*math.cos(A[0]),0,3.72*math.sin(A[0])),bulb,8))
join(P,'Ring')
P=[laz([(.0,.74),(.035,.74),(.05,.70),(.19,.05),(.19,.04)],ora,20),laz([(.088,.545),(.128,.36)],wei,20),laz([(.151,.255),(.175,.14)],wei,20),box(.46,.46,.045,(0,0,.022),ora,.02,1)]
for o in P[:3]: fix(o)
for o in P[1:3]: o.data.transform(Matrix.Scale(1.02,4))
o=join(P,'Pylone'); o=[q for q in out if q.name=='Pylone'][0]; o.data.transform(Matrix.Scale(1.25,4))
# --- Fallschirm: 14 Bahnen, Leinen laufen zu den Schultern (Ursprung = Füße)
P=[]; n=14; RB,HB=2.5,1.25
for i in range(n):
    A=np.linspace(2*math.pi*i/n,2*math.pi*(i+1)/n,5); q=[[(RB*math.sin(t)*math.cos(a)*(1+.035*math.sin(math.pi*j/4)),RB*math.sin(t)*math.sin(a)*(1+.035*math.sin(math.pi*j/4)),4.5+HB*math.cos(t)+.10*math.sin(math.pi*j/4)*math.sin(t)) for j,a in enumerate(A)] for t in np.linspace(.10,1.62,8)]; o=surf(q,[rotl,wei,gelb][i%3 if i<12 else i-12] if False else (rotl if i%2 else wei)); P+=[o,two(o)]
    a=A[0]; P.append(rod((RB*.998*math.cos(a),RB*.998*math.sin(a),4.44),(.20*(1 if math.cos(a)>0 else -1),0,1.46),.006,stoff,3))
join(P,'Fallschirm')
# --- Triebwerksrad, Radar, Windsack
P=[]; 
for i in range(20): a=2*math.pi*i/20; o=surf([[(r*math.cos(a)+w*math.sin(a)*-.13*(r/1.)*q,-.05*q*w-0.,r*math.sin(a)+w*math.cos(a)*.13*(r/1.)*q) for w in(-1,1)] for r,q in((.30,1.),(.80,1.),(1.42,.9))],G_,s=1.4); P+=[o,two(o)]
P+=[fix(lay([(.52,.0),(.45,.10),(.20,.27),(.0,.36),(-.1,.36)],dunk,22))]; sp=[((.05+.29*t)*math.cos(t*7),.53-.52*t**1.5+.0,(.05+.29*t)*math.sin(t*7)) for t in np.linspace(0,1,18)]; P+=[rod(sp[i],sp[i+1],.022,wei,5) for i in range(17)]; join(P,'Fan')
P=[box(4.6,.30,.62,(0,.35,.55),R_,.05,2),box(4.5,.06,.52,(0,.52,.55),wei,.02,1),box(.3,.6,.3,(0,.0,.45),dunk,.03,1),cyl(.14,.6,(0,0,.15),dunk,'Z',12)]; join(P,'Radar')
P=[rod((0,0,-4.),(0,0,.25),.05,wei,8)]; 
for i in range(5): t=i/5; q=lambda t:.36-.17*t; o=lay([(.15+2.2*t,q(t)),(.15+2.2*(t+.2),q(t+.2))],ora if i%2==0 else wei,16); P+=[o,two(o)]
join(P,'Windsack')
# --- ferner Linienjet (nur am Himmel)
P=[fix(lay([(18,.0),(17,1.),(14,1.9),(-10,1.9),(-18,.5),(-19,.0)],W_,14))]
for s in(-1,1):
    o=surf([[(s*1.5,4,-.6),(s*1.5,-3,-.6)],[(s*17,-6,.4),(s*17,-8.5,.4)]],G_); P+=[o,two(o)]; o=surf([[(s*.5,-13.5,.6),(s*.5,-17,.6)],[(s*6,-17,.9),(s*6,-18.6,.9)]],G_); P+=[o,two(o),fix(lay([(2.,.9),(-2.,.7)],R_,10,(s*6,0,-1.6)))]
o=surf([[(0,-12.5,1.5),(0,-17.6,1.2)],[(0,-17,7),(0,-19,7)]],R_); P+=[o,two(o)]; join(P,'Jet')
P=[box(1.0,.30,.02,(0,0,-.01),dunk,0,1)]+[box(1.0,.03,.006,(0,y,.002),G_,0,1) for y in(-.12,0,.12)]; join(P,'Band')
# --- Fundstücke: Reisepass, Goldflieger, Tomatensaft
pe=mat('PassRot',(.42,.03,.05),.45); pap=mat('Papier',(.93,.87,.70),.8)
P=[box(.46,.030,.62,(0,.030,0),pe,.02,2),box(.46,.030,.62,(0,-.030,0),pe,.02,2),box(.43,.034,.59,(.005,0,0),pap,.0,1),box(.03,.075,.62,(-.225,0,0),pe,.012,2)]
for s in(-1,1): q=ringz(.105,.011,(0,0,0),gold,28,6); dreh(q,math.pi/2,'X'); q.data.transform(Matrix.Translation((0,s*.047,.03))); P.append(q); P+=[box(.24,.006,.030,(0,s*.047,.235),gold,.0,1),box(.18,.006,.022,(0,s*.047,.19),gold,.0,1),box(.13,.006,.055,(0,s*.047,-.21),gold,.01,1)]+[box(.18,.007,.026,(0,s*.047,.035),gold,.0,1),box(.022,.007,.17,(0,s*.047,.03),gold,.0,1),box(.09,.007,.02,(0,s*.047,-.025),gold,.0,1)]
join(P,'Pass')
P=[sph(.10,(0,0,0),gold,18,(.85,3.2,.9))]
for s in(-1,1): o=surf([[(s*.05,.10,-.01),(s*.05,-.12,-.01)],[(s*.40,-.10,.05),(s*.40,-.20,.05)]],gold); P+=[o,two(o)]; o.data.transform(Matrix.Translation((0,0,.012))); q=surf([[(s*.05,.10,-.02),(s*.05,-.12,-.02)],[(s*.40,-.10,.04),(s*.40,-.20,.04)]],gold); P+=[q,two(q)]; o=surf([[(s*.02,-.22,.02),(s*.02,-.30,.02)],[(s*.15,-.29,.04),(s*.15,-.33,.04)]],gold); P+=[o,two(o),fix(lay([(.10,.0),(.09,.035),(-.02,.03),(-.03,.0)],gold,12,(s*.17,.02,-.03)))]
q=[(-.17,.06),(-.28,.24),(-.33,.24),(-.31,.03)]; o=surf([[(.008,a,b),(.008,-.27,.12)] for a,b in q+q[:1]],gold); P+=[o,two(o)]
P+=[ringz(.12,.018,(0,0,-.40),gold,24,6),rod((0,0,-.40),(0,0,-.08),.018,gold,8)]
for o in P[:-2]: dreh(o,.35,'X'); dreh(o,.9,'Z')
join(P,'Goldflieger')
tom=mat('Tomate',(.72,.055,.02),.18); eis=mat('Glasrand',(.80,.90,.92),.05); sel=mat('Sellerie',(.35,.62,.16),.5); zit=mat('Zitrone',(.98,.85,.15),.4)
P=[laz([(.0,-.26),(.125,-.26),(.15,.17),(.0,.17)],tom,28),laz([(.0,-.30),(.14,-.30),(.142,-.262)],eis,28),laz([(.153,.17),(.162,.29),(.150,.29),(.142,.17)],eis,28),rod((.05,.02,.10),(.10,.05,.50),.018,wei,8),rod((-.05,.0,.10),(-.10,-.03,.46),.032,sel,8),sph(.075,(-.12,-.035,.50),sel,10,(1,.6,1.1))]; q=cyl(.10,.028,(.155,-.02,.27),zit,'Y',20); P.append(q)
for o in P[:3]: fix(o)
join(P,'Saft')
o=poly([(0,.30),(.26,.02),(.11,.02),(.11,-.26),(-.11,-.26),(-.11,.02),(-.26,.02)],.07,mat('LichtP',(1,.5,.1),.4)); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.2 else None; join([o],'Pfeil')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'JETLAG'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Flieger':(-6,-4,0),'Propeller':(-6,-1.8,1.42),'Zugmaschine':(-1.2,-6,0),'Karren':(1.4,-6.6,0),'Koffer_1':(1.4,-6.6,.5),'Koffer_2':(3.8,-7,0),'Koffer_3':(5.4,-7,0),'Bahn_1':(-3.6,-9,0),'Bahn_2':(-1.6,-10.2,0),'Karussell':(7,2,.1),'Ring':(-9,8,4.3),'Pylone':(.5,-10.6,0),'Fallschirm':(2.2,4,.5),'Fan':(6,-5,3.2),'Radar':(8.5,-2,2.4),'Windsack':(-1.5,1,5),'Pass':(1.4,-12,1.2),'Goldflieger':(2.4,-12,1.2),'Saft':(3.3,-12,1.2),'Letter_J':(4.3,-12,1.3),'Pfeil':(5.2,-12,1.2)}
rz={'Flieger':2.5,'Propeller':2.5,'Zugmaschine':2.6,'Bahn_1':2.5,'Bahn_2':2.7,'Radar':2.8,'Fan':2.8,'Windsack':1.,'Karren':.5,'Koffer_1':.6}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,rz.get(o.name,.4))
    else: o.hide_render=True
for m,n in(('fweiss','fx_weiss'),('frot','fx_rot'),('fblau','fx_blau'),('fgrau','fx_grau'),('alu','fx_alu'),('gelb','px_gelb'),('zebra','hx_zebra'),('markise','px_markise')):
    m=bpy.data.materials.get('T_'+m); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-20,4.4)").replace("c.data.lens=27","c.data.lens=30"))
