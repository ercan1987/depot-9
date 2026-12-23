# Einkaufswagen, Rolltreppenstufen, Roboter, Kegel und Sammelobjekte der Mall (z oben, +y = Fahrtrichtung)
src=open('/home/claude/park/rides_p.py').read(); a=src.index("# ---------------- Riesenrad"); pre=src[:a]; exec(pre)
chrom=chrome; draht=mat('Draht',(.72,.74,.78),.25,.9); rotl=mat('RotLack',(.80,.05,.05),.3); gelb=mat('GelbLack',(.95,.66,.08),.35); wei=mat('Weiss',(.90,.90,.88),.3); dunk=mat('Dunkel',(.05,.05,.06),.4); cya=mat('LichtC',(.3,.95,1),.4); pinkl=mat('LichtP',(1,.25,.65),.4); stufe=mat('Stufe',(.34,.35,.37),.45,.6)
def img(w,h,c): i=Image.new('RGB',(w,h),c); return i,ImageDraw.Draw(i)
# --- Einkaufswagen: 1.05 lang, .66 breit, Korb .46-.98
P=[]; L0,L1=-.50,.56
def rng_(t): return .30+.035*t   # halbe Breite nach oben hin
def pt(s,y,t):   # Korbwand: s=-1/1, y längs, t 0..1 hoch
    return (s*(.245+.065*t),(y if y<L1-.01 else L1+.10*t),.46+.50*t+(.05*t if y<0 else 0))
for s in(-1,1):
    for t in(0,.33,.66): P.append(rod(pt(s,L0,t),pt(s,L1,t),.0065,draht,5))
    P.append(rod(pt(s,L0,1),pt(s,L1,1),.013,draht,7))
    for y in np.linspace(L0,L1,11): P.append(rod(pt(s,y,0),pt(s,y,1),.0055,draht,5))
    P+=[rod((s*.245,L0,.46),(s*.25,L0-.10,1.02),.015,draht,8),rod((s*.25,L0-.10,1.02),(s*.25,L0-.20,1.08),.015,rotl,8),rod((s*.23,L0+.02,.46),(s*.27,L0-.04,.15),.017,draht,8),rod((s*.27,L0-.04,.15),(s*.20,L1+.02,.17),.017,draht,8),rod((s*.24,L1-.16,.46),(s*.20,L1-.30,.16),.013,draht,7)]
    for y,x in((L0+.0,.27),(L1-.04,.205)): P+=[cyl(.066,.035,(s*x,y,.066),rub,'Y',16),box(.05,.07,.06,(s*x,y,.125),chrom,.008,1)]; P[-2].data.transform(Matrix.Translation((s*x,y,.066))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Translation((-s*x,-y,-.066))) if False else None; P[-2].rotation_euler=(0,math.pi/2,0)
