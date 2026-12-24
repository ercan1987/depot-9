import sys; QQ=sys.argv[1] if len(sys.argv)>1 else '1'
import cv2; from scene_r import *; from scene_r import S0
src=open('/home/claude/work/post.py').read(); i0=src.index("def cover("); i1=src.index("bpy.ops.wm.read_factory_settings(use_empty=True)\nfor g in(0,1):"); exec(src[i0:i1]); Z=np.load('lvl/bake.npz'); SUNS=SUNE*max(SUNC); RNG=.8; enc=lambda x:np.sqrt(np.clip(x/RNG,0,1))
os.makedirs('out/props',exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True)
for g in(0,1,2):
    C=Z['C%d'%g].astype('f'); m=cover(2048,g)
    # direktes Licht nur über belegte Texel mitteln, sonst bleiben an den Inselrändern helle Säume stehen
    F_=np.load(f'lvl/teile_{QQ}/F{g}.npy')[...,:3].astype('f'); M_=np.load(f'lvl/teile_{QQ}/M{g}.npy').astype('f'); k_=M_.shape[0]//2048; c_=cover(M_.shape[0],g).astype('f')*(1 if True else 0); q_=lambda x:x.reshape(2048,k_,2048,k_,-1).sum((1,3)); w_=q_(c_[...,None]); A=np.maximum(F_-np.where(w_>0,q_(M_*c_[...,None])/np.maximum(w_,1),F_),1e-5*(F_.sum(2,keepdims=True)>0)); A[w_[...,0]==0]=0; valid=m&(A.sum(2)>1e-6); a=fill(A,valid,6); lum=a[m].mean(1); print('Licht',g,'Abdeckung %.2f median %.3f p95 %.3f p99.5 %.3f'%(m.mean(),np.median(lum),*np.percentile(lum,[95,99.5])))
    b=oidn(a); b=fill(b,m,4); rng=np.random.default_rng(1); o=enc(b)*255+rng.random(b.shape)-.5; cv2.imwrite(f'out/light{g}.png',np.clip(o+.5,0,255).astype(np.uint8)[...,::-1])
    m4=cover(C.shape[0],g); c4=fill(C/(SUNS/math.pi),m4,4); c4=cv2.GaussianBlur(c4,(3,3),.6); print('Sonne max',np.percentile(c4[m4],99.9)); cv2.imwrite(f'out/sun{g}.png',(np.clip(c4,0,1)*255+.5).astype(np.uint8))
gx,gy,gz=Z['gx'],Z['gy'],Z['gz']; nx,ny,nz=len(gx),len(gy),len(gz); G=(Z['gA'].astype('f')+Z['gB'].astype('f')).reshape(-1,4,3).mean(1).reshape(ny,nz,nx,6,3)
bad=G.mean((3,4))<.0015
for _ in range(8):
    if not bad.any(): break
    q=np.where(bad[...,None,None],0,G); w=(~bad).astype('f'); acc=np.zeros_like(q); aw=np.zeros_like(w)
    for ax in(1,2):
        for s in(-1,1): acc+=np.roll(q,s,ax); aw+=np.roll(w,s,ax)
    ok=bad&(aw>0); G[ok]=(acc/np.maximum(aw,1)[...,None,None])[ok]; bad&=~ok
json.dump(dict(x0=float(gx[0]),dx=4.,nx=nx,ys=gy.tolist(),ny=ny,z0=float(gz[0]),dz=4.,nz=nz,rng=RNG),open('out/probes.json','w')); G.astype('<f4').tofile('out/probes.bin')
def probe(p):
    fx=np.clip((p[0]-gx[0])/4,0,nx-1.001); fz=np.clip((p[2]-gz[0])/4,0,nz-1.001); iy=int(np.clip(np.searchsorted(gy,p[1])-1,0,ny-2)); fy=np.clip((p[1]-gy[iy])/(gy[iy+1]-gy[iy]),0,1); ix,iz=int(fx),int(fz); fx-=ix;fz-=iz; o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+G[iy+a,iz+b,ix+c]*((fy if a else 1-fy)*(fz if b else 1-fz)*(fx if c else 1-fx))
    return o
