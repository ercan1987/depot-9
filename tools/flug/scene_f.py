# Szene des Flughafens für den Path-Tracer: goldener Spätnachmittag
src=open('/home/claude/park/scene_p.py').read().replace("WK='/home/claude/park/'","WK='/home/claude/flug/'").replace("/home/claude/dl/hdri/spruit_sunrise/spruit_sunrise_2k.hdr","/home/claude/dl/hdri/kloppenheim_06_puresky/kloppenheim_06_puresky_2k.hdr"); exec(src)
MF=dict(terrazzo='mx_terrazzo',teppich2='fx_teppich',decke='mx_decke',ltweiss='white_plaster_02',tiles='long_white_tiles',vorfeld='asphalt_04',weg='hangar_concrete_floor',hboden='concrete_floor_painted',wellblech='box_profile_metal_sheet',alu='fx_alu',fweiss='fx_weiss',fblau='fx_blau',frot='fx_rot',fgrau='fx_grau',orange='hx_orange',kran='hx_kran',zebra='hx_zebra',schwarz='mx_schwarz',stahl='mx_stahl',weissm='hx_weiss',kabine='fx_kabine',gras='leafy_grass')
S0.TEX.update(MF); S0.TINT.update(vorfeld=(.74,.72,.68),weg=(1.15,1.13,1.10),ltweiss=(1.35,1.32,1.26),hboden=(1.1,1.08,1.05),gras=(1.25,1.2,.8),stahl=(1.1,1.1,1.1)); [S0.TINT.pop(k,None) for k in('schwarz','tiles','gelb')]
SUNP=np.array([-.62,.46,.64]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=3.8; SUNC=(1,.77,.50); SU=.578
_mh=material_p
def material_f(m,texture=True,two=False):
    if m.startswith('neon_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(.9,.95,1,1); b.inputs['Emission Strength'].default_value=4; return M
    return _mh(m,texture,two)
S0.material=material_f; S0.SKIP=()
SKY=.62
def sky_f(strength=SKY):
    import cv2; p='lvl/sky_nosun.hdr'
    if not os.path.exists(p):
        a=np.maximum(cv2.imread(HDP,-1),0); h,w=a.shape[:2]; l=a.mean(2); a=np.minimum(a,9.0*a/np.maximum(l,1e-6)[...,None]); a[h//2+6:]=np.array([.10,.15,.12])*.9; cv2.imwrite(p,cv2.resize(a.astype(np.float32),(1024,512),interpolation=cv2.INTER_AREA)); print('Himmel: mittlere Helligkeit',a[:h//2].mean())
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); B=gb(SUNP); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*(SU-.5))-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
def lamps_f(k=1.0):
    for n in DK['neon']:
        a,b=np.array(n['a']),np.array(n['b']); c=(a+b)/2; L_=np.linalg.norm(b-a); l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.energy=n['e']*4.2*k; l.color=n['col']; ax=abs(b[0]-a[0])>.1; l.size=L_ if ax else .12; l.size_y=.12 if ax else L_; o=bpy.data.objects.new('Neon',l); o.location=gb((c[0],c[1]-.08,c[2])); o.visible_camera=False; bpy.context.scene.collection.objects.link(o)
PF=dict(laterne=('street_lamp_02',1100),bank=('modular_street_seating',900),trash=('metal_trash_can',800),barrel_r=('Barrel_01',600),barrel_b=('barrel_03',600),tyre=('old_tyre',340),pcrate=('plastic_crate_02',420),mcrate=('old_military_crate',700),ubox=('utility_box_01',600),pbox=('power_box_01',500),wcrate=('wooden_crate_02',380),gen=('portable_generator',1400),koffer=('vintage_suitcase',700),wagen=('industrial_storage_cart',900),karre=('hand_truck',800),klima=('exterior_aircon_unit',800),barr=('concrete_road_barrier',400),barr2=('concrete_road_barrier_02',500),flut=('flood_lights',900),ext=('korean_fire_extinguisher_01',500),palme=('potted_plant_04',1600),palme2=('potted_plant_02',1600),nass=('WetFloorSign_01',300),auto=('covered_car',2600),kanister=('metal_jerrycan',500),cam=('security_camera_01',500),stuhl=('modern_arm_chair_01',900),carton=('cardboard_box_01',300),propan=('propane_tank',700))
def props_f():
    S0.PROPS.clear(); S0.PROPS.update({k:v for k,v in PF.items() if any(q[0]==k for q in DK['props'])}); S0.placement=lambda:[(q[0],(q[1],q[2],q[3]),(math.radians(q[6]),math.radians(q[4]),math.radians(q[7])),q[5],None) for q in DK['props']]
    return S0.props()
def rasen_f():
    """Wiesen rund um den Platz als Lichtgeber"""
    V=[];F=[]
    for x0,x1,z0,z1 in((-300,-62,-300,300),(62,300,-300,300),(-62,62,-300,-52),(-62,62,60,300)): o=len(V); V+=[(x0,-z0,-.1),(x1,-z0,-.1),(x1,-z1,-.1),(x0,-z1,-.1)]; F.append((o,o+3,o+2,o+1))
    me=bpy.data.meshes.new('Wiese'); me.from_pydata(V,[],F); M=bpy.data.materials.new('Wiese'); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.085,.095,.035,1); b.inputs['Roughness'].default_value=.95; me.materials.append(M); o=bpy.data.objects.new('Wiese',me); bpy.context.scene.collection.objects.link(o); return o
