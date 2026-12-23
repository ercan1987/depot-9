# Bäume und Büsche als Bildkarten: im Path-Tracer gerendert, mit Alphakanal
import bpy, sys, math, os, numpy as np, cv2
from mathutils import Vector
MO='/home/claude/dl/mod/'
def go(n,res,out,rot=0,pick=None,tint=(1,1,1)):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; bpy.ops.import_scene.gltf(filepath=f'{MO}{n}/1k/{n}_1k.gltf'); ob=[o for o in bpy.data.objects if o.type=='MESH']; print(n,[(o.name,len(o.data.polygons)) for o in ob][:8])
    if pick is not None:
        for i,o in enumerate(sorted(ob,key=lambda o:o.name)):
            if i!=pick: o.hide_render=True
        ob=[sorted(ob,key=lambda o:o.name)[pick]]
    bpy.context.view_layer.update(); pts=[o.matrix_world@Vector(v) for o in ob for v in o.bound_box]; mn=[min(p[i] for p in pts) for i in range(3)]; mx=[max(p[i] for p in pts) for i in range(3)]; c=[(a+b)/2 for a,b in zip(mn,mx)]; w=max(math.hypot(mx[0]-mn[0],mx[1]-mn[1])*.86 if rot%90 else (mx[0]-mn[0]),.1)*1.02; h=(mx[2]-mn[2])*1.02; sz=max(w,h)
    cam=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(cam); s.camera=cam; cam.data.type='ORTHO'; cam.data.ortho_scale=sz; a=math.radians(rot); cam.location=(c[0]+50*math.sin(a),c[1]-50*math.cos(a),mn[2]+sz/2-.005*sz); cam.rotation_euler=(math.pi/2,0,a); cam.data.clip_end=200
    wd=bpy.data.worlds.new('w'); s.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(1,1,1,1); wd.node_tree.nodes['Background'].inputs[1].default_value=.75
    l=bpy.data.objects.new('l',bpy.data.lights.new('l','SUN')); l.data.energy=1.6; l.data.angle=.6; l.rotation_euler=(math.radians(35),math.radians(25),0); s.collection.objects.link(l)
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=40; s.cycles.transparent_max_bounces=24; s.render.film_transparent=True; s.view_settings.view_transform='Standard'; s.render.resolution_x=s.render.resolution_y=res; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.filepath=os.path.abspath(f'cards/{out}.png'); bpy.ops.render.render(write_still=True)
    im=cv2.imread(f'cards/{out}.png',-1).astype('f'); al=im[...,3:]/255; 
    # Farbe unter durchsichtigen Pixeln auffüllen
    rgb=im[...,:3].copy(); m=(al[...,0]>.4).astype('f'); acc=rgb*m[...,None]; ww=m.copy()
    for k in(3,7,15,31,63): b=cv2.blur(acc,(k,k)); q=cv2.blur(ww,(k,k)); f=(ww<.01)&(q>.001); acc[f]=(b/np.maximum(q,1e-4)[...,None])[f]; ww[f]=1
    im[...,:3]=np.clip(acc*np.array(tint[::-1]),0,255); cv2.imwrite(f'cards/{out}.png',im.astype(np.uint8)); open('cards/sizes.txt','a').write(f'{out} {sz}\n'); print(out,'Kante',sz,'m')
open('cards/sizes.txt','w').close()
go('tree_small_02',1024,'baum1',20,tint=(1.5,1.15,.55)); go('jacaranda_tree',1024,'baum2',0,tint=(1.35,1.2,.6)); go('jacaranda_tree',1024,'baum3',90,tint=(1.7,1.0,.42))
go('shrub_04',1536,'r1',0,None,(1.2,1.05,.7)); go('shrub_02',1536,'r2',0,None,(1.2,1.05,.7)); go('weed_plant_02',1536,'r3',0); go('grass_medium_01',1024,'r4',0,None,(1.3,1.15,.7))
Z=dict(l.split() for l in open('cards/sizes.txt')); 
def teile(r,n,mx=4):
    a=cv2.imread(f'cards/{r}.png',-1); m=(a[...,3]>90); col=m.any(0); runs=[];st=None
    for x in range(len(col)+1):
        on=x<len(col) and col[x]
        if on and st is None: st=x
        if not on and st is not None:
            if x-st>40: runs.append((st,x))
            st=None
    runs=sorted(runs,key=lambda q:q[0]-q[1])[:mx]; print(r,runs)
    for k,(x0,x1) in enumerate(runs):
        y=np.nonzero(m[:,x0:x1].any(1))[0]; y0=y[0]; c=a[y0:a.shape[0],x0:x1]; q=max(c.shape[:2]); o=np.zeros((q,q,4),np.uint8); o[...,:3]=np.median(c[c[...,3]>128][:,:3],axis=0); dx=(q-c.shape[1])//2; o[q-c.shape[0]:,dx:dx+c.shape[1]]=c; cv2.imwrite(f'cards/{n}{k+1}.png',cv2.resize(o,(512,512),interpolation=cv2.INTER_AREA)); open('cards/sizes.txt','a').write(f'{n}{k+1} {q/a.shape[0]*float(Z[r])}\n')
teile('r1','busch',2); teile('r2','strauch',2); teile('r3','kraut',2); teile('r4','gras',1)
import glob
fs=[f for f in sorted(glob.glob('cards/*.png')) if '/r' not in f]; S=[cv2.resize(cv2.imread(n,-1),(260,260)) for n in fs]; S=[(s[...,:3]*(s[...,3:]/255.)+np.array([140,120,100])*(1-s[...,3:]/255.)).astype(np.uint8) for s in S]; print(fs); S+= [S[0]*0]*(-len(S)%6); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+6]) for i in range(0,len(S),6)]))