for x in np.linspace(-.245,.245,8): P+=[rod((x,L0,.46),(x,L1,.46),.0055,draht,5),rod((x,L1,.46),(x*1.26,L1+.10,.96),.0055,draht,5)]
for y in np.linspace(L0,L1,8): P.append(rod((-.245,y,.458),(.245,y,.458),.0055,draht,5))
for t in(0,.33,.66,1): P.append(rod(pt(-1,L1,t),pt(1,L1,t),.0065 if t<1 else .013,draht,6))
P.append(rod((-.27,L0-.20,1.08),(.27,L0-.20,1.08),.022,rotl,12)); P.append(box(.34,.015,.10,(0,L1+.075,.80),rotl,.004,1)); 
im,d=img(256,80,(214,26,34)); d.text((128,40),'SPARFUCHS',font=f('Anton.ttf',52),fill=(255,246,230),anchor='mm'); im.save('lvl/wagen.png'); wl=mat('WagenSchild',(1,1,1),.35,0,'/home/claude/mall/lvl/wagen.png')
o=surf([[(x,L1+.105 if False else L1+.09,.75),(x,L1+.095,.85)] for x in(-.165,.165)],wl,uv=np.array([[(1,0),(1,1)],[(0,0),(0,1)]],float)); P+=[o,two(o)]
P+=[rod((.27,L0-.02,.96),(.31,L0-.10,1.95),.007,draht,6),poly([(0,0),(.26,.07),(0,.15)],.006,gelb)]; q=P[-1]; q.data.transform(Matrix.Translation((.31,L0-.10,1.78))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(math.pi/2,4,'X'))
for s in(-1,1): P.append(sph(.028,(s*.20,L1+.09,.52),bulb,8))
join(P,'Wagen')
# --- Rolltreppenstufe (Ursprung: Trittkante vorn, Oberfläche z=0) und Bandsegment
P=[box(1.74,.40,.26,(0,0,-.13),stufe,.0,1,uvs=lambda v,n:(v.x/.25,(v.y if abs(n.z)>.5 else v.z)/.25))]
for x in np.linspace(-.83,.83,16): P.append(box(.030,.392,.010,(x,0,.004),dunk,0,1))
P+=[box(1.72,.026,.014,(0,-.187,.004),gelb,0,1),box(.026,.39,.014,(-.86,0,.004),gelb,0,1),box(.026,.39,.014,(.86,0,.004),gelb,0,1)]; join(P,'Stufe')
P=[box(1.0,.30,.02,(0,0,-.01),dunk,0,1)]+[box(1.0,.03,.006,(0,y,.002),stufe,0,1) for y in(-.12,-.06,0,.06,.12)]; join(P,'Band')
# --- Wischroboter
P=[laz([(.0,.08),(.40,.08),(.44,.13),(.45,.32),(.40,.40),(.34,.46),(.31,.86),(.27,.97),(.14,1.03),(.0,1.04)],wei,32,s=2.),ringz(.445,.03,(0,0,.20),gelb,32,8),laz([(.445,.10),(.47,.02),(.36,.02)],rub,32),ringz(.325,.012,(0,0,.56),cya,28,6),cyl(.05,.10,(0,0,1.08),dunk,'Z',14),sph(.07,(0,0,1.16),pinkl,14)]
v=surf([[(.315*math.sin(a),-.315*math.cos(a)-.012,z) for z in(.66,.86)] for a in np.linspace(-.8,.8,13)],dunk); P.append(v); P.append(two(v))
for s in(-1,1): P.append(sph(.042,(s*.10,-.318,.77),cya,12,(1,.4,1.25)))
P.append(box(.12,.012,.018,(0,-.336,.70),cya,.004,1)); join(P,'Robot')
# --- Kegel
P=[laz([(.0,0),(.028,0),(.060,.10),(.0605,.12),(.052,.19),(.030,.255),(.024,.275),(.030,.32),(.032,.340),(.024,.372),(.0,.385)],wei,18),ringz(.0285,.0045,(0,0,.262),rotl,18,5),ringz(.0245,.0045,(0,0,.280),rotl,18,5)]; o=join(P,'Kegel'); o.data.transform(Matrix.Scale(1.55,4))
P=[sph(.16,(0,0,.16),mat('Kugel',(.10,.16,.60),.06),20)]; P+=[cyl(.018,.01,(x,-.03,.316),dunk,'Z',8) for x in(-.03,.03)]; join(P,'Kugel')
# --- Platte: Rillen und Etikett
im,d=img(1024,1024,(12,12,14)); 
for k in range(150,505,3): c=16+int(10*math.sin(k*1.7)+8*(k%27==0)); d.ellipse((512-k,512-k,512+k,512+k),outline=(c,c,c+2))
for k in(230,318,407): d.ellipse((512-k,512-k,512+k,512+k),outline=(4,4,5),width=5)
d.ellipse((362,362,662,662),fill=(232,96,40)); d.ellipse((374,374,650,650),outline=(255,214,90),width=5); d.text((512,440),'VULKAN',font=f('Anton.ttf',60),fill=(255,240,210),anchor='mm'); d.text((512,590),'33 1/3 · SEITE A',font=f('BarlowB.ttf',27),fill=(60,16,10),anchor='mm'); d.ellipse((498,498,526,526),fill=(200,200,205)); im.save('lvl/platte.png')
pl=mat('Platte',(1,1,1),.16,.1,'/home/claude/mall/lvl/platte.png'); R=2.6; A=np.linspace(0,2*math.pi,73); P=[surf([[(R*q*math.cos(a),R*q*math.sin(a),0) for q in(1,.6,.02)] for a in A],pl,uv=np.array([[(.5+.492*q*math.cos(a),.5+.492*q*math.sin(a)) for q in(1,.6,.02)] for a in A])),laz([(R,-.05),(R,0)],dunk,72),cyl(.05,.14,(0,0,.05),chrom,'Z',14)]; join(P,'Platte')
# --- Lüfter, Hinweispfeil, Mühlenflügel
P=[ringz(1.02,.05,(0,0,.0),gelb,40,8),cyl(.16,.12,(0,0,-.04),dunk,'Z',18)]
for k in range(7):
    a=k*2*math.pi/7; o=surf([[(r,(-.10-.16*r)*1+w_*(.20+.32*r),-.05+.10*(.5-w_)*(1.3-r*.4)) for w_ in(0,.5,1)] for r in(.14,.5,.95)],stufe); o.data.transform(Matrix.Rotation(a,4,'Z')); P+=[o,two(o)]
