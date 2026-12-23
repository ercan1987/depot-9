ST=7.5; UG,EG,O1,O2,TE,DA=[ST*k for k in range(-1,5)]   # Geschosshöhen wie in mall_build.py
import sys,time; from scene_m import *; from scene_m import S0
Q=float(sys.argv[1]) if len(sys.argv)>1 else 1.0; GR=(0,1,2)
setup(); s=bpy.context.scene; s.cycles.use_denoising=False; t0=time.time(); S0.SKIP=('birne','neon','schirm_')
LV=[level(True,which='level',grp=g)[0] for g in GR]; DE=[level(True,which='decal',grp=g)[0] for g in GR]
# Bildschirme und Leuchtkästen leuchten als Fläche mit
_l=json.load; S0.SKIP=(); SC=level(True,which='level')[0]; import bmesh; bm=bmesh.new(); bm.from_mesh(SC.data); ok={i for i,m in enumerate(SC.data.materials) if m.name.startswith('schirm_')}; bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index not in ok],context='FACES'); bm.to_mesh(SC.data); bm.free(); print('Schirmflächen',len(SC.data.polygons))
pr=props_m(); bpy.ops.object.select_all(action='DESELECT')
for o in pr:
    for c in list(o.data.color_attributes): o.data.color_attributes.remove(c)
    o.select_set(True); o.data.uv_layers[0].name='UVMap'
bpy.context.view_layer.objects.active=pr[0]; bpy.ops.object.join(); pr=bpy.context.view_layer.objects.active; pr.name='Props'; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
print('Props Tris',sum(len(p.vertices)-2 for p in pr.data.polygons))
KA=cards_p(); PX=proxy_p()
gx=np.arange(-47,74,4.); gy=np.array([UG+.7,UG+3.,UG+5.8,EG+.7,EG+3.,EG+5.8,O1+.7,O1+3.,O1+5.8,O2+.7,O2+3.,O2+5.8,TE+.7,TE+5.,DA+1.,DA+4.,DA+10.]); gz=np.arange(-26,27,4.); V=[];F=[]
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
PX.visible_camera=PX.visible_diffuse=PX.visible_glossy=False
sky_p(); sn=sun_p(); lamps_m(1.2); bg=s.world.node_tree.nodes['Background']; L=[o for o in bpy.data.objects if o.type=='LIGHT' and o!=sn]; s.cycles.use_light_tree=True; s.cycles.sample_clamp_indirect=4.; s.cycles.sample_clamp_direct=0
hid=[o for o,_ in KA]+[pb,*DE]; rs=np.random.default_rng(2); sd=gb(SUNP); cs={}
for o in hid: o.hide_set(True)
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
for o,C in KA:
    cs[o.name]=[]; memo={}
    for x,y,z,h in C:
        if (x,y,z) not in memo:
            k=0
            for _ in range(6): q=np.array([x,y,z])+rs.normal(0,.22,3)*h*np.array([1,.3,1]); k+=not s.ray_cast(dg,gb(q),sd)[0]
            memo[(x,y,z)]=k/6
        cs[o.name].append([x,y,z,memo[(x,y,z)]])
json.dump(cs,open('lvl/karten.json','w'))
for o in hid: o.hide_set(False)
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
    o.data.color_attributes.active_color_index=0
def vget(o): c=o.data.color_attributes[0]; a=np.empty(len(c.data)*4,'f'); c.data.foreach_get('color',a); return a.reshape(-1,4)[:,:3].copy()
def state(sun,rest):
    sn.hide_render=not sun; bg.inputs[1].default_value=1.0 if rest else 0; SC.hide_render=not rest
    for l in L: l.hide_render=not rest
vcol(pr); vcol(pb); R={}
# Alles in einem Durchgang; das direkte Mondlicht kommt getrennt (rauschfrei) und wird wieder abgezogen. Jeder Teil landet auf der Platte, ein Abbruch kostet nur einen Teil
bounce=lambda n:(setattr(s.cycles,'max_bounces',n),setattr(s.cycles,'diffuse_bounces',min(n,4))); TD='lvl/teile_%g/'%Q; os.makedirs(TD,exist_ok=True)
def teil(n,f):
    p=TD+n+'.npy'
    if not os.path.exists(p): np.save(p+'.tmp.npy',f().astype(np.float16)); os.replace(p+'.tmp.npy',p)
    R[n]=np.load(p,mmap_mode='r')
def atlas(g,size,flt,spp):
    i=target(size,g); bk(LV[g],flt,spp); bk(DE[g],flt,spp,clear=False); a=np.empty(size*size*4,'f'); i.pixels.foreach_get(a); a=a.reshape(size,size,4)[::-1].astype(np.float16); bpy.data.images.remove(i); return a
def vert(o,flt,spp): bk(o,flt,spp,True); return vget(o)
state(True,False); bounce(0); MO=14/min(1,max(Q,.25))
for g in GR: teil('M%d'%g,lambda:atlas(g,4096 if g==1 else 2048,('DIRECT',),MO)[...,:3])
teil('pM',lambda:vert(pr,('DIRECT',),32)); teil('gM',lambda:vert(pb,('DIRECT',),24)); state(True,True); bounce(5); AL=('DIRECT','INDIRECT')
teil('pF',lambda:vert(pr,AL,100)); teil('gF',lambda:vert(pb,AL,80))
for g in GR: teil('F%d'%g,lambda:atlas(g,2048,AL,64))
for g in GR:
    f=np.array(R['F%d'%g],'f'); c=np.array(R['M%d'%g],'f'); k=c.shape[0]//2048; m=c.reshape(2048,k,2048,k,3).mean((1,3)); f[...,:3]=np.maximum(f[...,:3]-m,1e-5*(f[...,3:]>0)); R['A%d'%g]=f.astype(np.float16); R['B%d'%g]=np.zeros((2048,2048,4),np.float16); R['C%d'%g]=c.max(2).astype(np.float16)
R['pA']=np.maximum(np.array(R['pF'],'f')-R['pM'],0); R['pB']=R['pA']*0; R['pC']=R['pM']; R['gA']=np.maximum(np.array(R['gF'],'f')-R['gM'],0); R['gB']=R['gA']*0; R={k:v for k,v in R.items() if k[0]+k[1:] in('A0','A1','A2','B0','B1','B2','C0','C1','C2','pA','pB','pC','gA','gB')}
np.savez('lvl/bake.npz',gx=gx,gy=gy,gz=gz,**{k:v.astype(np.float16) for k,v in R.items()})
bpy.data.objects.remove(pb); PX.visible_camera=False; state(True,True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('lvl/baked.blend')); print('fertig %.0fs'%(time.time()-t0))
