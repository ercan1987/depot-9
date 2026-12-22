# Sammelobjekte: Buchstaben, Mixtape, Geldbündel, Holzkiste
import bpy, math, random, numpy as np
from mathutils import Matrix, Vector
from PIL import Image, ImageDraw, ImageFont
bpy.ops.wm.read_factory_settings(use_empty=True); col=bpy.context.scene.collection; random.seed(3)
f=lambda n,s:ImageFont.truetype('/home/claude/work/fonts/'+n,s)
# --- Texturen
rng=np.random.default_rng(4)
def grain(im,a): x=np.asarray(im).astype(float)+rng.normal(0,a,(im.height,im.width,1)); return Image.fromarray(x.clip(0,255).astype(np.uint8))
c=Image.new('RGB',(512,256),(196,210,176)); d=ImageDraw.Draw(c); d.rectangle((14,14,497,241),outline=(44,92,60),width=7); d.rectangle((28,28,483,227),outline=(92,134,96),width=2)
for k in range(44): d.arc((150-k*3,30-k*2,362+k*3,226+k*2),k*7,k*7+120,fill=(150,176,140),width=1)
d.ellipse((176,34,336,222),fill=(214,224,194),outline=(44,92,60),width=6); d.text((222,24),'9',font=f('Anton.ttf',150),fill=(38,84,54))
for x,y in((40,30),(398,30),(40,160),(398,160)): d.text((x,y),'50',font=f('Anton.ttf',54),fill=(38,84,54))
d.text((40,108),'DEPOTBANK',font=f('BarlowB.ttf',26),fill=(60,104,72)); grain(c,5).save('char/note.png')
c=Image.new('RGB',(512,300),(238,228,204)); d=ImageDraw.Draw(c); d.rectangle((0,96,512,132),fill=(222,92,38)); d.rectangle((0,138,512,156),fill=(236,184,52)); d.rectangle((0,162,512,172),fill=(40,38,44)); d.text((26,8),'MIXTAPE',font=f('Anton.ttf',66),fill=(34,32,36)); d.text((420,2),'A',font=f('Anton.ttf',74),fill=(222,92,38)); d.text((28,236),'DEPOT 9 · 60 MIN',font=f('Marker.ttf',34),fill=(54,60,120)); grain(c,4).save('char/label.png')
def mat(n,c,r,m=0,img=None):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if img: t=M.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); M.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    return M
gold=mat('Gold',(.95,.62,.20),.22,1); enam=mat('Enamel',(.86,.20,.05),.16); paper=mat('Note',(1,1,1),.8,0,'/home/claude/work/char/note.png'); edge=mat('Edge',(.70,.76,.62),.9); band=mat('Band',(.80,.24,.10),.55); plast=mat('Plastic',(.045,.043,.05),.24); lab=mat('Label',(1,1,1),.6,0,'/home/claude/work/char/label.png'); chrome=mat('Chrome',(.85,.86,.88),.18,1); white=mat('White',(.88,.87,.84),.35); glass=mat('Window',(.30,.17,.08),.08)
wood=mat('Wood',(1,1,1),.85,0,'/home/claude/depot-9/assets/tex/planks_c.jpg'); iron=mat('Iron',(.20,.19,.19),.5,.8)
out=[]
def done(o,n):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.transform_apply(location=False,rotation=True,scale=True); o.name=n; o.data.name=n; out.append(o)
def join(os_,n):
    bpy.ops.object.select_all(action='DESELECT')
    for o in os_: o.select_set(True)
    bpy.context.view_layer.objects.active=os_[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); o.name=n; o.data.name=n; out.append(o); return o
def box(sx,sy,sz,loc,m,bev=.004,seg=2,rot=(0,0,0),uvs=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz); bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.data.materials.append(m)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'; bpy.ops.object.modifier_apply(modifier='b')
    if uvs:
        l=o.data.uv_layers.active or o.data.uv_layers.new()
        for p in o.data.polygons:
            for li in p.loop_indices: v=o.data.vertices[o.data.loops[li].vertex_index].co; l.data[li].uv=uvs(v,p.normal)
    bpy.ops.object.shade_smooth_by_angle(angle=.6) if hasattr(bpy.ops.object,'shade_smooth_by_angle') else None
    return o
