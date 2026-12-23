import sys,time; from scene import *
Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.0
setup(); s=bpy.context.scene; s.cycles.use_denoising=False; t0=time.time()
LV=[level(True,which='level',grp=g)[0] for g in(0,1)]; DE=[level(True,which='decal',grp=g)[0] for g in(0,1)]
pr=props(); bpy.ops.object.select_all(action='DESELECT')
for o in pr: 
    for c in list(o.data.color_attributes): o.data.color_attributes.remove(c)
    o.select_set(True); o.data.uv_layers[0].name='UVMap'
bpy.context.view_layer.objects.active=pr[0]; bpy.ops.object.join(); pr=bpy.context.view_layer.objects.active; pr.name='Props'; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
print('Props Tris',sum(len(p.vertices)-2 for p in pr.data.polygons),[m.name for m in pr.data.materials])
# Sonden
gx=np.arange(-31,72,3.); gy=np.array([-9.0,-7.0,-4.6,-2.4,.9,2.6,5.7,7.5,9.4,11.2,14.4]); gz=np.arange(-21,21.1,3.); V=[];F=[]
D=[np.array(d,float) for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1))]
for y in gy:
    for z in gz:
        for x in gx:
            for d in D:
                u=np.array([0,1.,0]) if abs(d[1])<.5 else np.array([1.,0,0]); r=np.cross(u,d); c=np.array([x,y,z])+d*.02; o=len(V)
                for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): p=c+r*a*.01+u*b*.01; V.append((p[0],-p[2],p[1]))
                F.append((o,o+1,o+2,o+3))
me=bpy.data.meshes.new('Sonden'); me.from_pydata(V,[],F); pb=bpy.data.objects.new('Sonden',me); s.collection.objects.link(pb)
w=bpy.data.materials.new('grau'); w.use_nodes=True; w.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.8,.8,.8,1); w.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=0; me.materials.append(w)

for de in DE: de.data.materials.clear(); de.data.materials.append(w.copy()) 
for o in(*DE,pb): o.visible_diffuse=o.visible_glossy=o.visible_shadow=o.visible_transmission=False
sky(); sn=sun(); lamps(); gate(); bg=s.world.node_tree.nodes['Background']; L=[o for o in bpy.data.objects if o.type=='LIGHT' and o!=sn]
def target(size,g):
    im=bpy.data.images.new('LM%d_%d'%(size,g),size,size,float_buffer=True,alpha=True)
    for o in(LV[g],DE[g]):
        o.data.uv_layers.active=o.data.uv_layers['Light']
        for m in o.data.materials:
            n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im
            for k in m.node_tree.nodes: k.select=False
            n.select=True; m.node_tree.nodes.active=n
    return im
def bk(o,flt,spp,vc=False,clear=True):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; s.cycles.samples=max(1,int(spp*Q))
    bpy.ops.object.bake(type='DIFFUSE',pass_filter=set(flt),target='VERTEX_COLORS' if vc else 'IMAGE_TEXTURES',margin=0,use_clear=clear); print(o.name,flt,spp,'%.0fs'%(time.time()-t0),flush=True)
def grab(im): a=np.empty(im.size[0]*im.size[1]*4,'f'); im.pixels.foreach_get(a); return a.reshape(im.size[1],im.size[0],4)[::-1].copy()
def vcol(o):
    if not o.data.color_attributes: o.data.color_attributes.new('L','FLOAT_COLOR','POINT')
    o.data.color_attributes.active_color_index=0; return o.data.color_attributes[0]
def vget(o): c=o.data.color_attributes[0]; a=np.empty(len(c.data)*4,'f'); c.data.foreach_get('color',a); return a.reshape(-1,4)[:,:3].copy()
def state(sunon):
    sn.hide_render=not sunon; bg.inputs[1].default_value=0 if sunon else 1.0
    for l in L: l.hide_render=sunon
vcol(pr); vcol(pb); R={}
im=[target(2048,g) for g in(0,1)]
state(False)
for g in(0,1): bk(LV[g],('DIRECT','INDIRECT'),160); bk(DE[g],('DIRECT','INDIRECT'),160,clear=False); R['A%d'%g]=grab(im[g])
bk(pr,('DIRECT','INDIRECT'),128,True); R['pA']=vget(pr); bk(pb,('DIRECT','INDIRECT'),96,True); R['gA']=vget(pb)
state(True)
for g in(0,1): bk(LV[g],('INDIRECT',),130); bk(DE[g],('INDIRECT',),130,clear=False); R['B%d'%g]=grab(im[g])
bk(pr,('INDIRECT',),96,True); R['pB']=vget(pr); bk(pb,('INDIRECT',),96,True); R['gB']=vget(pb)
bk(pr,('DIRECT',),32,True); R['pC']=vget(pr)
for g in(0,1): i4=target(4096 if g==0 else 2048,g); bk(LV[g],('DIRECT',),12); bk(DE[g],('DIRECT',),12,clear=False); R['C%d'%g]=grab(i4)[...,:3].mean(2)
np.savez('lvl/bake.npz',gx=gx,gy=gy,gz=gz,**{k:v.astype(np.float16) for k,v in R.items()})
bpy.data.objects.remove(pb)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lvl/baked.blend')); print('fertig %.0fs'%(time.time()-t0))
