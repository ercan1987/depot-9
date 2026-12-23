# Schlepper, Laufkatze, Lasten, Möwe, Radar und Sammelobjekte des Hafens (z oben, +y = Fahrtrichtung)
src=open('/home/claude/park/rides_p.py').read(); a=src.index("# ---------------- Riesenrad"); exec(src[:a])
wei=mat('Weiss',(.90,.90,.88),.3); dunk=mat('Dunkel',(.05,.05,.06),.4); glasm=mat('Scheibe',(.10,.17,.22),.08,.2); gummi=mat('Gummi2',(.045,.044,.045),.75); gelb=mat('GelbLack',(.95,.66,.08),.35); seilm=mat('Tau',(.62,.50,.32),.9); rotl=mat('RotLack',(.80,.05,.05),.3)
TR,TW_,TO,TU_,TK,TZ_,TS=[T(n,c) for n,c in(('rumpf',(.05,.155,.33)),('dweiss',(.8,.8,.76)),('orange',(.86,.23,.03)),('unter',(.40,.055,.035)),('kran',(.9,.62,.05)),('zebra',(.6,.5,.1)),('steg',(.45,.3,.2)))]
# --- Schlepper „Moppel“: 8,6 m, Wasserlinie z=0
hw=lambda y:1.62*(1-max(0,(y-1.2)/3.15)**2.3 if y>1.2 else 1-.16*max(0,(-y-2.6)/1.7)**2); dk=lambda y:.62+.030*max(0,y)**2
Y=np.linspace(-4.3,4.32,25); P=[]
for s in(-1,1):
    P.append(surf([[(s*max(.02,hw(y))*k,y-(0 if z>0 else .10*max(0,y)),z) for k,z in((.70,-.75),(.90,-.30),(.97,.0),(1.0,dk(y)*.55),(1.03,dk(y)+.28))][::s] for y in Y],TR)); P.append(surf([[(s*max(.02,hw(y))*(.70+.225*k)*1.012,y-.10*max(0,y),-.75+.80*k) for k in(0,.5,1)][::s] for y in Y],TU_)); P.append(surf([[(s*max(.01,hw(y)-.09),y,dk(y)),(s*max(.01,hw(y)-.09),y,dk(y)+.28),(s*max(.02,hw(y))*1.03,y,dk(y)+.28)][::s] for y in Y],TW_))
