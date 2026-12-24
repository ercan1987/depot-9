# Shuttle, Greifarm, Satelliten, Putzroboter, Glibber, Zentrifuge, Wohnrad, Jetpack, Taster und Fundstücke der Raumstation (z oben, +y = Fahrtrichtung)
_q=open('/home/claude/studio/rides_s.py').read(); _z=_q.split('\n')
exec('\n'.join(l for l in _z[:12] if not l.startswith('Y=')).split('# --- Stuntauto')[0])
WS,OG,PT_,HU,SO,HD,FO_,ST_,ZB=[T(n,c) for n,c in(('weissr',(.8,.79,.75)),('oranger',(.8,.3,.06)),('petrol',(.06,.3,.33)),('huelle',(.74,.74,.73)),('solar',(.02,.04,.12)),('dunkel',(.15,.16,.18)),('folie',(.92,.62,.2)),('stahl',(.5,.5,.5)),('zebra',(.6,.5,.1)))]
lichtt=mat('LichtT',(.25,1,.92),.4); lichtr=mat('LichtR',(1,.12,.08),.4); glib=mat('Glibber',(.36,.72,.10),.25); krist=mat('Kristall',(.20,.85,.95),.12); tubw=mat('Tubenweiss',(.90,.90,.86),.35); aug_=mat('AugW',(.94,.93,.88),.25)
rd=lambda P:[uvb(o) for o in P]
# --- Shuttle „Hornisse“: 6 m, Fahrer steht hinten auf dem Trittdeck
Yq=np.linspace(-2.7,3.2,30); hw=lambda y:1.05*(1-max(0,(y-.6)/2.75)**2.2)**.5+.02 if y<3.2 else .04; ho=lambda y:np.interp(y,[-2.7,-2.2,-.6,-.35,.9,2.2,3.2],[.62,.74,.76,1.02,1.18,.86,.44]); hu=lambda y:np.interp(y,[-2.7,-1.8,1.4,2.6,3.2],[.40,.16,.14,.24,.40])
def rq(y,a): c,s=math.cos(a),math.sin(a); e=.62; x=hw(y)*math.copysign(abs(c)**e,c); m=(ho(y)+hu(y))/2; h=(ho(y)-hu(y))/2; return (x,y,m+h*math.copysign(abs(s)**e,s))
AN=np.linspace(0,2*math.pi,33); P=[fix(surf([[rq(y,a) for a in AN] for y in Yq],HU,s=3.))]
for y,s in((-2.7,1),): o=surf([[(0,y,.5),rq(y,a)] for a in AN],HD); P+=[o,two(o)]
for x0,x1,w0,w1 in((.9,2.75,1.7,.8),):
    for s in(-1,1): P.append(platte([(s*x0,-1.9),(s*x0,.5),(s*x1,-.95),(s*x1,-2.15)],.38,.50,WS)); P.append(platte([(s*(x1-.55),-1.95),(s*(x1-.55),-.55),(s*x1,-.95),(s*x1,-2.15)],.50,.515,OG)); P.append(box(.10,1.5,.75,(s*x1,-1.75,.62),OG,.03,2)); P+=[cyl(.34,1.5,(s*1.18,-2.15,.72),WS,'Y',22),cyl(.37,.24,(s*1.18,-2.80,.72),dunk,'Y',22),cyl(.29,.03,(s*1.18,-2.93,.72),lichtt,'Y',22),cyl(.30,.06,(s*1.18,-1.40,.72),OG,'Y',22),sph(.07,(s*2.75,-1.02,.62),lichtr if s<0 else lichtg,10)]
