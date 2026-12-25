# Geisterkutsche, Geisterpferde, Teppich, Wagenradleuchter, Kanone, Rüstungen, Gespenster, Glocke, Zahnräder, Flickmonster, Skelette und Fundstücke (z oben, +y = Fahrtrichtung)
import os
_q=open('/home/claude/studio/rides_s.py').read(); _z=_q.split('\n')
exec('\n'.join(l for l in _z[:12] if not l.startswith('Y=')).split('# --- Stuntauto')[0])
EI,GO,ST_,EH,TA,SAM,TOR,QUA,TEP,BUC,KNO,KUE_=[T(n,c) for n,c in(('eisen',(.12,.12,.13)),('gold',(.8,.55,.2)),('stahl',(.5,.5,.5)),('eiche',(.3,.2,.12)),('taefer',(.12,.07,.05)),('samt',(.2,.03,.05)),('torholz',(.3,.2,.12)),('quader',(.4,.4,.4)),('teppichm',(.5,.05,.08)),('buch',(.2,.1,.08)),('knochen',(.6,.5,.4)),('kuerbis',(.8,.27,.03)))]
geist=mat('Geist',(.75,.95,.90),.5); geistd=mat('Geistauge',(.01,.02,.03),.5); kno=mat('Knochen',(.78,.70,.55),.6); pl_=mat('Pluesch',(.20,.10,.30),.9); plh=mat('PlueschHell',(.62,.42,.72),.9); aug_=mat('AugW',(.94,.93,.88),.25); rune=mat('Rune',(.4,1,.4),.4); kerz=mat('Kerze',(.90,.84,.70),.6); flam=mat('Flamme',(1,.62,.2),.4); metk=mat('Kugeleisen',(.07,.07,.08),.45); fl1,fl2,fl3,fl4=[mat('Flick%d'%i,c,.9) for i,c in enumerate(((.16,.34,.30),(.42,.20,.12),(.20,.18,.42),(.48,.40,.16)))]; lachs=mat('Zunge',(.75,.28,.28),.6)
rd=lambda P:[uvb(o) for o in P]
# --- Kutsche: schwarzer Wagenkasten mit Goldleisten, Kutschbock vorn, offenes Trittbrett hinten
def kast(y,z): return 1
prof=[(-1.55,1.55),(-1.45,.86),(-.95,.62),(.55,.62),(.95,.86),(1.05,1.55),(1.15,2.35),(-1.65,2.35)]   # Seitenansicht (y,z)
P=[]
for s in(-1,1): o=platte([(y,z) for y,z in prof],-.02,.02,TA); dreh(o,math.pi/2,'Z'); o.data.transform(Matrix.Translation((s*.72,0,0))); P.append(o)
Q=prof+[prof[0]]
for (y0,z0),(y1,z1) in zip(Q[:-1],Q[1:]): o=surf([[(x,y0,z0),(x,y1,z1)] for x in(-.72,.72)],TA,False); P+=[o,two(o)]
for s in(-1,1):
    P+=[rod((s*.75,y0,z0),(s*.75,y1,z1),.030,GO,6) for (y0,z0),(y1,z1) in zip(Q[:-1],Q[1:])]
    P+=[box(.05,.56,.62,(s*.735,-.68,1.86),lichtp,.01,1),box(.05,.50,.62,(s*.735,.36,1.86),lichtp,.01,1),box(.06,.62,.05,(s*.74,-.68,2.19),GO,.01,1),box(.06,.62,.05,(s*.74,-.68,1.53),GO,.01,1),box(.06,.56,.05,(s*.74,.36,2.19),GO,.01,1),box(.06,.56,.05,(s*.74,.36,1.53),GO,.01,1)]
    P+=[rod((s*.86,1.22,1.62),(s*.86,1.22,2.05),.02,EI,6),box(.16,.16,.26,(s*.86,1.22,2.12),lichtp,.02,1),laz([(.15,.0),(.01,.18)],EI,4,c=(s*.86,1.22,2.26))]