def cyl(r,h,loc,m,axis='Y',seg=24,bev=.002):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=seg,location=loc,rotation=(math.pi/2,0,0) if axis=='Y' else (0,0,0)); o=bpy.context.object; o.data.materials.append(m)
    bpy.ops.object.shade_smooth_by_angle(angle=.6); return o
def tor(R,r,loc,m,seg=40):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=seg,minor_segments=10,location=loc,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o
# --- Buchstaben: emaillierte Front, goldene Fase, dünner Goldring
font=bpy.data.fonts.load('/home/claude/work/fonts/Anton.ttf')
for ch in 'DEPOT':
    cu=bpy.data.curves.new(ch,'FONT'); cu.body=ch; cu.font=font; cu.size=1.16; cu.extrude=.060; cu.bevel_depth=.020; cu.bevel_resolution=3; cu.resolution_u=5; cu.align_x='CENTER'; cu.align_y='CENTER'; o=bpy.data.objects.new(ch,cu); col.objects.link(o); o.rotation_euler=(math.pi/2,0,0)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    co=np.array([v.co for v in o.data.vertices]); o.data.transform(Matrix.Translation((-(co[:,0].min()+co[:,0].max())/2,0,-(co[:,2].min()+co[:,2].max())/2)))
    o.data.materials.clear(); o.data.materials.append(gold); o.data.materials.append(enam)
    for p in o.data.polygons: p.material_index=1 if abs(p.normal.y)>.995 else 0
    bpy.ops.object.shade_smooth_by_angle(angle=.7)
    join([o,tor(.60,.017,(0,0,0),gold,56),tor(.655,.008,(0,0,0),enam,56)],'Letter_'+ch)
# --- Geldbündel: leicht versetzte Scheine, Banderole
def noteuv(v,n): return (v.x/.46+.5,v.y/.225+.5) if abs(n.z)>.5 else (.5,.03)
P=[]
for k in range(7):
    z=(k-3)*.0165; o=box(.46+random.uniform(-.004,.004),.225,.0150,(random.uniform(-.008,.008),random.uniform(-.006,.006),z),paper if k in(0,6) else edge,.0025,1,(0,0,random.uniform(-.03,.03)),noteuv if k in(0,6) else None)
    
    P.append(o)
b=box(.075,.236,.128,(0,0,.002),band,.006,2); P.append(b); o=join(P,'Cash'); o.rotation_euler=(math.pi/2-.35,0,0); bpy.ops.object.transform_apply(location=False,rotation=True,scale=False)
# --- Kassette
P=[box(.66,.105,.42,(0,0,0),plast,.018,3)]
for s in(-1,1):
    y=s*.054; P.append(box(.56,.006,.27,(0,y,.045),lab,.0,1,(0,0,0),lambda v,n,s=s:((v.x*s*-1)/.56+.5 if True else 0,v.z/.27+.5)))
    P.append(box(.30,.008,.086,(0,s*.0565,.030),plast,.004,2)); P.append(box(.12,.009,.052,(0,s*.0585,.030),glass,.003,1)); P.append(box(.36,.018,.072,(0,s*.052,-.160),plast,.006,2))
    for x in(-.098,.098):
        P.append(cyl(.031,.012,(x,s*.058,.030),white,seg=28)); P.append(cyl(.017,.016,(x,s*.0585,.030),plast,seg=6))
        for a in range(6): q=a*math.pi/3; P.append(box(.006,.017,.011,(x+.021*math.cos(q),s*.0585,.030+.021*math.sin(q)),plast,0,1,(0,-q+math.pi/2,0)))
    for x,z in((-.305,.185),(.305,.185),(-.305,-.185),(.305,-.185)): P.append(cyl(.010,.008,(x,y,z),chrome,seg=12))
    for x in(-.10,.10): P.append(cyl(.014,.006,(x,s*.0605,-.165),glass,seg=16))
