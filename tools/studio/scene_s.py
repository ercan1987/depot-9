# Szene des Filmstudios für den Path-Tracer: blaue Stunde, warme Scheinwerfer
src=open('/home/claude/park/scene_p.py').read().replace("WK='/home/claude/park/'","WK='/home/claude/studio/'"); exec(src)
MF=dict(mond='gx_mond',sterne='gx_sterne',wueste='gx_sand',fels='gx_fels',frosch='gx_frosch',bauch='gx_bauch',zunge='gx_zunge',haus1='gx_haus1',stadt1='gx_haus1',stadt2='gx_haus2',stadt3='gx_haus3',haus2='gx_haus2',haus3='gx_haus3',samt='gx_samt',rteppich='gx_rteppich',folie='gx_folie',brettr='gx_brettr',brettg='gx_brettg',brettb='gx_brettb',brettw='gx_brettw',sperr='gx_sperr',brett='weathered_planks',backstein='brick_wall_09',strasse2='asphalt_02',ltweiss='white_plaster_02',tiles='long_white_tiles',vorfeld='asphalt_04',weg='hangar_concrete_floor',hboden='concrete_floor_painted',wellblech='box_profile_metal_sheet',alu='fx_alu',frot='fx_rot',schiene='fx_rot',fblau='fx_blau',fgrau='fx_grau',orange='hx_orange',zebra='hx_zebra',schwarz='mx_schwarz',stahl='mx_stahl',weissm='hx_weiss')
S0.TEX.update(MF); S0.TINT.update(vorfeld=(.80,.76,.74),weg=(1.1,1.08,1.05),ltweiss=(1.25,1.16,1.02),hboden=(1.1,1.08,1.05),stahl=(1.1,1.1,1.1),brett=(1.1,1.,.9),backstein=(1.15,1.05,1.),strasse2=(.9,.9,.95)); [S0.TINT.pop(k,None) for k in('schwarz','tiles','gelb','weiss')]
SUNP=np.array([-.80,.345,.49]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=2.5; SUNC=(1,.60,.40); SU=.5
_mh=material_p
def material_s(m,texture=True,two=False):
    if m.startswith('neon_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(1,.80,.52,1); b.inputs['Emission Strength'].default_value=4; return M
    M=_mh(m,texture,two)
    if m in('haus1','haus2','haus3'):   # beleuchtete Fenster strahlen ein wenig
        pass
    return M
S0.material=material_s; S0.SKIP=()
SKY_=1.05
def sky_s(strength=SKY_):
    import cv2; p='lvl/sky_nosun.hdr'
    if not os.path.exists(p):
        a=np.load('lvl/himmel.npy').astype('f'); l=a.mean(2); a=l[...,None]+(a-l[...,None])*.62; a=np.minimum(a,1.1*a/np.maximum(l,1e-6)[...,None]); cv2.imwrite(p,a[...,::-1])
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); B=gb(SUNP); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*(SU-.5))-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
def lamps_s(k=1.0):
    C=bpy.context.scene.collection
    for n in DK['neon']:
        a,b=np.array(n['a']),np.array(n['b']); c=(a+b)/2; L_=np.linalg.norm(b-a); l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.energy=n['e']*3.4*k; l.color=n['col']; ax=abs(b[0]-a[0])>.1; l.size=L_ if ax else .12; l.size_y=.12 if ax else L_; o=bpy.data.objects.new('Neon',l); o.location=gb((c[0],c[1]-.08,c[2])); o.visible_camera=False; C.objects.link(o)
    for x,y,z,e,r,g,b in DK['lamps']:
        l=bpy.data.lights.new('Lampe','POINT'); l.energy=e*k; l.color=(r,g,b); l.shadow_soft_size=.22; o=bpy.data.objects.new('Lampe',l); o.location=gb((x,y,z)); C.objects.link(o)
    for s in DK['spots']:
        p,t=np.array(s[:3]),np.array(s[3:6]); l=bpy.data.lights.new('Spot','SPOT'); l.energy=s[6]*k*.42; l.color=s[7:10]; l.spot_size=math.radians(s[10]); l.spot_blend=.55; l.shadow_soft_size=.25; o=bpy.data.objects.new('Spot',l); o.location=gb(p); o.rotation_euler=gb(p-t).to_track_quat('Z','Y').to_euler(); C.objects.link(o)
PF=dict(gothic=('gothic_statue',2000),pferd=('horse_statue_01',1800),bueste=('marble_bust_01',1100),loewe=('lion_head',900),sofa=('Sofa_01',1300),bett=('GothicBed_01',2200),truhe=('treasure_chest',1200),entekl=('rubber_duck_toy',700),zwerg=('garden_gnome',700),uke=('Ukulele_01',700),wal=('bronze_whale_statue',900),katze=('concrete_cat_statue',700),uhrw=('ceramic_vase_02',600),schiff=('dutch_ship_medium',2600),mcrate=('old_military_crate',600),wfass=('wine_barrel_01',600),regalw=('wooden_display_shelves_01',900),korb=('wicker_basket_01',700),stuhl=('modern_arm_chair_01',800),gen=('portable_generator',1200),flut=('flood_lights',900),klappst=('plastic_monobloc_chair_01',700),auto=('covered_car',2000),wcrate=('wooden_crate_02',380),hocker=('bar_chair_round_01',600),barr2=('concrete_road_barrier_02',450),barrel_r=('Barrel_01',560),barrel_b=('barrel_03',560),tyre=('old_tyre',320),palme=('potted_plant_04',1500),trash=('metal_trash_can',700),ubox=('utility_box_01',600),kaffee=('CoffeeCart_01',3200),klima=('exterior_aircon_unit',800))
def props_s():
    S0.PROPS.clear(); S0.PROPS.update({k:v for k,v in PF.items() if any(q[0]==k for q in DK['props'])}); f=[q[0] for q in DK['props'] if q[0] not in PF]; print('fehlt',set(f)); S0.placement=lambda:[(q[0],(q[1],q[2],q[3]),(math.radians(q[6]),math.radians(q[4]),math.radians(q[7])),q[5],None) for q in DK['props'] if q[0] in PF]
    return S0.props()
def boden_s():
    """Umland als Lichtgeber"""
    V=[];F=[]
    for x0,x1,z0,z1 in((-300,-62.6,-300,300),(62.6,300,-300,300),(-62.6,62.6,-300,-52.6),(-62.6,62.6,82,300)): o=len(V); V+=[(x0,-z0,-.1),(x1,-z0,-.1),(x1,-z1,-.1),(x0,-z1,-.1)]; F.append((o,o+3,o+2,o+1))
    me=bpy.data.meshes.new('Umland'); me.from_pydata(V,[],F); M=bpy.data.materials.new('Umland'); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.09,.085,.08,1); b.inputs['Roughness'].default_value=.95; me.materials.append(M); o=bpy.data.objects.new('Umland',me); bpy.context.scene.collection.objects.link(o); return o