K_=[(x,y) for x,y in((-.62,.55),(.62,.55),(.50,1.7),(-.50,1.7))]; o=surf([[(x*(1-.55*max(0,(y-.55)/1.35)**2),y,ho(y)+.22*math.sin(math.pi*min(1,max(0,(y-.35)/1.6)))**.7*(1-abs(x/.62)**2.4)-.01) for x in np.linspace(-.62,.62,11)] for y in np.linspace(.35,1.95,13)],glasm); P.append(fix(o))
P+=[box(1.5,1.9,.05,(0,-1.45,.775),HD,.01,1),box(1.2,.08,.62,(0,-.42,.98),OG,.03,2),box(.7,.22,.10,(0,-.52,1.32),dunk,.03,2),rod((-.45,-.55,1.36),(.45,-.55,1.36),.035,chrom,8)]+[box(.04,1.7,.03,(s*.72,-1.45,.81),OG,.01,1) for s in(-1,1)]+[box(.12,.7,.10,(s*.75,.2,.07),dunk,.02,1) for s in(-1,1)]+[box(.10,.5,.10,(0,1.9,.10),dunk,.02,1)]
P.append(schrift('H-42',.42,.012,OG,(0,0,0))); q=P[-1]; dreh(q,-math.pi/2,'X') ; q.data.transform(Matrix.Rotation(math.pi/2,4,'Z')); [None]; q.data.transform(Matrix.Translation((-1.72,-1.3,.52)))
join(rd(P),'Shuttle')
# --- Greifarm
P=[cyl(.62,2.4,(0,0,1.2),WS,'Z',24),cyl(.72,.30,(0,0,.25),OG,'Z',24),cyl(.70,.24,(0,0,2.3),OG,'Z',24)]+[box(.18,.7,1.2,(s*.52,0,3.0),OG,.05,2) for s in(-1,1)]+[rod((-.7,0,3.2),(.7,0,3.2),.13,dunk,14)]; join(rd(P),'Kransaeule')
LN=15.; P=[]; k=lambda y:1-.42*max(0,y)/LN
for a in range(3):
    c,s=.34*math.cos(2*math.pi*a/3+math.pi/2),.34*math.sin(2*math.pi*a/3+math.pi/2); P.append(rod((c,-2.6,s),(c*k(LN),LN-.4,s*k(LN)),.055,WS,8))
for i in range(15):
    y0,y1=-2.6+(LN+2.2)*i/15,-2.6+(LN+2.2)*(i+1)/15
    for a in range(3): u=lambda b,y:(.34*k(y)*math.cos(2*math.pi*b/3+math.pi/2),y,.34*k(y)*math.sin(2*math.pi*b/3+math.pi/2)); P.append(rod(u(a+(i%2),y0),u(a+1-(i%2),y1),.026,ST_,5))
for y in(0.,5.,10.): P.append(cyl(.46*k(y),.42,(0,y,0),OG,'Y',20))
P+=[box(.9,1.0,.8,(0,-2.9,0),PT_,.06,2),box(.8,.06,.6,(0,-3.42,0),ZB,.02,1),sph(.36,(0,LN-.2,0),WS,16)]; join(rd(P),'Ausleger')
P=[cyl(.95,.10,(0,0,.05),HD,'Z',28),ringz(.95,.045,(0,0,.10),OG,40,8),box(.16,.16,1.0,(0,.70,.55),WS,.03,2),box(.56,.26,.12,(0,.62,1.06),dunk,.03,2),sph(.05,(.18,.55,1.15),lichtr,8),sph(.05,(-.18,.55,1.15),lichtg,8),rod((0,.60,1.1),(0,.50,1.34),.03,chrom,8),sph(.06,(0,.49,1.36),rotl,10)]
for i in range(3): a=2*math.pi*i/3+math.pi/2; c,s=math.cos(a),math.sin(a); P+=[rod((.55*c,.55*s,0),(1.05*c,1.05*s,-.55),.06,OG,8),rod((1.05*c,1.05*s,-.55),(.72*c,.72*s,-1.25),.055,OG,8),sph(.09,(1.05*c,1.05*s,-.55),dunk,10),box(.16,.16,.20,(.72*c,.72*s,-1.28),dunk,.02,1)]
join(rd(P),'Krankorb')
# --- Satellit
P=[box(.9,.9,1.1,(0,0,0),FO_,.05,2),cyl(.30,.25,(0,0,-.65),dunk,'Z',18),cyl(.10,.4,(0,0,.72),WS,'Z',12),lathe([(.02,.80),(.30,.86),(.55,1.04)],WS,24) if False else laz([(.02,.82),(.30,.87),(.56,1.05)],WS,24)]; P.append(two(P[-1]))
for s in(-1,1): P+=[rod((s*.45,0,0),(s*.75,0,0),.05,chrom,8),box(1.9,.04,.95,(s*1.7,0,0),SO,.01,1),box(1.96,.03,1.01,(s*1.7,.02,0),WS,.01,1)]
P+=[sph(.05,(0,0,1.12),lichtr,8)]; join(rd(P),'Satellit')
# --- Putzroboter „Putzi“
P=[cyl(.44,.16,(0,0,.14),WS,'Z',30),laz([(.44,.22),(.40,.30),(.24,.37),(.01,.39)],OG,30),cyl(.46,.07,(0,0,.10),dunk,'Z',30),box(.34,.05,.09,(0,.40,.24),dunk,.02,2)]+[sph(.036,(s*.09,.435,.24),lichtt,8) for s in(-1,1)]+[rod((.16,-.14,.36),(.16,-.14,.72),.012,chrom,6),sph(.03,(.16,-.14,.74),lichtr,8),platte([(-.10,-.02),(.10,-.02),(.10,.0),(-.10,0)],0,.12,OG,(.06,-.14,.60))]+[cyl(.06,.05,(s*.30,.12,.05),gummi,'X',12) for s in(-1,1)]
for s in(-1,1):
    for i in range(7): a=2*math.pi*i/7; P.append(rod((s*.30,.30,.06),(s*.30+.17*math.cos(a),.30+.17*math.sin(a),.02),.008,gummi,4))
