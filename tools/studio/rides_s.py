# Stuntauto, Kamerakran, Studio-Express, Rakete, Bankfassade, Quakors Augen, Felsbrocken, Pappkameraden, Zünder und Fundstücke (z oben, +y = Fahrtrichtung)
src=open('/home/claude/park/rides_p.py').read(); a=src.index("# ---------------- Riesenrad"); exec(src[:a])
fs=open('/home/claude/flug/rides_f.py').read(); a=fs.index("def dreh("); b=fs.index("def fluegel("); exec(fs[a:b])
wei=mat('Weiss',(.90,.89,.86),.3); dunk=mat('Dunkel',(.05,.05,.06),.4); glasm=mat('Scheibe',(.10,.17,.22),.08,.2); gummi=mat('Gummi2',(.045,.044,.045),.75); gelb=mat('GelbLack',(.95,.66,.08),.35); rotl=mat('RotLack',(.80,.05,.04),.25); ora=mat('Orange',(.95,.30,.04),.35); blau=mat('BlauLack',(.04,.18,.40),.3); gruen=mat('GruenLack',(.10,.42,.12),.4); haut_=mat('Hautton',(.80,.55,.38),.7); braun=mat('Braun',(.26,.13,.06),.7); lichtp=mat('LichtP',(1,.5,.1),.4); lichtg=mat('LichtG',(.25,1,.45),.4); popc=mat('Popcorn',(.98,.90,.62),.7); pap=mat('Pappe',(.55,.40,.25),.9)
FR_,FB_,FG_,ST_,SP_,BR_,BW_,BB_,GB,ZB,FE_,FO_,BRR=[T(n,c) for n,c in(('frot',(.7,.08,.05)),('fblau',(.03,.2,.36)),('fgrau',(.45,.47,.5)),('stahl',(.5,.5,.5)),('sperr',(.56,.42,.27)),('brett',(.4,.3,.2)),('brettw',(.7,.66,.56)),('brettb',(.16,.34,.42)),('gelb',(.9,.6,.08)),('zebra',(.6,.5,.1)),('fels',(.58,.3,.15)),('folie',(.92,.62,.2)),('brettr',(.5,.1,.07)))]; FS_=T('frosch',(.13,.36,.08))
def platte(pts,y0,y1,m,c=(0,0,0)):   # ebene Figur in x/z, Dicke y0..y1
    import bmesh as bm_; b=bm_.new(); f=b.faces.new([b.verts.new((c[0]+x,c[1]+y0,c[2]+z)) for x,z in pts]); r=bm_.ops.extrude_face_region(b,geom=[f]); bm_.ops.translate(b,verts=[v for v in r['geom'] if isinstance(v,bm_.types.BMVert)],vec=(0,y1-y0,0)); bm_.ops.recalc_face_normals(b,faces=b.faces); bm_.ops.triangulate(b,faces=[f for f in b.faces if len(f.verts)>4]); me=bpy.data.meshes.new('p'); b.to_mesh(me); b.free(); me.materials.append(m); o=bpy.data.objects.new('p',me); col.objects.link(o); return uvb(o)
def oval(cx,cz,a,b,n=20,p=0.,q=2*math.pi): return [(cx+a*math.cos(t),cz+b*math.sin(t)) for t in np.linspace(p,q,n,endpoint=abs(q-p-2*math.pi)>1e-6)]
def schrift(s,h,d,m,loc,rz=0.):
    fo=bpy.data.fonts.get('Anton') or bpy.data.fonts.load('/home/claude/work/fonts/Anton.ttf'); cu=bpy.data.curves.new('t','FONT'); cu.body=s; cu.font=fo; cu.size=h; cu.extrude=d; cu.resolution_u=2; cu.align_x='CENTER'; cu.align_y='CENTER'; o=bpy.data.objects.new('t',cu); col.objects.link(o); o.rotation_euler=(math.pi/2,0,rz); o.location=loc; bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.data.materials.clear(); o.data.materials.append(m); return uvb(o)
# --- Stuntauto: offener Rennwagen „37“, 4,4 m
Y=np.linspace(-2.2,2.2,45); hw=lambda y:.93*(1-.10*max(0,(abs(y)-1.5)/.7)**2); deck=lambda y:np.interp(y,[-2.2,-2.05,-1.2,-1.0,.5,.8,1.9,2.2],[.80,.94,.98,.96,.92,.90,.80,.60]); U=np.array([-1,-.985,-.93,-.80,-.755,-.75,-.4,0,.4,.75,.755,.80,.93,.985,1])
def zt(u,y):
    z=deck(y)-.16*max(0,abs(u)-.8)**1.3*5*.4
    if abs(u)<=.75 and -1.02<y<.42: z=.40
    if abs(u)<.42 and .9<y<1.75: z+=.09
    return z
