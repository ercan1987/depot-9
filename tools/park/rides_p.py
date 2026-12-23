# Bewegte Fahrgeschäfte und Sammelobjekte des Parks (Blender-Achsen: z oben, -y = Godot +z)
src=open('/home/claude/work/items.py').read(); exec(src[:src.index('# --- Buchstaben')]); exec(src[src.index('def lathe(pr,m'):src.index('P=[lathe([(.10')]); exec(src[src.index('def poly(pts'):src.index('hexa=lambda')])
import sys
HQ='-kurz' not in sys.argv
def T(n,c=(1,1,1),r=.5,m=0.): return bpy.data.materials.get('T_'+n) or mat('T_'+n,c,r,m)
rot,tue,gel,cre,dbl,lil,stl,plk,mk1,mk2,schf=T('rot',(.7,.06,.05)),T('tuerkis',(.06,.45,.45)),T('gelb',(.9,.55,.06)),T('creme',(.82,.75,.6)),T('dblau',(.06,.17,.5)),T('lila',(.22,.08,.33)),T('steel',(.4,.38,.36),.5,.6),T('steg',(.45,.3,.2)),T('markise',(.7,.1,.1)),T('markise2',(.1,.45,.45)),T('schiff',(.5,.33,.2))
bulb=mat('Birne',(1,.75,.4),.4); rub=mat('Gummi',(.035,.034,.036),.6); lea=mat('Polster',(.42,.05,.045),.45); leb=mat('Polster2',(.12,.10,.09),.5); chrom=chrome; spie=mat('Spiegel',(.85,.88,.92),.05,1.0); stoff=mat('Laken',(.86,.88,.84),.8); aug=mat('Auge',(.02,.02,.025),.3); glut=mat('Glut',(1.,.25,.05),.4); gelbg=mat('Lack',(1,1,1),.25)
def uvb(o,s=2.6):
    l=o.data.uv_layers.active or o.data.uv_layers.new(name='UVMap')
    for p in o.data.polygons:
        n=p.normal; a=max(range(3),key=lambda i:abs(n[i]))
        for li in p.loop_indices: v=o.data.vertices[o.data.loops[li].vertex_index].co; l.data[li].uv=((v.y,v.z) if a==0 else (v.x,v.z) if a==1 else (v.x,v.y)); l.data[li].uv/=s
    return o
