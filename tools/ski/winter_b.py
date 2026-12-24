# Winterkleidung für den Fahrer: Steppjacke, Schneehose, Handschuhe, Stiefel, Schal, Skibrille – am selben Skelett wie die Sommerfigur
import bpy,bmesh,numpy as np,math,cv2,os,sys
from mathutils import Vector
W='/home/claude/ski/winter/'; bpy.ops.wm.open_mainfile(filepath='/home/claude/work/char/skater.blend'); O=bpy.data.objects; ao=O['Rig']; col=bpy.context.scene.collection
# Stoffbild: Farbfelder nach Körperhöhe/Armlänge (u quer, v hoch)
N=512; im=np.zeros((N,N,3),np.float32); g=np.random.default_rng(3); X,Y=np.meshgrid(np.linspace(-.75,.75,N),np.linspace(.95,-.95,N))
ROT,NAV,WEI,GEL=[np.array(c,np.float32) for c in((.80,.16,.05),(.035,.07,.17),(.86,.88,.90),(.95,.62,.08))]
c=np.where((Y>.555-.20*np.abs(X))[...,None],NAV,ROT); b=np.abs(Y-(.535-.20*np.abs(X)))<.013; c=np.where(b[...,None],WEI,c); c=np.where((np.abs(X)>.42)[...,None],NAV,c); c=np.where((np.abs(np.abs(X)-.412)<.010)[...,None],GEL,c); c=np.where((np.abs(X)<.006)[...,None]&(Y<.60)[...,None],np.array([.75,.75,.78]),c)
c=cv2.GaussianBlur(c.astype(np.float32),(0,0),1.1); st=cv2.GaussianBlur(g.random((N,N)).astype(np.float32),(0,0),1.2); c=c*(.90+.35*(st-.5)*2)[...,None]; cv2.imwrite(W+'jacke.png',(np.sqrt(np.clip(c,0,1))*255 if False else np.clip(c,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1])
h=np.array([.075,.095,.13],np.float32)*np.ones((N,N,1),np.float32); h=np.where((np.abs(X)>.19)[...,None]&(np.abs(X)<.205)[...,None],GEL*.8,h); h=h*(.85+.5*(st-.5)*2)[...,None]; cv2.imwrite(W+'hose.png',(np.clip(h,0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1])
def mat(n,img=None,c=(1,1,1),r=.8):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=r; b.inputs['Base Color'].default_value=(*c,1)
    if img: t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(W+img); m.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    return m
def teile(o):   # zusammenhängende Teile
    me=o.data; p=list(range(len(me.vertices)))
    def f(a):
        while p[a]!=a: p[a]=p[p[a]]; a=p[a]
        return a
    for e in me.edges: a,b=f(e.vertices[0]),f(e.vertices[1]); p[a]=b
    return np.array([f(i) for i in range(len(p))])
def wt(o):
    n=[g.name for g in o.vertex_groups]; return [{n[g.group]:g.weight for g in v.groups} for v in o.data.vertices]
def kopie(o,name,keep,off,m,sub=0,planar=True):
    """Teilnetz kopieren (keep je Punkt), entlang der Normalen aufblasen, eigener Stoff"""
    q=o.copy(); q.data=o.data.copy(); q.name=q.data.name=name; col.objects.link(q); bm=bmesh.new(); bm.from_mesh(q.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not keep[v.index]],context='VERTS')
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4)
    if sub: bmesh.ops.subdivide_edges(bm,edges=bm.edges,cuts=sub,use_grid_fill=True,smooth=.3)
    bm.normal_update(); P=[v.co.copy() for v in bm.verts]; NN=[v.normal.copy() for v in bm.verts]
    for v,p,n in zip(bm.verts,P,NN): v.co=p+n*off(p)
    if planar:
        l=bm.loops.layers.uv.active
        for f in bm.faces:
            for lo in f.loops: p=lo.vert.co; lo[l].uv=((p.x+.75)/1.5,(p.z+.95)/1.9)
    bm.to_mesh(q.data); bm.free(); q.data.materials.clear(); q.data.materials.append(m); [setattr(f,'use_smooth',True) for f in q.data.polygons]; return q
OF,SK,SH=O['Outfit'],O['Skin'],O['Shoes']; T=teile(OF); Z=np.array([v.co.z for v in OF.data.vertices]); hemd=np.zeros(len(T),bool); hose=np.zeros(len(T),bool)
for t in set(T):
    m=T==t
    if Z[m].max()>.35: hemd|=m
    else: hose|=m