P=[fix(surf([[(u*hw(y),y,zt(u,y)) for u in U] for y in Y],rotl,s=2.))]; P[0].data.flip_normals() if P[0].data.polygons[20].normal.z<0 else None
for s in(-1,1): o=surf([[(s*hw(y)*1.,y,z) for z in(.30,.50,zt(1,y))] for y in Y],rotl,s=2.); P+=[o,two(o)]; o=surf([[(s*(hw(y)+.004),y,.50),(s*(hw(y)+.004),y,.60)] for y in Y],wei); P+=[o,two(o)]
for y,m in((2.2,rotl),(-2.2,rotl)): o=surf([[(u*hw(y),y,.30),(u*hw(y),y,zt(u,y))] for u in U],m); P+=[o,two(o)]
P+=[box(1.86,4.3,.08,(0,0,.31),dunk,.02,1),box(1.9,.16,.16,(0,2.26,.42),chrom,.05,2),box(1.9,.16,.16,(0,-2.26,.46),chrom,.05,2),box(1.2,.03,.16,(0,2.21,.60),dunk,.01,1),box(.24,1.0,.02,(0,1.32,1.0),wei,.0,1),box(.24,.9,.02,(0,-1.60,.985),wei,.0,1),box(1.42,1.36,.04,(0,-.30,.42),lea,.01,1),box(1.40,.05,.52,(0,.44,.68),dunk,.01,1)]
for s in(-1,1): P+=[sph(.13,(s*.64,2.17,.63),wei,14,(1,.5,1)),sph(.09,(s*.64,2.21,.63),bulb,10,(1,.5,1)),box(.36,.03,.11,(s*.62,-2.21,.70),lichtp,.01,1),box(.60,.16,.52,(s*.36,-.82,.74),lea,.06,2),box(.60,.52,.16,(s*.36,-.50,.52),lea,.06,2),rod((s*.72,-1.02,.92),(s*.60,-1.05,1.56),.035,chrom,8),rod((s*1.02,-.6,.34),(s*1.02,-1.9,.34),.05,chrom,10)]
P+=[rod((-.60,-1.05,1.56),(.60,-1.05,1.56),.035,chrom,8),box(1.7,.42,.035,(0,-2.10,1.22),rotl,.01,1),box(.05,.3,.30,(-.6,-2.08,1.06),dunk,.01,1),box(.05,.3,.30,(.6,-2.08,1.06),dunk,.01,1)]
o=surf([[(x,.50-.10*abs(x)**2*.6,.90),(x*.88,.18-.06*abs(x)**2,1.30)] for x in np.linspace(-.80,.80,9)],glasm); P+=[o,two(o)]; Q=[(x*.88,.18-.06*abs(x)**2,1.305) for x in np.linspace(-.80,.80,9)]; P+=[rod(Q[i],Q[i+1],.018,chrom,6) for i in range(8)]; q=ringz(.17,.018,(0,0,0),dunk,22,8); dreh(q,1.1,'X'); q.data.transform(Matrix.Translation((-.36,.20,.90))); P.append(q)
for s in(-1,1): o=platte(oval(0,0,.34,.34,28),-.006,.006,wei); dreh(o,math.pi/2,'Z'); o.data.transform(Matrix.Translation((s*.945,-.25,.62))); P.append(o); o=schrift('37',.44,.006,dunk,(0,0,0)); dreh(o,math.pi/2*s,'Z'); o.data.transform(Matrix.Translation((s*.955,-.25,.62))); P.append(o)
for s in(-1,1):
    for y in(-1.38,1.42): P.append(dreh(cyl(.42,.02,(s*(hw(y)+.002),y,.38),dunk,'Z',26),math.pi/2,'Y',(s*(hw(y)+.002),y,.38)))
join(P,'Stuntauto')
P=[dreh(cyl(.36,.26,(0,0,0),gummi,'Z',26),math.pi/2,'Y'),dreh(cyl(.21,.275,(0,0,0),chrom,'Z',18),math.pi/2,'Y')]+[box(.285,.05,.36,(0,0,0),dunk,.01,1,(a,0,0)) for a in(0,1.047,2.094)]; join(P,'Rad')
# --- Kamerakran: Drehsäule, Ausleger (15 m, Drehpunkt = Ursprung), Korb
P=[cyl(1.05,.30,(0,0,.15),FG_,'Z',30),cyl(.55,2.3,(0,0,1.4),GB,'Z',22),box(.9,.7,.8,(0,-.0,2.65),FG_,.05,2)]+[box(.16,.55,1.0,(s*.52,0,3.0),GB,.03,1) for s in(-1,1)]+[rod((-.62,0,3.2),(.62,0,3.2),.10,dunk,12)]; join(P,'Kransaeule')
P=[]; LN=15.
for x,z in((-.28,.24),(.28,.24),(-.28,-.24),(.28,-.24)): k=lambda y:1-.45*max(0,y)/LN; P.append(rod((x,-3.2,z),(x*k(LN),LN,z*k(LN)),.045,GB,8))
n=16
for i in range(n):
    y0,y1=-3.2+(LN+3.2)*i/n,-3.2+(LN+3.2)*(i+1)/n
    for a,b in(((-.28,.24),(.28,.24)),((-.28,-.24),(.28,-.24)),((-.28,.24),(-.28,-.24)),((.28,.24),(.28,-.24))): f0,f1=(a,b) if i%2 else (b,a); P.append(rod((f0[0]*k(y0),y0,f0[1]*k(y0)),(f1[0]*k(y1),y1,f1[1]*k(y1)),.022,GB,5))
