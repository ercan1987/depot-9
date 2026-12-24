import bpy, json, numpy as np, math, os, sys, glob
from mathutils import Vector, Matrix, Euler
T='/home/claude/dl/tex/'; MO='/home/claude/dl/mod/'; HD='/home/claude/dl/hdri/brick_factory_02/brick_factory_02_2k.hdr'
TEX=dict(floor='concrete_floor_worn_001',concrete='brushed_concrete_2',concwall='concrete_wall_008',brick='large_red_bricks',plywood='plywood',steel='rust_coarse_01',girder='green_metal_rust',rust='rusty_metal_04',roof='corrugated_iron_02',asphalt='asphalt_02',pool='blue_plaster_weathered',tiles='interior_tiles',planks='weathered_planks',cont='box_profile_metal_sheet',wagon='blue_metal_plate',tread='metal_plate',plaster='peeling_painted_wall',paint='rusty_metal_02',cbrick='factory_brick',attic='wood_floor_worn',cfloor='dirty_concrete')
# Farbkorrektur je Material (Multiplikator auf Albedo)
TINT=dict(floor=(1.25,1.22,1.18),concrete=(1.15,1.12,1.08),concwall=(1,1,1),steel=(.75,.72,.7),plywood=(1.05,1,.95),paint=(1.0,.78,.25),roof=(1,1,1),planks=(1.35,1.25,1.15),asphalt=(1.2,1.2,1.2),girder=(1,1,1),wagon=(1,1,1),cont=(1,1,1),cfloor=(1.15,1.12,1.08),cbrick=(1.1,1.05,1.0),attic=(1.1,1.05,1.0),plaster=(1.05,1.05,1.05))
SUN=np.array([-.284,.703,.652]); SUN/=np.linalg.norm(SUN)   # Richtung zur Sonne (Godot-Achsen)
SKIP=()   # Materialien, die beim Backen ausgelassen werden
gb=lambda p:Vector((p[0],-p[2],p[1]))
def tfile(m,k):
    n=TEX[m]; f=f'{T}{n}/1k/{n}_{k}_1k.jpg'; return f if os.path.exists(f) else None
def level(texture=True,two=False,which='all',grp=None,zone=None):
    Z=np.load('lvl/patches.npz'); J=json.load(open('lvl/patches.json')); by={}
    for i,j in enumerate(J):
        if which!='all' and (j['mat'].startswith('decal_'))!=(which=='decal'): continue
        if zone is not None and j.get('zone','a')!=zone: continue
        if grp is not None and j.get('grp',0)!=grp: continue
        if j['mat'].startswith(SKIP) and SKIP: continue
        if j['vis']: by.setdefault(j['mat'],[]).append(i)
    V=[];F=[];M=[];U=[];W=[];mats=[];S=[]
    for mi,(m,ids) in enumerate(sorted(by.items())):
        mats.append(m)
        for i in ids:
            P=Z[f'P{i}'];u=Z[f'u{i}'];l=Z[f'l{i}'];nu,nv=P.shape[:2];o=len(V)
            V+=[(p[0],-p[2],p[1]) for p in P.reshape(-1,3)]; u=u.reshape(-1,2);l=l.reshape(-1,2)
            for a in range(nu-1):
                for b in range(nv-1):
                    q=[a*nv+b,(a+1)*nv+b,(a+1)*nv+b+1,a*nv+b+1]
                    # entartete Kanten entfernen
                    pts=[P.reshape(-1,3)[k] for k in q]; k2=[q[k] for k in range(4) if np.linalg.norm(pts[k]-pts[k-1])>1e-5]
                    if len(k2)<3: continue
                    F.append([o+k for k in k2]); M.append(mi); U+=[u[k] for k in k2]; W+=[l[k] for k in k2]
    me=bpy.data.meshes.new('Level'); me.from_pydata(V,[],F)
    a=me.uv_layers.new(name='UVMap'); a.data.foreach_set('uv',np.array(U,'f').ravel()); a=me.uv_layers.new(name='Light'); a.data.foreach_set('uv',np.array(W,'f').ravel())
    for m in mats: me.materials.append(material(m,texture,two))
    me.polygons.foreach_set('material_index',M); me.shade_smooth(); me.validate()
    ob=bpy.data.objects.new('Level',me); bpy.context.scene.collection.objects.link(ob); return ob,mats