P.append(surf([[(t*max(.01,hw(y)-.08),y,dk(y)) for t in(-1,-.5,0,.5,1)] for y in Y][::1],TS)); P[-1].data.flip_normals() if P[-1].data.polygons[0].normal.z<0 else None
P.append(surf([[(t*hw(-4.3),-4.3,z) for z in(-.7,0,.9)] for t in np.linspace(1,-1,5)],TR))
P+=[rod((s*(hw(y0)*1.03),y0,dk(y0)+.29),(s*max(.02,hw(y1))*1.03,y1,dk(y1)+.29),.06,wei,8) for s in(-1,1) for y0,y1 in zip(Y[:-1],Y[1:])]
P+=[box(1.9,2.3,1.75,(0,.1,1.55),TW_,.06,2),box(2.2,2.7,.14,(0,.1,2.5),TO,.05,2),box(1.94,.05,.62,(0,1.255,1.95),glasm,.02,1),box(1.94,.05,.62,(0,-1.055,1.95),glasm,.02,1)]+[box(.05,1.7,.62,(s*.955,.1,1.95),glasm,.02,1) for s in(-1,1)]
P+=[laz([(.36,.9),(.36,2.9),(.40,2.92),(.40,3.02),(.30,3.02),(.28,2.6)],TO,24,c=(0,-1.75,0)),laz([(.372,2.2),(.372,2.55)],wei,24,c=(0,-1.75,0)),rod((0,-.4,2.57),(0,-.4,4.3),.035,wei,8),rod((-.45,-.4,3.7),(.45,-.4,3.7),.022,wei,6),sph(.07,(0,-.4,4.34),bulb,10)]
P+=[ringz(.30,.11,(s*(hw(y)*1.03+.09),y,.42),gummi,20,8) for s in(-1,1) for y in(-3.2,-1.7,-.2,1.3)]
for o in P[-8:]: c=o.location.copy(); o.rotation_euler=(0,math.pi/2,0)
P+=[ringz(.34,.14,(0,4.36,.95),gummi,20,8)]; P[-1].rotation_euler=(math.pi/2,0,0)
P+=[sph(.21,(s*.62,3.62,1.02),wei,14) for s in(-1,1)]+[sph(.10,(s*.60+.02,3.80,1.05),dunk,10) for s in(-1,1)]+[cyl(.13,.5,(0,-3.1,.86),dunk,'Z',14),rod((-.3,-3.1,1.02),(.3,-3.1,1.02),.05,dunk,8),laz([(.5,0),(.5,.30),(.0,.30)],seilm,20,c=(.7,-2.6,.62))]
join(P,'Schlepper')
# --- Laufkatze (läuft zwischen den Trägern, Ursprung = Seilaustritt)
P=[box(4.1,3.2,.35,(0,0,.35),TK,.04,1),box(1.5,1.4,.9,(-.9,.4,.95),TW_,.05,2),cyl(.38,1.6,(.8,0,.85),dunk,'Y',20)]+[cyl(.24,.16,(s*1.98,y,.14),dunk,'X',16) for s in(-1,1) for y in(-1.2,1.2)]; join(P,'Katze')
P=[box(6.1,.34,.30,(0,s*1.05,0),TK,.03,1) for s in(-1,1)]+[box(.40,2.44,.30,(s*2.85,0,0),TZ_,.03,1) for s in(-1,1)]+[box(3.4,1.9,.10,(0,0,.17),TS,.01,1)]+[box(.20,.20,.34,(sx*2.92,sy*1.08,-.26),dunk,.02,1) for sx in(-1,1) for sy in(-1,1)]+[box(.5,.7,.5,(s*1.5,0,.35),TK,.04,1) for s in(-1,1)]; join(P,'Spreader')
for n,k in(('o','co'),('t','ct'),('p','cp')): m=T(k,(.5,.3,.1)); P=[box(6.06,2.44,2.56,(0,0,1.30),m,.0,1,uvs=None)]; uvb(P[0],2.5); P+=[box(.14,.14,2.58,(sx*2.97,sy*1.16,1.30),m,.01,1) for sx in(-1,1) for sy in(-1,1)]+[box(6.1,.12,.16,(0,sy*1.18,z),m,.01,1) for sy in(-1,1) for z in(.10,2.52)]; join(P,'Last_'+n)
P=[laz([(.0,-.35),(.30,-.30),(.42,-.05),(.42,.12),(.16,.5),(.08,1.5),(.0,1.5)],rotl,18),laz([(.30,.30),(.235,.40)],wei,18),sph(.13,(0,0,1.6),mat('LichtG',(.25,1,.45),.4),12)]; join(P,'Torboje')
P=[box(2.6,.16,.30,(0,0,.18),TW_,.03,1),cyl(.10,.3,(0,0,-.05),dunk,'Z',12)]; join(P,'Radar')
# --- Möwe: Rumpf und Flügel getrennt
sb=mat('MoeweGrau',(.55,.58,.62),.6); P=[sph(.11,(0,0,0),wei,14,(1,2.2,.95)),sph(.075,(0,.27,.05),wei,12),surf([[(-.02,.33,.045),(.02,.33,.045)],[(-.004,.42,.02),(.004,.42,.02)]],gelb)]; P+=[two(P[-1])]; q=surf([[(-.05,-.2,0),(.05,-.2,0)],[(-.09,-.42,-.01),(.09,-.42,-.01)]],wei); P+=[q,two(q)]; join(P,'Moewe')
q=surf([[(0,.13,0),(0,-.10,0)],[(.32,.17,.02),(.32,-.05,.02)],[(.72,.02,0),(.72,-.10,0)]],sb); join([q,two(q)],'MoeweFl')
# --- Fundstücke
gr=mat('Flaschenglas',(.10,.42,.22),.12); kork=mat('Kork',(.62,.42,.22),.85); pap=mat('Papier',(.93,.87,.70),.8)
join([laz([(.0,-.30),(.13,-.30),(.145,-.27),(.145,.03),(.10,.13),(.05,.18),(.05,.30),(.066,.30),(.066,.335),(.0,.335)],gr,28),laz([(.0,.32),(.046,.32),(.055,.41),(.0,.42)],kork,16),laz([(.151,-.21),(.151,.0)],pap,28)],'Flasche')
P=[rod((0,0,-.30),(0,0,.24),.035,gold,12),ringz(.085,.024,(0,0,.32),gold,24,8),rod((-.20,0,.14),(.20,0,.14),.028,gold,10),sph(.036,(-.21,0,.14),gold,10),sph(.036,(.21,0,.14),gold,10)]; P[1].rotation_euler=(math.pi/2,0,0)
A=np.linspace(math.radians(205),math.radians(335),11); q=[(.30*math.cos(t),0,-.06+.27*math.sin(t)) for t in A]; P+=[rod(q[i],q[i+1],.034,gold,10) for i in range(10)]
for s in(-1,1): o=poly([(-.09,-.05),(.09,-.05),(0,.14)],.03,gold); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.1 else None; o.data.transform(Matrix.Rotation(-s*.75,4,'Y')); o.data.transform(Matrix.Translation((s*.29,0,-.15))); P.append(o)
join(P,'Anker')
fb=mat('FischBlau',(.95,.42,.08),.25); fw=mat('FischWeiss',(.96,.94,.9),.3); P=[sph(.20,(0,0,0),fb,20,(.42,1.35,.80)),sph(.034,(.066,.17,.05),wei,10),sph(.034,(-.066,.17,.05),wei,10),sph(.018,(.092,.185,.05),dunk,8),sph(.018,(-.092,.185,.05),dunk,8)]
for y,w in((.06,.045),(-.10,.04)): P.append(ringz(.158 if y>0 else .15,.02,(0,y,0),fw,24,6)); P[-1].scale=(.46,1,1); P[-1].rotation_euler=(math.pi/2,0,0)
for pts,loc in(([(0,0),(-.20,.17),(-.13,0),(-.20,-.17)],(-.18,0)),([(-.10,.13),(.09,.14),(-.06,.27)],(0,0)),([(-.05,-.13),(.05,-.13),(-.07,-.24)],(0,0))):
    q=surf([[(0,p[0]+loc[0],p[1]),(0,(p[0]+pts[0][0])/2+loc[0],(p[1]+pts[0][1])/2)] for p in pts+[pts[0]]],fb); P+=[q,two(q)]
join(P,'Fisch')
o=poly([(0,.30),(.26,.02),(.11,.02),(.11,-.26),(-.11,-.26),(-.11,.02),(-.26,.02)],.07,mat('LichtP',(1,.5,.1),.4)); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.2 else None; join([o],'Pfeil')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'LOTSEN'"))
src=open('/home/claude/park/rides_p.py').read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Schlepper':(-4,-4,.6),'Katze':(4,-2,3.4),'Spreader':(4,-3,1.6),'Last_o':(4.6,2,0),'Torboje':(1.0,-7,.4),'Radar':(-1.2,-8,3.),'Moewe':(-2.,-10,2.7),'MoeweFl':(-1.9,-10,2.7),'Flasche':(-.4,-12,1.2),'Anker':(.5,-12,1.2),'Fisch':(1.4,-12,1.2),'Letter_T':(2.6,-12,1.4),'Pfeil':(3.4,-12,1.2)}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,2.4 if o.name=='Schlepper' else (1.1 if o.name=='Fisch' else (.4 if o.name=='Moewe' else 0)))
    else: o.hide_render=True
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-19,3.4)").replace("c.data.lens=27","c.data.lens=36"))