P+=[box(1.1,1.0,.95,(0,-3.5,-.1),FR_,.05,2),box(.9,.06,.75,(0,-4.02,-.1),ZB,.02,1),box(.5,.5,.5,(0,0,0),FG_,.04,1)]; join(P,'Ausleger')
P=[box(1.5,1.7,.10,(0,0,.05),ST_,.02,1),box(.34,.34,.5,(0,-.35,.33),dunk,.03,1),box(.5,.46,.10,(0,-.35,.60),lea,.04,2),box(.5,.09,.46,(0,-.60,.86),lea,.04,2),rod((0,.42,.1),(0,.42,.86),.05,dunk,10),box(.30,.62,.36,(0,.50,1.02),FG_,.04,2),cyl(.15,.30,(0,.95,1.02),dunk,'Y',18),cyl(.13,.02,(0,1.11,1.02),glasm,'Y',18),cyl(.24,.12,(0,.28,1.38),dunk,'X',22),cyl(.24,.12,(0,.72,1.38),dunk,'X',22)]+[rod((s*.72,-.8,.62),(s*.72,.8,.62),.025,GB,6) for s in(-1,1)]+[rod((s*.72,y,.1),(s*.72,y,.62),.025,GB,6) for s in(-1,1) for y in(-.8,.8)]; join(P,'Krankorb')
# --- Studio-Express (Schienenhöhe z=0)
def fahrwerk(L=1.05):
    P=[box(1.0,2*L,.08,(0,0,.16),FG_,.02,1)]
    for s in(-1,1):
        for y in(-.75,.75): P+=[dreh(cyl(.17,.07,(s*.55,y,.14),gummi,'Z',16),math.pi/2,'Y',(s*.55,y,.14)),dreh(cyl(.10,.08,(s*.55,y,.14),gelb,'Z',12),math.pi/2,'Y',(s*.55,y,.14))]
    return P
P=fahrwerk(); kess=dreh(cyl(.36,1.05,(0,.72,.62),dunk,'Z',26),math.pi/2,'X',(0,.72,.62)); P+=[kess]+[dreh(ringz(.37,.022,(0,y,.62),gold,30,6),math.pi/2,'X',(0,y,.62)) for y in(.28,.72,1.18)]+[cyl(.09,.34,(0,1.02,1.08),dunk,'Z',16),cyl(.17,.12,(0,1.02,1.28),rotl,'Z',18),sph(.13,(0,.55,1.0),gold,14),sph(.13,(0,1.28,.62),wei,14),sph(.09,(0,1.33,.62),bulb,10)]
for x in np.linspace(-.5,.5,7): P.append(rod((x*.2,1.55,.12),(x,1.22,.34),.026,rotl,6))
for s in(-1,1): o=surf([[(s*.66,y,z) for z in(.20,.45,.70)] for y in(-1.15,-.4,.18)],FR_,s=2.); P+=[o,two(o),rod((s*.66,-1.15,.71),(s*.66,.18,.71),.025,gold,6),rod((s*.60,-.80,.14),(s*.60,.70,.18),.03,chrom,8)]
P+=[box(1.30,.05,.52,(0,-1.16,.46),FR_,.01,1),box(1.10,.44,.12,(0,-.52,.40),lea,.05,2),box(1.10,.12,.62,(0,-.82,.72),lea,.05,2),box(1.24,.05,.45,(0,.17,.44),FR_,.01,1),rod((-.5,.0,.72),(.5,.0,.72),.03,gold,8)]; join(P,'Bahn_1')
for n_,m_ in(('Bahn_2',FB_),('Bahn_3',FR_)):
    P=fahrwerk()
    for s in(-1,1): o=surf([[(s*(.66+.06*math.sin(t*math.pi)),y,.20+.52*t) for t in np.linspace(0,1,5)] for y in np.linspace(-1.15,1.15,5)],m_,s=2.); P+=[o,two(o),rod((s*.66,-1.15,.73),(s*.66,1.15,.73),.025,gold,6)]
    P+=[box(1.30,.05,.52,(0,s*1.15,.46),m_,.01,1) for s in(-1,1)]
    if n_=='Bahn_2':
        for y in(.55,-.45): P+=[box(1.10,.40,.12,(0,y,.40),lea,.05,2),box(1.10,.11,.56,(0,y-.26,.68),lea,.05,2)]
    else:
        for x,y,z,r in((-.3,.6,.46,.30),(.3,.55,.46,.30),(-.28,.0,.46,.28),(.3,-.1,.46,.30),(0,-.65,.46,.34),(-.05,.3,.72,.30)): P+=[cyl(r,.24,(x,y,z),ST_,'Z',22),cyl(r*.9,.25,(x,y,z),dunk,'Z',22),cyl(.05,.27,(x,y,z),wei,'Z',10)]
    join(P,n_)