def material(m,texture=True,two=False):
    M=bpy.data.materials.new(m); M.use_nodes=True; nt=M.node_tree; b=nt.nodes['Principled BSDF']; N=nt.nodes; K=nt.links
    b.inputs['Specular IOR Level'].default_value=.3; b.inputs['Roughness'].default_value=.8
    uv=N.new('ShaderNodeUVMap'); uv.uv_map='UVMap'
    if m.startswith('decal_'):
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/home/claude/work/decal/'+m[6:]+'.png',check_existing=True); K.new(uv.outputs[0],t.inputs[0]); K.new(t.outputs[0],b.inputs['Base Color']); K.new(t.outputs[1],b.inputs['Alpha'])
    elif m=='neon': b.inputs['Base Color'].default_value=(.9,.95,1,1)
    elif texture:
        t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(tfile(m,'diff'),check_existing=True); K.new(uv.outputs[0],t.inputs[0])
        x=N.new('ShaderNodeVectorMath'); x.operation='MULTIPLY'; x.inputs[1].default_value=TINT.get(m,(1,1,1)); K.new(t.outputs[0],x.inputs[0]); K.new(x.outputs[0],b.inputs['Base Color'])
        f=tfile(m,'rough')
        if f: t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); t.image.colorspace_settings.name='Non-Color'; K.new(uv.outputs[0],t.inputs[0]); K.new(t.outputs[0],b.inputs['Roughness'])
        f=tfile(m,'nor_gl')
        if f and texture=='full': t=N.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f,check_existing=True); t.image.colorspace_settings.name='Non-Color'; K.new(uv.outputs[0],t.inputs[0]); n=N.new('ShaderNodeNormalMap'); n.uv_map='UVMap'; K.new(t.outputs[0],n.inputs['Color']); K.new(n.outputs[0],b.inputs['Normal'])
    if two: # Rückseiten rot zeigen
        g=N.new('ShaderNodeNewGeometry'); mix=N.new('ShaderNodeMixShader'); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,0,.6,1); e.inputs[1].default_value=2
        out=N['Material Output']; K.new(g.outputs['Backfacing'],mix.inputs[0]); K.new(b.outputs[0],mix.inputs[1]); K.new(e.outputs[0],mix.inputs[2]); K.new(mix.outputs[0],out.inputs[0])
    return M
def sky(strength=1.0):
    import cv2
    p='lvl/sky_nosun.hdr'
    if not os.path.exists(p):
        a=cv2.imread(HD,cv2.IMREAD_UNCHANGED); h,w=a.shape[:2]; l=a.mean(2); m=(cv2.dilate((l>12).astype(np.uint8),np.ones((25,25)))).astype(bool); y,x=np.nonzero(m); ring=cv2.dilate(m.astype(np.uint8),np.ones((9,9))).astype(bool)&~m; a[m]=a[ring].mean(0); cv2.imwrite(p,cv2.resize(a,(1024,512),interpolation=cv2.INTER_AREA))
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord')
    B=gb(SUN); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*.1)-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
