# Bäume schlank rechnen: Holz vereinfacht, vom Laub nur ein Teil der Blätter als einfache, größere Vierecke
import bpy,sys,numpy as np,os,shutil
from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
MO='/home/claude/dl/mod/'
def bau(name,neu,nl,gross,holz):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=f'{MO}{name}/1k/{name}_1k.gltf'); o=[o for o in bpy.data.objects if o.type=='MESH'][0]
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); me=o.data; n=len(me.vertices); V=np.empty(n*3,'f'); me.vertices.foreach_get('co',V); V=V.reshape(-1,3)
    F=np.empty(len(me.polygons)*3,'i'); me.loops.foreach_get('vertex_index',F); F=F.reshape(-1,3); M=np.empty(len(me.polygons),'i'); me.polygons.foreach_get('material_index',M); U=np.empty(len(me.loops)*2,'f'); me.uv_layers[0].data.foreach_get('uv',U); U=U.reshape(-1,3,2)
    li=[i for i,m in enumerate(me.materials) if 'leaves' in m.name][0]; lm=me.materials[li]
    # Punkte an gleicher Stelle zusammenlegen, dann Blätter als Inseln
    LF=F[M==li]; LU=U[M==li]; _,inv=np.unique(np.round(V[LF].reshape(-1,3),5),axis=0,return_inverse=True); G=inv.reshape(-1,3); k=G.max()+1
    A=coo_matrix((np.ones(len(G)*2),(np.r_[G[:,0],G[:,1]],np.r_[G[:,1],G[:,2]])),shape=(k,k)); nc,lab=connected_components(A,False); fl=lab[G[:,0]]; print(name,'Inseln',nc,'Dreiecke',len(LF))
    od=np.argsort(fl,kind='stable'); st=np.searchsorted(fl[od],np.arange(nc+1)); rs=np.random.default_rng(4); W=rs.permutation(nc)[:nl]; Q=[];T=[]
    for i in W:
        t=od[st[i]:st[i+1]]; P=V[LF[t]].reshape(-1,3); u=LU[t].reshape(-1,2); c=P.mean(0); _,_,R=np.linalg.svd(P-c,full_matrices=False); a=(P-c)@R[0]; b=(P-c)@R[1]; n_=R[2]
        # UV als affine Abbildung der Blattebene
        X,_,_,_=np.linalg.lstsq(np.c_[a,b,np.ones(len(a))],u,rcond=None); a0,a1,b0,b1=a.min(),a.max(),b.min(),b.max(); m=(a0+a1)/2
        # Raute: Spitze, Bauch, Stiel, Bauch
        K=np.array([(a0,(b0+b1)/2),(m,b0),(a1,(b0+b1)/2),(m,b1)]); Q.append(c+gross*(K[:,:1]*R[0]+K[:,1:]*R[1])); T.append(np.c_[K,np.ones(4)]@X)
    Q=np.array(Q); T=np.array(T); bm=bpy.data.meshes.new('Laub'); m=len(Q); bm.from_pydata(Q.reshape(-1,3).tolist(),[],[(4*i,4*i+1,4*i+2,4*i+3) for i in range(m)]); uv=bm.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',T.reshape(-1).astype('f')); bm.materials.append(lm); lo=bpy.data.objects.new('Laub',bm); bpy.context.scene.collection.objects.link(lo)
    # Holz: Laub löschen, vereinfachen
    import bmesh; B=bmesh.new(); B.from_mesh(me); B.faces.ensure_lookup_table(); bmesh.ops.delete(B,geom=[f for f in B.faces if f.material_index==li],context='FACES'); bmesh.ops.remove_doubles(B,verts=B.verts,dist=.0004); B.to_mesh(me); B.free(); me.update(); 
    if me.has_custom_normals: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    t=len(me.polygons); d=o.modifiers.new('d','DECIMATE'); d.ratio=holz/t; bpy.ops.object.modifier_apply(modifier='d'); print('Holz',t,'->',len(me.polygons),len(me.vertices))
    lo.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active=o; o.name=o.data.name=neu; bpy.ops.object.join(); z=f'{MO}{neu}/1k'; shutil.rmtree(f'{MO}{neu}',ignore_errors=True); os.makedirs(z)
    bpy.ops.export_scene.gltf(filepath=f'{z}/{neu}_1k.gltf',export_format='GLTF_SEPARATE',export_texture_dir='textures',export_yup=True); print('fertig',neu,len(o.data.vertices),len(o.data.polygons),[round(v,2) for v in o.dimensions],os.listdir(z))
bau('tree_small_02','baum_a',5200,2.6,2600); bau('island_tree_02','baum_b',5600,2.3,2800)