# --- Rakete, 9 m
P=[laz([(.0,9.2),(.10,9.0),(.42,8.1),(.72,7.1),(.88,6.2)],rotl,28),laz([(.88,6.2),(.95,5.),(.95,2.6),(.86,1.5),(.70,.9)],wei,28),laz([(.955,4.0),(.965,3.6)],rotl,28),laz([(.70,.9),(.42,.75),(.40,.62),(.62,.10),(.60,.10)],dunk,22)]
for o in P: fix(o)
for x in(.0,): P+=[cyl(.30,.06,(0,.92,5.2),chrom,'Y',22),cyl(.23,.08,(0,.93,5.2),glasm,'Y',22)]
for i in range(4):
    a=math.pi/4+i*math.pi/2; o=platte([(.80,3.0),(1.85,1.2),(1.95,-.0),(1.60,.0),(1.20,.75),(.74,1.0)],-.05,.05,rotl); dreh(o,a,'Z'); P.append(o)
P+=[schrift('NG-1',.62,.012,dunk,(0,.965,4.45),math.pi)]; join(P,'Rakete')
# --- Bankfassade: Scharnier unten in der Mitte (Ursprung), Vorderseite nach -y
W2,H2=3.98,9.4; F0,F1,G0,G1=-1.2,1.2,5.0,7.6
P=[]
for x0,x1,z0,z1 in((-W2,W2,0,G0),(-W2,F0,G0,G1),(F1,W2,G0,G1),(-W2,W2,G1,H2)):
    q=box(x1-x0,.10,z1-z0,((x0+x1)/2,-.06,(z0+z1)/2),BW_,.0,1); P.append(uvb(q)); q=box(x1-x0,.04,z1-z0,((x0+x1)/2,.02,(z0+z1)/2),SP_,.0,1); P.append(uvb(q))
for x in(-W2+.1,-1.4,1.4,W2-.1): P.append(uvb(box(.12,.14,H2,(x,.10,H2/2),BR_,.0,1)))
for z in(1.2,4.7,7.9): P.append(uvb(box(2*W2,.12,.14,(0,.12,z),BR_,.0,1)))
P+=[uvb(box(2*W2+.3,.40,.22,(0,-.16,H2+.02),BB_,.02,1)),uvb(box(2*W2+.1,.26,.14,(0,-.16,4.62),BB_,.02,1)),uvb(box(5.4,.08,1.15,(0,-.15,8.55),BB_,.02,1)),schrift('BANK',1.05,.03,gold,(0,-.21,8.52)),uvb(box(2.0,.05,2.7,(0,-.13,1.35),BR_,.01,1)),uvb(box(2.3,.08,.14,(0,-.14,2.78),BB_,.0,1)),sph(.07,(.12,-.19,1.3),gold,10),sph(.07,(-.12,-.19,1.3),gold,10),uvb(box(.03,.07,2.7,(0,-.14,1.35),BB_,.0,1))]
for x0 in(-2.75,2.75):
    for z0 in(1.7,6.3): P+=[uvb(box(1.5,.04,1.9,(x0,-.125,z0),wei,.0,1)),box(1.26,.05,1.66,(x0,-.13,z0),mat('Fensterlicht',(1.,.72,.36),.5),.0,1),box(.06,.06,1.66,(x0,-.135,z0),wei,.0,1),box(1.26,.06,.06,(x0,-.135,z0),wei,.0,1)]