def sun(strength=4.2):
    l=bpy.data.lights.new('Sonne','SUN'); l.energy=strength; l.angle=math.radians(.6); l.color=(1,.9,.76); o=bpy.data.objects.new('Sonne',l); o.rotation_euler=gb(SUN).to_track_quat('Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
LAMPS=[(x,z) for x in(-24,-8,8,24) for z in(-9.5,9.5)]
CY,AY,GY,RY=-8.0,8.35,5.0,13.35
KL=[(-26.5,7.),(-26.5,-7.),(-12.,-9.5),(-12.,12.6),(9.,-9.),(12.,8.5),(24.5,-3.5),(24.5,8.),(24.5,-15.5),(1.5,16.6)]   # Kellerlampen
AL=[(-26.,-2.2),(-13.,-2.2),(12.,-2.2),(26.,-2.2)]   # Dachboden
UL=[-17.,-7.,9.,19.]; GL=[-26.,-6.,12.,26.]   # unter und über der Galerie
NEON=[(x,z) for x in(-18.,-9.,0.,8.) for z in(-3.9,3.9)]+[(33.,-16.8),(-26.8,-16.)]
def lamps(power=230):
    def spot(p,e,col=(1,.80,.58),size=2.5):
        l=bpy.data.lights.new('Lampe','SPOT'); l.energy=e; l.color=col; l.shadow_soft_size=.16; l.spot_size=size; l.spot_blend=.5; o=bpy.data.objects.new('Lampe',l); o.location=gb(p); bpy.context.scene.collection.objects.link(o)
    for x,z in LAMPS: spot((x,6.42,z),power*3)
    for x,z in KL: spot((x,-1.5-2.66,z),power*3.2,(1,.74,.48),2.75)
    for x,z in AL: spot((x,10.35,z),power*.8,(1,.76,.5),2.7)
    [spot((x,3.72,-17.2),power*.9) for x in UL]; [spot((x,7.12,-17.2),power*1.1) for x in GL]; spot((11.4,7.3,16.6),power*.9)
    for i,(x,z) in enumerate(NEON):
        l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.size=1.5; l.size_y=.12; l.energy=95 if x<32 else 38; l.color=(1,.16,.10) if x<-26 else ((.62,1,.86) if i<8 else (.8,.92,1)); o=bpy.data.objects.new('Neon',l); o.location=gb((x,-4.48 if x<32 else -2.12,z)); o.visible_camera=False; bpy.context.scene.collection.objects.link(o)
def gate():
    me=bpy.data.meshes.new('Tor'); me.from_pydata([gb(p) for p in((32.25,0,-4),(32.25,0,4),(32.25,4.6,4),(32.25,4.6,-4))],[],[(0,1,2,3)]); o=bpy.data.objects.new('Tor',me); bpy.context.scene.collection.objects.link(o); m=bpy.data.materials.new('Tor'); m.use_nodes=True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.3,.3,.3,1); me.materials.append(m); return o
