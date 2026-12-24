# Szene des Skigebiets für den Path-Tracer: Vollmond, Himmelsblau, Flutlicht, warme Fenster
s_=open('/home/claude/studio/scene_s.py').read().replace('/home/claude/studio/','/home/claude/ski/'); exec(s_[:s_.index("MF=dict(")]); import bmesh
MF=dict(gelaende='wx_gelaende',schnee='wx_schnee',schneeb='wx_schnee',eis='wx_eis',gletscher='wx_gletscher',fels='wx_fels',blockholz='wx_block',schalung='wx_schalung',schindel='wx_schindel',kupfer='wx_kupfer',putz='white_plaster_02',concwall='concrete_wall_008',brett='weathered_planks',brettr='gx_brettr',brettg='gx_brettg',brettb='gx_brettb',brettw='gx_brettw',planks='worn_planks',steg='wooden_planks',stahl='mx_stahl',schwarz='black_painted_planks',alu='fx_alu',frot='fx_rot',schiene='fx_rot',fblau='fx_blau',gelb='px_gelb',zebra='hx_zebra',tread='metal_plate_02',wellblech='box_profile_metal_sheet')
S0.TEX.update(MF); S0.TINT.clear(); S0.TINT.update(putz=(1.05,1.02,.96),planks=(1.1,1.05,1.),brett=(1.1,1.,.9),schalung=(1.2,1.2,1.2),schwarz=(1,1,1))
SUNP=np.array([-.62,.55,.56]); SUNP/=np.linalg.norm(SUNP); S0.SUN=SUNP; SUNE=1.15; SUNC=(.60,.75,1.); SU=.5
NEO=dict(w=((1,.70,.36),5.),k=((.25,.85,1.),2.6),p=((.85,.30,1.),2.6),r=((1,.12,.08),4.),g=((.2,1,.35),4.),b=((.15,.45,1),4.))
_mh=material_p
def material_s(m,texture=True,two=False):
    if m.startswith('neon_'):
        c,e=NEO[m[5:]]; M=bpy.data.materials.new(m); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e; return M
    return _mh(m,texture,two)
S0.material=material_s; S0.SKIP=(); SKY_=1.25
a=s_.index("def sky_s("); b=s_.index("PF=dict("); exec(s_[a:b])
PF=dict(laterne=('street_lamp_02',1500),bank=('painted_wooden_bench',900),picknick=('wooden_picnic_table',1300),fass=('wine_barrel_01',600),korb=('wicker_basket_01',700),holz=('wooden_crate_01',300),holz2=('wooden_crate_02',300),truhe=('treasure_chest',1200),fels1=('boulder_01',900),fels2=('rock_09',900),fels3=('rock_07',900),fels4=('namaqualand_boulder_02',900),stumpf=('tree_stump_01',900),laternchen=('wooden_lantern_01',700),oel=('vintage_oil_lamp',900),stuhl=('mid_century_lounge_chair',900),sofa=('Sofa_01',1300),zwerg=('garden_gnome',700),wal=('bronze_whale_statue',900),koffer=('vintage_suitcase',700),gen=('portable_generator',1200),eimer=('wooden_bucket_01',500),kissen=('throw_pillows_01',900),pferd=('horse_statue_01',1800))
a=s_.index("def props_s("); b=s_.index("def boden_s("); exec(s_[a:b])
def boden_s():
    """Umgebung als Lichtgeber: die Alpenkulisse"""
    q=np.load('out/fern.npz'); me=bpy.data.meshes.new('Umland'); me.from_pydata([gb(p) for p in q['p']],[],q['f'].reshape(-1,3).tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); # Schattierung glatt
    M=bpy.data.materials.new('Umland'); M.use_nodes=True; b=M.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.45,.50,.56,1); b.inputs['Roughness'].default_value=.95; me.materials.append(M); o=bpy.data.objects.new('Umland',me); bpy.context.scene.collection.objects.link(o); return o