for a in((F0,F1),): P+=[uvb(box(.10,.30,G1-G0,(F0-.02,-.05,(G0+G1)/2),wei,.0,1)),uvb(box(.10,.30,G1-G0,(F1+.02,-.05,(G0+G1)/2),wei,.0,1)),uvb(box(2.6,.30,.10,(0,-.05,G0),wei,.0,1)),uvb(box(2.6,.30,.10,(0,-.05,G1),wei,.0,1))]
join(P,'Bankfassade')
# --- Quakors Auge (Blick +y) und Lid
P=[sph(1.16,(0,0,0),mat('AugGelb',(.95,.72,.10),.15),28)]; pu=sph(1.0,(0,.19,0),dunk,24,(.20,.995,.72)); P+=[pu,sph(.16,(-.42,.98,.46),wei,10)]; join(P,'Auge')
o=laz([(1.27*math.cos(t),1.27*math.sin(t)) for t in np.linspace(.0,math.pi/2-.02,9)],FS_,28); fix(o); q=two(o); r=ringz(1.265,.07,(0,0,0),FS_,30,6); join([o,q,r],'Lid')
# --- Felsbrocken aus Pappmaché
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1.75); o=bpy.context.object; r=np.random.default_rng(3); D=r.normal(size=(14,3)); D/=np.linalg.norm(D,axis=1)[:,None]; F_=r.uniform(.6,2.4,14); f0=r.uniform(0,6.28,14)
for v in o.data.vertices: n=np.array(v.co)/1.75; k=1+.05*sum(math.sin(3.1*F_[i]*(n@D[i])+f0[i]) for i in range(14))/2.6; m_=max(n@d for d in D[:9]); k=min(k,.93/max(m_,.6) if m_>.86 else k); v.co=Vector(n*1.75*k)
o.data.materials.append(FE_); uvb(o,2.2); bpy.ops.object.shade_smooth_by_angle(angle=.5); P=[o]+[box(.9,.55,.03,(0,1.70,0),wei,.0,1,(math.pi/2,0,0))]; join(P[:1],'Felsbrocken'); bpy.data.objects.remove(P[1])
# --- Pappkameraden (1,85 m, Rückseite Pappe)
def papp(n,teile):
    P=[]; 
    for i,(pts,m) in enumerate(teile): P.append(platte(pts,-.022-.004*i,-.0+0*.001,m) if i else platte(pts,-.02,.02,m)); 
    P.append(platte(teile[0][0],.021,.024,pap)); P+=[box(.5,.5,.03,(0,.12,.015),pap,.0,1),rod((0,.36,.03),(0,.03,1.05),.02,pap,5)]; join(P,n)