join(P,'Tape')
# --- Holzkiste mit Rahmen, Brettern, Nägeln (jedes Brett liegt auf genau einer Planke der Textur, Maserung längs)
S=.82; P=[]
def board(sx,sz,loc,ax,rot=(0,0,0),th=.026):
    k=random.randrange(1,8); u0=(30+57.5*k+4)/512; du=49/512; v0=random.random(); w=sz if ax=='x' else sx; fl=random.choice((-1,1))
    def uv(v,n):
        a,c=(v.x,v.z) if ax=='x' else (v.z,v.x)
        if abs(n.y)<.5: c=(v.y/th)*w*.4
        return (u0+du*(.5+max(-.5,min(.5,c/w))),v0+a*.62*fl)
    return box(sx,th,sz,loc,wood,.004,1,rot,uv)
P.append(box(S-.06,S-.06,S-.06,(0,0,0),plast,0,1))
def face(R):
    L=[]; w=(S-.02)/5
    for k in range(5): L.append(board(S-.03,w-.011,(0,-(S/2-.034),-S/2+.01+w*(k+.5)),'x',(0,random.uniform(-.007,.007),0)))
    for z in(-1,1): L.append(board(S,.10,(0,-(S/2-.012),z*(S/2-.05)),'x'))
    for x in(-1,1): L.append(board(.10,S-.20,(x*(S/2-.05),-(S/2-.012),0),'z'))
    L.append(board(.09,(S-.2)*1.33,(0,-(S/2-.016),0),'z',(0,math.pi/4,0)))
    for x in(-1,1):
        for z in(-1,1):
            for q in(-.018,.018): L.append(cyl(.007,.008,(x*(S/2-.05)+q,-(S/2+.003),z*(S/2-.05)+q*.6),iron,seg=6))
    for o in L: o.data.transform(o.matrix_basis); o.matrix_basis=Matrix.Identity(4); o.data.transform(R)
    return L
for a in range(4): P+=face(Matrix.Rotation(a*math.pi/2,4,'Z'))
P+=face(Matrix.Rotation(-math.pi/2,4,'X'))
join(P,'Crate')
# --- Spraydose
P=[cyl(.085,.30,(0,0,-.03),mat('CanBody',(.10,.42,.85),.28,.2),'Z',28),cyl(.087,.05,(0,0,.02),mat('CanStripe',(.95,.88,.70),.4),'Z',28),cyl(.088,.018,(0,0,.075),enam,'Z',28),tor(.080,.010,(0,0,0),chrome,28),tor(.080,.010,(0,0,0),chrome,28),cyl(.052,.05,(0,0,.165),chrome,'Z',24),cyl(.034,.07,(0,0,.215),enam,'Z',20),cyl(.012,.03,(0,-.03,.225),white,'Y',10)]
P[3].rotation_euler=(0,0,0); P[3].location=(0,0,-.178); P[4].rotation_euler=(0,0,0); P[4].location=(0,0,.12)
bpy.ops.mesh.primitive_cone_add(radius1=.083,radius2=.05,depth=.045,vertices=28,location=(0,0,.143)); o=bpy.context.object; o.data.materials.append(chrome); P.append(o); join(P,'Can')
# --- Goldene Rolle: Skateboard-Rolle mit Lager
def lathe(pr,m,seg=40):
    V=[];F=[]; n=len(pr)
    for k in range(seg):
        a=2*math.pi*k/seg
        for r,y in pr: V.append((r*math.cos(a),y,r*math.sin(a)))
    for k in range(seg):
        for j in range(n-1): a=k*n+j;b=((k+1)%seg)*n+j; F.append((a,b,b+1,a+1))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); o=bpy.data.objects.new('l',me); col.objects.link(o); me.materials.append(m)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); bpy.ops.object.shade_smooth_by_angle(angle=.6); return o