# ---- Netze: je Bereich eins, Name = L/D + Atlas + Zone
bpy.ops.wm.read_factory_settings(use_empty=True)
def plain(ob,names):
    ob.data.materials.clear()
    for n in names: ob.data.materials.append(bpy.data.materials.new(n))
J=json.load(open('lvl/patches.json')); zs=sorted({(j['zone'],j['grp']) for j in J if j['vis']})
for z,g in zs:
    for w,L_ in(('level','L'),('decal','D')):
        if not any(j['vis'] and j['zone']==z and j['grp']==g and j['mat'].startswith('decal_')==(w=='decal') for j in J): continue
        ob,mats=level(False,which=w,grp=g,zone=z); idx=np.empty(len(ob.data.polygons),'i'); ob.data.polygons.foreach_get('material_index',idx); plain(ob,mats); ob.data.polygons.foreach_set('material_index',idx); ob.name=ob.data.name=f'{L_}{g}_{z}'
print('Netze',[o.name for o in bpy.data.objects]); bpy.ops.export_scene.gltf(filepath='out/level.glb',export_format='GLB',export_materials='EXPORT',export_animations=False,export_yup=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(os.path.abspath('lvl/baked.blend')) as (s_,d_): d_.objects=['Props']
pr=d_.objects[0]; bpy.context.scene.collection.objects.link(pr)
def setcol(ob,c):
    for k in list(ob.data.color_attributes): ob.data.color_attributes.remove(k)
    ca=ob.data.color_attributes.new('Col','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',c.astype('f').ravel()); ob.data.color_attributes.active_color_index=0; ob.data.color_attributes.render_color_index=0
setcol(pr,np.column_stack([enc(Z['pA'].astype('f')+Z['pB'].astype('f')),np.clip(Z['pC'].astype('f').max(1)/(SUNS/math.pi),0,1)]))
i0=src.index("info={}; names=[]"); i1=src.index("idx=np.empty(len(pr.data.polygons)"); exec(src[i0:i1])
idx=np.empty(len(pr.data.polygons),'i'); pr.data.polygons.foreach_get('material_index',idx); plain(pr,names); pr.data.polygons.foreach_set('material_index',idx); json.dump(info,open('out/props.json','w'),indent=1)
i0=src.index("import bmesh\ndef split"); i1=src.index("for nm,t in(('PropsKeller'"); exec(src[i0:i1])
for nm,t in(('PropsRing',lambda x,y,z:y<-25),('PropsKeller',lambda x,y,z:y<-.7),('PropsKuppel',lambda x,y,z:y>14.7 and y<26 and z>20.6 and abs(x)<17.6),('PropsFracht',lambda x,y,z:x<-20.4 and x>-58.3 and abs(z)<16.2 and y<14.5),('PropsHangar',lambda x,y,z:x>20.4 and x<52.2 and abs(z)<16.2 and y<14.5),('PropsLabor',lambda x,y,z:abs(x)<18.2 and z<-20.4 and z>-54.2 and y<14.5),('PropsProm',lambda x,y,z:abs(x)<18.2 and z>20.4 and z<54.2 and y<14.5)): split(pr,nm,t)
KS=json.load(open('lvl/karten.json')); K_=cards_p()
for o,C in K_:
    sun={(round(a,2),round(b,2),round(c,2)):s for a,b,c,s in KS[o.name]}; memo={}; col=[]
    for x,y,z,h in C:
        k=(round(x,2),round(y,2),round(z,2))
        if k not in memo: q=probe((x,y,z)); memo[k]=np.append(enc(q[[0,1,4,5]].mean(0)*.5+q[2]*.5),sun.get(k,0))
        col.append(memo[k])
    col=np.array(col); lo=np.tile(np.repeat([.78,.95,1.05],3),len(col)//9); col[:,:3]*=lo[:,None]; setcol(o,col); plain(o,[o.name.split('.')[0]])
    # große Karten räumlich teilen
bpy.ops.object.select_all(action='SELECT'); bpy.ops.export_scene.gltf(filepath='out/props.glb',export_format='GLB',export_materials='EXPORT',export_animations=False,export_vertex_color='ACTIVE',use_visible=False)