kont=[(-.34,.02),(-.10,.02),(-.05,.72),(.05,.72),(.10,.02),(.34,.02),(.26,.80),(.30,1.05),(.52,.78),(.62,.86),(.40,1.36),(.16,1.44),(.16,1.50),(.21,1.62),(.46,1.66),(.44,1.73),(.20,1.76),(.17,1.94),(-.17,1.94),(-.20,1.76),(-.44,1.73),(-.46,1.66),(-.21,1.62),(-.16,1.50),(-.16,1.44),(-.40,1.36),(-.62,.86),(-.52,.78),(-.30,1.05),(-.26,.80)]
papp('Pappe_1',[(kont,braun),([(-.33,.04),(-.11,.04),(-.05,.70),(.05,.70),(.11,.04),(.33,.04),(.25,.86),(-.25,.86)],blau),([(-.27,.88),(.27,.88),(.36,1.32),(.14,1.42),(-.14,1.42),(-.36,1.32)],rotl),(oval(0,1.56,.14,.15,16),haut_),([(-.44,1.67),(.44,1.67),(.42,1.72),(.18,1.75),(.15,1.92),(-.15,1.92),(-.18,1.75),(-.42,1.72)],gelb),([(-.14,1.44),(.14,1.44),(0,1.24)],wei),([(-.12,1.52),(.12,1.52),(.10,1.48),(-.10,1.48)],dunk),(oval(-.05,1.60,.018,.022,8),dunk),(oval(.05,1.60,.018,.022,8),dunk),(oval(.18,1.20,.05,.05,10),gelb)])
al=[(-.24,.02),(-.06,.02),(-.05,.55),(.05,.55),(.06,.02),(.24,.02),(.18,.62),(.20,1.0),(.46,.66),(.54,.72),(.26,1.18),(.08,1.22),(.10,1.28)]+oval(0,1.58,.34,.33,14,-1.1,math.pi+1.1)+[(-.10,1.28),(-.08,1.22),(-.26,1.18),(-.54,.72),(-.46,.66),(-.20,1.0),(-.18,.62)]
papp('Pappe_2',[(al,gruen),([(-.17,.60),(.17,.60),(.19,1.0),(.10,1.16),(-.10,1.16),(-.19,1.0)],mat('Silber',(.62,.66,.70),.3)),([(a*1.,b) for a,b in oval(-.13,1.56,.11,.07,14)],dunk),(oval(.13,1.56,.11,.07,14),dunk),(oval(-.10,1.59,.03,.02,8),wei),(oval(.16,1.59,.03,.02,8),wei),(oval(0,1.36,.07,.018,10),dunk),(oval(0,.90,.06,.06,12),lichtg)])
fa=[(-.26,.02),(-.06,.02),(-.05,.70),(.05,.70),(.06,.02),(.26,.02),(.24,1.05),(.34,1.40),(.42,1.92),(.33,1.94),(.20,1.46),(.10,1.44)]+oval(0,1.62,.20,.22,12,-.9,math.pi+.9)+[(-.10,1.44),(-.20,1.46),(-.33,1.94),(-.42,1.92),(-.34,1.40),(-.24,1.05)]
papp('Pappe_3',[(fa,dunk),([(-.25,.04),(-.07,.04),(-.05,.68),(.05,.68),(.07,.04),(.25,.04),(.23,.80),(-.23,.80)],blau),([(-.23,.82),(.23,.82),(.30,1.38),(.10,1.42),(-.10,1.42),(-.30,1.38)],ora),(oval(0,1.62,.15,.17,16),haut_),(oval(0,1.55,.06,.04,12,math.pi,2*math.pi),wei),(oval(-.055,1.66,.02,.025,8),dunk),(oval(.055,1.66,.02,.025,8),dunk),([(-.17,.95),(.17,.95),(.17,1.22),(-.17,1.22)],wei),([(-.12,1.0),(.12,1.0),(0,1.18)],rotl)])
# --- Zünder: Kiste mit Druckhebel
P=[box(.62,.62,.58,(0,0,.29),FR_,.03,2),box(.66,.66,.06,(0,0,.60),GB,.02,1),box(.66,.66,.08,(0,0,.05),GB,.02,1),platte([(-.10,0),(.02,.26),(-.02,.12),(.10,.26),(.0,-.02),(.05,.12)],-.325,-.315,gelb,(0,0,.18))]; join(P,'Zuender')
P=[rod((0,0,-.30),(0,0,.46),.035,chrom,10),rod((-.30,0,.46),(.30,0,.46),.05,dunk,10)]+[sph(.065,(s*.30,0,.46),rotl,10) for s in(-1,1)]; join(P,'Griff')
P=[laz([(.0,.0),(.29,.0),(.30,.02),(.30,.30),(.315,.32),(.30,.34),(.30,.58),(.315,.60),(.30,.62),(.30,.90),(.29,.92),(.0,.92)],FR_,22,s=1.6),laz([(.304,.38),(.304,.54)],gelb,22)]; fix(P[0]); join(P,'Fass')
# --- Fahnenpaar fürs Rennen, Ziel einer Kamerafahrt, Pfeil
P=[rod((0,0,0),(0,0,3.1),.05,wei,8),cyl(.28,.12,(0,0,.06),dunk,'Z',16)]; o=surf([[(.03+1.15*u,.10*math.sin(u*5)*u,2.95-.95*v) for v in(0,.5,1)] for u in np.linspace(0,1,8)],rotl); P+=[o,two(o)]; o=surf([[(.03+1.15*u,.10*math.sin(u*5)*u-.012,2.62-.28*v) for v in(0,1)] for u in np.linspace(0,1,8)],wei); P+=[o,two(o)]; o=surf([[(.03+1.15*u,.10*math.sin(u*5)*u+.012,2.62-.28*v) for v in(0,1)] for u in np.linspace(0,1,8)],wei); P+=[o,two(o)]; join(P,'Fahne')
P=[box(1.7,.08,1.1,(0,0,-.12),dunk,.02,1),box(1.7,.10,.22,(0,0,.56),dunk,.02,1)]; q=box(1.7,.10,.20,(0,0,.0),dunk,.02,1)
for i in range(4): P+=[platte([(-.80+i*.42,.46),(-.62+i*.42,.46),(-.50+i*.42,.66),(-.68+i*.42,.66)],s*.055-.004,s*.055+.004,wei) for s in(-1,1)]
S_=[q]+[platte([(-.80+i*.42,.09),(-.62+i*.42,.09),(-.50+i*.42,-.09),(-.68+i*.42,-.09)],s*.055-.004,s*.055+.004,wei) for i in range(4) for s in(-1,1)]
for o in S_: o.data.transform(Matrix.Translation((.85,0,0))); dreh(o,-.38,'Y'); o.data.transform(Matrix.Translation((-.85,0,.80)))
P+=S_+[schrift('ACTION',.36,.004,wei,(0,-.046,.10)),schrift('ACTION',.36,.004,wei,(0,.046,.10),math.pi)]+[box(1.4,.09,.02,(0,0,z),wei,.0,1) for z in(-.18,-.40)]; join(P,'Klappe')
o=poly([(0,.30),(.26,.02),(.11,.02),(.11,-.26),(-.11,-.26),(-.11,.02),(-.26,.02)],.07,mat('LichtP',(1,.5,.1),.4)); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.2 else None; join([o],'Pfeil')
# --- Modellflieger um Quakor, Haifischflosse, Steppenläufer, Windrad
P=[fix(laz([(.0,.95),(.10,.85),(.13,.4),(.12,-.2),(.04,-.9),(.0,-.92)],gelb,14))]; dreh(P[0],-math.pi/2,'X')
for s in(-1,1):
    for z in(-.08,.34): o=platte([(0,-.2),(1.05,-.16),(1.05,.16),(0,.2)],-.015,.015,rotl); dreh(o,-math.pi/2,'X'); o.data.transform(Matrix.Scale(s,4,(1,0,0))); fix(o); o.data.transform(Matrix.Translation((0,.35,z))); P.append(o)
    P+=[rod((s*.75,.35,-.08),(s*.75,.35,.34),.012,wei,5)]; o=platte([(0,-.10),(.36,-.08),(.36,.08),(0,.10)],-.01,.01,rotl); dreh(o,-math.pi/2,'X'); o.data.transform(Matrix.Scale(s,4,(1,0,0))); fix(o); o.data.transform(Matrix.Translation((0,-.80,.02))); P.append(o)