def rod(a,b,r,m,seg=8):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d.length,vertices=seg,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler()); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth_by_angle(angle=.7); return o
def sph(r,loc,m,seg=12,sc=(1,1,1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r,segments=seg,ring_count=max(4,seg//2+1),location=loc); o=bpy.context.object; o.scale=sc; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def ringz(R,r,loc,m,seg=48,ms=8): bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=seg,minor_segments=ms,location=loc); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
def surf(P,m,smooth=True,s=2.6,uv=None):
    P=np.asarray(P,float); nu,nv=P.shape[:2]; me=bpy.data.meshes.new('s'); me.from_pydata([tuple(p) for p in P.reshape(-1,3)],[],[(a*nv+b,(a+1)*nv+b,(a+1)*nv+b+1,a*nv+b+1) for a in range(nu-1) for b in range(nv-1)]); me.materials.append(m); o=bpy.data.objects.new('s',me); col.objects.link(o)
    l=me.uv_layers.new(name='UVMap'); 
    if uv is None: U=np.zeros((nu,nv,2)); U[1:,:,0]=np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=2),0); U[:,1:,1]=np.cumsum(np.linalg.norm(np.diff(P,axis=1),axis=2),1); U/=s
    else: U=uv
    for p in me.polygons:
        for li in p.loop_indices: l.data[li].uv=U.reshape(-1,2)[me.loops[li].vertex_index]
    if smooth: me.shade_smooth()
    return o
def laz(pr,m,seg=40,s=2.6,c=(0,0,0),f=None):   # Drehkörper um z
    A=np.linspace(0,2*math.pi,seg+1); P=[[(c[0]+r*math.cos(a)*(1 if f is None else f(a,j)),c[1]+r*math.sin(a)*(1 if f is None else f(a,j)),c[2]+z) for j,(r,z) in enumerate(pr)] for a in A]; return surf(P,m,s=s)
def dach(pr,m,seg,k):   # Markise: Streifen laufen zur Spitze
    A=np.linspace(0,2*math.pi,seg+1); return surf([[(r*math.cos(a),r*math.sin(a),z) for r,z in pr] for a in A],m,uv=np.array([[(a/(2*math.pi)*k,j*.5) for j in range(len(pr))] for a in A]))
def two(o,m2=None):   # Rückseite ergänzen
    q=o.copy(); q.data=o.data.copy(); col.objects.link(q); q.data.flip_normals()
    if m2: q.data.materials.clear(); q.data.materials.append(m2)
    return q
B=lambda *a,**k: uvb(box(*a,**{**dict(bev=.01,seg=1),**k}))
# ---------------- Riesenrad (Achse = Godot z = Blender -y)
WR=12.; P=[]
def torY(R,r,y,m,seg=80): o=ringz(R,r,(0,0,0),m,seg,6); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')); o.data.transform(Matrix.Translation((0,y,0))); return uvb(o)
for y in(-.95,.95):
    P+=[torY(WR,.075,y,rot),torY(WR-1.1,.055,y,rot),torY(3.2,.05,y,rot,40)]
    for k in range(10):
        a=k*math.pi/5; b=a+math.pi/10; c,s=math.cos(a),math.sin(a); P.append(uvb(rod((.4*c,y*.8,.4*s),(WR*c,y,WR*s),.05,rot,7)))
        for g in(a,a+math.pi/5): P.append(uvb(rod((WR*math.cos(b),y,WR*math.sin(b)),((WR-1.1)*math.cos(g+ (0 if g==a else 0)),y,(WR-1.1)*math.sin(g)),.032,rot,6)))
for k in range(10): a=k*math.pi/5; c,s=math.cos(a),math.sin(a); P.append(uvb(rod((WR*c,-1.02,WR*s),(WR*c,1.02,WR*s),.06,stl,8)))
P.append(uvb(cyl(.55,1.9,(0,0,0),gel,'Y',20)))
for y in(-1.06,1.06):
    for k in range(60): a=k*math.pi/30; P.append(sph(.06,(WR*math.cos(a),y,WR*math.sin(a)),bulb,5))
    for k in range(10):
        a=k*math.pi/5
        for r in np.arange(1.6,WR-1.2,1.35): P.append(sph(.05,(r*math.cos(a),y*(.8+.2*r/WR)*.99,r*math.sin(a)),bulb,5))
join(P,'Rad')
def gondel(n,m,mk):
    P=[]; F=-2.15; P.append(uvb(cyl(1.02,.10,(0,0,F-.05),plk,'Z',28))); P.append(laz([(1.02,F-.16),(1.16,F-.09),(1.2,F+.02),(1.01,F+.02)],m,28)); P.append(laz([(.2,F-.22),(1.02,F-.16)],m,28))
    A=[a for a in np.linspace(0,2*math.pi,29)]
    for s in(-1,1):   # Brüstungen nur vorn/hinten, seitlich offen
        q=np.linspace(math.radians(52),math.radians(128),11)*s; W=[[(1.2*math.cos(a),1.2*math.sin(a),F+z) for z in(.0,.30,.62)] for a in q]; o=surf(W,m); P+=[o,two(o,cre)]; P.append(uvb(rod(W[0][2],W[-1][2],.0001,stl,4))) if False else None
        for a,b in zip(W[:-1],W[1:]): P.append(rod(a[2],b[2],.03,chrom,6))
        for a in(q[0],q[-1]): P.append(uvb(rod((1.18*math.cos(a),1.18*math.sin(a),F),(.95*math.cos(a),.95*math.sin(a),-.18),.035,gel,7)))
    o=dach([(1.42,-.32),(.9,-.10),(.0,.05)],mk,24,2); P+=[o,two(o)]; P.append(uvb(rod((0,-.9,0),(0,.9,0),.05,stl,8))); P.append(uvb(rod((0,0,-.1),(0,0,.0),.06,stl,8)))
    for k in range(12): a=k*math.pi/6; P.append(sph(.045,(1.42*math.cos(a),1.42*math.sin(a),-.34),bulb,6))
    join(P,n)
gondel('Gondel_1',tue,mk1); gondel('Gondel_2',gel,mk2); gondel('Gondel_3',dbl,mk1)
# ---------------- Karussell (Ursprung: Oberkante Plattform)
R=6.05; P=[laz([(R,0),(4,0),(2,0),(0,0)],plk,48,s=2.4),laz([(R,-.22),(R,0)],rot,48),laz([(R+.02,-.02),(R+.02,.02),(R-.06,.03)],stl,48)]
for k in range(12):
    a,b=k*math.pi/6,(k+1)*math.pi/6; fq=lambda q,r,z:(r*math.cos(q),r*math.sin(q),z); m=[cre,spie][k%2]; P.append(surf([[fq(a,1.25,0),fq(a,1.05,3.6)],[fq(b,1.25,0),fq(b,1.05,3.6)]],m,False)); P.append(uvb(rod(fq(a,1.27,0),fq(a,1.07,3.6),.045,gold,6)))
o=dach([(6.45,3.55),(3.2,4.7),(.35,5.7),(.0,5.75)],mk1,48,5); P+=[o,two(o,cre)]; e=[]
A=np.linspace(0,2*math.pi,97); sc=[[(6.46*math.cos(a),6.46*math.sin(a),3.58),(6.46*math.cos(a),6.46*math.sin(a),3.02-.16*abs(math.sin(a*8)))] for a in A]; o=surf(sc,rot); P+=[o,two(o)]; P+=[uvb(ringz(6.46,.05,(0,0,3.58),gel,64,6)),sph(.22,(0,0,5.9),gold,14)]
for k in range(48): a=k*math.pi/24; P.append(sph(.05,(6.5*math.cos(a),6.5*math.sin(a),3.46),bulb,6))
join(P,'Karussell')
# Pferde: Statue verkleinern, Sockel weg, drei Lackfarben
bpy.ops.import_scene.gltf(filepath='/home/claude/dl/mod/horse_statue_01/1k/horse_statue_01_1k.gltf'); H=[o for o in bpy.context.selected_objects if o.type=='MESH']; bpy.ops.object.select_all(action='DESELECT')
for o in H: o.select_set(True)
bpy.context.view_layer.objects.active=H[0]
if len(H)>1: bpy.ops.object.join()
h=bpy.context.view_layer.objects.active; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); co=np.array([v.co for v in h.data.vertices]); print('Pferd',len(h.data.polygons),co.min(0),co.max(0))
import bmesh; h.shape_key_clear()
bm=bmesh.new(); bm.from_mesh(h.data); zc=co[:,2].min()+(co[:,2].max()-co[:,2].min())*.085; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<zc],context='VERTS'); bm.to_mesh(h.data); bm.free()
d=h.modifiers.new('d','DECIMATE'); d.ratio=min(1,1500/max(1,sum(len(p.vertices)-2 for p in h.data.polygons))); bpy.context.view_layer.objects.active=h; bpy.ops.object.modifier_apply(modifier='d'); co=np.array([v.co for v in h.data.vertices]); c=(co.min(0)+co.max(0))/2; k=1.75/(co[:,2].max()-co[:,2].min()); h.data.transform(Matrix.Scale(k,4)@Matrix.Translation((-c[0],-c[1],-co[:,2].min()))); co=np.array([v.co for v in h.data.vertices]); lx=co.max(0)-co.min(0); print('Pferd skaliert',lx)
if lx[1]>lx[0]: h.data.transform(Matrix.Rotation(math.pi/2,4,'Z'))
for i,cc in enumerate(((.86,.82,.74),(.55,.09,.07),(.10,.36,.38))):
    o=h.copy(); o.data=h.data.copy(); col.objects.link(o); o.data.materials.clear(); o.data.materials.append(mat('PferdLack%d'%i,cc,.28)); o.data.shade_smooth(); q=[o,rod((0,0,-.7),(0,0,3.3),.035,gold,8),uvb(cyl(.2,.05,(-.05,0,1.08),lea,'Z',14))]; join(q,'Pferd_%d'%(i+1))