o=laz([(1.,.0),(.96,.16),(.72,.30),(.3,.38),(.01,.40)],TA,28); o.data.transform(Matrix.Diagonal((.86,1.50,1.,1.))); o.data.transform(Matrix.Translation((0,-.25,2.35))); P.append(o); P+=[laz([(.10,0),(.14,.08),(.05,.18),(.10,.26),(.01,.40)],GO,14,c=(x,y,2.42)) for x in(-.6,.6) for y in(-1.35,.85)]; P.append(laz([(.16,0),(.22,.10),(.08,.24),(.01,.50)],GO,14,c=(0,-.25,2.72)))
P+=[box(1.5,.62,.09,(0,1.42,1.30),EH,.02,1),box(1.4,.5,.12,(0,1.38,1.72),SAM,.04,2),box(1.4,.10,.5,(0,1.10,1.96),SAM,.04,2),box(1.4,.05,.55,(0,1.76,1.02),TA,.02,1),box(1.5,.72,.07,(0,-1.96,.92),EH,.02,1)]+[rod((s*.6,-1.6,.9),(s*.6,1.9,.72),.05,EI,8) for s in(-1,1)]+[rod((-.98,y,.62 if y<0 else .52),(.98,y,.62 if y<0 else .52),.055,EI,8) for y in(-1.25,1.45)]
P+=[rod((0,1.9,.72),(0,4.5,.95),.045,EH,8),rod((-.95,2.35,.80),(.95,2.35,.80),.04,EH,8)]; join(rd(P) if False else P,'Kutsche')
def rad(n,r):
    P=[dreh(ringz(r-.05,.055,(0,0,0),EH,36,8),math.pi/2,'Y'),dreh(ringz(r,.03,(0,0,0),EI,36,6),math.pi/2,'Y'),dreh(cyl(.11,.24,(0,0,0),GO,'Z',14),math.pi/2,'Y')]
    for i in range(10): a=2*math.pi*i/10; P.append(rod((0,.08*math.cos(a),.08*math.sin(a)),(0,(r-.06)*math.cos(a),(r-.06)*math.sin(a)),.026,EH,6))
    join(P,n)
rad('Kutschrad',.62); rad('Kutschradk',.50)
# --- Geisterpferd aus der Pferdefigur, rund 1,9 m hoch, blickt nach +y
bpy.ops.import_scene.gltf(filepath='/home/claude/dl/mod/horse_statue_01/1k/horse_statue_01_1k.gltf'); H=[o for o in bpy.context.selected_objects if o.type=='MESH']; bpy.ops.object.select_all(action='DESELECT')
for o in H: o.select_set(True)
bpy.context.view_layer.objects.active=H[0]; len(H)>1 and bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
if o.data.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
o.data.shape_keys and o.shape_key_clear(); m_=o.modifiers.new('d','DECIMATE'); m_.ratio=3200/max(1,len(o.data.polygons)); bpy.ops.object.modifier_apply(modifier='d'); V_=np.array([v.co for v in o.data.vertices]); print('Pferd',V_.min(0),V_.max(0)); np.save('/tmp/pferd.npy',V_)
o.data.transform(Matrix.Rotation(PFA:=float(__import__('os').environ.get('PF','1.5708')),4,'Z')); V_=np.array([v.co for v in o.data.vertices]); lo,hi=V_.min(0),V_.max(0); k=2.05/(hi[2]-lo[2]); o.data.transform(Matrix.Scale(k,4)@Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2]))); o.data.materials.clear(); o.data.materials.append(geist)
for c in list(o.users_collection): c.objects.unlink(o)
col.objects.link(o); [pp.__setattr__('material_index',0) for pp in o.data.polygons]; join([o],'Geisterpferd')
# --- Teppich: fein unterteilt, damit er im Wind wogt
nx,ny=13,25; W_,L_=1.9,3.1; U=np.array([[(i/(nx-1),j/(ny-1)) for j in range(ny)] for i in range(nx)]); f=lambda i,j,dz:((i/(nx-1)-.5)*W_,(j/(ny-1)-.5)*L_,dz); o=surf([[f(i,j,.03) for j in range(ny)] for i in range(nx)],TEP,uv=U); o2=surf([[f(i,j,-.0) for j in range(ny)] for i in range(nx)],SAM); [q.data.flip_normals() for q in(o,) if q.data.polygons[0].normal.z<0]; [q.data.flip_normals() for q in(o2,) if q.data.polygons[0].normal.z>0]; P=[o,o2]
for i in range(20):
    x=(i/19-.5)*W_
    for s in(-1,1): P.append(rod((x,s*L_/2,.02),(x+.01*(i%3-1),s*(L_/2+.20),-.03),.018,GO,5))
