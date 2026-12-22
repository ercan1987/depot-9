# Baut den Skater aus CC0-Daten (MakeHuman-Community): Grundnetz + Morphs + Kleidung + Skelett -> GLB
import bpy, json, gzip, numpy as np, math, re, cv2
from mathutils import Vector, Matrix
D='/home/claude/dl/mpfb/src/mpfb/data/'; S='/home/claude/dl/pk/sys/'; O='/home/claude/work/char/'
def load_obj(p):
    v=[];vt=[];groups={};g='';
    for l in open(p,errors='ignore'):
        t=l.split()
        if not t: continue
        if t[0]=='v': v.append([float(x) for x in t[1:4]])
        elif t[0]=='vt': vt.append([float(x) for x in t[1:3]])
        elif t[0]=='g': g=t[1] if len(t)>1 else ''
        elif t[0]=='f':
            f=[(int(a.split('/')[0])-1, int(a.split('/')[1])-1 if '/' in a and a.split('/')[1] else 0) for a in t[1:]]
            groups.setdefault(g,[]).append(f)
    return np.array(v),np.array(vt) if vt else np.zeros((1,2)),groups
V,VT,G=load_obj(D+'3dobjs/base.obj')
def target(name,w):
    for l in gzip.open(D+'targets/'+name+'.target.gz','rt'):
        if l.startswith('#') or not l.strip(): continue
        i,x,y,z=l.split(); V[int(i)]+=np.array([float(x),float(y),float(z)])*w
target('macrodetails/caucasian-male-young',1.0)
target('macrodetails/universal-male-young-averagemuscle-averageweight',.75)
target('macrodetails/universal-male-young-maxmuscle-minweight',.25)
import os
def opt(n,w):
    if os.path.exists(D+'targets/'+n+'.target.gz'): target(n,w)
    else: print('kein Ziel',n)
opt('macrodetails/proportions/male-young-averagemuscle-averageweight-idealproportions',.6)
# ---- Kleidung anpassen
def fit(mhclo):
    base=os.path.dirname(mhclo)+'/'; sc=[1,1,1]; rows=[]; obj=None; dele=set(); mode=None
    for l in open(mhclo,errors='ignore'):
        if l.startswith('#') : continue
        t=l.split()
        if not t: continue
        if t[0] in('x_scale','y_scale','z_scale'):
            a,b,d=int(t[1]),int(t[2]),float(t[3]); k='xyz'.index(t[0][0]); sc[k]=abs(V[a][k]-V[b][k])/d
        elif t[0]=='obj_file': obj=t[1]
        elif t[0]=='verts': mode='v'
        elif t[0]=='delete_verts': mode='d'
        elif mode=='v' and re.match(r'^-?\d',t[0]):
            if len(t)==1: rows.append(([int(t[0])]*3,[1,0,0],[0,0,0]))
            else: rows.append(([int(x) for x in t[:3]],[float(x) for x in t[3:6]],[float(x) for x in t[6:9]] if len(t)>=9 else [0,0,0]))
        elif mode=='d' and re.match(r'^\d',t[0]):
            i=0
            while i<len(t):
                if i+2<len(t) and t[i+1]=='-': dele|=set(range(int(t[i]),int(t[i+2])+1)); i+=3
                else: dele.add(int(t[i])); i+=1
    P=np.array([sum(V[r[0][k]]*r[1][k] for k in range(3))+np.array(r[2])*sc for r in rows])
    v,vt,g=load_obj(base+obj); fs=[f for x in g.values() for f in x]
    return P,vt,fs,rows,dele
W=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
R=json.load(open(D+'rigs/standard/rig.game_engine.json')); 
bw={b:dict((i,w) for i,w in l) for b,l in W.items()}
vb=[{} for _ in range(len(V))]
for b,l in W.items():
    for i,w in l:
        if w>.001 and i<len(vb): vb[i][b]=w
def toB(p): return Vector((p[0]*.1,-p[2]*.1,p[1]*.1))
bpy.ops.wm.read_factory_settings(use_empty=True)
col=bpy.context.scene.collection
def cube(n):
    ids={v for f in G[n] for v,_ in f}; return V[list(ids)].mean(0)