o=platte([(-.72,.05),(-.95,.05),(-.98,.34),(-.86,.34)],-.01,.01,rotl); dreh(o,math.pi/2,'Z'); P.append(o); o=cyl(.42,.01,(0,1.0,0),mat('Schleier',(.7,.7,.7),.5),'Y',20); P+=[o,sph(.05,(0,1.0,0),dunk,8),sph(.10,(0,.0,.14),haut_,10)]; join(P,'Modellflieger')
P=[]; pr_=[(-.95,.0),(-.55,.42),(-.12,1.02),(.10,1.22),(.10,.80),(.22,.30),(.42,.0)]
o=surf([[(sg*w*.14*(1-z/1.3)*(1-abs(2*t-1)**2),y0+(y1-y0)*t,z) for sg,t in [(1,t) for t in np.linspace(0,1,7)]+[(-1,t) for t in np.linspace(1,0,7)]] for z,y0,y1,w in((0,-.42,.95,1.6),(.3,-.24,.66,1.4),(.6,-.13,.42,1.2),(.9,-.10,.22,1.),(1.15,-.10,.0,.6),(1.24,-.10,-.08,.2))],FG_); fix(o); P+=[o,fix(surf([[((.42*math.sin(q))*(1-abs(v)**2.2),v*1.5,.30*math.cos(q)*(1-abs(v)**2.2)-.04) for q in np.linspace(-1.6,1.6,9)] for v in np.linspace(-.99,.99,15)],FG_)),box(.10,2.4,.06,(0,0,.03),dunk,.01,1)]; join(P,'Haiflosse')
P=[]; r=random.Random(5)
for i in range(34):
    a=Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1))).normalized(); b=a.cross(Vector((r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)))).normalized(); R_=r.uniform(.30,.46); q=[(a*math.cos(t)+b*math.sin(t))*R_*(1+.1*math.sin(3*t+i)) for t in np.linspace(0,r.uniform(3,6),12)]; P+=[rod(q[j],q[j+1],.007,braun,3) for j in range(11)]
join(P,'Steppenlaeufer')
P=[cyl(.24,.34,(0,0,0),dunk,'Y',18),sph(.24,(0,.17,0),FR_,16,(1,.6,1))]
for i in range(5):
    a=2*math.pi*i/5; o=surf([[((r_*math.cos(a)+w*math.sin(a)*-.30),.16*w*(1.6-r_)*1.0,(r_*math.sin(a)+w*math.cos(a)*.30)) for w in(-1,0,1)] for r_ in(.22,.7,1.15,1.54)],GB,s=1.4); P+=[o,two(o)]
join(P,'Fan')
# --- Fundstücke: goldene Filmrolle, Goldener Mops, Popcorn
P=[]
for s in(-1,1): P+=[ringz(.34,.022,(0,s*.10,0),gold,36,8)]; dreh(P[-1],math.pi/2,'X',(0,s*.10,0))
for s in(-1,1):
    o=laz([(.33,.0),(.31,.006),(.09,.006),(.07,.012),(.0,.012)],gold,36); dreh(o,-math.pi/2*s,'X'); o.data.transform(Matrix.Translation((0,s*.10,0))); P.append(o)
    for i in range(5): a=2*math.pi*i/5+.3; P.append(cyl(.072,.006,(.205*math.cos(a),s*.111,.205*math.sin(a)),dunk,'Y',16))