for s in(-1,1): P+=[rod((s*W_/2,-L_/2,.015),(s*W_/2,L_/2,.015),.03,GO,6)]
join(P,'Teppich')
# --- Wagenradleuchter: Ring 1,7 m, acht Speichen, zwölf Kerzen, vier Ketten bis 1,9 m
P=[ringz(1.7,.09,(0,0,0),EH,48,8),ringz(1.7,.035,(0,0,.10),EI,48,6),ringz(.75,.06,(0,0,0),EH,32,8),laz([(.01,-.35),(.18,-.22),(.10,0),(.16,.12),(.05,.9)],EI,14)]+[rod((.1*math.cos(a),.1*math.sin(a),0),(1.7*math.cos(a),1.7*math.sin(a),0),.05,EH,8) for a in np.radians(range(0,360,45))]
for a in np.radians(range(15,375,30)): x,y=1.7*math.cos(a),1.7*math.sin(a); P+=[laz([(.04,.08),(.12,.12),(.12,.15)],EI,10,c=(x,y,0)),cyl(.045,.26,(x,y,.27),kerz,'Z',8),sph(.045,(x,y,.47),flam,8,(1,1,1.9))]
P+=[rod((1.7*math.cos(a),1.7*math.sin(a),.05),(0,0,1.9),.022,EI,6) for a in np.radians((0,90,180,270))]; join(P,'Leuchter')
# --- Burgkanone: Lafette und Rohr (Drehpunkt = Schildzapfen)
P=[]
for s in(-1,1): o=platte([(-1.5,.10),(1.0,.10),(1.0,.95),(.55,1.12),(.15,1.05),(-.5,.75),(-1.5,.45)],-.06,.06,EH); dreh(o,math.pi/2,'Z'); o.data.transform(Matrix.Translation((s*.42,0,0))); P.append(o); P+=[dreh(cyl(.34,.14,(0,0,0),EH,'Z',22),math.pi/2,'Y',(0,0,0))]; P[-1].data.transform(Matrix.Translation((s*.60,.62,.34))); P+=[dreh(cyl(.28,.14,(0,0,0),EH,'Z',22),math.pi/2,'Y',(0,0,0))]; P[-1].data.transform(Matrix.Translation((s*.60,-1.05,.28))); P+=[box(.03,2.3,.06,(s*.49,-.2,.30),EI,.01,1)]
P+=[box(.9,.2,.2,(0,.70,.45),EH,.02,1),box(.9,.2,.2,(0,-1.1,.40),EH,.02,1)]+[rod((-.72,y,z),(.72,y,z),.05,EI,8) for y,z in((.62,.34),(-1.05,.28))]; join(rd(P),'Lafette')
P=[lay([(-1.05,.01),(-1.0,.10),(-.92,.13),(-.86,.06),(-.80,.30),(-.66,.40),(-.35,.42),(.0,.38),(.7,.34),(1.35,.32),(1.45,.40),(1.60,.42),(1.66,.33),(1.66,.30),(1.0,.30),(.95,.01)],EI,28)]+[dreh(ringz(r,.035,(0,0,0),GO,32,6),math.pi/2,'X',(0,0,0)) for r in(.42,.38,.35)]
for q,y in zip(P[1:],(-.40,.05,.9)): q.data.transform(Matrix.Translation((0,y,0)))
P+=[rod((-.55,0,0),(.55,0,0),.075,EI,12)]; [fix(P[0])]; join(P,'Kanonenrohr')
P=[sph(.24,(0,0,0),metk,18)]; join(P,'Kugel')
# --- Rüstung (Kopf getrennt) mit Hellebarde
def bein(s): return [laz([(.09,.02),(.11,.12),(.075,.42),(.095,.50),(.085,.56),(.12,.80),(.13,.90)],ST_,14,c=(s*.15,0,0)),box(.13,.32,.09,(s*.15,.07,.05),ST_,.04,2),sph(.085,(s*.15,.03,.50),GO,10)]
P=bein(-1)+bein(1)+[laz([(.20,.86),(.27,.92),(.24,1.02),(.25,1.12),(.31,1.32),(.30,1.46),(.18,1.54),(.10,1.58)],ST_,22,f=None),ringz(.245,.022,(0,0,1.04),GO,24,6),platte([(-.10,1.42),(.10,1.42),(.02,1.10),(-.02,1.10)],.29,.31,GO)]
for s in(-1,1): P+=[sph(.14,(s*.37,0,1.44),ST_,14,(1,1,.85)),rod((s*.40,0,1.40),(s*.46,.05,1.12),.075,ST_,10),sph(.075,(s*.46,.05,1.12),GO,10),rod((s*.46,.05,1.12),(s*.44,.30,.98),.06,ST_,10),sph(.075,(s*.44,.32,.98),EI,10)]
P+=[rod((.44,.34,.02),(.44,.34,2.15),.022,EH,8),platte([(0,1.72),(.26,1.66),(.30,1.92),(.06,1.90)],-.012,.012,ST_,(.44,.34,0)),platte([(0,1.80),(-.14,1.76),(-.12,1.88)],-.012,.012,ST_,(.44,.34,0)),laz([(.05,2.10),(.06,2.16),(.01,2.42)],ST_,4,c=(.44,.34,0))]; join(P,'Ruestung')
P=[laz([(.115,-.14),(.145,-.06),(.15,.06),(.12,.17),(.05,.23),(.01,.24)],ST_,20),box(.24,.05,.035,(0,.135,.03),geistd,.005,1),platte([(-.02,-.10),(.02,-.10),(.02,.18),(-.02,.18)],.140,.165,GO)]+[sph(.018,(s*.05,.158,.03),lichtg,8) for s in(-1,1)]+[sph(.055,(0,-.02-.05*i,.27+.05*math.sin(i*.9)),rotl,8) for i in range(5)]; join(P,'Helm')
# --- Gespenst: Laken mit Wellensaum, Arme, Augenhöhlen
P=[]; A=np.linspace(0,2*math.pi,41); pr=[(.02,.62),(.17,.59),(.29,.46),(.33,.26),(.34,.02),(.37,-.25),(.42,-.52),(.47,-.80)]
o=surf([[(r*(1+(.10*math.sin(7*a)*(j/7)**2))*math.cos(a),r*(1+(.10*math.sin(7*a)*(j/7)**2))*math.sin(a),z+(.07*math.sin(5*a+1) if j==7 else 0)) for j,(r,z) in enumerate(pr)] for a in A],geist); P.append(fix(o))
for s in(-1,1): P+=[rod((s*.28,.05,.12),(s*.50,.26,.16),.075,geist,10),sph(.085,(s*.51,.28,.17),geist,10)]+[sph(.062,(s*.105,.275,.38),geistd,12,(1,.5,1.35))]
P.append(sph(.05,(0,.325,.20),geistd,12,(1,.4,1.5))); join(P,'Gespenst')
# --- Glocke, Klöppel, Zahnräder, Zeiger, Pendel
P=[laz([(.95,-1.35),(1.0,-1.28),(.84,-1.05),(.66,-.70),(.58,-.30),(.50,-.10),(.30,.02),(.01,.05)],GO,36),laz([(.95,-1.35),(.86,-1.30),(.60,-.70),(.50,-.25),(.01,-.05)],EI,36),ringz(.86,.03,(0,0,-1.10),GO,40,6),ringz(.60,.03,(0,0,-.36),GO,36,6),dreh(ringz(.16,.05,(0,0,0),EI,18,8),math.pi/2,'X',(0,0,0))]; P[1].data.flip_normals(); P[-1].data.transform(Matrix.Translation((0,0,.16))); join(P,'Glocke')
P=[rod((0,0,0),(0,0,-1.15),.04,EI,8),sph(.17,(0,0,-1.22),EI,14)]; join(P,'Kloeppel')
def zahn(n,R,z_,m,d=.16,sp=6):   # flaches Zahnrad um z, Oberseite bei 0
    P=[]; k=z_; A=[]; 
    for i in range(k):
        for f_,r in((0,R),(.22,R),(.32,R+.20),(.68,R+.20),(.78,R)): a=2*math.pi*(i+f_)/k; A.append((r*math.cos(a),r*math.sin(a)))
    o=platte([(x,y) for x,y in A],-d,0,m); dreh(o,-math.pi/2,'X') ; o.data.transform(Matrix.Diagonal((1,1,1,1))); zz=[v.co.z for v in o.data.vertices]; o.data.transform(Matrix.Translation((0,0,-max(zz)))); P.append(o)
    P+=[ringz(R*.86,.05,(0,0,.01),GO,48,6),ringz(R*.30,.05,(0,0,.01),GO,32,6),laz([(R*.16,0),(R*.14,.10),(.01,.12)],EI,20)]
    for i in range(sp): a=2*math.pi*i/sp; q=box(R*.52,R*.10,.05,(R*.58,0,.015),EI,.01,1); dreh(q,a,'Z'); P.append(q)
    join(rd(P),n)
