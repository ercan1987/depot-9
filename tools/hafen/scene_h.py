# Szene des Hafens für den Path-Tracer
src=open('/home/claude/park/scene_p.py').read().replace("WK='/home/claude/park/'","WK='/home/claude/hafen/'").replace("/home/claude/dl/hdri/spruit_sunrise/spruit_sunrise_2k.hdr","/home/claude/dl/hdri/kloofendal_48d_partly_cloudy_puresky/kloofendal_48d_partly_cloudy_puresky_2k.hdr"); exec(src)
S0.TEX.update(kai='hangar_concrete_floor',weg='asphalt_04',dock='hx_dock',rumpf='hx_rumpf',unter='hx_unter',deck='hx_deck',dweiss='hx_weiss',weissm='hx_weiss',orange='hx_orange',kran='hx_kran',hblau='hx_blau',grau='hx_grau',uboot='hx_uboot',ltrot='hx_ltrot',ltweiss='white_plaster_02',zebra='hx_zebra',backstein='large_red_bricks',fels='concrete_layers_02',planke='worn_planks',mblau='blue_painted_planks',mrot='worn_planks',seil='worn_planks',schwarz='mx_schwarz',**{k:'hx_'+k for k in 'cr cb cg co cw ct cp'.split()})
S0.TINT.update(kai=(1.25,1.22,1.16),weg=(1.0,.98,.96),steg=(1.2,1.12,1.02),backstein=(1.05,1.,.95),mblau=(1.2,1.2,1.2),ltweiss=(1.02,1.0,.96)); S0.TINT.pop('schwarz',None)
SUNP=np.array([.50,.735,.46]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=2.8; SUNC=(1,.93,.80); WY=-2.2; SU=json.load(open('lvl/level.json'))['sun_u'] if os.path.exists('lvl/level.json') else .59
_mh=material_p
def material_h(m,texture=True,two=False):
    if m.startswith('neon_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(.9,.95,1,1); b.inputs['Emission Strength'].default_value=4; return M
    return _mh(m,texture,two)
S0.material=material_h; S0.SKIP=()
def sky_h(strength=.5):
    import cv2; p='lvl/sky_nosun.hdr'
    if not os.path.exists(p):
        a=np.maximum(cv2.imread(HDP,-1),0); h,w=a.shape[:2]; l=a.mean(2); m=cv2.dilate((l>14).astype(np.uint8),np.ones((13,13))).astype(bool); a=np.minimum(a,14.0*a/np.maximum(l,1e-6)[...,None]); a=np.where(m[...,None],cv2.GaussianBlur(a,(0,0),10),a); a[h//2+6:]=np.array([.20,.155,.10])*.9; cv2.imwrite(p,cv2.resize(a.astype(np.float32),(1024,512),interpolation=cv2.INTER_AREA)); print('Himmel: mittlere Helligkeit',a[:h//2].mean())
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); B=gb(SUNP); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*(SU-.5))-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
def lamps_h(k=1.0):
    for n in DK['neon']:
        a,b=np.array(n['a']),np.array(n['b']); c=(a+b)/2; L_=np.linalg.norm(b-a); l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.energy=n['e']*4.2*k; l.color=n['col']; ax=abs(b[0]-a[0])>.1; l.size=L_ if ax else .12; l.size_y=.12 if ax else L_; o=bpy.data.objects.new('Neon',l); o.location=gb((c[0],c[1]-.08,c[2])); o.visible_camera=False; bpy.context.scene.collection.objects.link(o)
PH=dict(laterne=('street_lamp_01',900),bank=('painted_wooden_bench',800),trash=('metal_trash_can',800),barrel_r=('Barrel_01',600),barrel_b=('barrel_03',600),tyre=('old_tyre',340),pcrate=('plastic_crate_01',420),mcrate=('old_military_crate',700),ubox=('utility_box_01',600),pbox=('power_box_01',500),wcrate=('wooden_crate_02',380),wein=('wine_barrel_01',600),gen=('portable_generator',1400),ring=('lifebuoy',500),boje=('ocean_buoy',1200),tonne_s=('ocean_buoy',1200),seezeichen=('lateral_sea_marker',900),pinasse=('ship_pinnace',7000),segler=('dutch_ship_medium',11000),propan=('propane_tank',700))
def props_h():
    S0.PROPS.clear(); S0.PROPS.update({k:v for k,v in PH.items() if any(q[0]==k for q in DK['props'])}); S0.placement=lambda:[(q[0],(q[1],q[2],q[3]),(math.radians(q[6]),math.radians(q[4]),math.radians(q[7])),q[5],None) for q in DK['props']]
    return S0.props()
def wasser_h():
    """Wasserfläche als Lichtgeber für das Backen: dunkles Blaugrün, leicht rau"""
    V=[];F=[]
    for x0,x1,z0,z1 in((-260,260,18.05,300),(23.4,34.,-17.5,18.05),(37.,45.,12.,18.05),(57.,260.,12.,18.05),(62.1,260,-260,12.),(-260,-62.6,-34.,18.05)): o=len(V); V+=[(x0,-z0,WY),(x1,-z0,WY),(x1,-z1,WY),(x0,-z1,WY)]; F.append((o,o+3,o+2,o+1))
    me=bpy.data.meshes.new('Wasser'); me.from_pydata(V,[],F); M=bpy.data.materials.new('Wasser'); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.025,.075,.075,1); b.inputs['Roughness'].default_value=.22; me.materials.append(M); o=bpy.data.objects.new('Wasser',me); bpy.context.scene.collection.objects.link(o); return o