P+=[cyl(.265,.17,(0,0,0),dunk,'Y',32),cyl(.05,.27,(0,0,0),gold,'Y',14)]; o=surf([[(.26+.02*t*9,y,-.02-.5*t+.10*math.sin(t*5)) for y in(-.07,.07)] for t in np.linspace(0,.62,8)],dunk); P+=[o,two(o)]; join(P,'Filmrolle')
P=[cyl(.20,.10,(0,0,-.42),dunk,'Z',24),cyl(.17,.05,(0,0,-.35),gold,'Z',24),sph(.16,(0,-.02,-.16),gold,20,(.95,.9,1.2)),sph(.175,(0,.035,.17),gold,22,(1.05,.95,.95)),sph(.10,(0,.17,.12),dunk,16,(1.1,.6,.85)),sph(.032,(0,.235,.16),gold,10,(1.2,.7,.8))]+[sph(.034,(s*.075,.185,.215),wei,10) for s in(-1,1)]+[sph(.019,(s*.078,.213,.215),dunk,8) for s in(-1,1)]+[sph(.055,(s*.09,.09,-.28),gold,12,(.9,1.1,1.6)) for s in(-1,1)]+[sph(.06,(s*.12,.02,-.31),gold,12,(1,1.5,.8)) for s in(-1,1)]
for s in(-1,1): o=sph(.07,(0,0,0),dunk,12,(.35,.9,1.25)); dreh(o,s*.5,'Y'); o.data.transform(Matrix.Translation((s*.165,.05,.24))); P.append(o)
q=ringz(.045,.017,(0,0,0),gold,14,6); dreh(q,math.pi/2,'Y'); q.data.transform(Matrix.Translation((0,-.17,-.02))); P.append(q); join(P,'GoldMops')
P=[]
for i in range(12): A=np.linspace(2*math.pi*i/12,2*math.pi*(i+1)/12,3); o=surf([[((.15+.075*t)*math.cos(a),(.15+.075*t)*math.sin(a),-.30+.44*t) for t in(0,1)] for a in A],rotl if i%2 else wei); fix(o); P.append(o) if (o.data.polygons[0].normal@Vector(o.data.polygons[0].center*Vector((1,1,0))))>0 else (o.data.flip_normals(),P.append(o))
P.append(cyl(.15,.01,(0,0,-.30),wei,'Z',16)); r=random.Random(2)
for i in range(30): a=r.uniform(0,6.28); q=r.uniform(0,.20); P.append(sph(r.uniform(.040,.062),(q*math.cos(a),q*math.sin(a),.15+.13*(1-(q/.2)**2)+r.uniform(-.02,.03)),popc,6,(1,r.uniform(.7,1.1),r.uniform(.7,1.1))))
join(P,'PopcornTuete')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'ACTION'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Stuntauto':(-6,-4,0),'Rad':(-9.4,-5,.4),'Kransaeule':(-13,4,0),'Krankorb':(-10,-2,0),'Bahn_1':(-2.6,-5.6,0),'Bahn_2':(-.8,-6.4,0),'Bahn_3':(1.2,-6.8,0),'Rakete':(9,4,0),'Bankfassade':(0,8,0),'Auge':(4,-2,1.2),'Lid':(7,-2,1.2),'Felsbrocken':(12,0,1.7),'Pappe_1':(3.0,-7.5,0),'Pappe_2':(4.3,-7.5,0),'Pappe_3':(5.6,-7.5,0),'Zuender':(6.8,-8,0),'Griff':(6.8,-8,.6),'Fass':(7.8,-8,0),'Fahne':(-13,-2,0),'Klappe':(-6,-1,3.6),'Modellflieger':(-3,-2,4.4),'Haiflosse':(9.4,-6,0),'Steppenlaeufer':(1.6,-10.,.5),'Fan':(13,-4,2.),'Filmrolle':(-1.6,-12,1.2),'GoldMops':(-.4,-12,1.2),'PopcornTuete':(.8,-12,1.2),'Letter_A':(2.,-12,1.3),'Pfeil':(3.2,-12,1.2)}
rz={'Stuntauto':2.5,'Bahn_1':2.5,'Bahn_2':2.7,'Bahn_3':2.7,'Krankorb':2.4,'Auge':3.0,'Rakete':2.8,'Klappe':.3,'Modellflieger':2.4,'Haiflosse':2.2,'Fan':2.7,'GoldMops':2.8,'Filmrolle':.6}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,rz.get(o.name,.2 if o.name[:5]=='Pappe' else 0.))
    else: o.hide_render=True
for m,n in(('frot','fx_rot'),('fblau','fx_blau'),('fgrau','fx_grau'),('stahl','mx_stahl'),('sperr','gx_sperr'),('brett','weathered_planks'),('brettw','gx_brettw'),('brettb','gx_brettb'),('brettr','gx_brettr'),('gelb','px_gelb'),('zebra','hx_zebra'),('fels','gx_fels'),('folie','gx_folie'),('frosch','gx_frosch')):
    m=bpy.data.materials.get('T_'+m); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-22,4.6)").replace("c.data.lens=27","c.data.lens=29"))