zahn('Zahnrad',3.15,28,GO); zahn('Zahnradk',1.25,14,EI,.14,5)
P=[box(.10,.04,1.45,(0,0,.62),EI,.01,1),platte([(-.16,1.25),(.16,1.25),(0,1.62)],-.02,.02,EI),laz([(.12,-.03),(.12,.03),(.01,.04)],EI,16)]; dreh(P[-1],math.pi/2,'X'); join(P,'ZeigerG'); P=[box(.14,.04,.95,(0,0,.40),EI,.01,1),platte([(-.20,.80),(.20,.80),(0,1.14)],-.02,.02,EI)]; join(P,'ZeigerK')
P=[rod((0,0,0),(0,0,-3.2),.05,GO,8),dreh(laz([(.62,-.05),(.66,.0),(.62,.05),(.01,.09)],GO,30),math.pi/2,'X')]; P[-1].data.transform(Matrix.Translation((0,0,-3.4))); P.append(two(P[-1])); join(P,'Pendel')
# --- Flickmonster „Fritz Flicken“: liegt auf dem Tisch, setzt sich auf (Drehpunkt = Hüfte, sitzt aufrecht entlang z)
P=[sph(.52,(0,0,.52),fl1,20,(1,.86,1.05)),sph(.40,(.02,.02,1.22),fl2,20,(1.05,.92,.95)),sph(.30,(-.10,.28,.50),fl4,14,(1,.6,1.1))]
for s,m,h in((-1,fl3,.35),(1,fl4,.30)): P+=[rod((s*.44,0,.80),(s*.78,.16,.50),.13,m,12),sph(.13,(s*.78,.16,.50),m,12),rod((s*.78,.16,.50),(s*.70,.52,.42),.12,fl1 if s<0 else fl2,12),sph(.17,(s*.70,.60,.42),m,14)]+[sph(.06,(s*.70+d,.74,.44),fl2,8) for d in(-.09,0,.09)]
P+=[sph(.16,(-.36,.0,1.52),fl3,12,(1,.5,1)),sph(.16,(.40,.0,1.50),fl4,12,(1,.5,1)),sph(.115,(-.15,.34,1.30),aug_,14),sph(.055,(-.14,.44,1.31),dunk,10)]+[dreh(cyl(.10,.03,(0,0,0),gold,'Z',18),math.pi/2,'X')]; P[-1].data.transform(Matrix.Translation((.17,.39,1.30)))
P+=[rod((.13,.41,1.26),(.21,.41,1.34),.012,dunk,5),rod((.21,.41,1.26),(.13,.41,1.34),.012,dunk,5)]+[box(.34,.05,.03,(.02,.375,1.09),dunk,.01,1),box(.06,.05,.09,(-.07,.385,1.05),wei,.01,1),box(.05,.05,.07,(.11,.385,1.055),wei,.01,1)]
for a in np.linspace(-1.0,1.0,9): P.append(rod((.52*math.sin(a)*.98,.44*math.cos(a)+.01,.80),(.52*math.sin(a+.05)*.98,.44*math.cos(a+.05)+.01,.92),.012,wei,5))
P+=[rod((s*.30,-.05,1.14),(s*.44,-.05,1.14),.05,ST_,10) for s in(-1,1)]; join(P,'Flick')
P=[]
for s,m in((-1,fl4),(1,fl3)): P+=[rod((s*.24,.1,.16),(s*.26,.90,.17),.16,m,12),sph(.17,(s*.26,.95,.17),fl1,12),sph(.19,(s*.26,1.05,.28),fl2,14,(1,.7,1.3))]
join(P,'Flickbein')
# --- Tanzendes Skelett
def schaedel(m,k=1.,c=(0,0,0)): 
    P=[sph(.15*k,(c[0],c[1]-.01*k,c[2]+.04*k),m,18,(1,1.12,1)),box(.17*k,.15*k,.12*k,(c[0],c[1]+.05*k,c[2]-.09*k),m,.04*k,2)]+[sph(.042*k,(c[0]+s*.062*k,c[1]+.140*k,c[2]+.03*k),geistd,10,(1,.6,1.15)) for s in(-1,1)]+[sph(.02*k,(c[0],c[1]+.150*k,c[2]-.035*k),geistd,8,(1,.6,1.5))]+[box(.006*k,.01*k,.05*k,(c[0]+x*k,c[1]+.128*k,c[2]-.115*k),geistd,.0,1) for x in(-.05,-.025,0,.025,.05)]; return P