def joint(j):
    if j['strategy']=='CUBE': return cube(j['cube_name'])
    if j['strategy']=='VERTEX': return V[j['vertex_index']]
    if j['strategy']=='MEAN': return V[j['vertex_indices']].mean(0)
    raise Exception(j['strategy'])
arm=bpy.data.armatures.new('Rig'); ao=bpy.data.objects.new('Rig',arm); col.objects.link(ao)
bpy.context.view_layer.objects.active=ao; bpy.ops.object.mode_set(mode='EDIT')
info={}
for n,b in R.items():
    if n=='Root': continue
    e=arm.edit_bones.new(n); e.head=toB(joint(b['head'])); e.tail=toB(joint(b['tail'])); e.roll=b['roll']; info[n]=[list(e.head),list(e.tail)]
for n,b in R.items():
    if n!='Root' and b['parent'] and b['parent']!='Root': arm.edit_bones[n].parent=arm.edit_bones[b['parent']]
bpy.ops.object.mode_set(mode='OBJECT')
def mat(name,img,rough,alpha=False,normal=None,metal=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); nt.links.new(t.outputs[0],b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs[1],b.inputs['Alpha'])
    if normal:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(normal); t.image.colorspace_settings.name='Non-Color'
        n=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t.outputs[0],n.inputs['Color']); nt.links.new(n.outputs[0],b.inputs['Normal'])
    return m
def add(name,P,vt,faces,weights,m):
    used=sorted({v for f in faces for v,_ in f}); mp={v:i for i,v in enumerate(used)}
    me=bpy.data.meshes.new(name); me.from_pydata([toB(P[v]) for v in used],[],[[mp[v] for v,_ in f] for f in faces])
    uv=me.uv_layers.new(name='UVMap'); k=0
    for f in faces:
        for _,t in f: uv.data[k].uv=vt[t]; k+=1
    me.materials.append(m); me.shade_smooth()
    o=bpy.data.objects.new(name,me); col.objects.link(o)
    vg={}
    for v in used:
        w=weights(v); s=sorted(w.items(),key=lambda x:-x[1])[:4]; t=sum(x for _,x in s) or 1
        if not s: s=[('spine_02',1)]; t=1
        for b,x in s:
            if b=='Root': b='pelvis'
            if b not in vg: vg[b]=o.vertex_groups.new(name=b)
            vg[b].add([mp[v]],x/t,'ADD')
    o.parent=ao; o.modifiers.new('Arm','ARMATURE').object=ao
    return o
def cw(rows):
    def f(v):
        r=rows[v]; w={}
        for k in range(3):
            for b,x in vb[r[0][k]].items(): w[b]=w.get(b,0)+x*max(r[1][k],0)
        return w
    return f
# ---- Texturen
def rd(p): return cv2.imread(p,cv2.IMREAD_UNCHANGED)
suit=rd(S+'clothes/male_casualsuit06/male_casualsuit06_diffuse.png'); ref=rd(S+'clothes/male_casualsuit04/male_casualsuit04_diffuse.png')
aoimg=cv2.imread(S+'clothes/male_casualsuit06/male_casualsuit06_ao.png',0)
print('suit',suit.shape,ref.shape,aoimg.shape)
json.dump(info,open(O+'bones.json','w'))
P,vt,fs,rows,d1=fit(S+'clothes/male_casualsuit06/male_casualsuit06.mhclo')
P2,vt2,fs2,rows2,d2=fit(S+'clothes/shoes06/shoes06.mhclo')
np.savez(O+'fit.npz',P=P,vt=vt)
from char_tex import make; T=make(S,O)
add('Outfit',P,vt,fs,cw(rows),mat('Outfit',T['suit'],.92,normal=T['suitn']))
add('Shoes',P2,vt2,fs2,cw(rows2),mat('Shoes',T['shoe'],.75))
dele=d1|d2
body=[f for f in G['body'] if not all(v in dele for v,_ in f)]
add('Skin',V,VT,body,lambda v:vb[v],mat('Skin',T['skin'],.55))
for nm,p,r in (('Eyes','eyes/low-poly/low-poly.mhclo',.15),('Brows','eyebrows/eyebrow001/eyebrow001.mhclo',.9),('Lashes','eyelashes/eyelashes01/eyelashes01.mhclo',.9)):
    P3,vt3,fs3,rows3,_=fit(S+p)
    img={'Eyes':S+'eyes/materials/brown_eye.png','Brows':S+'eyebrows/eyebrow001/eyebrow001.png','Lashes':S+'eyelashes/eyelashes01/eyelashes01.png'}[nm]
    add(nm,P3,vt3,fs3,lambda v:{'head':1.0},mat(nm,T.get(nm,img),r,alpha=nm!='Eyes'))
