import bpy, numpy as np, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
bpy.ops.wm.read_factory_settings(use_empty=True); col=bpy.context.scene.collection
# Unterseite: eigene Grafik, Oberseite: Griptape
g=Image.new('RGB',(1024,256),(28,26,30)); d=ImageDraw.Draw(g)
for i,c in enumerate(((236,186,54),(226,96,40),(196,44,48),(240,232,214))): d.polygon([(120+i*62,0),(170+i*62,0),(40+i*62,256),(-10+i*62,256)],fill=c)
f=ImageFont.truetype('fonts/Anton.ttf',190); d.text((335,2),'DEPOT 9',font=f,fill=(240,232,214)); d.rectangle((335,232,900,240),fill=(226,96,40))
rng=np.random.default_rng(2); a=np.asarray(g).astype(float)
for _ in range(240): 
    x=rng.integers(200,820) if rng.random()<.8 else rng.integers(0,1024); y=rng.integers(0,256); l=rng.integers(20,160); a[y:y+rng.integers(1,3),x:x+l]=a[y:y+1,x:x+1]*.4+np.array([196,160,116])*.6
Image.fromarray(a.clip(0,255).astype(np.uint8)).save('char/deck_b.png')
n=rng.normal(0,1,(128,512)); t=np.stack([26+n*7]*3,2); t[60:68,250:262]=(170,60,40); Image.fromarray(t.clip(0,255).astype(np.uint8)).save('char/deck_t.png')
def mat(n,c,r,m=0,img=None):
    M=bpy.data.materials.new(n); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=m
    if img: t=M.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/home/claude/work/char/'+img); M.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    return M
Mt=mat('Grip',(1,1,1),.98,0,'deck_t.png'); Mb=mat('Graphic',(1,1,1),.35,0,'deck_b.png'); Ms=mat('Ply',(.55,.36,.2),.6); Mm=mat('Truck',(.62,.62,.64),.38,.9); Mw=mat('Wheel',(.86,.82,.72),.45); Mc=mat('Core',(.12,.12,.13),.5)
G=lambda x,y,z:(x,-z,y)   # Godot -> Blender
def obj(n,V,F,ms,mi=None,uv=None,loc=(0,0,0)):
    me=bpy.data.meshes.new(n); me.from_pydata([G(*v) for v in V],[],F); 
    for m in ms: me.materials.append(m)
    if mi: me.polygons.foreach_set('material_index',mi)
    if uv: l=me.uv_layers.new(); k=[uv[i] for f in F for i in f]; l.data.foreach_set('uv',np.array(k,'f').ravel())
    me.shade_smooth() ; o=bpy.data.objects.new(n,me); o.location=G(*loc); col.objects.link(o); return o
L,Wd=.815,.206; NU,NV=40,10; V=[];F=[];U=[];mi=[]
def half(z):  # Umriss mit runden Enden
    e=abs(z)/(L/2); r=Wd/2; k=(L/2-abs(z)); return r*math.sqrt(max(0,1-max(0,1-k/r)**2.3)) if k<r else r
def hy(z): 
    s=abs(z); return .094+(0 if s<.235 else (s-.235)*math.tan(math.radians(19))*min(1,(s-.235)/.04*.5+.5))
for side in(0,1):
    for i in range(NU+1):
        z=-L/2+L*(.5-.5*math.cos(math.pi*i/NU)); w=max(half(z),.004)
        for j in range(NV+1):
            q=-1+2*j/NV; x=w*q; y=hy(z)+.007*q*q-(0 if side==0 else .0115); V.append((x,y,z)); U.append((i/NU,j/NV) if side==0 else (i/NU,1-j/NV))
o=(NU+1)*(NV+1); at=lambda s,i,j:s*o+i*(NV+1)+j
for i in range(NU):
    for j in range(NV): F.append((at(0,i,j),at(0,i+1,j),at(0,i+1,j+1),at(0,i,j+1))); mi.append(0); F.append((at(1,i,j),at(1,i,j+1),at(1,i+1,j+1),at(1,i+1,j))); mi.append(1)
rim=[(i,0) for i in range(NU)]+[(NU,j) for j in range(NV)]+[(i,NV) for i in range(NU,0,-1)]+[(0,j) for j in range(NV,0,-1)]
for a,b in zip(rim,rim[1:]+rim[:1]):
    k=len(V); 
    for s,p in((0,a),(1,a),(1,b),(0,b)): V.append(V[at(s,*p)]); U.append((0,0))
    F.append((k,k+1,k+2,k+3)); mi.append(2)
obj('Deck',V,F,[Mt,Mb,Ms],mi,U)
def cyl(p0,p1,r,seg=14,caps=True,r1=None):
    p0,p1=np.array(p0,float),np.array(p1,float); d=(p1-p0)/np.linalg.norm(p1-p0); u=np.array([0,1.,0]) if abs(d[1])<.9 else np.array([1.,0,0]); a=np.cross(d,u);a/=np.linalg.norm(a);b=np.cross(d,a); V=[];F=[]
    for p,rr in((p0,r),(p1,r1 or r)):
        for k in range(seg): t=2*math.pi*k/seg; V.append(tuple(p+rr*(math.cos(t)*a+math.sin(t)*b)))
    F=[(k,(k+1)%seg,seg+(k+1)%seg,seg+k) for k in range(seg)]
    if caps: F+=[tuple(range(seg-1,-1,-1)),tuple(range(seg,2*seg))]
    return V,F
def join(parts):
    V=[];F=[]
    for v,f in parts: o=len(V); V+=v; F+=[tuple(o+i for i in q) for q in f]
    return V,F
def box(x0,x1,y0,y1,z0,z1):
    V=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; return V,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
for s in(-1,1):
    z=s*.178; V,F=join([box(-.027,.027,.070,.0825,z-.04,z+.04),cyl((-.068,.03,z),(.068,.03,z),.0085),cyl((-.095,.027,z),(.095,.027,z),.004),cyl((0,.03,z),(0,.074,z-s*.012),.017,14,True,.012)]); obj('Truck',V,F,[Mm]); bpy.context.scene.collection.objects[-1].data.shade_flat()
    for q in(-1,1):
        x=q*.083; prof=[(-.017,.020),(-.016,.0255),(-.011,.027),(.011,.027),(.016,.0255),(.017,.020)]; V=[];F=[];m=[];n=20
        for px,r in prof:
            for k in range(n): t=2*math.pi*k/n; V.append((px,r*math.cos(t),r*math.sin(t)))
        for i in range(len(prof)-1):
            for k in range(n): F.append((i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k)); m.append(0)
        for i,rv in((0,1),(len(prof)-1,0)):
            c=len(V); V.append((prof[i][0]*.7,0,0)); 
            for k in range(n): f=(c,i*n+(k+1)%n,i*n+k); F.append(f if rv else f[::-1]); m.append(1)
        obj('Wheel%d%d'%(s+1,q+1),V,F,[Mw,Mc],m,None,(x,.027,z))
import bmesh
for o in bpy.data.objects:
    if o.type=='MESH' and o.name!='Deck': b=bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(o.data); b.free()
bpy.ops.export_scene.gltf(filepath='/home/claude/work/char/board.glb',export_format='GLB',export_animations=False)