P=schaedel(kno,1.,(0,0,1.56))+[rod((0,0,.92),(0,0,1.42),.028,kno,8),sph(.11,(0,0,.92),kno,12,(1.3,.7,.7))]
for i,z in enumerate((1.06,1.14,1.22,1.30)): q=ringz(.13+.014*i,.013,(0,0,0),kno,20,5); q.data.transform(Matrix.Diagonal((1,.72,1,1))); q.data.transform(Matrix.Translation((0,.02,z))); P.append(q)
for s in(-1,1): P+=[rod((0,0,1.36),(s*.21,0,1.36),.018,kno,6),rod((s*.21,0,1.36),(s*.40,.03,1.52 if s>0 else 1.12),.020,kno,6),rod((s*.40,.03,1.52 if s>0 else 1.12),(s*.36,.10,1.80 if s>0 else .90),.017,kno,6),sph(.04,(s*.36,.10,1.83 if s>0 else .87),kno,8),rod((s*.09,0,.90),(s*.13,.08,.47),.025,kno,6),rod((s*.13,.08,.47),(s*.12,0,.05),.021,kno,6),box(.08,.18,.04,(s*.12,.05,.03),kno,.02,1)]
join(P,'Skelett')
# --- Fundstücke: Plüschfledermaus, Goldschädel, Kürbislaterne
P=[sph(.13,(0,0,0),pl_,16,(1,.85,1.08)),sph(.10,(0,.045,-.03),plh,14,(.9,.8,.95))]
for s in(-1,1): P+=[laz([(.045,0),(.035,.06),(.01,.11)],pl_,8,c=(s*.07,0,.10)),sph(.026,(s*.045,.108,.045),aug_,10),sph(.013,(s*.045,.130,.047),dunk,8),platte([(-.015,.0),(.015,.0),(0,-.035)],.108,.120,wei,(s*.025,0,-.015))]; o=platte([(0,.06),(.10,.13),(.24,.15),(.38,.06),(.31,-.02),(.24,.0),(.18,-.08),(.11,-.03),(.02,-.07)] if s>0 else [(0,.06),(-.10,.13),(-.24,.15),(-.38,.06),(-.31,-.02),(-.24,.0),(-.18,-.08),(-.11,-.03),(-.02,-.07)],-.008,.008,pl_,(s*.10,-.02,0)); P.append(o)
join(P,'Fledermaus')
P=schaedel(gold,1.15,(0,0,.05))+[cyl(.16,.05,(0,0,-.20),dunk,'Z',20),cyl(.13,.05,(0,0,-.15),gold,'Z',20)]; join(P,'Goldschaedel')
A=np.linspace(0,2*math.pi,61); pr=[(.03,-.19),(.14,-.18),(.235,-.09),(.25,.02),(.21,.13),(.12,.19),(.02,.17)]; kue=mat('Kuerbis',(.86,.30,.04),.5); kin=mat('KuerbisGlut',(1,.72,.2),.4)
o=surf([[(r*(1-.07*abs(math.cos(5*a)))*math.cos(a),r*(1-.07*abs(math.cos(5*a)))*math.sin(a),z) for r,z in pr] for a in A],kue); P=[fix(o),rod((0,0,.15),(.04,.0,.28),.03,gruen,8)]
for s in(-1,1): P.append(platte([(s*.03,.02),(s*.15,.02),(s*.10,.11)],.205,.245,kin))
P.append(platte([(-.15,-.03),(-.09,-.06),(-.05,-.03),(0,-.07),(.05,-.03),(.09,-.06),(.15,-.03),(.09,-.12),(0,-.14),(-.09,-.12)],.215,.250,kin)); join(P,'Kuerbislaterne')
# --- Tore: Kürbisfackeln am Weg, magischer Ring, Pfeil
P=[rod((0,0,0),(0,0,2.1),.06,EI,8),laz([(.05,2.05),(.20,2.12),(.22,2.20)],EI,12)]; o=surf([[(r*1.25*(1-.07*abs(math.cos(5*a)))*math.cos(a),r*1.25*(1-.07*abs(math.cos(5*a)))*math.sin(a),2.42+1.25*z) for r,z in pr] for a in A],kue); P.append(fix(o)); P+=[platte([(s*.04,2.44),(s*.19,2.44),(s*.12,2.56)],.25,.30,kin) for s in(-1,1)]+[platte([(-.19,2.38),(0,2.33),(.19,2.38),(.11,2.27),(-.11,2.27)],.26,.31,kin)]; join(P,'Kuerbisfackel')
P=[]; q=ringz(4.,.15,(0,0,0),GO,72,10); dreh(q,math.pi/2,'X'); P.append(q); q=ringz(3.80,.05,(0,0,0),rune,72,6); dreh(q,math.pi/2,'X'); P.append(q)
for a in np.radians(range(0,360,45)): S_=[(.42*(1 if i%2==0 else .42)*math.cos(math.radians(36*i-90)),.42*(1 if i%2==0 else .42)*math.sin(math.radians(36*i-90))) for i in range(10)]; P.append(platte(S_,-.06,.06,rune,(4*math.cos(a),0,4*math.sin(a))))
join(rd(P),'Ring')
P=[poly([(-.10,-.5),(.10,-.5),(.10,.05),(.26,.05),(0,.5),(-.26,.05),(-.10,.05)],.08,gold)] if 'poly' in globals() else [box(.2,1.,.08,(0,0,0),gold)]; join(P,'Pfeil')
# --- Runenplatte (Schalter), Drehregal, Orgelhauch, Netz im Brunnen, Kürbisdeckel
P=[laz([(.98,.0),(.95,.07),(.74,.10),(.70,.06)],QUA,10),cyl(.70,.05,(0,0,.03),dunk,'Z',10)]; join(rd(P),'Taster')
P=[laz([(.66,.0),(.66,.12),(.60,.16),(.01,.165)],lichtp,10)]; S_=[(.42*(1 if i%2==0 else .42)*math.cos(math.radians(36*i-90)),.42*(1 if i%2==0 else .42)*math.sin(math.radians(36*i-90))) for i in range(10)]; join(P,'Tasterkappe')
P=[]; o=surf([[(x,y,z) for z in(0,3.5)] for x,y in((-1.6,.16),(1.6,.16))],BUC,False,uv=np.array([[(0,0),(0,1)],[(.9143,0),(.9143,1)]],float)); P.append(o); o2=surf([[(x,y,z) for z in(0,3.5)] for x,y in((-1.6,-.16),(1.6,-.16))],BUC,False,uv=np.array([[(0,0),(0,1)],[(.9143,0),(.9143,1)]],float)); P.append(o2)
if P[0].data.polygons[0].normal.y<0: P[0].data.flip_normals()
if P[1].data.polygons[0].normal.y>0: P[1].data.flip_normals()
P+=[uvb(box(.08,.42,3.6,(s*1.6,0,1.8),EH,.01,1)) for s in(-1,1)]+[uvb(box(3.28,.42,.08,(0,0,z),EH,.01,1)) for z in(.04,3.58)]; join(P,'Drehregal')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'GESPNT'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Kutsche':(-6,2,0),'Geisterpferd':(-9.4,-.5,0),'Teppich':(1.6,2,1.4),'Leuchter':(6.4,3,1.6),'Lafette':(10.6,1,0),'Kanonenrohr':(10.6,1,1.05),'Ruestung':(-3.,-5,0),'Helm':(-3.,-5,1.72),'Gespenst':(-1.2,-6,1.1),'Glocke':(13.4,6,3.),'Zahnrad':(4,10,3.4),'Flick':(2.0,-5,0),'Flickbein':(2.0,-5,0),'Skelett':(4.4,-6,0),'Fledermaus':(-4.8,-9.4,.7),'Goldschaedel':(-3.6,-9.4,.6),'Kuerbislaterne':(-2.5,-9.4,.6),'Kuerbisfackel':(6.4,-6,0),'Taster':(8.4,-6.5,0),'Tasterkappe':(8.4,-6.5,.05),'Ring':(-13,9,4.2),'Pfeil':(-1.4,-9.4,.8),'Letter_G':(-.4,-9.4,.7),'Letter_P':(.5,-9.4,.7),'Drehregal':(-13.,0,0),'Pendel':(13.4,0,4.4)}
rz={'Kutsche':2.5,'Geisterpferd':2.6,'Teppich':.4,'Lafette':2.4,'Kanonenrohr':2.4,'Ruestung':2.9,'Helm':2.9,'Gespenst':3.0,'Flick':3.1,'Flickbein':3.1,'Skelett':3.1,'Fledermaus':3.1,'Goldschaedel':2.9,'Kuerbislaterne':3.1,'Kuerbisfackel':3.1,'Drehregal':2.7}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(1.2 if o.name=='Zahnrad' else 0,0,rz.get(o.name,0.))
    else: o.hide_render=True
for m,n in(('eisen','mx_stahl'),('gold','mx_messing'),('stahl','mx_stahl'),('eiche','medieval_wood'),('taefer','dark_paneled_wood'),('samt','kx_samt'),('torholz','wooden_gate'),('quader','medieval_blocks_05'),('buch','kx_buch'),('teppichm','kx_teppichm')):
    m=bpy.data.materials.get('T_'+m)
    if m and os.path.exists(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'): t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-20,4.6)").replace("c.data.lens=27","c.data.lens=24"))