def baum_geo(B,seed=0):
    """Eine Tanne aus Zweigmänteln: Punkte, Flächen, UV, Normalen, Innenanteil (0 außen .. 1 innen), Rindenflächen"""
    x,y,z,h,a=B; r=np.random.default_rng(int(abs(x*131+z*71)*10)); T=max(6,int(round(4.5+h*.42))); S=9; V=[];F=[];U=[];N=[];I=[]; R0=h*r.uniform(.20,.25); y0=.07*h+.35
    for t in range(T):
        f=t/(T-1); yb=y+y0+(h*.86-y0)*f**.92; R=R0*(1-f)**.82*r.uniform(.92,1.08)+.10*h*.35; hh_=h*.24*(1-.35*f); yt=min(yb+hh_,y+h) if t<T-1 else y+h; rt=.02 if t==T-1 else R*.10; o=len(V); ph=r.uniform(0,6.28); u0=r.uniform(0,1); rep=2 if f<.45 else 1
        for i in range(S+1):
            w=ph+2*math.pi*i/S; q=1+.13*math.sin(i%S*2.4+t*1.7); c,s=math.cos(w),math.sin(w)
            for k,(rr,yy,v,inn) in enumerate(((rt,yt,.02,1.),(R*.55*q,yb+(yt-yb)*.42,.52,.45),(R*q,yb-.05*h*(1-f),.99,0.))): V.append((x+c*rr,yy,z+s*rr)); U.append((u0+rep*i/S,1-v)); n=np.array([c,.62,s]); N.append(n/np.linalg.norm(n)); I.append(inn)
        for i in range(S):
            for k in(0,1): p=o+i*3+k; F.append((p,p+3,p+4,p+1))
    nb=len(V); FR=[]; rw=.026*h+.05
    for i in range(7):
        w=2*math.pi*i/6; c,s=math.cos(w),math.sin(w)
        for yy,rr,v in((y,rw,0),(y+h*.42,rw*.55,2.)): V.append((x+c*rr,yy,z+s*rr)); U.append((i/6*1.,v)); N.append(np.array([c,0,s])); I.append(.35)
    for i in range(6): p=nb+i*2; FR.append((p,p+1,p+3,p+2))
    return np.array(V),F,U,np.array(N),I,FR
def BZONE(B):
    x,z=B[0],B[2]
    if x<-28 and z<-30: return 'WaldN'
    if x<-20 and z<20: return 'WaldS'
    if z>20 or abs(x)<30 and z>-20: return 'Tal'
    return 'Ost'
def cards_p():
    """Bäume je Bereich als ein Netz mit zwei Stoffen (Tanne, Rinde); C je Punkt: x,y,z,Innenanteil,Normale"""
    G={}; [G.setdefault(BZONE(b),[]).append(b) for b in DK['baum']]; out=[]; M=[]
    for n in('tanne','rinde'):
        m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(os.path.abspath(f'cards/{n}.png'),check_existing=True); nt.links.new(t.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=.95; b.inputs['Specular IOR Level'].default_value=.1
        if n=='tanne': nt.links.new(t.outputs[1],b.inputs['Alpha'])
        M.append(m)
    for g,BB in G.items():
        V=[];F=[];U=[];C=[];mi=[];NN=[]
        for B in BB:
            v,f,u,n,i,fr=baum_geo(B); o=len(V); V+=[(p[0],-p[2],p[1]) for p in v]; U+=u; NN+=[(q[0],-q[2],q[1]) for q in n]; C+=[[*map(float,p),float(k),*map(float,q)] for p,k,q in zip(v,i,n)]; F+=[tuple(o+k for k in q) for q in f+fr]; mi+=[0]*len(f)+[1]*len(fr)
        me=bpy.data.meshes.new('Baum'+g); me.from_pydata(V,[],F); [me.materials.append(m) for m in M]; me.polygons.foreach_set('material_index',mi); me.polygons.foreach_set('use_smooth',[True]*len(F)); ul=me.uv_layers.new(name='UVMap'); li=np.empty(len(me.loops),'i'); me.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(U,'f')[li].ravel()); me.normals_split_custom_set_from_vertices(NN); o_=bpy.data.objects.new('Baum'+g,me); bpy.context.scene.collection.objects.link(o_); out.append((o_,C))
    print('Baumdreiecke',sum(len(o.data.polygons)*2 for o,_ in out)); return out

_lv=level; _HG={}
def level(texture=True,two=False,which='all',grp=None,zone=None):
    """Geländekacheln bekommen glatte Normalen aus dem Höhenfeld, sonst sieht man die Kachelränder"""
    ob,mats=_lv(texture,two,which,grp,zone)
    if 'gelaende' in mats:
        if not _HG:
            import gelaende as GL; from scipy.interpolate import RegularGridInterpolator as RI
            gx,gz=np.gradient(GL.H); _HG['f']=[RI((GL.xs,GL.zs),g,bounds_error=False,fill_value=None) for g in(gx,gz)]
        me=ob.data; n=len(me.loops); N=np.empty(n*3,'f'); me.corner_normals.foreach_get('vector',N); N=N.reshape(-1,3); li=np.empty(n,'i'); me.loops.foreach_get('vertex_index',li); co=np.empty(len(me.vertices)*3,'f'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); ls=np.empty(len(me.polygons),'i'); me.polygons.foreach_get('loop_total',ls); mi=np.empty(len(me.polygons),'i'); me.polygons.foreach_get('material_index',mi); m=np.repeat(mi,ls)==mats.index('gelaende'); q=co[li[m]]; p=np.column_stack([q[:,0],-q[:,1]]); gx,gz=[f(p) for f in _HG['f']]; w=np.column_stack([-gx,gz,np.ones(len(gx))]); w/=np.linalg.norm(w,axis=1)[:,None]; N[m]=w; me.normals_split_custom_set(N.tolist())
    return ob,mats
