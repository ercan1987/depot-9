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
for o in out: print(o.name,sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in o.dimensions])
bpy.ops.export_scene.gltf(filepath='/home/claude/work/char/items.glb',export_format='GLB',export_animations=False)
# Vorschau
for i,o in enumerate(out): o.location=((i%4)*1.35-2,0,1.3-(i//4)*1.35); o.rotation_euler=(0,0,.45)
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=32; s.render.resolution_x=1200; s.render.resolution_y=640; w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load('/home/claude/dl/hdri/brick_factory_02/brick_factory_02_2k.hdr'); w.node_tree.links.new(e.outputs[0],w.node_tree.nodes['Background'].inputs[0]); w.node_tree.nodes['Background'].inputs[1].default_value=.8
c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(c); c.location=(0,-7,.7); c.rotation_euler=(math.pi/2,0,0); c.data.lens=48; s.camera=c; s.render.filepath='/tmp/items.png'; bpy.ops.render.render(write_still=True)