join(P,'Luefter'); P=[ringz(r,.012,(0,0,.03),chrom,36,5) for r in(.3,.55,.8)]+[rod((-math.cos(a),-math.sin(a),.03),(math.cos(a),math.sin(a),.03),.014,chrom,6) for a in(0,math.pi/3,2*math.pi/3)]; join(P,'Luefterkorb')
o=poly([(0,.30),(.26,.02),(.11,.02),(.11,-.26),(-.11,-.26),(-.11,.02),(-.26,.02)],.07,pinkl); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.2 else None; join([o],'Pfeil')
P=[sph(.12,(0,0,0),rotl,12),]
for k in range(4): a=k*math.pi/2; q=[box(.05,.05,1.25,(0,0,.68),wei,0,1),box(.34,.02,.95,(.17,0,.80),[gelb,pinkl][k%2],.006,1)]; [o.data.transform(Matrix.Rotation(a,4,'Y')@o.matrix_world) or setattr(o,'location',(0,0,0)) for o in q]; P+=q
join(P,'Fluegel')
# --- Sammelobjekte
i0=src.index("font=bpy.data.fonts.load"); i1=src.index("# --- Geldb") if "# --- Geldb" in src else None
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'KAUFEN'"))
im,d=img(512,300,(20,16,40)); [d.rectangle((0,200+k*14,512,208+k*14),fill=c) for k,c in enumerate(((255,62,150),(255,130,40),(255,206,62),(40,220,235)))]; d.text((256,70),'VIDEOTHEK',font=f('Anton.ttf',92),fill=(255,206,62),anchor='mm'); d.text((256,152),'BITTE ZURÜCKSPULEN',font=f('BarlowB.ttf',44),fill=(240,240,250),anchor='mm'); grain(im,4).save('lvl/vhs.png')
vh=mat('VhsLabel',(1,1,1),.45,0,'/home/claude/mall/lvl/vhs.png'); P=[box(.60,.10,.34,(0,0,0),dunk,.012,2)]
for s in(-1,1):
    o=surf([[(x,s*.0525,z) for z in(-.13,.03)] for x in(-.26,.26)],vh,uv=np.array([[(0 if s<0 else 1,0),(0 if s<0 else 1,1)],[(1 if s<0 else 0,0),(1 if s<0 else 0,1)]],float)); 
    if s>0: o.data.flip_normals()
    P.append(o)
    for x in(-.14,.14): P+=[cyl(.055,.008,(x,s*.052,.10),wei,'Y',20),cyl(.026,.012,(x,s*.053,.10),dunk,'Y',8)]
join(P,'VHS')
P=[laz([(.0,-.20),(.115,-.20),(.165,.14),(.172,.145),(.165,.155)],mat('Becher',(.95,.95,.95),.35),28),laz([(.119,-.17),(.160,.10)],pinkl,28),laz([(.164,.15),(.15,.22),(.09,.27),(.0,.285)],mat('Slush',(.12,.62,.95),.2),24),rod((.04,.0,.05),(.10,-.02,.44),.014,rotl,8)]; P[1].data.transform(Matrix.Scale(1.012,4)); join(P,'Becher')
bpy.ops.import_scene.gltf(filepath='/home/claude/dl/mod/rubber_duck_toy/1k/rubber_duck_toy_1k.gltf'); H=[o for o in bpy.context.selected_objects if o.type=='MESH']; bpy.ops.object.select_all(action='DESELECT')
for o in H: o.select_set(True)
bpy.context.view_layer.objects.active=H[0]
if len(H)>1: bpy.ops.object.join()
h=bpy.context.view_layer.objects.active; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); co=np.array([v.co for v in h.data.vertices]); c=(co.min(0)+co.max(0))/2; k=.46/(co[:,2].max()-co[:,2].min()); h.data.transform(Matrix.Scale(k,4)@Matrix.Translation(-Vector(c))); d_=h.modifiers.new('d','DECIMATE'); d_.ratio=min(1,1400/sum(len(p.vertices)-2 for p in h.data.polygons)); bpy.ops.object.modifier_apply(modifier='d'); h.data.materials.clear(); h.data.materials.append(gold); 
for p in h.data.polygons: p.material_index=0
h.data.shade_smooth(); join([h],'Ente')
src=open('/home/claude/park/rides_p.py').read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
for m in bpy.data.materials:
    if m.name in('LichtC','LichtP','Birne'): q=m.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=q.inputs['Base Color'].default_value; q.inputs['Emission Strength'].default_value=2
pos={'Wagen':(-3.2,-9,0),'Stufe':(-.9,-8,.3),'Robot':(1.,-9,0),'Kegel':(2.,-10,0),'Kugel':(2.5,-10,0),'Platte':(5,-4,.1),'Luefter':(-7,-6,1),'Pfeil':(3.1,-9.6,.5),'Fluegel':(-5.2,-5,2.2),'VHS':(3.4,-10.6,1.4),'Becher':(4.1,-10.6,1.4),'Ente':(2.6,-10.6,1.4),'Letter_F':(1.8,-10.6,1.6)}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(0,0,2.5 if o.name=='Wagen' else (.4 if o.name in('Robot','Ente') else 0)); 
    else: o.hide_render=True
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-17,2.6)").replace("c.data.lens=27","c.data.lens=36"))