join(rd(P),'Putzi')
# --- Glibber: dreiäugiges Tankwesen; dazu die goldene Sammelfigur
def glibber(n,m,mw,md,k=1.):
    P=[laz([(.0,-.42),(.26,-.40),(.38,-.24),(.40,-.02),(.34,.20),(.18,.34),(.0,.38)],m,28)]
    for i in range(6): a=2*math.pi*i/6+.3; c,s=math.cos(a),math.sin(a); P+=[rod((.26*c,.26*s,-.32),(.34*c,.34*s,-.56),.06,m,8),rod((.34*c,.34*s,-.56),(.26*c+.05*s,.26*s,-.80),.045,m,8),sph(.05,(.26*c+.05*s,.26*s,-.81),m,8)]
    for q,x in((-1,-.17),(0,0.),(1,.17)): P+=[rod((x*.6,.05,.28),(x*1.3,.10,.54+(.06 if q==0 else 0)),.032,m,8),sph(.105,(x*1.3,.12,.60+(.06 if q==0 else 0)),mw,14),sph(.055,(x*1.3,.205,.61+(.06 if q==0 else 0)),md,10)]
    q=ringz(.13,.022,(0,.355,.02),md,20,6); dreh(q,math.pi/2,'X',(0,.355,.02)); P.append(q); [o.data.transform(Matrix.Scale(k,4)) for o in P if False]; join(P,n)