P=[lathe([(.10,-.10),(.17,-.115),(.235,-.095),(.262,-.05),(.27,0),(.262,.05),(.235,.095),(.17,.115),(.10,.10)],gold),lathe([(.045,-.085),(.10,-.09),(.10,.09),(.045,.085),(.045,-.085)],chrome),tor(.074,.012,(0,-.09,0),enam,24),tor(.074,.012,(0,.09,0),enam,24),cyl(.03,.24,(0,0,0),iron,'Y',16)]
join(P,'Wheel')
# --- Stoppuhr
wm=mat('Dial',(.93,.90,.82),.35); red=mat('RedLac',(.80,.05,.03),.2)
P=[cyl(.21,.085,(0,0,0),red,'Y',40),cyl(.185,.095,(0,0,0),wm,'Y',40),tor(.20,.018,(0,-.045,0),chrome,40),tor(.20,.018,(0,.045,0),chrome,40),cyl(.03,.08,(0,0,.24),chrome,'Z',16),cyl(.045,.04,(0,0,.285),red,'Z',16)]
for sgn in(-1,1):
    y=sgn*.05
    for k in range(12): a=k*math.pi/6; P.append(box(.010 if k%3 else .018,.004,.03 if k%3 else .045,(.155*math.sin(a),y,.155*math.cos(a)),iron,0,1,(0,a,0)))
    P.append(box(.014,.006,.13,(.035*sgn,y+sgn*.002,.052),iron,0,1,(0,.6*sgn,0))); P.append(box(.010,.006,.10,(-.04*sgn,y+sgn*.002,.02),red,0,1,(0,-1.1*sgn,0))); P.append(cyl(.016,.012,(0,y,0),iron,'Y',12))
join(P,'Clock')
# --- Bonusmarken: sechseckige Münzen mit Symbol
def poly(pts,h,m,y=0):
    n=len(pts); V=[(x,y-h/2,z) for x,z in pts]+[(x,y+h/2,z) for x,z in pts]; F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    me=bpy.data.meshes.new('p'); me.from_pydata(V,[],F); o=bpy.data.objects.new('p',me); col.objects.link(o); me.materials.append(m); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
    b=o.modifiers.new('b','BEVEL'); b.width=.010; b.segments=2; bpy.ops.object.modifier_apply(modifier='b'); return o
hexa=lambda r:[(r*math.cos(math.pi/6+k*math.pi/3),r*math.sin(math.pi/6+k*math.pi/3)) for k in range(6)]
def sym_text(t,sz,m):
    cu=bpy.data.curves.new('t','FONT'); cu.body=t; cu.font=font; cu.size=sz; cu.extrude=.085; cu.bevel_depth=.006; cu.align_x='CENTER'; cu.align_y='CENTER'; o=bpy.data.objects.new('t',cu); col.objects.link(o); o.rotation_euler=(math.pi/2,0,0); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.convert(target='MESH'); o=bpy.context.object; o.data.materials.clear(); o.data.materials.append(m); return o
SYM={'X2':((.95,.55,.05),lambda m:[sym_text('X2',.42,m)]),'Turbo':((.10,.55,.95),lambda m:[poly([(.06,.25),(-.14,-.03),(-.01,-.03),(-.07,-.26),(.14,.05),(.01,.05)],.18,m)]),
 'Jump':((.25,.80,.30),lambda m:[poly([(0,.24),(.19,.05),(.08,.05),(.08,-.06),(-.08,-.06),(-.08,.05),(-.19,.05)],.18,m),poly([(-.13,-.12),(.13,-.12),(.13,-.19),(-.13,-.19)],.18,m)]),
 'Balance':((.72,.25,.85),lambda m:[poly([(0,.03),(.11,-.2),(-.11,-.2)],.18,m),poly([(-.23,.055),(.23,.055),(.23,.115),(-.23,.115)],.18,m),poly([(-.045+.0,.135),(.045,.135),(.045,.225),(-.045,.225)],.18,m)])}
for k,(c,f_) in SYM.items():
    M_=mat('Tok'+k,c,.22,.3); join([poly(hexa(.36),.12,gold),poly(hexa(.305),.135,M_)]+f_(white),'Token_'+k)
for o in out: print(o.name,sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in o.dimensions])
bpy.ops.export_scene.gltf(filepath='/home/claude/work/char/items.glb',export_format='GLB',export_animations=False)
# Vorschau
for i,o in enumerate(out): o.location=((i%6)*1.2-3,0,1.6-(i//6)*1.2); o.rotation_euler=(0,0,.45)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=32; s.render.resolution_x=1200; s.render.resolution_y=640; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/home/claude/dl/hdri/brick_factory_02/brick_factory_02_2k.hdr'); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=.8
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(c); c.location=(0,-8.4,.5); c.rotation_euler=(math.pi/2,0,0); c.data.lens=48; s.camera=c; s.render.filepath='/tmp/items.png'; bpy.ops.render.render(write_still=True)
