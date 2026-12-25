# Szene des Spukkinderes für den Path-Tracer: riesiger Vollmond, violettblauer Himmel, Fackeln, Kerzen, grüner Spuk
s_=open('/home/claude/studio/scene_s.py').read().replace('/home/claude/studio/','/home/claude/kinder/'); exec(s_[:s_.index("MF=dict(")])
MF=dict(diele='wooden_planks',tapete='kz_tapete',putz='beige_wall_001',leiste='kz_weiss',ziegel='brick_wall_09',daemm='brown_mud_leaves_01',staub='dirty_concrete',teppich='dirty_carpet',rand='dirty_carpet',holzw='kz_weiss',buche='laminate_floor_02',kiefer='plywood',schrankw='blue_painted_planks',balken='dark_wooden_planks',klr='gx_brettr',klb='gx_brettb',klg='gx_brettg',klw='gx_brettw',eisen='mx_stahl',stahl='mx_stahl',gold='mx_messing',samt='kx_samt',kreide='kz_weiss',**{k:'kz_'+k for k in 'rot blau gelb gruen lila tuerk weiss schwarz nopr nopb nopy nopg lineal laken decke kissen papier seiten pappe wolle kr_g kr_b kr_p kr_y kr_r'.split()})
S0.TEX.update(MF); S0.TINT.clear(); S0.TINT.update(teppich=(.42,.86,.40),rand=(.95,.55,.20),leiste=(1.,.98,.94),holzw=(.98,.96,.92),kiefer=(1.05,.92,.74),buche=(1.02,.94,.82),putz=(1.05,1.03,1.),staub=(.72,.62,.52),ziegel=(.95,.82,.72),stahl=(.85,.87,.9),eisen=(.3,.3,.33),schrankw=(.95,1.02,1.1),wolle=(1.,.92,.85),diele=(1.02,.92,.80))
SUNP=np.array([-.27,.50,-.82]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=13.; SUNC=(1.,.86,.66); SU=.5
NEO=dict(tuer=((1.,.66,.30),5.),birne=((1.,.80,.50),7.),kerze=((1.,.55,.18),8.),l1=((1.,.25,.15),4.),l2=((1.,.75,.2),4.),l3=((.3,1.,.4),3.4),l4=((.3,.55,1.),4.),lamp=((1.,.9,.7),2.))
_mh=material_p
def material_s(m,texture=True,two=False):
    if m.startswith('neon_'):
        c,e=NEO[m[5:]]; M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e; return M
    return _mh(m,texture,two)
S0.material=material_s; S0.SKIP=(); SKY_=16.
a=s_.index("def sky_s("); b=s_.index("PF=dict("); exec(s_[a:b])
PF=dict(ball=('football',1200),zwerg=('garden_gnome',900),korb=('wicker_basket_01',1500),uke=('Ukulele_01',900),ente=('rubber_duck_toy',800),karton=('cardboard_box_01',500),uhr=('wall_clock',900),dart=('dartboard',700),koffer=('vintage_suitcase',900),sofa2=('sofa_02',1100),ctisch=('coffee_table_round_01',500),sessel1=('mid_century_lounge_chair',1200),schrankv=('vintage_cabinet_01',1500),esst=('round_wooden_table_01',700),stuhlb=('bar_chair_round_01',500),pflanz2=('potted_plant_02',2600),topf=('potted_plant_01',2600),pflanz4=('potted_plant_04',2600),bettg=('GothicBed_01',2000),schaukel=('Rockingchair_01',900),komm=('GothicCommode_01',900),konsole=('ClassicConsole_01',900),truhe=('treasure_chest',1100),kissenp=('throw_pillows_01',1200),dosen=('spray_paint_bottles',1200),katzef=('concrete_cat_statue',1000),schach=('chess_set',3000),vase2=('brass_vase_01',700),pferdk=('horse_head',1100),ratte=('street_rat',1500))
a=s_.index("def props_s("); b=s_.index("def boden_s("); exec(s_[a:b])
def boden_s():   # Garten vor dem Fenster als grüner Boden
    me=bpy.data.meshes.new('Umland'); me.from_pydata([gb(p) for p in((-300,-14,-400),(300,-14,-400),(300,-14,-58),(-300,-14,-58))],[],[(0,1,2,3)]); M=bpy.data.materials.new('Umland'); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.10,.17,.05,1); b.inputs['Roughness'].default_value=.95; me.materials.append(M); o=bpy.data.objects.new('Umland',me); bpy.context.scene.collection.objects.link(o); return o
def cards_p(): return []
