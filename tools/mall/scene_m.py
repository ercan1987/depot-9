# Szene der Mall für den Path-Tracer
src=open('/home/claude/park/scene_p.py').read().replace("WK='/home/claude/park/'","WK='/home/claude/mall/'"); exec(src)
MT=dict(garage='mx_garage',parkett='herringbone_parquet',bahn='laminate_floor_02',kletter='climbing_wall',gitter='metal_grate_rusty',rollo='painted_metal_shutter',granit='granite_tile_03',marmor='marble_01',noppen='metal_plate_02',gummi='mx_schwarz')
for k in 'terrazzo terrazzo2 karo karo2 schach schwarz rosaf weissf teppich kinot rosa mint creme nacht petrol weiss decke messing stahl pink blau gelb gruen rot baelle'.split(): MT[k]='mx_'+k
S0.TEX.update(MT); S0.TINT.update(garage=(1.25,1.25,1.25),kletter=(1.25,1.2,1.15),gitter=(.75,.85,1.),rollo=(.95,1.,1.05),noppen=(1.3,1.35,1.4),marmor=(1.05,1.0,.98),granit=(1.1,1.1,1.15),bahn=(1.25,1.08,.88),parkett=(1.1,1.,.9),pool=(1.1,1.2,1.25),teppich=(1.6,1.6,1.6),kinot=(1.5,1.4,1.4))
for k in('schwarz','rot','gelb'): S0.TINT.pop(k,None)
SUNP=np.array([-.72,.68,.15]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=1.5; SUNC=(.60,.76,1.); S0.SKIP=()
EMC=dict(w=(.86,.94,1),p=(1,.16,.55),c=(.10,.85,1),y=(1,.72,.16),v=(.50,.16,1),g=(.25,1,.40),r=(1,.12,.10),b=(.14,.36,1),o=(1,.42,.10))
_mp=material_p
def material_m(m,texture=True,two=False):
    if m.startswith('neon_') or m.startswith('schirm_') or m=='birne':
        M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Strength'].default_value=3.5 if m[0]!='s' else (3.2 if m=='schirm_film' else 1.2)
        if m.startswith('schirm_'): nt=M.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(WK+'decal/'+m[7:]+'.png',check_existing=True); uv=nt.nodes.new('ShaderNodeUVMap'); uv.uv_map='UVMap'; nt.links.new(uv.outputs[0],t.inputs[0]); nt.links.new(t.outputs[0],b.inputs['Emission Color']); return M
        c=EMC[m[5:]] if m!='birne' else (1,.6,.2); b.inputs['Emission Color'].default_value=(*c,1); return M
    return _mp(m,texture,two)
S0.material=material_m
def lamps_m(k=1.0):
    lamps_pt=DK['lamps']
    for x,y,z,e,r,g,b in lamps_pt:
        l=bpy.data.lights.new('Lampe','POINT'); l.energy=e*k; l.color=(r,g,b); l.shadow_soft_size=.2; o=bpy.data.objects.new('Lampe',l); o.location=gb((x,y,z)); bpy.context.scene.collection.objects.link(o)
    for n in DK['neon']:
        a,b=np.array(n['a']),np.array(n['b']); c=(a+b)/2; L_=np.linalg.norm(b-a); l=bpy.data.lights.new('Neon','AREA'); l.shape='RECTANGLE'; l.energy=n['e']*2.6*k; l.color=n['col']; l.size=L_; l.size_y=n.get('w',.12)
        N_=np.array(n.get('n',[0,-1,0]),float); X_=(b-a)/L_; Z_=-N_; Y_=np.cross(Z_,X_); M_=Matrix([[*gb(X_)],[*gb(Y_)],[*gb(Z_)]]).transposed().to_4x4(); o=bpy.data.objects.new('Neon',l); M_.translation=gb(c+N_*.06); o.matrix_world=M_; o.visible_camera=False; bpy.context.scene.collection.objects.link(o)
PM=dict(sofa1=('Sofa_01',825),sofa2=('sofa_02',825),sessel=('modern_arm_chair_01',605),lounge=('mid_century_lounge_chair',660),ctisch=('coffee_table_round_01',375),mono=('plastic_monobloc_chair_01',315),friseur=('BarberShopChair_01',990),konsole=('ClassicConsole_01',675),regal=('steel_frame_shelves_01',375),vitrine=('wooden_display_shelves_01',525),sitz=('modular_street_seating',605),wagen=('industrial_storage_cart',600),hocker=('bar_chair_round_01',375),rtisch=('round_wooden_table_01',375),handk=('hand_truck',375),pflanze1=('potted_plant_01',825),pflanze2=('potted_plant_02',825),pflanze4=('potted_plant_04',825),pachira=('pachira_aquatica_01',1430),bueste=('marble_bust_01',990),wal=('bronze_whale_statue',1210),zwerg=('garden_gnome',675),katze=('concrete_cat_statue',600),vase=('ceramic_vase_02',375),kissen=('throw_pillows_01',525),ente=('rubber_duck_toy',880),ball=('football',300),ukulele=('Ukulele_01',675),nass=('WetFloorSign_01',150),klima=('exterior_aircon_unit',675),schacht=('modular_airduct_rectangular_01',675),alarm=('fire_alarm',225),kamera=('security_camera_02',375),kiste2=('plastic_crate_02',375),fass=('wine_barrel_01',450),pkasten=('planter_box_02',300),koffer=('vintage_suitcase',525),truhe=('treasure_chest',660),auto=('covered_car',1980),barrier=('concrete_road_barrier',375),trash=('metal_trash_can',600),barrel_b=('barrel_03',375),tyre=('old_tyre',225),carton=('cardboard_box_01',187),ubox=('utility_box_01',375),pbox=('power_box_01',300),ext=('korean_fire_extinguisher_01',337),bag=('trashbag',300),wcrate=('wooden_crate_02',225),mcrate=('old_military_crate',375),laterne=('street_lamp_02',675))
def props_m():
    S0.PROPS.clear(); S0.PROPS.update({k:v for k,v in PM.items() if any(q[0]==k for q in DK['props'])}); S0.placement=lambda:[(q[0],(q[1],q[2],q[3]),(math.radians(q[6]),math.radians(q[4]),math.radians(q[7])),q[5],None) for q in DK['props']]
    return S0.props()
def glas_m():   # nur Vorschau
    pass
