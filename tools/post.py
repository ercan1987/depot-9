import bpy, numpy as np, cv2, json, math, os, sys
from scene import *
Z=np.load('lvl/bake.npz'); SUNS=4.2
def cover(size,grp):
    P=np.load('lvl/patches.npz'); J=json.load(open('lvl/patches.json')); m=np.zeros((size,size),np.uint8)
    for i,j in enumerate(J):
        if j['vis'] and j['grp']==grp:
            l=P[f'l{i}']; x0,y0=l[...,0].min()*size,(1-l[...,1].max())*size; x1,y1=l[...,0].max()*size,(1-l[...,1].min())*size
            m[int(y0+.01):int(math.ceil(y1-.01)),int(x0+.01):int(math.ceil(x1-.01))]=1
    return m.astype(bool)
def fill(a,m,n=4):
    a=a.copy(); m=m.copy(); 
    if a.ndim==2: a=a[...,None]
    a[~m]=0
    for _ in range(n):
        w=cv2.blur(m.astype('f'),(3,3))[...,None]; b=cv2.blur(a,(3,3)); b=b.reshape(a.shape)/np.maximum(w,1e-6); new=(~m)&(w[...,0]>0); a[new]=b[new]; m|=new
    return a.squeeze()
def oidn(a):
    s=bpy.context.scene; h,w=a.shape[:2]; im=bpy.data.images.new('d',w,h,float_buffer=True,alpha=False); im.pixels.foreach_set(np.dstack([a[::-1],np.ones((h,w),'f')]).astype('f').ravel()); im.update()
    g=bpy.data.node_groups.new('Comp','CompositorNodeTree'); s.compositing_node_group=g; g.interface.new_socket('Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    i=g.nodes.new('CompositorNodeImage'); i.image=im; d=g.nodes.new('CompositorNodeDenoise'); o=g.nodes.new('NodeGroupOutput')
    try: d.inputs['HDR'].default_value=True
    except Exception as e: print(e)
    g.links.new(i.outputs[0],d.inputs[0]); g.links.new(d.outputs[0],o.inputs[0])
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.use_compositing=True; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.filepath='/tmp/dn.exr'; s.cycles.samples=1; s.render.engine='CYCLES'
    if not s.camera: c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c
    bpy.ops.render.render(write_still=True); r=bpy.data.images.load('/tmp/dn.exr'); q=np.empty(w*h*4,'f'); r.pixels.foreach_get(q); return q.reshape(h,w,4)[::-1,:,:3].copy()
bpy.ops.wm.read_factory_settings(use_empty=True)
for g in(0,1):
    A=(Z['A%d'%g].astype('f')+Z['B%d'%g].astype('f'))[...,:3]; C=Z['C%d'%g].astype('f'); sfx='' if g==0 else '2'; m=cover(2048,g); print('Abdeckung',m.mean(),'gebacken>0',(A.sum(2)>0).mean())
    # Schwarze Texel innerhalb der Inseln (Ränder ohne Treffer) als ungültig werten
    valid=m&(A.sum(2)>1e-6); a=fill(A,valid,6)
    lum=a[m].mean(1); print('Licht: median %.3f  p95 %.3f  p99.5 %.3f max %.2f'%(np.median(lum),*np.percentile(lum,[95,99.5]),lum.max()))
    b=oidn(a); print('Entrauscht, mittlere Abweichung',np.abs(b-a)[m].mean()); b=fill(b,m,4)
    RNG=0.8; enc=lambda x:np.sqrt(np.clip(x/RNG,0,1)); rng=np.random.default_rng(1)
    o=enc(b)*255+rng.random(b.shape)-.5; cv2.imwrite('out/light%s.png'%sfx,np.clip(o+.5,0,255).astype(np.uint8)[...,::-1])
    m4=cover(C.shape[0],g); sm=C/(SUNS/math.pi); 
    c4=fill(sm,m4,4); c4=cv2.GaussianBlur(c4,(3,3),.6); print('Sonne max',np.percentile(c4[m4],99.9)); cv2.imwrite('out/sun%s.png'%sfx,(np.clip(c4,0,1)*255+.5).astype(np.uint8))
# Sonden: 6 Richtungen
gA=(Z['gA'].astype('f')+Z['gB'].astype('f')).reshape(-1,4,3).mean(1); nx,ny,nz=len(Z['gx']),len(Z['gy']),len(Z['gz']); g=gA.reshape(ny,nz,nx,6,3)
bad=g.mean((3,4))<.0015
for _ in range(8):
    if not bad.any(): break
    G=np.where(bad[...,None,None],0,g); w=(~bad).astype('f'); acc=np.zeros_like(G); aw=np.zeros_like(w)
    for ax in range(3):
        for s in(-1,1): acc+=np.roll(G,s,ax); aw+=np.roll(w,s,ax)
    ok=bad&(aw>0); g[ok]=(acc/np.maximum(aw,1)[...,None,None])[ok]; bad&=~ok
json.dump(dict(x0=float(Z['gx'][0]),dx=3.,nx=nx,ys=Z['gy'].tolist(),ny=ny,z0=float(Z['gz'][0]),dz=3.,nz=nz,rng=RNG),open('out/probes.json','w')); g.astype('<f4').tofile('out/probes.bin')
# ---- Netze exportieren
bpy.ops.wm.read_factory_settings(use_empty=True)
def plain(ob,names):
    ob.data.materials.clear()
    for n in names: ob.data.materials.append(bpy.data.materials.new(n))
for w,g,zn,nm in(('level',0,None,'Level'),('decal',0,None,'Decals'),('level',1,'k','Keller'),('decal',1,'k','DecalsKeller'),('level',1,'a','Aussen'),('decal',1,'a','DecalsAussen')):
    ob,mats=level(False,which=w,grp=g,zone=zn); idx=np.empty(len(ob.data.polygons),'i'); ob.data.polygons.foreach_get('material_index',idx); plain(ob,mats); ob.data.polygons.foreach_set('material_index',idx); ob.name=nm; ob.data.name=nm
bpy.ops.export_scene.gltf(filepath='out/level.glb',export_format='GLB',export_materials='EXPORT',export_animations=False,export_yup=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(os.path.abspath('lvl/baked.blend')) as (src,dst): dst.objects=['Props']
pr=dst.objects[0]; bpy.context.scene.collection.objects.link(pr)
l=enc(Z['pA'].astype('f')+Z['pB'].astype('f')); cs=np.clip(Z['pC'].astype('f').mean(1)/(SUNS/math.pi),0,1)
for c in list(pr.data.color_attributes): pr.data.color_attributes.remove(c)
ca=pr.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.column_stack([l,cs]).astype('f').ravel()); pr.data.color_attributes.active_color_index=0; pr.data.color_attributes.render_color_index=0
os.makedirs('out/props',exist_ok=True); info={}; names=[]
for mt in pr.data.materials:
    n=mt.name.replace('.','_'); names.append(n); im={}
    for nd in mt.node_tree.nodes:
        if nd.type=='TEX_IMAGE' and nd.image:
            k=nd.image.name.lower(); t='diff' if '_diff' in k else 'nor' if '_nor' in k else 'arm' if '_arm' in k or '_rough' in k else None
            if t: im[t]=nd.image
    info[n]={}
    for t,i in im.items():
        nm=i.name.split('.')[0].split('-')[0].replace('_metal','_arm') if t=='arm' else i.name.split('.')[0]
        nm=nm[:-3] if nm.endswith('_1k') else nm; f=[x for x in glob.glob(MO+'*/1k/textures/*') if os.path.basename(x).split('.')[0] in(nm+'_1k',nm)]
        if not f: print('fehlt',i.name); continue
        q=cv2.imread(f[0]); z=512 if t!='arm' else 256
        fn=os.path.basename(f[0]).split('.')[0]+'.jpg'; cv2.imwrite('out/props/'+fn,cv2.resize(q,(z,z),interpolation=cv2.INTER_AREA),[1,90]); info[n][t]=fn
idx=np.empty(len(pr.data.polygons),'i'); pr.data.polygons.foreach_get('material_index',idx); plain(pr,names); pr.data.polygons.foreach_set('material_index',idx); json.dump(info,open('out/props.json','w'),indent=1)
# nach Bereichen trennen, damit Unsichtbares nicht gezeichnet wird
import bmesh
def split(ob,name,test):
    bpy.ops.object.select_all(action='DESELECT'); ob.select_set(True); bpy.context.view_layer.objects.active=ob; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT'); n=0
    for p in ob.data.polygons:
        c=p.center; p.select=test(c.x,c.z,-c.y); n+=p.select
    if not n: return
    old=set(bpy.data.objects); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT'); q=(set(bpy.data.objects)-old).pop(); q.name=name; q.data.name=name; print(name,len(q.data.polygons))
for nm,t in(('PropsKeller',lambda x,y,z:y<-1.2),('PropsHof',lambda x,y,z:x>32.4),('PropsOben',lambda x,y,z:y>4.9),('PropsNord',lambda x,y,z:z<-6)): split(pr,nm,t)
bpy.ops.export_scene.gltf(filepath='out/props.glb',export_format='GLB',export_materials='EXPORT',export_animations=False,export_vertex_color='ACTIVE',use_visible=False)