# ---------------- Requisiten
PROPS=dict(lamp=('hanging_industrial_lamp',900),barrel_r=('Barrel_01',900),barrel_b=('barrel_03',800),barrier=('concrete_road_barrier',900),tyre=('old_tyre',420),ubox=('utility_box_01',800),pbox=('power_box_01',700),mcrate=('old_military_crate',900),trash=('metal_trash_can',1100),carton=('cardboard_box_01',350),cement=('cement_bag',350),bag=('trashbag',700),car=('covered_car',4200),crane=('overhead_crane',9000),shutter=('rollershutter_door',1104),street=('street_lamp_01',1500),escape=('modular_fire_escape',4500),spray=('spray_paint_bottles',500),pcrate=('plastic_crate_01',600),wcrate=('wooden_crate_02',500),ext=('korean_fire_extinguisher_01',700),duct=('modular_airduct_circular_01',1400))
def placement():
    r=np.random.default_rng(5); P=[]; a=lambda n,x,y,z,ry=0,s=1.,rx=0,rz=0,sub=None:P.append((n,(x,y,z),(math.radians(rx),math.radians(ry),math.radians(rz)),s,sub))
    for x,z in LAMPS: a('lamp',x,7.95,z,r.random()*360,1.15)
    for x,z,k in((-21.2,-17.6,'r'),(-20.5,-18.1,'b'),(-20.9,-16.9,'b'),(-6.2,-18.0,'b'),(-5.5,-18.2,'r'),(26.2,-15.2,'b'),(26.5,-14.2,'r')): 
        y=1.15 if x<0 else 0
        if x<20: a('barrel_'+k,x,y,z,r.random()*360)
    for x,z in((-13,-18.2),(-12.2,-18.1),(-12.6,-17.4)): a('mcrate',x,1.15,z,r.integers(-15,15),1.15)
    a('mcrate',-12.6,1.44,-18.1,12,1.15)
    for i,(x,z,h) in enumerate(((10.1,17.9,4),(10.8,18.2,3),(10.45,17.3,2),(8.6,-18.2,2),)):
        for k in range(h): a('tyre',x+r.normal()*.03,.09+k*.165,z+r.normal()*.03,r.random()*360,1.0,rx=90)
    a('ubox',-15.5,1.15,-18.6,0,1.2); a('pbox',-10,2.9,-18.9,0,1.3); a('ubox',11.9,0,18.6,180,1.25); a('pbox',13,1.2,18.9,180,1.3)
    for x,z in((8.2,18.0),): a('carton',x,0,z,r.random()*360,1.3) if False else None
    for k in range(4): a('cement',-26.2+(k%2)*.1,.0+k*.17,17.8,90+r.integers(-8,8),1.)
    a('trash',12.4,0,-18.1,20); a('pcrate',9.2,0,-18.3,20,1.2); a('spray',5.3,0,-18.4,0,1.2); a('bag',9.9,0,-18.0,0,1.1)
    a('crane',0,7.98,0,0,1.0)
    # Hof
    for i in range(6): a('barrier',42.75+i*1.56,0,-19.2,r.integers(-1,2),1.0)
    a('car',35.6,0,-17.6,8,1.0); a('car',64.8,0,14.2,-82,1.0)
    a('shutter',YXW,0,12.2,90,1.15,sub='rollershutter_door_graffiti'); a('shutter',YXW,0,-11.8,90,1.15,sub='rollershutter_door')
    a('escape',YXW+.75,3.4,-13.2,90,1.0)
    for x,z in((38.2,-20.6),(66,20.6)): a('street',x,0,z,0,1.35)
    for x,z,k in((56.4,12.0,'b'),(57.1,12.4,'b'),(56.7,11.4,'r'),(39.8,20.6,'r'),(40.6,20.9,'b')): a('barrel_'+k,x,0,z,r.random()*360)
    for x,z in((37.0,-20.9),(37.6,-20.5),(68.6,20.9)): a('bag',x,0,z,r.random()*360,1.2)
    for x,z,h in((69.6,18.6,4),(70.3,18.9,2),(33.6,-20.8,3)): 
        for k in range(h): a('tyre',x,.09+k*.165,z,r.random()*360,1.0,rx=90)
    a('trash',64.6,0,-20.8,0)
    # Keller
    for x,z in KL: a('lamp',x,-1.5-1.55,z,r.random()*360,.85)
    for x,z,k in((-29.9,-12.6,'b'),(-29.2,-12.4,'r'),(13.2,16.9,'b'),(13.8,17.5,'b'),(13.1,17.8,'r'),(22.8,-13.0,'b'),(23.5,-12.6,'b'),(-9.3,-17.8,'r'),(-8.6,-17.6,'b'),(29.9,-14.2,'b')): a('barrel_'+k,x,CY,z,r.random()*360)
    for x,z in((-23.8,-17.9),(-15.4,-17.8),(24.,17.7),(25.,17.5)): a('mcrate',x,CY,z,r.integers(-20,20),1.15)
    for x,z,h in((11.6,-17.7,4),(12.3,-17.2,2),(-20.8,12.6,3)):
        for k in range(h): a('tyre',x,CY+.09+k*.165,z,r.random()*360,1.0,rx=90)
    for k in range(5): a('cement',26.3+(k%2)*.1,CY+k*.17,-9.2,90+r.integers(-8,8),1.)
    a('ubox',7.5,CY,-18.2,0,1.2); a('pbox',10.,CY+1.4,-18.45,0,1.3); a('pbox',-6.8,CY+1.4,-18.45,0,1.3); a('ext',-7.9,CY+.0,-9.0,0,1.1); a('bag',26.6,CY,16.8,40,1.2); a('trash',22.4,CY,-17.9,10); a('pcrate',-9.6,CY,17.9,20,1.2)
    for x,z in((-29.7,-17.6),(-28.6,-17.7),(-23.6,-14.6)): a('wcrate',x,CY,z,r.integers(-12,12),1.0)
    # Galerie
    for x,z in((-15.6,-18.3),(-14.9,-18.2),(24.2,-18.4)): a('barrel_b',x,GY,z,r.random()*360)
    a('pbox',-8.6,GY+1.3,-18.9,0,1.2); a('ext',22.6,GY,-18.7,0,1.1); a('mcrate',10.2,GY,18.2,10,1.1); a('carton',-14.2,GY,-18.4,30,1.3)
    for x in UL: a('lamp',x,4.76,-17.2,r.random()*360,.7)
    for x in GL: a('lamp',x,8.5,-17.2,r.random()*360,.95)
    a('lamp',11.4,8.55,16.6,40,.9)
    # Dachboden
    for x,z in AL: a('lamp',x,11.88,z,r.random()*360,1.0)
    for x,z in((-14.6,.9),(-15.5,.8),(18.6,.8),(29.8,-5.2),(9.2,10.8)): a('wcrate',x,AY if z<2 else 8.12,z,r.integers(-15,15),.95)
    for x,z in((-5.1,-5.3),(-26.4,.9),(30.4,.9)): a('carton',x,AY,z,r.random()*360,1.3)
    a('mcrate',-10.6,AY,-5.2,8,1.1); a('trash',22.9,AY,.9,0)
    # Dach
    for x,z in((3.2,13.6),(-27.5,14.2)): a('duct',x,13.16-5*abs(z)/19-.05,z,0,1.) if False else None
    for x,z,h in((-8.6,14.6,3),): 
        for k in range(h): a('tyre',x,13.16-5*abs(z)/19+.12+k*.165,z,r.random()*360,1.0,rx=90)
    return P