# ---- Mütze aus der Kopfform
hv=np.array([V[i] for i in {v for f in G['body'] for v,_ in f} if vb[i].get('head',0)>.6])
eye=P3.mean(0); top=hv[:,1].max(); c=np.array([0,eye[1]+.25,hv[:,2].mean()-.05])
NU,NV=56,18
def rad(dirs):  # Kopfradius je Richtung
    q=hv-c; ql=np.linalg.norm(q,axis=1); qn=q/ql[:,None]; out=[]
    for d in dirs:
        dt=qn@d; w=np.exp((dt-1)*160); out.append((w*ql).sum()/max(w.sum(),1e-6))
    return np.array(out)
def shell(rows_el,off,vscale):
    pts=[];uvs=[]
    for j,(el,o) in enumerate(zip(rows_el,off)):
        a=np.linspace(0,2*np.pi,NU+1); 
        # Rand vorne höher (Stirn) als hinten (Nacken)
        e=np.array([el+(.17*math.cos(x)-.05)*(1-max(0,el)/1.57)**2 for x in a])
        dirs=np.stack([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)],1); r=rad(dirs)+o
        pts+=list(c+dirs*r[:,None]); uvs+=[(k/NU*10,j*vscale) for k in range(NU+1)]
    n=NU+1; f=[[(j*n+i,j*n+i),(j*n+i+1,j*n+i+1),((j+1)*n+i+1,(j+1)*n+i+1),((j+1)*n+i,(j+1)*n+i)] for j in range(len(rows_el)-1) for i in range(NU)]
    return np.array(pts),np.array(uvs),f
el=np.linspace(.12,1.55,NV); off=np.array([.13+.16*math.sin(min(1,max(0,(x-.5)/1.05))*math.pi/2)*(1 if x<1.5 else 1) for x in el]); off[0]=.02
bm=mat('Beanie',T['knit'],.95,normal=T['knitn'])
p,u,f=shell(el,off,.35); add('Beanie',p,u,f,lambda v:{'head':1.0},bm)
el=[.10,.09,.13,.24,.36,.42,.41]; off=[.05,.17,.235,.25,.24,.19,.10]
p,u,f=shell(el,off,.3); add('BeanieBrim',p,u,f,lambda v:{'head':1.0},bm)
print('Höhe',V[[v for f in body for v,_ in f]][:,1].min()*.1,top*.1)
bpy.ops.export_scene.gltf(filepath=O+'skater.glb',export_format='GLB',export_image_format='AUTO',export_apply=False,export_animations=False)
bpy.ops.wm.save_as_mainfile(filepath=O+'skater.blend')
# ---- Vorschau
def shot(fn,loc,tgt,lens=50):
    sc=bpy.context.scene; cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(cam); cam.data.lens=lens
    cam.location=loc; cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.camera=cam; sc.render.filepath=fn; bpy.ops.render.render(write_still=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x=500; sc.render.resolution_y=800
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.65,.7,1); w.node_tree.nodes['Background'].inputs[1].default_value=.6
l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l.data.energy=3; l.rotation_euler=(.8,.2,.6); col.objects.link(l)
z=V[[v for f in body for v,_ in f]][:,1].min()*.1; m=(z+top*.1)/2
shot(O+'p1.png',(1.2,-3.2,m+.2),(0,0,m)); shot(O+'p2.png',(-1.2,3.2,m+.2),(0,0,m)); shot(O+'p3.png',(.25,-.9,top*.1-.1),(0,0,top*.1-.13)); shot(O+'p4.png',(0.5,-.6,z+.35),(0,-.05,z+.08))