bpy.data.objects.remove(h)
# ---------------- Schiffschaukel (Ursprung: Achse, Rumpf hängt 7.3 darunter)
Lh=4.7; x=np.linspace(-Lh,Lh,29); dk=lambda q:-7.3+.052*q*q; wd=lambda q:1.35*np.sqrt(np.clip(1-(q/(Lh+.35))**4,0,1)); P=[surf([[(q,-wd(q)*.98,dk(q)),(q,0,dk(q)),(q,wd(q)*.98,dk(q))] for q in x],plk,s=2.2)]
for s in(-1,1):
    o=surf([[(q,s*(wd(q)+.02),dk(q)+.62+.05*(abs(q)/Lh)**3*8),(q,s*(wd(q)+.10),dk(q)+.15),(q,s*wd(q)*.80,dk(q)-.55),(q,s*wd(q)*.25,dk(q)-.95),(q,0,dk(q)-1.02)] for q in x],schf,s=2.4); P+=[o]; o2=surf([[(q,s*wd(q)*.97,dk(q)),(q,s*(wd(q)-.02),dk(q)+.62+.05*(abs(q)/Lh)**3*8)] for q in x],rot); P+=[o2,two(o),two(o2)]
    for a,b in zip(x[:-1],x[1:]): P.append(rod((a,s*wd(a),dk(a)+.64+.05*(abs(a)/Lh)**3*8),(b,s*wd(b),dk(b)+.64+.05*(abs(b)/Lh)**3*8),.045,gel,6))
    for g in(-1,1): P.append(uvb(rod((g*2.4,s*1.35,dk(2.4)+.1),(g*.12,s*1.5,0),.075,dbl,8)))
    P.append(uvb(rod((-2.4,s*1.36,dk(2.4)+2.2),(2.4,s*1.36,dk(2.4)+2.2),.05,dbl,7))) if False else None