YXW=32.62
def props():
    base={}; out=[]
    for k,(n,tr) in PROPS.items():
        before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{MO}{n}/1k/{n}_1k.gltf'); new=[o for o in bpy.data.objects if o not in before]; ms=[o for o in new if o.type=='MESH']
        groups={}
        for o in ms:
            nm=o.name.split('.')[0]
            if n=='rollershutter_door': g=nm
            elif n=='old_military_crate': 
                if not nm.endswith('_a'): continue
                g=''
            elif n=='metal_trash_can':
                if 'rust' not in nm: continue
                g=''
            elif n=='spray_paint_bottles': g=''
            elif n=='modular_fire_escape':
                if not any(s in nm for s in('platform_middle','railing_middle','ladder')): continue
                g=''
            elif n=='power_box_01': g=''
            else: g=''
            groups.setdefault(g,[]).append(o)
        for g,os_ in groups.items():
            bpy.ops.object.select_all(action='DESELECT')
            for o in os_: o.select_set(True)
            bpy.context.view_layer.objects.active=os_[0]
            if n=='metal_trash_can' or n=='rollershutter_door' or n=='old_military_crate':
                c=sum((o.matrix_world.translation for o in os_ ),Vector())/len(os_)
                mn=Vector([min((o.matrix_world@Vector(v))[i] for o in os_ for v in o.bound_box) for i in range(3)]); mx=Vector([max((o.matrix_world@Vector(v))[i] for o in os_ for v in o.bound_box) for i in range(3)])
                sh=Vector((-(mn.x+mx.x)/2,-(mn.y+mx.y)/2,-mn.z))
                for o in os_: 
                    mw=o.matrix_world.copy(); o.parent=None; o.matrix_world=Matrix.Translation(sh)@mw
                bpy.context.view_layer.update()
            bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM')
            for o in os_: o.data=o.data.copy()
            if len(os_)>1: bpy.ops.object.join()
            o=bpy.context.view_layer.objects.active; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
            t=sum(len(p.vertices)-2 for p in o.data.polygons)
            if o.data.shape_keys: o.shape_key_clear()
            if t>tr*1.1: d=o.modifiers.new('d','DECIMATE'); d.ratio=tr/t; bpy.ops.object.modifier_apply(modifier='d')
            base[(k,g)]=o; b=[Vector(v) for v in o.bound_box]; print('Requisite',k,g,'Tris',sum(len(p.vertices)-2 for p in o.data.polygons),'min',[round(min(v[i] for v in b),2) for i in range(3)],'max',[round(max(v[i] for v in b),2) for i in range(3)],'mats',len(o.data.materials))
        for o in new:
            try:
                if o.name in bpy.data.objects and o not in base.values(): bpy.data.objects.remove(o)
            except ReferenceError: pass
    C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
    for i,(k,p,rot,s,sub) in enumerate(placement()):
        g=sub or ''; o=base[(k,g)]; c=o.copy(); c.data=o.data.copy(); c.name=f'P_{k}_{i}'
        R=Matrix.Translation(Vector(p))@Matrix.Rotation(rot[1],4,'Y')@Matrix.Rotation(rot[0],4,'X')@Matrix.Rotation(rot[2],4,'Z')@Matrix.Scale(s,4)
        c.matrix_world=C@R@C.inverted(); bpy.context.scene.collection.objects.link(c); out.append(c)
    for o in base.values(): bpy.data.objects.remove(o)
    return out
def cam(fn,loc,tgt,lens=20,res=(960,540),spp=24):
    s=bpy.context.scene; c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); c.data.lens=lens; a,b=gb(loc),gb(tgt); c.location=a; c.rotation_euler=(b-a).to_track_quat('-Z','Y').to_euler(); s.camera=c; s.render.filepath=os.path.abspath(fn); s.render.resolution_x,s.render.resolution_y=res; s.cycles.samples=spp; bpy.ops.render.render(write_still=True)
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=True; s.cycles.max_bounces=6; s.cycles.diffuse_bounces=5; s.cycles.transparent_max_bounces=6; s.view_settings.view_transform='AgX'; s.cycles.sample_clamp_indirect=8
