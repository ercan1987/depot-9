# Szene der Raumstation für den Path-Tracer: harte Sonne, blauer Schein der Erde, viele Lampen innen
src=open('/home/claude/park/scene_p.py').read().replace("WK='/home/claude/park/'","WK='/home/claude/raum/'"); exec(src)
MF=dict(labor='rx_labor',hex='rx_hex',kachel='rx_kachel',schale='rx_schale',schalet='rx_schalet',gras='leafy_grass',erde='dirty_carpet',kies='wx_fels',huelle='rx_huelle',deck='rx_deck',wand0='rx_wand0',wandt0='rx_wandt0',wandd0='rx_wandd0',dunkel='rx_dunkel',wand='rx_wand',wandt='rx_wandt',wandd='rx_wandd',solar='rx_solar',oranger='rx_orange',weissr='rx_weiss',petrol='rx_petrol',kupfer='wx_kupfer',folie='gx_folie',gitter='anti_skid_tiles',parkett='herringbone_parquet',teppichr='gx_rteppich',zebra='hx_zebra',stahl='mx_stahl',fels='dark_rock_02',gelb='px_gelb')
S0.TEX.update(MF); [S0.TINT.pop(k,None) for k in('schwarz','tiles','weiss')]; S0.TINT.update(gelb=(1.,1.,1.),stahl=(1.1,1.1,1.1),gras=(1.25,1.25,.85),erde=(.55,.42,.32),kies=(1.5,1.42,1.3),gitter=(.50,.60,.78),fels=(1.7,1.6,1.5),parkett=(1.05,1.0,.95),teppichr=(1.35,.75,.45))
SUNP=np.array([-.62,.545,.565]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=3.0; SUNC=(1,.93,.84); SU=.5
_mh=material_p; LEUCHT=dict(neon_kern=(.30,.85,1.),neon_w=(.92,.96,1.),neon_o=(1.,.55,.22),neon_t=(.25,1.,.9),neon_r=(1.,.12,.08),neon_warm=(1.,.80,.55))
def material_r(m,texture=True,two=False):
    if m.startswith('neon_'):
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*LEUCHT.get(m,(1,.8,.5)),1); b.inputs['Emission Strength'].default_value=5. if m=='neon_kern' else 4; return M
    return _mh(m,texture,two)
S0.material=material_r; S0.SKIP=()
SKY_=1.15
def sky_s(strength=SKY_):
    import cv2; p='lvl/sky_nosun.hdr'
    if not os.path.exists(p) or os.path.getmtime(p)<os.path.getmtime('lvl/himmel.npy'):
        a=np.load('lvl/himmel.npy').astype('f'); l=a.mean(2); l2=l[...,None]; a=l2+(a-l2)*.62; a=np.minimum(a,.9*a/np.maximum(l2,1e-6)); a=a+np.array([.050,.054,.062],'f'); cv2.imwrite(p,a[...,::-1])
    s=bpy.context.scene; w=bpy.data.worlds.new('Himmel'); s.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes['Background']; bg.inputs[1].default_value=strength
    e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(os.path.abspath(p)); mp=nt.nodes.new('ShaderNodeMapping'); tc=nt.nodes.new('ShaderNodeTexCoord'); B=gb(SUNP); az=math.atan2(B.y,B.x); mp.inputs['Rotation'].default_value=(0,0,(-2*math.pi*(SU-.5))-az)
    nt.links.new(tc.outputs['Generated'],mp.inputs['Vector']); nt.links.new(mp.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],bg.inputs[0])
_s=open('/home/claude/studio/scene_s.py').read(); exec(_s[_s.index("def lamps_s("):_s.index("PF=dict(")])
PF=dict(mcrate=('old_military_crate',600),regals=('steel_frame_shelves_01',700),pcrate=('plastic_crate_01',500),stuhl=('modern_arm_chair_01',800),sofa=('sofa_02',1200),liege=('mid_century_lounge_chair',1100),ctisch=('coffee_table_round_01',500),hocker=('bar_chair_round_01',600),baumi=('baum_b',20000),baumj=('baum_b',20000),baums=('baum_a',26000),busch2=('busch_a',900),busch4=('shrub_04',1500),topf1=('potted_plant_01',1300),topf2=('potted_plant_02',1300),topf4=('potted_plant_04',1300),pachira=('pachira_a',1500),planter=('planter_box_02',900),fels7=('rock_07',500),fels9=('rock_09',500),entekl=('rubber_duck_toy',700),zwerg=('garden_gnome',700),uke=('Ukulele_01',700),konsole=('ClassicConsole_01',1300),ubox=('utility_box_01',700),pbox=('power_box_01',600),gen=('portable_generator',1200),tank=('propane_tank',500),duct=('modular_airduct_circular_01',700),kamera=('security_camera_02',500),ext=('korean_fire_extinguisher_01',500),uhr=('wall_clock',400),trash=('metal_trash_can',800),kiste2=('plastic_crate_02',450),kiste3=('plastic_crate_03',450),koffer=('vintage_suitcase',600),kaffee=('CoffeeCart_01',3000),kissen=('throw_pillows_01',900),ball=('football',500),jerry=('metal_jerrycan',400),aircon=('exterior_aircon_unit',700))
_p=open('/home/claude/studio/scene_s.py').read(); exec(_p[_p.index("def props_s():"):_p.index("def boden_s")])
def boden_s(): return None