print('Hemd',hemd.sum(),'Hose',hose.sum(),Z[hemd].min(),Z[hose].max())
arm=lambda x:max(0.,abs(x)-.16)
def puff(p,b=.016,a=.013): s=arm(p.x) if abs(p.x)>.20 else p.z; return b+a*abs(math.sin(math.pi*s/.062))**.7
mj=mat('Jacke','jacke.png',r=.6); J=kopie(OF,'Jacke',hemd,puff,mj,0)
ws=wt(SK); ar=np.array([max(w.get('lowerarm_l',0)+w.get('upperarm_l',0),w.get('lowerarm_r',0)+w.get('upperarm_r',0))>.45 and abs(v.co.x)>.19 for w,v in zip(ws,SK.data.vertices)]); A=kopie(SK,'Aermel',ar,lambda p:puff(p,.022,.012),mj,0)
FI=('hand','index','middle','ring','pinky','thumb'); hx=np.array([abs(v.co.x) for v in SK.data.vertices]); ha=np.array([sum(x for k,x in w.items() if k.startswith(FI))>.02 or (w.get('lowerarm_l',0)+w.get('lowerarm_r',0)>.5 and x_>.435) for w,x_ in zip(ws,hx)]); kopie(SK,'Handschuhe',ha,lambda p:.009,mat('Handschuh',None,(.05,.055,.065),.8),0)
kopie(OF,'Schneehose',hose,lambda p:.012+.006*max(0,min(1,(-.1-p.z)/.5)),mat('Hose','hose.png',r=.75),0); kopie(SH,'Stiefel',np.ones(len(SH.data.vertices),bool),lambda p:.013,mat('Stiefel',None,(.09,.085,.09),.6),0)
def neu(name,V,F,U,wf,m):
    me=bpy.data.meshes.new(name); me.from_pydata([Vector(v) for v in V],[],F); u=me.uv_layers.new(name='UVMap'); k=0
    for f in F:
        for i in f: u.data[k].uv=U[i]; k+=1
    me.materials.append(m); me.shade_smooth(); o=bpy.data.objects.new(name,me); col.objects.link(o); vg={}
    for i,v in enumerate(V):
        for b,x in wf(v).items(): vg.setdefault(b,o.vertex_groups.new(name=b) if b not in vg else None).add([i],x,'REPLACE')
    o.parent=ao; o.modifiers.new('Arm','ARMATURE').object=ao; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); return o
def ring(P,r,seg,flach=1.,zu=True):   # Schlauch um Punkte
    V=[];U=[];F=[]; n=len(P)
    for i,p in enumerate(P):
        p=np.array(p); t=np.array(P[(i+1)%n if zu else min(i+1,n-1)])-np.array(P[(i-1)%n if zu else max(i-1,0)]); t/=np.linalg.norm(t); up=np.array([0,0,1.]) if abs(t[2])<.8 else np.array([0,1.,0]); a=np.cross(t,up); a/=np.linalg.norm(a); b=np.cross(a,t)
        for j in range(seg): w=2*math.pi*j/seg; rr=r*(1+.10*math.sin(i*1.9+j)); V.append(p+a*math.cos(w)*rr*flach+b*math.sin(w)*rr); U.append((i/n*4,j/seg))
    for i in range(n if zu else n-1):
        for j in range(seg): a=i*seg+j; b=i*seg+(j+1)%seg; c=((i+1)%n)*seg; F.append((a,b,c+(j+1)%seg,c+j))
    return V,F,U
# Hals: Mitte und Radius messen
hv=np.array([v.co for v in SK.data.vertices]); nk=hv[np.array([w.get('neck_01',0)>.5 for w in ws])]; cn=nk.mean(0); print('Hals',nk.min(0),nk.max(0)); zc=.70; hr=np.percentile(np.hypot(nk[:,0]-cn[0],nk[:,1]-cn[1]),80)
ms=mat('Schal',None,(.93,.60,.08),.95); AN=np.linspace(0,2*math.pi,29)[:-1]
for k,(z,r) in enumerate(((zc-.035,hr+.040),(zc+.012,hr+.028))): V,F,U=ring([(cn[0]+r*math.sin(a)*1.05,cn[1]+r*.98*math.cos(a)+.004,z+.012*math.cos(a+k)-.018*max(0,-math.cos(a))) for a in AN],.030,8); neu('Schal%d'%k,V,F,U,lambda v:{'neck_01':.45,'spine_03':.55},ms)
# Brille auf der Mütze
bv=np.concatenate([np.array([v.co for v in O[n].data.vertices]) for n in('Beanie','BeanieBrim')]); ch=np.array([0,(bv[:,1].min()+bv[:,1].max())/2,.845])
def kr(az,z):   # Mützenradius in Richtung az auf Höhe z (vorn = -y)
    d=np.array([math.sin(az),-math.cos(az)]); q=bv[np.abs(bv[:,2]-z)<.016]; p=q[:,:2]-ch[:2]; s=p@d; w=np.abs(p[:,0]*d[1]-p[:,1]*d[0])<.022; return s[w&(s>0)].max() if (w&(s>0)).any() else .09