glibber('Glibber',glib,aug_,dunk); 
P=[laz([(.0,-.20),(.13,-.19),(.18,-.10),(.17,.04),(.10,.13),(.0,.15)],gold,22),cyl(.19,.07,(0,0,-.40),dunk,'Z',22),cyl(.16,.03,(0,0,-.35),gold,'Z',22)]+[rod((.09*math.cos(a),.09*math.sin(a),-.18),(.13*math.cos(a),.13*math.sin(a),-.34),.025,gold,8) for a in np.radians((45,135,225,315))]
for x,h in((-.10,.26),(0,.31),(.10,.26)): P+=[rod((x*.6,.0,.10),(x,.02,h-.04),.014,gold,8),sph(.052,(x,.03,h),wei,12),sph(.028,(x,.072,h+.004),dunk,8)]
join(P,'GoldGlibber')
# --- Datenkristall und Astronautentube
P=[]; A=np.linspace(0,2*math.pi,7)
for r0,z0,r1,z1 in((0.,-.36,.15,-.12),(.15,-.12,.19,.10),(.19,.10,0.,.40)): o=surf([[(r0*math.cos(a),r0*math.sin(a),z0),(r1*math.cos(a),r1*math.sin(a),z1)] for a in A],krist,False); P.append(fix(o))
P+=[ringz(.24,.014,(0,0,.0),gold,36,6)]; q=ringz(.27,.010,(0,0,0),gold,36,6); dreh(q,.5,'X'); P.append(q); join(P,'Kristall')
P=[surf([[(w*math.cos(a),d*math.sin(a),z) for z,w,d in((-.30,.17,.012),(-.22,.165,.06),(.0,.14,.12),(.16,.125,.125),(.20,.07,.07),(.22,.05,.05))] for a in np.linspace(0,2*math.pi,21)],tubw),cyl(.062,.10,(0,0,.27),ora,'Z',18),box(.35,.026,.05,(0,0,-.31),ora,.005,1)]; P[0]=fix(P[0]); o=surf([[((.150-.02*(z+.16)/.3+.004)*math.cos(a)*(1.0),(.09+.12*(z+.16)/.3*.3+.004)*math.sin(a)*1.05,z) for z in(-.10,.08)] for a in np.linspace(0,2*math.pi,21)],blau); P.append(fix(o)); join(P,'Tube')
# --- Zentrifuge
R_=5.2; P=[]
o=surf([[(r*math.cos(a),r*math.sin(a),.0) for r in(1.2,2.6,4.0,R_)] for a in np.linspace(0,2*math.pi,61)],HU,s=3.); P.append(o if o.data.polygons[0].normal.z>0 else (o.data.flip_normals(),o)[1]); o=laz([(R_,.0),(R_+.02,-.10),(R_-.02,-.16)],OG,60); P.append(fix(o)); P+=[laz([(1.25,.0),(1.1,.35),(.6,.62),(.01,.70)],OG,32)]
for i in range(8): a=2*math.pi*i/8; c,s=math.cos(a),math.sin(a); q=box(3.4,.16,.012,(3.2,0,.006),OG if i%2 else PT_,.0,1); dreh(q,a,'Z'); P.append(q)
for r in(2.6,4.7): P.append(ringz(r,.025,(0,0,.006),lichtt,60,5))
P+=[cyl(.10,1.4,(0,0,1.2),chrom,'Z',14),sph(.24,(0,0,1.95),lichtt,16)]; join(rd(P),'Zentrifuge')
# --- Wohnrad (Fernmodell, Achse = y)
RW=23.; P=[]
def quer(a): return [(math.cos(a)*(RW+x),y,math.sin(a)*(RW+x)) for x,y in((-5.5,-5.2),(-5.5,5.2),(-3.4,7.2),(1.2,7.2),(2.6,5.4),(2.6,-5.4),(1.2,-7.2),(-3.4,-7.2),(-5.5,-5.2))]
P.append(fix(surf([quer(a) for a in np.linspace(0,2*math.pi,73)],HU,False,s=6.)))
for i in range(36):
    a=2*math.pi*(i+.5)/36
    if i%6==0: continue
    for s in(-1,1): q=box(1.9,.10,2.9,(0,0,0),lichtp if i%3 else glasm,.0,1); q.data.materials[0]=bulb if i%3 else glasm; dreh(q,-a,'Y'); q.data.transform(Matrix.Translation((math.cos(a)*(RW-1.1),s*7.22,math.sin(a)*(RW-1.1)))); P.append(q)