P.append(uvb(cyl(.32,3.3,(0,0,0),gel,'Y',18)))
for g in(-1,1):   # Teufelskopf vorn und hinten
    X=g*(Lh+.42); Zz=dk(Lh)+1.0; P+=[uvb(rod((g*(Lh-.1),0,dk(Lh)-.2),(X,0,Zz),.26,rot,12)),uvb(sph(.46,(X,0,Zz+.22),rot,18,(1.1,.9,1.))),uvb(sph(.24,(X+g*.4,0,Zz+.05),rot,12,(1.1,1.1,.8)))]
    for s in(-1,1): P+=[sph(.11,(X+g*.36,s*.2,Zz+.36),bulb,10),sph(.05,(X+g*.46,s*.21,Zz+.37),aug,8)]; P+=[uvb(rod((X-g*.05,s*.3,Zz+.5),(X-g*.12,s*.62,Zz+.95),.10,cre,8)),uvb(rod((X-g*.12,s*.62,Zz+.95),(X+g*.12,s*.66,Zz+1.32),.055,cre,7))]
    for i in range(5): P.append(rod((X+g*.58,-.16+i*.08,Zz-.06),(X+g*.60,-.16+i*.08,Zz-.2),.028,white,5))
join(P,'Schiff')
# ---------------- Achterbahnwagen (Fahrtrichtung Godot -z = Blender +y)
def wagen(n,front,m,m2):
    P=[]; L=1.18; y=np.linspace(-L,L+(.55 if front else 0),14)
    def hw(q): return .66 if q<L*.6 or not front else .66*max(.18,1-((q-L*.6)/(L*.4+.55))**2*.9)
    def ht(q): return .60 if q<.55 or not front else .60-.30*((q-.55)/(L-.0))**1.3
    for s in(-1,1): o=surf([[(s*hw(q)*.86,q,.12),(s*hw(q)*1.04,q,.30),(s*hw(q)*1.0,q,ht(q)),(s*hw(q)*.88,q,ht(q)+.03)] for q in y],m,s=2.); P+=[o,two(o)]
    P.append(B(1.2,2.36,.06,(0,0,.14),stl)); P.append(B(1.24,.08,.62,(0,-L,.42),m)); 
    if front: P+=[surf([[(-hw(q)*.88,q,ht(q)+.03),(0,q,ht(q)+.10),(hw(q)*.88,q,ht(q)+.03)] for q in y if q>.42],m2,s=2.),poly([(.10,.34),(-.20,-.02),(-.03,-.02),(-.12,-.36),(.20,.06),(.03,.06)],.02,gelbg)]; b=P[-1]; b.data.transform(Matrix.Translation((0,1.12,.555))@Matrix.Rotation(-.22,4,'X')@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Scale(.8,4)); P.append(two(P[-2])); [P.append(sph(.075,(s*.36,1.62,.30),bulb,10)) for s in(-1,1)]
    for q in((.0,-.92) if front else (.55,-.55)):   # Sitzreihen
        P+=[box(1.08,.46,.14,(0,q,.30),lea,.03,2),box(1.08,.13,.62,(0,q-.27,.62),lea,.04,2,(.16,0,0))]
        for s in(-1,1): P.append(box(.40,.14,.20,(s*.28,q-.32,1.02),lea,.04,2)); P.append(rod((s*.5,q+.32,.34),(s*.5,q+.24,.66),.022,chrom,7))
        P.append(rod((-.5,q+.24,.66),(.5,q+.24,.66),.032,rub,8))
    for s in(-1,1):
        for q in(-.85,.85): P+=[cyl(.13,.07,(s*.55,q,.10),rub,'Y',14)]; w=P[-1]; w.rotation_euler=(0,math.pi/2,0); P.append(B(.10,.30,.16,(s*.62,q,.06),stl))
    P.append(uvb(rod((0,-L-.32,.16),(0,-L,.16),.04,stl,7))) ; join(P,n)