Q=np.linspace(-1.12,1.12,23); zb=.886
def streifen(Q,z0,z1,off,n=5,bau=.0):
    V=[];U=[];F=[]
    for i,a in enumerate(Q):
        r=kr(a,zb)
        for j in range(n): t=j/(n-1); s=math.sin(math.pi*t); V.append((ch[0]+math.sin(a)*(r+off+bau*s*.72),ch[1]-math.cos(a)*(r+off+bau*s*.72),z0+(z1-z0)*t)); U.append((i/len(Q),t))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(Q)-1) for j in range(n-1)]; return V,F,U
kopf=lambda v:{'head':1.}
def hoehe(a,z0,z1): k=max(0,min(1,(abs(a)-.72)/.4)); m=(z0+z1)/2; return m+(z0-m)*(1-.45*k),m+(z1-m)*(1-.45*k)
def glas(z0,z1,off,bau,m,name):
    V=[];U=[];n=7
    for i,a in enumerate(Q):
        r=kr(a,zb); y0,y1=hoehe(a,z0,z1); nase=.010*max(0,1-abs(a)/.22)
        for j in range(n): t=j/(n-1); s=math.sin(math.pi*t)**.5; V.append((ch[0]+math.sin(a)*(r+off+bau*s*.72),ch[1]-math.cos(a)*(r+off+bau*s*.72),y0+nase*(1-t)+(y1-y0)*t)); U.append((i/len(Q),t))
    neu(name,V,[(i*n+j,(i+1)*n+j,(i+1)*n+j+1,i*n+j+1) for i in range(len(Q)-1) for j in range(n-1)],U,kopf,m)
glas(zb-.036,zb+.036,.004,.020,mat('BrilleRahmen',None,(.90,.91,.93),.4),'BrilleRahmen'); glas(zb-.028,zb+.028,.010,.021,mat('BrilleGlas',None,(.95,.32,.05),.08),'BrilleGlas')
R=np.linspace(0,2*math.pi,45); V,F,U=streifen(R,zb-.015,zb+.015,.006,3,.003); neu('Gurt',V,F,U,kopf,mat('Gurt',None,(.06,.07,.09),.8))
for n in('Outfit','Skin','Shoes','Eyes','Brows','Lashes','Beanie','BeanieBrim'): O[n].hide_render='x'=='y'
neu_=[o for o in O if o.type=='MESH' and o.name in('Jacke','Aermel','Handschuhe','Schneehose','Stiefel','Schal0','Schal1','BrilleRahmen','BrilleGlas','Gurt')]; print([(o.name,len(o.data.polygons)) for o in neu_])
bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in neu_+[ao]]
os.makedirs('/home/claude/ski/out',exist_ok=True); bpy.ops.export_scene.gltf(filepath='/home/claude/ski/out/winter.glb',export_format='GLB',use_selection=True,export_image_format='JPEG',export_apply=False,export_animations=False)
sc=bpy.context.scene; w_=bpy.data.worlds.new('w'); sc.world=w_; w_.use_nodes=True; w_.node_tree.nodes['Background'].inputs[0].default_value=(.6,.65,.7,1); w_.node_tree.nodes['Background'].inputs[1].default_value=.6; l_=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l_.data.energy=3; l_.rotation_euler=(.8,.2,.6); col.objects.link(l_); sc.render.engine='CYCLES'; sc.cycles.samples=16; sc.cycles.use_denoising=True; sc.render.resolution_x=420; sc.render.resolution_y=700; O['Outfit'].hide_render=True; O['Shoes'].hide_render=True
for i,(l,t,f) in enumerate((((1.2,-3.2,.3),(0,0,.05),50),((-1.6,2.9,.4),(0,0,.05),50),((.35,-1.1,.9),(0,-.03,.72),50))):
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); col.objects.link(cam); cam.data.lens=f; cam.location=l; cam.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler(); sc.camera=cam; sc.render.filepath=W+f'w{i}.png'; bpy.ops.render.render(write_still=True)
cv2.imwrite('/home/claude/ski/s.jpg',np.hstack([cv2.imread(W+f'w{i}.png') for i in range(3)]))