for s in(-1,1): P+=[ringz(RW+2.62,.28,(0,0,0),OG,96,6)]; dreh(P[-1],math.pi/2,'X'); P[-1].data.transform(Matrix.Translation((0,s*4.2,0)))
P+=[cyl(4.2,16.,(0,0,0),WS,'Y',28),cyl(4.4,1.2,(0,6.4,0),OG,'Y',28),cyl(4.4,1.2,(0,-6.4,0),OG,'Y',28),cyl(2.2,22.,(0,0,0),HD,'Y',20)]
for i in range(4): a=math.pi/2*i+math.pi/4; c,s=math.cos(a),math.sin(a); P+=[rod((3.8*c,0,3.8*s),((RW-5.2)*c,0,(RW-5.2)*s),1.5,WS,14),rod((8.*c,0,8.*s),(9.2*c,0,9.2*s),1.75,OG,14)]
join(rd(P),'Wohnrad')
# --- Taster, Jetpack, Meteorit, Pfeil, Gebläse, Ring
P=[laz([(.95,.0),(.92,.07),(.74,.10),(.70,.06)],ZB,32),cyl(.70,.05,(0,0,.03),dunk,'Z',32)]; join(rd(P),'Taster'); P=[laz([(.62,.0),(.62,.12),(.56,.17),(.01,.18)],lichtp,30)]; join(P,'Tasterkappe'); 
P=[]
for s in(-1,1): P+=[cyl(.13,.46,(s*.16,0,.10),WS,'Z',18),sph(.13,(s*.16,0,.33),OG,16),laz([(.05,-.14),(.09,-.20),(.12,-.32)],dunk,16,c=(s*.16,0,0)),cyl(.135,.05,(s*.16,0,.0),OG,'Z',18)]
P+=[box(.22,.14,.42,(0,.02,.12),PT_,.03,2),sph(.03,(0,-.08,.22),lichtt,8)]; join(rd(P),'Jetpack')
P=[box(.12,.12,1.0,(0,-.30,.5),ST_,.02,1),box(.9,.7,.06,(0,0,.03),HD,.01,1),box(.7,.08,.30,(0,-.26,1.12),OG,.03,2),sph(.05,(0,-.2,1.32),lichtt,8)]; join(rd(P),'Jetstand')
import random; r=random.Random(4); o=sph(1.,(0,0,0),T('fels',(.18,.16,.15)),20)
for v in o.data.vertices: d=v.co.normalized(); v.co=d*(1+.22*math.sin(d.x*5+1)*math.cos(d.y*4)+.12*math.sin(d.z*9+d.x*6)+r.uniform(-.04,.04))
join(rd([o]),'Meteorit')
P=[]; q=ringz(4.,.16,(0,0,0),OG,72,10); dreh(q,math.pi/2,'X'); P.append(q); q=ringz(3.78,.05,(0,0,0),lichtt,72,6); dreh(q,math.pi/2,'X'); P.append(q); [P.append(box(.5,.34,.5,(4*math.cos(a),0,4*math.sin(a)),WS,.06,2)) for a in np.radians((0,90,180,270))]; join(rd(P),'Ring')
P=[poly([(-.10,-.5),(.10,-.5),(.10,.05),(.26,.05),(0,.5),(-.26,.05),(-.10,.05)],.08,gold)] if 'poly' in globals() else [box(.2,1.,.08,(0,0,0),gold)]; join(P,'Pfeil')
_f=_q[_q.index("P=[cyl(.24,.34,(0,0,0),dunk,'Y',18),sph(.24"):_q.index("# --- Fundstücke")]; FR_,GB=OG,WS; exec(_f)
# --- Hydraulikkolben für die Reaktorringe: leuchtender Impulsring
q=ringz(3.4,.16,(0,0,0),lichtt,56,8); join([q],'Impuls')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'ORBITAL'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Shuttle':(-5,-4,0),'Kransaeule':(-13,6,0),'Krankorb':(-10,-3,1.4),'Satellit':(0,-4,1.4),'Putzi':(-1.8,-8,0),'Glibber':(-.4,-8,.9),'GoldGlibber':(.8,-9,.5),'Kristall':(1.6,-9,.5),'Tube':(2.4,-9,.5),'Zentrifuge':(8,2,.2),'Wohnrad':(0,60,20),'Taster':(3.6,-8,0),'Tasterkappe':(3.6,-8,.05),'Jetpack':(5.,-8.,.5),'Jetstand':(6.2,-8,0),'Meteorit':(8,-6,1),'Ring':(-12,12,4),'Pfeil':(-3.4,-9,.8),'Letter_O':(-4.4,-9,.8),'Letter_B':(-5.8,-9,.8),'Fan':(11,-5,1.8)}
rz={'Shuttle':2.6,'Krankorb':2.6,'Putzi':2.8,'Glibber':3.,'GoldGlibber':2.9,'Jetpack':.2,'Jetstand':3.,'Fan':2.7,'Satellit':.4}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,rz.get(o.name,0.))
    else: o.hide_render=True
for m,n in(('weissr','rx_weiss'),('oranger','rx_orange'),('petrol','rx_petrol'),('huelle','rx_huelle'),('solar','rx_solar'),('dunkel','rx_dunkel'),('folie','gx_folie'),('stahl','mx_stahl'),('zebra','hx_zebra'),('fels','dark_rock_02')):
    m=bpy.data.materials.get('T_'+m); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-20,4.6)").replace("c.data.lens=27","c.data.lens=26"))
