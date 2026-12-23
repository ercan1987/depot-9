# Szene des Parks für Path-Tracer: Material, Himmel, Sonne, Lampen, Requisiten, Pflanzenkarten
import sys; sys.path.insert(0,'/home/claude/work')
import scene as S0; from scene import *
S0.TEX.update(pflaster='patterned_paving',weg='asphalt_04',steg='wooden_planks',blau='blue_painted_planks',weiss='distressed_painted_planks',schwarz='black_painted_planks',schiff='worn_planks',gras='leafy_grass',rot='px_rot',tuerkis='px_tuerkis',gelb='px_gelb',creme='px_creme',dblau='px_blau',lila='px_lila',markise='px_markise',markise2='px_markise2',markise3='px_markise3',rutsche='px_rutsche',rutsche2='px_rutsche2')
S0.TINT.update(pflaster=(1.75,1.55,1.35),weg=(.92,.86,.78),steg=(1.15,1.05,.95),blau=(1.3,1.3,1.25),weiss=(1.15,1.08,1.0),schwarz=(1.9,1.75,1.9),schiff=(1.2,1.15,1.1),gras=(1.3,1.25,.8),pool=(1.1,1.2,1.25))
SUNP=np.array([-.80,.375,.47]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=4.6; SUNC=(1,.80,.54)
HDP='/home/claude/dl/hdri/spruit_sunrise/spruit_sunrise_2k.hdr'; WK='/home/claude/park/'
_mat=S0.material
def material_p(m,texture=True,two=False):
    if m.startswith('decal_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; nt=M.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(WK+'decal/'+m[6:]+'.png',check_existing=True); uv=nt.nodes.new('ShaderNodeUVMap'); uv.uv_map='UVMap'; nt.links.new(uv.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha']); return M
    if m=='birne' or m.startswith('neon_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; c=dict(birne=(1,.55,.18),neon_v=(.55,.12,1),neon_g=(.2,1,.25),neon_r=(1,.12,.1),neon_w=(.8,.92,1),neon_b=(.1,.6,1))[m]; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=3.2 if m=='birne' else 4; return M
    return _mat(m,texture,two)
S0.material=material_p
def sky_p(strength=1.0):
    import cv2; p='lvl/sky_nosun.hdr'
    if not os.path.exists(p):
        a=cv2.imread(HDP,-1); h,w=a.shape[:2]; l=a.mean(2); m=cv2.dilate((l>9).astype(np.uint8),np.ones((13,13))).astype(bool); a=np.minimum(a,9.0*a/np.maximum(l,1e-6)[...,None]); a=np.where(m[...,None],cv2.GaussianBlur(a,(0,0),14),a); l=a.mean(2,keepdims=True); a=l+(a-l)*.55; a*=np.array([.93,1.0,1.10]); cv2.imwrite(p,cv2.resize(a,(1024,512),interpolation=cv2.INTER_AREA)); print('Himmel: mittlere Helligkeit',a[:h//2].mean())
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); B=gb(SUNP); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*.1)-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
def sun_p():
    l=bpy.data.lights.new('Sonne','SUN'); l.energy=SUNE; l.angle=math.radians(.8); l.color=SUNC; o=bpy.data.objects.new('Sonne',l); o.rotation_euler=gb(SUNP).to_track_quat('Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
DK=json.load(open('lvl/deko.json')) if os.path.exists('lvl/deko.json') else None
def lamps_p(k=1.0):
    for x,y,z,e,r,g,b in DK['lamps']:
        l=bpy.data.lights.new('Lampe','POINT'); l.energy=e*k; l.color=(r,g,b); l.shadow_soft_size=.25; o=bpy.data.objects.new('Lampe',l); o.location=gb((x,y,z)); bpy.context.scene.collection.objects.link(o)
    for n in DK['neon']:
        a,b=np.array(n['a']),np.array(n['b']); c=(a+b)/2; L_=np.linalg.norm(b-a); l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.energy=n['e']*2.6*k; l.color=n['col']; ax=abs(b[0]-a[0])>.1; l.size=L_ if ax else .12; l.size_y=.12 if ax else L_; o=bpy.data.objects.new('Neon',l); o.location=gb((c[0],c[1]-.08,c[2])); o.visible_camera=False; bpy.context.scene.collection.objects.link(o)
PP=dict(laterne=('street_lamp_02',1500),bank=('painted_wooden_bench',900),picknick=('wooden_picnic_table',1300),trash=('metal_trash_can',1000),barrel_r=('Barrel_01',800),barrel_b=('barrel_03',700),tyre=('old_tyre',380),wagen=('CoffeeCart_01',4200),carton=('cardboard_box_01',300),pcrate=('plastic_crate_01',500),mcrate=('old_military_crate',800),ubox=('utility_box_01',700),pbox=('power_box_01',600),ext=('korean_fire_extinguisher_01',600),wcrate=('wooden_crate_02',400),gothic=('gothic_statue',2600))
def props_p():
    S0.PROPS.clear(); S0.PROPS.update({k:v for k,v in PP.items() if any(q[0]==k for q in DK['props'])}); S0.placement=lambda:[(q[0],(q[1],q[2],q[3]),(math.radians(q[6]),math.radians(q[4]),math.radians(q[7])),q[5],None) for q in DK['props']]
    return S0.props()
def cards_p():
    """Pflanzenkarten als ein Netz je Bild; Eckpunkte 3x3, Normalen nach oben gebogen"""
    out=[]; by={}
    for c in DK['cards']: by.setdefault(c[0],[]).append(c)
    asp=dict(gras1=.5)
    for n,cs in by.items():
        V=[];F=[];U=[]; C=[]
        for _,x,y,z,s,ry,t in cs:
            for q in((0,90) if t=='k' else (0,)):
                a=math.radians(ry+q); d=np.array([math.cos(a),0,-math.sin(a)]); h=s*asp.get(n,1.); o=len(V)
                for j in range(3):
                    for i in range(3): p=np.array([x,y,z])+d*s*(i/2-.5)+np.array([0,h*j/2,0]); V.append((p[0],-p[2],p[1])); C.append((x,y+h*.55,z,h))
                for j in range(2):
                    for i in range(2): k=o+j*3+i; F.append((k,k+1,k+4,k+3)); U+=[(i/2,j/2),((i+1)/2,j/2),((i+1)/2,(j+1)/2),(i/2,(j+1)/2)]
        me=bpy.data.meshes.new('karte_'+n); me.from_pydata(V,[],F); l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.array(U,'f').ravel()); M=bpy.data.materials.new('karte_'+n); M.use_nodes=True; nt=M.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.9; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(WK+f'cards/{n}.png',check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color']); g=nt.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.4; nt.links.new(t.outputs[1],g.inputs[0]); nt.links.new(g.outputs[0],b.inputs['Alpha']); me.materials.append(M)
        o=bpy.data.objects.new('karte_'+n,me); bpy.context.scene.collection.objects.link(o); out.append((o,C))
    return out
def proxy_p():
    Z=np.load('lvl/patches.npz'); J=json.load(open('lvl/patches.json')); V=[];F=[]
    for i,j in enumerate(J):
        if not j['proxy']: continue
        P=Z[f'P{i}']; nu,nv=P.shape[:2]; o=len(V); V+=[(p[0],-p[2],p[1]) for p in P.reshape(-1,3)]; F+=[(o+a*nv+b,o+(a+1)*nv+b,o+(a+1)*nv+b+1,o+a*nv+b+1) for a in range(nu-1) for b in range(nv-1)]
    me=bpy.data.meshes.new('Schatten'); me.from_pydata(V,[],F); ob=bpy.data.objects.new('Schatten',me); bpy.context.scene.collection.objects.link(ob); return ob
