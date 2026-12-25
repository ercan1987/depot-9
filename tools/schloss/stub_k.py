# Vorläufige Dateien ohne berechnetes Licht, um Fahrphysik und Skripte zu prüfen
import cv2,shutil; from scene_k import *; from scene_k import S0
G='/home/claude/depot-9/assets/schloss/'; [os.makedirs(G+d,exist_ok=True) for d in('tex','decal','cards','props','audio')]
bpy.ops.wm.read_factory_settings(use_empty=True)
def plain(ob,names):
    ob.data.materials.clear()
    for n in names: ob.data.materials.append(bpy.data.materials.new(n))
J=json.load(open('lvl/patches.json')); zs=sorted({(j['zone'],j['grp']) for j in J if j['vis']})
p=open('post_k.py').read(); i=p.index("for z,g in zs:"); j=p.index("bpy.ops.wm.read_factory_settings(use_empty=True)\nwith bpy"); exec(p[i:j])
bpy.ops.wm.read_factory_settings(use_empty=True); me=bpy.data.meshes.new('Props'); me.from_pydata([(0,0,-90),(.1,0,-90),(0,.1,-90)],[],[(0,1,2)]); me.materials.append(bpy.data.materials.new('leer')); me.uv_layers.new(name='UVMap'); o=bpy.data.objects.new('Props',me); bpy.context.scene.collection.objects.link(o); bpy.ops.export_scene.gltf(filepath='out/props.glb',export_format='GLB')
json.dump({},open('out/props.json','w'))
for g in(0,1,2):
    if not os.path.exists(f'out/light{g}.png'): cv2.imwrite(f'out/light{g}.png',np.full((64,64,3),120,np.uint8)); cv2.imwrite(f'out/sun{g}.png',np.zeros((64,64),np.uint8))
for n in('saal','aussen','gruft','spiegel'):
    if not os.path.exists(f'out/pano_{n}.png'): cv2.imwrite(f'out/pano_{n}.png',np.full((512,1024,3),90,np.uint8))
gy=[-39.6,-37.4,-34.6,-30.8,-27.2,-12.6,-10.2,-7.6,-4.9,-2.,.9,3.2,5.9,7.9,10.6,13.4,15.9,18.6,22.2,24.9,28.,32.6,34.9,38.,44.,56.]; nx,nz=32,30
if not os.path.exists('lvl/baked.blend'): json.dump(dict(x0=-62.,dx=4.,nx=nx,ys=gy,ny=len(gy),z0=-58.,dz=4.,nz=nz,rng=.8),open('out/probes.json','w')); np.full((len(gy)*nz*nx*6*3),.12,'<f4').tofile('out/probes.bin')
if not os.path.exists(G+'extra.json'): json.dump(dict(klein=[],extra={},sicht={}),open(G+'extra.json','w')); [open(G+n,'wb').close() for n in('extra.bin','sicht.bin')]