wagen('Wagen_1',True,dbl,gel); wagen('Wagen_2',False,dbl,gel)
# ---------------- Autoscooter
def scooter(n,m):
    P=[]; A=np.linspace(0,2*math.pi,33); rr=lambda a,k:((.62*k)*np.sign(math.cos(a))*abs(math.cos(a))**.62,(.98*k)*np.sign(math.sin(a))*abs(math.sin(a))**.62)
    pr=[(1.0,.10),(1.13,.16),(1.15,.26),(1.05,.33)]; P.append(surf([[(*rr(a,k),z) for k,z in pr] for a in A],rub,s=1.)); P.append(surf([[(*rr(a,k),z) for k,z in((1.05,.33),(1.0,.52),(.86,.62),(.70,.60))] for a in A],m,s=1.6)); P.append(surf([[(*rr(a,k),z) for k,z in((.70,.60),(.66,.30))] for a in A],leb,s=1.)); P.append(box(.80,1.2,.04,(0,0,.30),leb,0,1))
    P+=[box(.86,.40,.16,(0,-.36,.40),lea,.04,2),box(.86,.14,.50,(0,-.62,.68),lea,.05,2,(.18,0,0)),uvb(sph(.36,(0,.62,.52),m,16,(1.,1.05,.55))),cyl(.13,.02,(0,.24,.76),rub,'Z',18),rod((0,.40,.55),(0,.24,.75),.02,chrom,6),rod((0,-.86,.5),(0,-.92,4.15),.02,chrom,6),sph(.05,(0,-.92,4.18),bulb,8)]
    for s in(-1,1): P.append(sph(.08,(s*.30,.90,.50),bulb,10))
    join(P,n)
scooter('Scooter_1',rot); scooter('Scooter_2',tue); scooter('Scooter_3',gel)
# ---------------- Gespenst: Laken über unsichtbarem Kopf
A=np.linspace(0,2*math.pi,41); pr=[(.0,1.98),(.16,1.95),(.27,1.84),(.31,1.66),(.30,1.50),(.36,1.36),(.46,1.05),(.52,.70),(.60,.35),(.70,.10)]
P=[surf([[(r*(1+.16*(j/9)**2*math.sin(a*7))*math.cos(a),r*(1+.16*(j/9)**2*math.sin(a*7))*math.sin(a),z+.07*(j/9)**3*math.sin(a*5+1)) for j,(r,z) in enumerate(pr)] for a in A],stoff,s=2.)]; P.append(two(P[0]))
for s in(-1,1): P+=[sph(.062,(s*.115,-.265,1.72),aug,12,(1,.5,1.45))]; a=surf([[(s*(.36+.30*t),-.10-.34*t+dy*(.11-.03*t),1.34-.02*t+dz*(.11-.02*t)-.16*t*(dz<0)) for dy,dz in((0,1),(-1,.2),(-.6,-1),(.6,-1),(1,.2),(0,1))] for t in(0,.35,.7,1.)],stoff,s=2.); P+=[a,two(a)]
P.append(sph(.075,(0,-.285,1.52),aug,12,(1,.5,1.3))); join(P,'Geist')
# ---------------- Trampoline und Schleudern
P=[uvb(ringz(.98,.07,(0,0,.16),gel,36,8)),uvb(cyl(.92,.02,(0,0,.15),mk1,'Z',32))]
for k in range(8): a=k*math.pi/4; P.append(uvb(rod((.98*math.cos(a),.98*math.sin(a),.14),(1.05*math.cos(a),1.05*math.sin(a),0),.035,stl,6)))
for k in range(28): a=k*math.pi/14; P.append(rod((.9*math.cos(a),.9*math.sin(a),.16),(.97*math.cos(a),.97*math.sin(a),.16),.010,chrom,4))
join(P,'Trampolin')
P=[uvb(cyl(.95,.10,(0,0,.05),rot,'Z',28)),uvb(cyl(.70,.05,(0,0,.12),cre,'Z',24)),cyl(.32,.05,(0,0,.15),lea,'Z',20)]   # Hau den Lukas: Säule steht dahinter
X=1.35; P+=[B(.62,.16,4.6,(0,X,2.3),dbl),B(.44,.04,4.2,(0,X-.09,2.3),cre)]
for k in range(9): P.append(B(.40,.02,.05,(0,X-.115,.55+k*.45),[gel,rot][k%2]))
for s in(-1,1):
    for k in range(13): P.append(sph(.045,(s*.32,X-.08,.25+k*.35),bulb,6))
P+=[laz([(.34,4.55),(.30,4.75),(.16,4.95),(.0,4.98)],gold,20,c=(0,X,.05)),poly([(.10,.34),(-.20,-.02),(-.03,-.02),(-.12,-.36),(.20,.06),(.03,.06)],.03,gelbg)]; P[-1].data.transform(Matrix.Translation((0,X-.12,4.15))); join(P,'Lukas')
P=[uvb(ringz(.92,.05,(0,0,.03),stl,32,6))]+[uvb(B(1.8*math.sqrt(max(.02,1-(k/6.5)**2)),.05,.03,(0,k*.14,.02),stl)) for k in range(-6,7)]; join(P,'Gitter')
# ---------------- Sammelobjekte
for ch in 'KIRMES':
    exec("for ch in ['%s']:\n"%ch+src[src.index("    cu=bpy.data.curves.new(ch,'FONT')"):src.index('# --- Geldb')]) if False else None
i0=src.index("font=bpy.data.fonts.load"); i1=src.index("# --- Geldb"); exec(src[i0:i1].replace("'DEPOT'","'KIRMES'"))
c=Image.new('RGB',(512,256),(238,176,62)); d=ImageDraw.Draw(c); d.rectangle((16,16,495,239),outline=(150,34,22),width=8); d.rectangle((60,16,64,240),fill=(150,34,22)); d.text((256,92),'FREIFAHRT',font=f('Anton.ttf',84),fill=(150,34,22),anchor='mm'); d.text((276,176),'DONNERPFEIL · 1 PERSON',font=f('BarlowB.ttf',32),fill=(60,30,24),anchor='mm'); grain(c,5).save('lvl/ticket.png')
tick=mat('Ticket',(1,1,1),.5,.15,'/home/claude/park/lvl/ticket.png'); a=np.linspace(0,1,15); P=[]
for s in(-1,1):
    e=np.linspace(-.36,.36,19); o=surf([[(x,s*.006+.03*math.sin(x*7),z*(.17+(.012 if i%2 else 0)*(abs(x)>.34))) for z in(-1,1)] for i,x in enumerate(e)],tick,uv=np.array([[((x/.72+.5) if s<0 else 1-(x/.72+.5),(z+1)/2) for z in(-1,1)] for x in e])); 
    if s>0: o.data.flip_normals()
    P.append(o)
join(P,'Ticket')
fell=mat('Fell',(.92,.62,.20),.55,.35); fell2=mat('Fell2',(.98,.84,.55),.6,.1); P=[sph(.20,(0,0,-.10),fell,20,(1,.9,1.1)),sph(.165,(0,-.02,.20),fell,20),sph(.12,(0,-.12,-.10),fell2,14,(1,.6,1.1)),sph(.075,(0,-.15,.16),fell2,14,(1.1,.8,.85)),sph(.026,(0,-.215,.185),aug,10,(1.3,.8,.9)),sph(.10,(0,-.0,.03),rot,12,(1.25,1.1,.22))]
for s in(-1,1): P+=[sph(.062,(s*.125,0,.325),fell,12,(1,.6,1)),sph(.036,(s*.125,-.03,.325),fell2,10,(1,.5,1)),sph(.075,(s*.20,-.06,-.02),fell,12,(1.5,.9,.9)),sph(.09,(s*.12,-.12,-.29),fell,12,(.95,1.25,.9)),sph(.05,(s*.12,-.225,-.29),fell2,10,(1,.4,1)),sph(.020,(s*.062,-.155,.235),aug,8)]
join(P,'Teddy')
zucker=mat('Zucker',(.72,.02,.03),.07); P=[laz([(.0,-.15),(.08,-.165),(.15,-.11),(.185,0),(.18,.10),(.13,.17),(.05,.175),(0,.145)],zucker,28),cyl(.016,.42,(0,0,-.34),plk,'Z',10),laz([(.0,-.19),(.10,-.175),(.13,-.13)],zucker,24)]; join(P,'Apfel')
# ---- Umgebungsverdeckung in Eckpunktfarben
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=32 if HQ else 4; w=bpy.data.worlds.new('w'); s.world=w; w.light_settings.distance=1.2
for o in out: o.hide_render=True
for o in out:
    o.hide_render=False
    for c in list(o.data.color_attributes): o.data.color_attributes.remove(c)
    o.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); o.data.color_attributes.active_color_index=0; o.data.color_attributes.render_color_index=0
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); n=len(o.data.vertices); a=np.empty(n*4,'f'); o.data.color_attributes[0].data.foreach_get('color',a); a=a.reshape(-1,4); v=np.clip(a[:,:3].mean(1)*1.05,.12,1); a[:,:3]=v[:,None]; a[:,3]=1; o.data.color_attributes[0].data.foreach_set('color',a.ravel()); o.hide_render=True
for o in out: o.hide_render=False; print(o.name,sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in o.dimensions],len(o.data.materials))
bpy.ops.export_scene.gltf(filepath='out/rides.glb',export_format='GLB',export_animations=False,export_vertex_color='ACTIVE')
# Vorschau
TX={'rot':'px_rot','tuerkis':'px_tuerkis','gelb':'px_gelb','creme':'px_creme','dblau':'px_blau','lila':'px_lila','steel':'rust_coarse_01','steg':'wooden_planks','markise':'px_markise','markise2':'px_markise2','schiff':'worn_planks'}
for m in bpy.data.materials:
    if m.name.startswith('T_') and m.name[2:] in TX: n=TX[m.name[2:]]; t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
    if m.name=='Birne': b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.55,.2,1); b.inputs['Emission Strength'].default_value=4
pos={'Rad':(-13,14,12.4),'Karussell':(5,6,0),'Schiff':(17,12,9),'Gondel_1':(-8,-2,2.6),'Gondel_2':(-5,-2,2.6),'Wagen_1':(-2.4,-3,0),'Wagen_2':(-.4,-3,0),'Scooter_1':(2,-3,0),'Scooter_2':(3.8,-3,0),'Geist':(5.8,-3,0),'Trampolin':(8,-3,0),'Lukas':(10.6,-3,0),'Pferd_1':(1,-7,0),'Pferd_2':(3,-7,0),'Ticket':(-3.4,-9,.8),'Teddy':(-2.4,-9,.8),'Apfel':(-1.6,-9,.8),'Letter_K':(-.6,-9,.8)}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,.5 if o.name[:5] in('Wagen','Scoot','Geist','Pferd','Teddy') else 0)
    else: o.hide_render=True
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,-.02)); s.cycles.samples=24; s.cycles.use_denoising=True; s.render.resolution_x=1500; s.render.resolution_y=800; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/home/claude/dl/hdri/spruit_sunrise/spruit_sunrise_2k.hdr'); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0]); s.view_settings.exposure=1.
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(c); c.location=(1,-19,4.2); c.rotation_euler=(math.radians(84),0,0); c.data.lens=27; s.camera=c; s.render.image_settings.file_format='JPEG'; s.render.filepath='/tmp/rides.jpg'; bpy.ops.render.render(write_still=True)
