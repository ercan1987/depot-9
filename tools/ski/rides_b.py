# Snowboard, Bob, Sessel, Schneemobil, Pistenraupe, Yeti, Schneemänner, Weihnachtsbaum, Schneekanone und Fundstücke (z oben, +y = Fahrtrichtung)
src=open('/home/claude/studio/rides_s.py').read(); exec(src[:src.index("# --- Stuntauto")].replace("FR_,FB_,FG_,ST_,SP_","FR_,FB_,FG_,ST_,SP_")); import random, json, sys
FEL=T('fels',(.42,.44,.48)); EIS=T('eis',(.45,.68,.85)); GLE=T('gletscher',(.45,.70,.88)); SCH=T('schnee',(.90,.93,.97)); BLK=T('blockholz',(.4,.23,.12)); TAN=T('tanne2',(.10,.22,.12))
fell=mat('Fell',(.80,.86,.93),.95); fell2=mat('Fell2',(.52,.62,.76),.95); hautb=mat('YetiHaut',(.22,.32,.46),.7); aug=mat('Auge',(.95,.96,.98),.15); pup=mat('Pupille',(.02,.02,.03),.1); zahn=mat('Zahn',(.96,.93,.84),.3); moehre=mat('Moehre',(.95,.38,.05),.6); kohle=mat('Kohle',(.03,.03,.035),.7); lebk=mat('LebkTeig',(.46,.21,.075),.75); guss=mat('Zuckerguss',(.97,.95,.93),.35); kug=mat('Glaskugel',(.62,.80,.95),.06,.1); lichtw=mat('LichtW',(1,.85,.55),.4); lichtr=mat('LichtR',(1,.12,.08),.4); lichtb=mat('LichtB',(.3,.65,1),.4)
def rohrz(P,r,m,seg=8,r1=None):
    out=[]; n=len(P)-1
    for i in range(n): out.append(rod(P[i],P[i+1],r if r1 is None else r+(r1-r)*(i+.5)/n,m,seg))
    return out
def gl(P): [o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)) for o in P]; return P
# --- Snowboard: 1,56 m, aufgebogene Enden, Bindungen; Brettmitte im Ursprung, Unterseite bei z=0 (Spitze +y)
BL,BW_2=.78,.145; Yb=np.linspace(-BL,BL,33)
def bw(y): a=abs(y)/BL; w=BW_2*(1-.12*(1-min(1,(a/.72)**2))); return w*(math.sqrt(max(0,1-((a-.74)/.26)**2)) if a>.74 else 1)
bz=lambda y:.006+.105*max(0,(abs(y)-.52)/.26)**1.9
def decke(z0,m,u0=1.): return fix(surf([[(u*max(bw(y),.004)*u0,y,bz(y)+z0) for u in np.linspace(-1,1,7)] for y in Yb],m,s=1.))
to_=mat('BrettOben',(1,1,1),.35); un_=mat('BrettUnten',(1,1,1),.25); o=decke(.012,to_); o2=decke(0.,un_)
for q,fl in((o,1),(o2,-1)):
    l=q.data.uv_layers[0].data
    for f in q.data.polygons:
        for li in f.loop_indices: v=q.data.vertices[q.data.loops[li].vertex_index].co; l[li].uv=((v.x/.30+.5),(v.y/1.60+.5))
    if (q.data.polygons[len(q.data.polygons)//2].normal.z>0)!=(fl>0): q.data.flip_normals()
E=[(max(bw(y),.004),y) for y in Yb]; E=E+[(-x,y) for x,y in E[::-1]]; ka=surf([[(x,y,bz(y)),(x,y,bz(y)+.012)] for x,y in E+[E[0]]],chrom); P=[o,o2,ka,two(ka)]
for y,a in((.25,.32),(-.25,-.22)):   # Bindungen: Scheibe, Highback, Riemen (Zehen +x)
    B_=[box(.235,.105,.018,(0,0,.030),dunk,.006,1),box(.03,.10,.16,(-.118,0,.115),rotl,.012,2,(0,-.18,0)),box(.02,.012,.10,(-.10,.052,.07),dunk,.003,1),box(.02,.012,.10,(-.10,-.052,.07),dunk,.003,1),box(.05,.125,.012,(.015,0,.125),dunk,.004,1),box(.035,.120,.012,(.09,0,.085),dunk,.004,1)]
    for q in B_: q.data.transform(Matrix.Translation((0,y,0))@Matrix.Rotation(a,4,'Z'))
    P+=B_
join(P,'Snowboard')
# --- Bob: Zweierbob, Kufen auf z=0
P=[]; Yq=np.linspace(-1.35,1.55,21); wq=lambda y:np.interp(y,[-1.35,-.9,.2,1.0,1.55],[.40,.46,.44,.32,.10]); hq=lambda y:np.interp(y,[-1.35,-.8,.0,.7,1.3,1.55],[.50,.54,.62,.60,.44,.28])
AN_=np.linspace(-.25*math.pi,1.25*math.pi,15)
def bobq(y,a): x=wq(y)*math.cos(a)*(1.06 if math.sin(a)<.2 else 1); z=.16+(hq(y)-.16)*(.42+.58*math.sin(a)) if math.sin(a)>-.7 else .16; return (x,y,max(.14,z))
def offen_(y): return -1.05<y<.36
S1=[]
for y in Yq: S1.append([bobq(y,a) for a in AN_])
R_=[]
for i in range(len(Yq)-1):
    ym=(Yq[i]+Yq[i+1])/2; rng_=[(0,4),(10,14)] if offen_(ym) else [(0,14)]
    for a,b in rng_: q=surf([[S1[i+k][j] for j in range(a,b+1)] for k in(0,1)],rotl,s=2.); P+=[q,two(q)]
for y in(Yq[0],): q=surf([[(bobq(y,a)[0]*k,y,.3+(bobq(y,a)[2]-.3)*k) for a in AN_] for k in(.02,1)],rotl); P+=[q,two(q)]
P+=[box(.62,2.3,.04,(0,-.1,.17),dunk,.01,1),box(.40,.10,.42,(0,-1.02,.44),lea,.04,2),box(.44,.8,.08,(0,-.55,.23),lea,.03,2)]+[rod((s*.36,-1.2,.05),(s*.36,1.0,.05),.028,chrom,8) for s in(-1,1)]+[rod((s*.36,1.0,.05),(s*.30,1.28,.16),.028,chrom,8) for s in(-1,1)]+[rod((s*.36,y,.05),(s*.30,y,.20),.022,chrom,6) for s in(-1,1) for y in(-1.0,.0,.85)]+[rod((s*.30,-1.32,.36),(s*.30,-1.50,.52),.02,chrom,6) for s in(-1,1)]+[rod((-.30,-1.50,.52),(.30,-1.50,.52),.022,dunk,8)]
q=schrift('ROTE NASE',.20,.004,wei,(0,0,0)); dreh(q,math.pi/2,'Z'); q.data.transform(Matrix.Rotation(-.22,4,'Y') if False else Matrix.Identity(4)); q.data.transform(Matrix.Translation((.478,-.35,.36))); P.append(q); q=schrift('ROTE NASE',.20,.004,wei,(0,0,0)); dreh(q,-math.pi/2,'Z'); q.data.transform(Matrix.Translation((-.478,-.35,.36))); P.append(q); P.append(sph(.085,(0,1.56,.24),lichtr,14)); join(P,'Bob')
# --- Sessel (Ursprung am Seil, Blick +y)
P=[box(.14,.5,.16,(0,0,-.02),dunk,.03,1)]+rohrz([(0,0,-.05),(0,.02,-.5),(0,-.10,-1.0),(0,-.42,-1.5),(0,-.46,-2.0)],.035,chrom,10)+[rod((-.78,-.46,-1.72),(.78,-.46,-1.72),.03,chrom,8),box(1.5,.50,.07,(0,-.16,-2.42),lea,.03,2),box(1.5,.07,.52,(0,-.42,-2.08),lea,.03,2,(-.10,0,0))]+[rod((s*.78,-.46,-1.72),(s*.78,-.44,-2.44),.028,chrom,8) for s in(-1,1)]+[rod((s*.78,-.44,-2.44),(s*.78,.12,-2.44),.028,chrom,8) for s in(-1,1)]+[rod((s*.78,-.46,-1.72),(s*.78,.34,-1.86),.024,rotl,8) for s in(-1,1)]+[rod((-.78,.34,-1.86),(.78,.34,-1.86),.028,rotl,8)]
join(P,'Sessel')
# --- Schneemobil 2,7 m: Haube, Sitzbank, Raupe, Lenker, Skier getrennt
P=[]; Yh=np.linspace(-.05,1.25,12); hw=lambda y:np.interp(y,[-.05,.5,1.0,1.25],[.36,.42,.32,.12]); hh_=lambda y:np.interp(y,[-.05,.25,.7,1.25],[.92,.90,.72,.44])
q=fix(surf([[(hw(y)*math.sin(a),y,.34+(hh_(y)-.34)*max(0,math.cos(a))**.7) for a in np.linspace(-math.pi/2,math.pi/2,11)] for y in Yh],gelb,s=2.)); P+=gl([q]); P.append(two(q))
P+=[box(.74,1.2,.14,(0,.55,.32),dunk,.05,2),box(.34,1.35,.20,(0,-.72,.72),lea,.08,3),box(.46,1.5,.16,(0,-.70,.55),dunk,.04,2),box(.30,.30,.24,(0,-1.36,.84),lea,.08,2),box(.05,.5,.02,(0,.62,.80),dunk,.0,1,(-.45,0,0))]
rp=[(0,y,z) for y,z in((-1.42,.20),(-1.30,.40),(-.4,.44),(.35,.36),(.42,.18),(.25,.05),(-1.2,.05),(-1.38,.10))]; q=surf([[(x,p[1],p[2]) for x in(-.21,.21)] for p in rp+[rp[0]]],gummi,s=4.); P+=[q,two(q)]
for s in(-1,1): q=platte([(p[1],p[2]) for p in rp],-.004,.004,gummi); dreh(q,math.pi/2,'Z'); q.data.transform(Matrix.Translation((s*.21,0,0))); P.append(q); P+=[dreh(cyl(.10,.02,(s*.215,y,.15),chrom,'Z',14),math.pi/2,'Y',(s*.215,y,.15)) for y in(-1.15,-.7,-.25,.2)]; P+=[box(.16,1.4,.035,(s*.36,-.35,.34),dunk,.01,1),rod((s*.18,.75,.42),(s*.46,.92,.16),.03,chrom,8),sph(.075,(s*.15,1.20,.52),bulb,12,(1,.6,.8))]
q=surf([[(x,.42-.10*abs(x)**2*5,.90),(x*.86,.22-.08*abs(x)**2*5,1.26)] for x in np.linspace(-.30,.30,7)],glasm); P+=[q,two(q),rod((0,.36,.84),(0,.12,1.06),.03,dunk,8),rod((-.36,.06,1.06),(.36,.06,1.06),.022,dunk,8)]+[box(.10,.05,.06,(s*.34,.05,1.06),gummi,.02,1) for s in(-1,1)]+[box(.30,.03,.08,(0,-1.52,.76),lichtr,.01,1),rod((0,-1.5,.70),(0,-1.75,1.9),.012,chrom,5)]+[box(.012,.34,.24,(0,-1.92,1.80),mat('Orange',(.95,.30,.04),.35),.0,1)]
for s in(-1,1): q=schrift('77',.24,.004,dunk,(0,0,0)); dreh(q,math.pi/2*s,'Z'); q.data.transform(Matrix.Translation((s*.418,.42,.52))); P.append(q)
join(P,'Schneemobil')
P=[]; q=surf([[(x,y,.02+.16*max(0,(y-.32)/.26)**1.8) for x in(-.075,0,.075)] for y in np.linspace(-.42,.58,12)],ora); P+=[q,two(q),box(.04,.16,.14,(0,.0,.09),dunk,.01,1),rod((0,.52,.12),(0,.10,.16),.012,chrom,6)]; join(P,'Mobilski')
# --- Pistenraupe 6,4 m: Fahrgestell, Kabine, Räumschild, Fräse, Lichtbalken
P=[box(1.7,3.9,.62,(0,-.15,.92),rotl,.08,2),box(2.0,.12,.10,(0,1.85,.80),dunk,.02,1)]
def kab():
    q=[(1.75,1.22),(1.45,2.25),(.85,2.72),(-.35,2.72),(-.55,1.22)]; R=[]
    for s in(-1,1): o=platte([(y,z) for y,z in q],-.03,.03,rotl); dreh(o,math.pi/2,'Z'); o.data.transform(Matrix.Translation((s*.98,0,0))); R.append(o); o=platte([(1.50,1.42),(1.28,2.20),(.80,2.56),(-.20,2.56),(-.34,1.42)],-.036,.036,glasm); dreh(o,math.pi/2,'Z'); o.data.transform(Matrix.Translation((s*.985,0,0))); R.append(o)
    for a,b,m in((q[0],q[1],glasm),(q[1],q[2],glasm),(q[2],q[3],rotl),(q[3],q[4],glasm)): o=surf([[(-.95,a[0],a[1]),(.95,a[0],a[1])],[(-.95,b[0],b[1]),(.95,b[0],b[1])]],m); R+=[o,two(o)]
    R+=[box(2.0,1.5,.06,(0,.25,2.76),rotl,.03,1),box(1.7,.12,.14,(0,.86,2.88),dunk,.03,1),box(1.1,.5,.4,(0,.1,1.38),lea,.06,2)]+[sph(.095,(x,.95,2.88),bulb,12,(1,.5,1)) for x in(-.7,-.35,0,.35,.7)]+[cyl(.09,.16,(s*.75,-.25,2.88),lichtp,'Z',12) for s in(-1,1)]; return R
P+=kab()+[box(1.5,1.5,.5,(0,-1.45,1.42),rotl,.06,2),box(1.2,.05,.34,(0,-2.22,1.42),dunk,.01,1),cyl(.07,.6,(.55,-.9,1.95),chrom,'Z',10)]
q=schrift('FROSTNASE',.34,.006,wei,(0,0,0)); dreh(q,math.pi/2,'Z'); q.data.transform(Matrix.Translation((.866,-1.1,.98))); P.append(q); q=schrift('FROSTNASE',.34,.006,wei,(0,0,0)); dreh(q,-math.pi/2,'Z'); q.data.transform(Matrix.Translation((-.866,-1.1,.98))); P.append(q)
for s in(-1,1):   # Ketten mit Stegen
    K_=[(1.75,.45),(1.55,.82),(-1.75,.90),(-2.15,.62),(-1.95,.18),(-1.6,.02),(1.35,.02),(1.68,.20)]; q=surf([[(s*x,a,b) for x in(.92,1.62)] for a,b in K_+[K_[0]]],gummi,s=3.); P+=[q,two(q)]
    q=platte(K_,-.01,.01,dunk); dreh(q,math.pi/2,'Z'); q.data.transform(Matrix.Translation((s*1.60,0,0))); P.append(q); P+=[dreh(cyl(.30,.06,(s*1.62,y,.36),ora,'Z',20),math.pi/2,'Y',(s*1.62,y,.36)) for y in(-1.55,-.75,.05,.85)]+[dreh(cyl(.10,.09,(s*1.63,y,.36),dunk,'Z',12),math.pi/2,'Y',(s*1.63,y,.36)) for y in(-1.55,-.75,.05,.85)]
    L_=0; KK=np.array(K_+[K_[0]]); seg_=np.linalg.norm(np.diff(KK,axis=0),axis=1); cu=np.concatenate([[0],np.cumsum(seg_)])
    for d in np.arange(0,cu[-1]-.05,.28): i=min(np.searchsorted(cu,d,side='right')-1,len(seg_)-1); t=(d-cu[i])/seg_[i]; p=KK[i]*(1-t)+KK[i+1]*t; w=math.atan2(*(KK[i+1]-KK[i])[::-1]); P.append(box(.74,.05,.07,(s*1.27,p[0],p[1]),chrom,.0,1,(w,0,0)))
    P+=[rod((s*.7,1.7,.7),(s*.7,2.45,.62),.07,gelb,8)]
Q=[(x,2.62+.20*abs(x/1.9)**3*1.4) for x in np.linspace(-1.9,1.9,9)]; q=surf([[(x,y+dy,z) for z,dy in((.06,.16),(.30,.02),(.70,-.02),(1.02,.14))] for x,y in Q],gelb,s=2.); P+=[q,two(q),box(3.1,.10,.10,(0,2.52,.62),dunk,.02,1)]
P+=[dreh(cyl(.24,3.3,(0,-2.75,.30),chrom,'Z',14),math.pi/2,'Y',(0,-2.75,.30)),box(3.4,.55,.10,(0,-2.8,.60),dunk,.03,1),box(3.4,.7,.04,(0,-3.2,.12),gummi,.01,1),rod((.5,-2.1,.9),(.5,-2.7,.6),.06,gelb,8),rod((-.5,-2.1,.9),(-.5,-2.7,.6),.06,gelb,8)]; join(P,'Pistenraupe')
# --- Schneemann und platt gewalzter Schneemann
def mann(n,hut,sch,k):
    g=random.Random(k); P=gl([sph(.42,(0,0,.36),SCH,18,(1,1,.92)),sph(.31,(0,0,.92),SCH,16,(1,1,.95)),sph(.225,(0,0,1.36),SCH,16)])
    P+=[sph(.028,(s*.08,.205,1.42),kohle,8) for s in(-1,1)]+[sph(.02,(.10*math.sin(a),.212-.02*abs(a),1.30-.03*math.cos(a)),kohle,6) for a in(-.8,-.4,0,.4,.8)]+[sph(.03,(0,.31-.02*i,.82+.12*i),kohle,8) for i in range(3)]
    c=cone(.045,.26,(0,.33,1.36),moehre,'Y',10) if 'cone' in globals() else laz([(.045,0),(.0,.26)],moehre,10); 
    if 'cone' not in globals(): c.data.transform(Matrix.Translation((0,.20,1.36))@Matrix.Rotation(-math.pi/2,4,'X'))
    P.append(c); P+=[rod((s*.27,0,.98),(s*.66,.06,1.20),.018,braun,6) for s in(-1,1)]+[rod((s*.58,.05,1.155),(s*.70,.16,1.18),.012,braun,5) for s in(-1,1)]+[rod((s*.58,.05,1.155),(s*.62,-.02,1.34),.012,braun,5) for s in(-1,1)]
    P+=[ringz(.215,.05,(0,0,1.17),sch,20,8),box(.10,.05,.34,(.13,.26,1.0),sch,.02,1,(.25,0,.1))]
    P+=[cyl(.30,.03,(0,0,1.54),hut,'Z',20),cyl(.19,.28,(0,0,1.68),hut,'Z',20),cyl(.195,.06,(0,0,1.585),sch,'Z',20)] if k!=1 else gl([sph(.235,(0,-.01,1.44),hut,16,(1,1,.75)),sph(.07,(0,0,1.66),wei,10)])
    join(P,n)
mann('Schneemann_1',kohle,rotl,0); mann('Schneemann_2',blau,gelb,1); mann('Schneemann_3',braun,gruen,2)
P=[]; g=random.Random(5); q=platte([((.85+.18*math.sin(a*3+1)+.10*math.sin(a*5))*math.cos(a),(.80+.16*math.sin(a*4))*math.sin(a)) for a in np.linspace(0,2*math.pi,29)[:-1]],0,.05,SCH); dreh(q,-math.pi/2,'X') if False else None
q.data.transform(Matrix.Rotation(math.pi/2,4,'X')); q.data.transform(Matrix.Translation((0,0,-min(v.co.z for v in q.data.vertices)))); P.append(q); P+=[cyl(.31,.03,(.1,-.55,.07),kohle,'Z',20),sph(.03,(-.08,.42,.06),kohle,6),sph(.03,(.10,.45,.06),kohle,6),rod((0,.30,.07),(.05,.58,.07),.03,moehre,8),box(.5,.12,.03,(-.2,.1,.07),rotl,.01,1,(0,0,.5)),rod((-.9,.1,.06),(-.4,.2,.06),.018,braun,6),rod((.9,-.1,.06),(.4,.1,.06),.018,braun,6)]; join(P,'Schneemann_platt')
# --- Yeti, etwa 5 m hoch: Rumpf (sitzt), Arme mit Schulter im Ursprung, Lider
import bmesh
def zottel(o,amp=.10,sd=1):   # Fell: Büschel nach unten
    import mathutils; me=o.data; me.calc_loop_triangles(); bm=bmesh.new(); bm.from_mesh(me); bm.normal_update()
    for v in bm.verts: n=mathutils.noise.noise(v.co*2.3+mathutils.Vector((sd,0,0))); m=mathutils.noise.noise(v.co*6.1); v.co+=v.normal*(amp*n+amp*.45*m)+mathutils.Vector((0,0,-amp*.4*abs(m)))
    bm.to_mesh(me); bm.free(); return o
def bueschel(P,n,m,l=.34,sd=3):
    g=np.random.default_rng(sd); V=[];F=[]
    for o in P:
        me=o.data; bpy.context.view_layer.update(); MW=o.matrix_world.copy(); NW=MW.to_3x3().inverted().transposed(); T_=[(MW@f.center,(NW@f.normal).normalized(),f.area) for f in me.polygons]; A=np.array([t[2] for t in T_]); A/=A.sum()
        for i in g.choice(len(T_),n,p=A): c,no,_=T_[i]; no=Vector(no); d=(no*.55+Vector((0,0,-1))+Vector(g.normal(0,.22,3))).normalized(); s=no.cross(d); s=(s.normalized() if s.length>.01 else Vector((1,0,0))); k=l*g.uniform(.6,1.25); b=c-no*.03; o_=len(V); V+=[b+s*k*.20,b-s*k*.20,b+d*k+no*.02]; F.append((o_,o_+1,o_+2))
    me=bpy.data.meshes.new('b'); me.from_pydata(V,[],F); me.materials.append(m); o=bpy.data.objects.new('b',me); col.objects.link(o); q=uvb(o); return [q,two(q)]
ru=[zottel(sph(1.55,(0,-.1,1.55),fell,30,(1.05,.92,1.05)),.12,1),zottel(sph(1.35,(0,-.15,2.95),fell,28,(1.12,.86,.85)),.10,2),zottel(sph(.86,(0,.10,4.15),fell,26,(1.,.95,1.02)),.06,3)]+[zottel(sph(.62,(s*.95,1.15,.62),fell,20,(1.,1.5,.95)),.07,4) for s in(-1,1)]
P=gl(ru); P+=bueschel(ru,420,fell,.42)+bueschel(ru,160,fell2,.40,8)
P+=gl([sph(.62,(0,.52,4.10),hautb,24,(1.,.60,.92)),sph(.95,(0,.55,1.75),hautb,24,(.82,.50,.95)),sph(.20,(0,1.02,4.02),rotl,16,(1.1,.8,.8))])+gl([sph(.17,(s*.24,.84,4.32),aug,18) for s in(-1,1)]+[sph(.075,(s*.22,.985,4.31),pup,12) for s in(-1,1)])
P+=[box(.86,.10,.16,(0,.86,4.62),fell2,.06,2,(-.3,0,0))]; q=surf([[(x,1.0-.30*abs(x)**2,3.66-.10*(1-(x/.36)**2)*t+.02) for t in(0,1.)] for x in np.linspace(-.36,.36,9)],pup); P+=[q,two(q)]+[laz([(.055,0),(.0,.15)],zahn,8) for _ in(0,1)]
for o,s in zip(P[-2:],(-1,1)): o.data.transform(Matrix.Translation((s*.20,.98,3.62)))
for s in(-1,1):   # Hörner, Ohren, Sohlen
    H=[(s*(.55+.34*math.sin(t*1.9)),-.05,4.70+.62*t-.10*t*t) for t in np.linspace(0,1,7)]; P+=rohrz(H,.15,zahn,12,.03); P+=gl([sph(.20,(s*.84,.12,4.22),hautb,12,(.5,.6,1.))]); P+=gl([sph(.40,(s*1.0,2.05,.62),hautb,18,(.9,.35,1.05))])+gl([sph(.12,(s*1.0+(j-1.5)*.17,2.16,1.02-.03*abs(j-1.5)),hautb,10,(.9,.8,1.1)) for j in range(4)])
join(P,'Yeti')
P=[]; r_=[zottel(sph(.50,(0,.0,-.35),fell,18,(1,1,1.5)),.06,6),zottel(sph(.42,(0,.35,-1.25),fell,18,(1.,1.1,1.45)),.06,7)]; P=gl(r_)+bueschel(r_,170,fell,.36,4)+bueschel(r_,60,fell2,.34,5)+gl([sph(.38,(0,.62,-2.0),hautb,16,(1.,1.,1.05))])+gl([sph(.13,(x,.62+y,-2.34),hautb,10,(.9,.9,1.6)) for x,y in((-.22,.10),(-.07,.16),(.09,.15),(.24,.05))]+[sph(.13,(.0,.98,-1.98),hautb,10,(1,1.4,1))]); join(P,'YetiArm')
P=gl([sph(.185,(0,0,0),hautb,16)]); b=bmesh.new(); b.from_mesh(P[0].data); bmesh.ops.delete(b,geom=[v for v in b.verts if v.co.z<-.02],context='VERTS'); b.to_mesh(P[0].data); b.free(); P.append(two(P[0])); join(P,'YetiLid')
# --- Weihnachtsbaum 13 m: Zweigmäntel mit Tannentextur, Kugeln, Stern
P=[]; T_=11; TANN=mat('Tannenzweig',(1,1,1),.95); g=random.Random(4)
def mantel(yb,yt,R,rep,u0):
    V=[];F=[];U=[]; S=22
    for i in range(S+1):
        w=2*math.pi*i/S; q=1+.07*math.sin(i%S*2.4+yb*3)
        for rr,z,v in((R*.10,yt,.02),(R*.55*q,yb+(yt-yb)*.42,.52),(R*q,yb-.25,.99)): V.append((rr*math.cos(w),rr*math.sin(w),z)); U.append((u0+rep*i/S,1-v))
    for i in range(S):
        for k in(0,1): p=i*3+k; F.append((p,p+3,p+4,p+1))
    me=bpy.data.meshes.new('m'); me.from_pydata(V,[],F); me.materials.append(TANN); ul=me.uv_layers.new(name='UVMap'); li=np.empty(len(me.loops),'i'); me.loops.foreach_get('vertex_index',li); ul.data.foreach_set('uv',np.array(U,'f')[li].ravel()); o=bpy.data.objects.new('m',me); col.objects.link(o); return o
KU=[]
for t in range(T_):
    f=t/(T_-1); yb=1.5+10.6*f**.94; R=3.9*(1-f)**.86+.42; yt=min(yb+3.0*(1-.45*f),13.2); P.append(mantel(yb,yt,R,3 if f<.35 else (2 if f<.75 else 1),g.random()))
    m=max(4,int(13*(1-f)+3)); KU+=[(R*.93*math.cos(a),R*.93*math.sin(a),yb-.10+.10*g.random(),g.randrange(4)) for a in [2*math.pi*(i+.5*(t%2))/m for i in range(m)]]
P.append(cyl(.34,2.6,(0,0,1.0),braun,'Z',14)); join(P,'Weihnachtsbaum')
P=gl([sph(.17,k[:3],(rotl,gold,blau,wei)[k[3]],12) for k in KU])+[cyl(.035,.06,(k[0],k[1],k[2]+.18),gold,'Z',6) for k in KU]; join(P,'Baumkugeln')
q=platte([((.62 if i%2==0 else .26)*math.sin(i*math.pi/5),(.62 if i%2==0 else .26)*math.cos(i*math.pi/5)) for i in range(10)],-.07,.07,mat('SternGold',(1,.78,.25),.3)); q.data.transform(Matrix.Translation((0,0,13.5))); join([q],'Baumstern')
# --- Glocke, Zünder, Griff, Torstangen, Pfeil, Eisplatte mit Schollen, Zapfen, Schneekanone, Feuerwerksbatterie
P=gl([laz([(.0,.0),(.10,-.02),(.30,-.12),(.38,-.40),(.44,-.72),(.60,-.95),(.62,-1.0),(.56,-1.0),(.40,-.70),(.30,-.2)],gold,30)])+[ringz(.10,.03,(0,0,.08),chrom,16,8),rod((0,0,-.2),(0,0,-.98),.03,dunk,8),sph(.10,(0,0,-1.02),dunk,12)]; join(P,'Glocke')
P=[box(.62,.62,.58,(0,0,.29),FR_,.03,2),box(.66,.66,.06,(0,0,.60),GB,.02,1),box(.66,.66,.08,(0,0,.05),GB,.02,1),platte([(-.10,0),(.02,.26),(-.02,.12),(.10,.26),(.0,-.02),(.05,.12)],-.325,-.315,gelb,(0,0,.18))]; join(P,'Zuender')
P=[rod((0,0,-.30),(0,0,.46),.035,chrom,10),rod((-.30,0,.46),(.30,0,.46),.05,dunk,10)]+[sph(.065,(s*.30,0,.46),rotl,10) for s in(-1,1)]; join(P,'Griff')
for n,m in(('Tor_r',rotl),('Tor_b',blau)):
    P=[rod((s*.62,0,-.4),(s*.62,0,1.75),.022,m,8) for s in(-1,1)]; P+=[box(1.24,.014,.80,(0,0,1.25),m,.0,1),box(1.24,.020,.26,(0,0,1.25),wei,.0,1)]; join(P,n)
for n,m in(('Fahne_r',rotl),('Fahne_b',blau)):
    P=[rod((0,0,-.4),(0,0,2.9),.035,wei,8)]; q=surf([[(.03+1.0*u,.08*math.sin(u*5)*u,2.8-.8*v) for v in(0,.5,1)] for u in np.linspace(0,1,8)],m); P+=[q,two(q)]; join(P,n)
o=poly([(0,.30),(.26,.02),(.11,.02),(.11,-.26),(-.11,-.26),(-.11,.02),(-.26,.02)],.07,mat('LichtP',(1,.5,.1),.4)); o.data.transform(Matrix.Rotation(math.pi/2,4,'X')) if abs(o.dimensions.z)<.2 else None; join([o],'Pfeil')
g=random.Random(9); PS=[(0,0)]+[(2.2*math.cos(a),2.2*math.sin(a)) for a in np.radians(np.arange(15,375,72))]+[(3.4*math.cos(a),3.4*math.sin(a)) for a in np.radians(np.arange(0,360,40))]
from scipy.spatial import Voronoi
def zellen(R=4.0):   # Schollen: Voronoi-Zellen im Kreis
    pts=np.array(PS); out=[]
    for i,p in enumerate(pts):
        poly_=[(R*math.cos(a),R*math.sin(a)) for a in np.linspace(0,2*math.pi,49)[:-1]]
        for j,q in enumerate(pts):
            if i==j: continue
            m=(p+q)/2; n=q-p; Q=[]
            for k in range(len(poly_)):
                a,b=np.array(poly_[k]),np.array(poly_[(k+1)%len(poly_)]); da,db=(a-m)@n,(b-m)@n
                if da<=0: Q.append(tuple(a))
                if da*db<0: Q.append(tuple(a+(b-a)*da/(da-db)))
            poly_=Q
            if len(poly_)<3: break
        if len(poly_)>=3: out.append((p,poly_))
    return out
def eisuv(o,c=(0,0)):
    l=o.data.uv_layers[0].data
    for f in o.data.polygons:
        for li in f.loop_indices: v=o.data.vertices[o.data.loops[li].vertex_index].co; l[li].uv=((v.x+c[0])/5,(v.y+c[1])/5)
    return o
def scheibe(poly_,z0,z1,m,c):
    q=platte([(x-c[0],y-c[1]) for x,y in poly_],z0,z1,m); q.data.transform(Matrix(((1,0,0,0),(0,0,1,0),(0,1,0,0),(0,0,0,1)))); 
    bm=bmesh.new(); bm.from_mesh(q.data); [setattr(v,'co',Vector((v.co.x,v.co.y,v.co.z))) for v in bm.verts]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(q.data); bm.free(); return eisuv(q,c)
Zc=zellen(); join([scheibe([(4.*math.cos(a),4.*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]],-.34,0.,EIS,(0,0))],'Eisplatte'); SCHC=[]
for i,(p,q) in enumerate(Zc): join([scheibe(q,-.34,0.,EIS,p)],'Scholle_%d'%i); SCHC.append([round(float(p[0]),3),round(float(p[1]),3)])
json.dump(SCHC,open('out/schollen.json','w')); print('Schollen',len(SCHC))
P=gl([laz([(.0,-2.3),(.05,-2.0),(.11,-1.4),(.19,-.8),(.27,-.3),(.42,.0)],GLE,12)]); q=laz([(.0,-1.4),(.05,-1.0),(.12,-.3),(.2,.0)],GLE,10); q.data.transform(Matrix.Translation((.28,.1,0))); P+=gl([q]); join(P,'Zapfen')
P=[cyl(.60,.14,(0,0,.07),dunk,'Z',22),cyl(.14,1.1,(0,0,.65),GB,'Z',14),box(.50,.36,.44,(0,-.05,1.22),blau,.05,2)]; fa=gl([laz([(.42,-.62),(.46,-.55),(.46,.45),(.50,.60),(.44,.60),(.40,.45),(.38,-.5)],gelb,28)])[0]; fr=laz([(.0,-.35),(.16,-.32),(.15,.10),(.0,.24)],dunk,16); bl=[box(.09,.36,.02,(0,.24,0),wei,.0,1,(0,.5,0)) for _ in range(6)]; [b.data.transform(Matrix.Rotation(i*math.pi/3,4,'Z')) for i,b in enumerate(bl)]; du=[sph(.03,(.47*math.cos(a),.47*math.sin(a),.60),chrom,8) for a in np.linspace(0,2*math.pi,17)[:-1]]
TK=[fa,two(fa),fr]+bl+du; [o.data.transform(Matrix.Translation((0,.05,1.72))@Matrix.Rotation(-.85,4,'X')) for o in TK]; P+=TK; join(P,'Schneekanone')
P=[box(1.1,.8,.42,(0,0,.21),rotl,.03,1),box(1.14,.84,.06,(0,0,.40),gelb,.01,1)]+[cyl(.085,.42,(x,y,.60),(blau,gelb,gruen,wei)[(i+j)%4],'Z',12) for i,x in enumerate(np.linspace(-.42,.42,5)) for j,y in enumerate((-.24,0,.24))]; join(P,'Feuerwerk')
P=gl([sph(.5,(0,0,0),SCH,14)]); q=P[0]; zottel(q,.10,9); join(P,'Schneeball')
# ---------------- Fundstücke: goldene Schneekugel, Goldyeti, Lebkuchenmann, Buchstaben
P=[laz([(.0,-.30),(.21,-.30),(.22,-.25),(.17,-.20),(.19,-.14),(.0,-.14)],gold,26)]+gl([sph(.205,(0,0,.03),kug,24)])+[laz([(.0,.17),(.06,.17),(.03,.10),(.09,.10),(.05,.02),(.12,.02),(.07,-.07),(.0,-.07)],gruen,10),sph(.022,(0,0,.18),gold,8)]; r=random.Random(3); P+=[sph(.012,((.16*math.sqrt(r.random()))*math.cos(a),(.16*math.sqrt(r.random()))*math.sin(a),r.uniform(-.08,.16)),wei,5) for a in [r.uniform(0,6.28) for _ in range(22)]]+[ringz(.212,.010,(0,0,-.13),gold,30,6)]; join(P,'Schneekugel')
yk=[sph(.17,(0,0,-.10),gold,20,(1.,.85,1.1)),sph(.13,(0,.0,.14),gold,18)]+[sph(.07,(s*.10,.05,-.27),gold,12,(1,1.6,.8)) for s in(-1,1)]+[sph(.06,(s*.19,.02,.02),gold,12,(.9,.9,2.0)) for s in(-1,1)]+[sph(.055,(s*.235,.0,.16),gold,10,(1,1,1.3)) for s in(-1,1)]
P=gl(yk)+[laz([(.03,0),(.0,.10)],gold,8) for _ in(0,1)]+[sph(.020,(s*.045,.118,.17),pup,8) for s in(-1,1)]+[sph(.028,(0,.13,.125),rotl,10)]+[box(.09,.02,.018,(0,.125,.075),pup,.0,1)]
for o,s in zip(P[len(yk):len(yk)+2],(-1,1)): o.data.transform(Matrix.Translation((s*.075,0,.235))@Matrix.Rotation(s*.4,4,'Y'))
join(P,'GoldYeti')
def lebkf():
    Q=[]; 
    for a in np.linspace(-1.05*math.pi/1.35,1.05*math.pi/1.35,13): Q.append((.105*math.sin(a),.20+.105*math.cos(a)))
    Q=Q[::-1]; L_=[(-.09,.09),(-.21,.12),(-.25,.07),(-.24,.01),(-.12,-.02),(-.10,-.12),(-.16,-.26),(-.11,-.30),(-.05,-.29),(0,-.17)]; return Q[::-1][::-1]+L_[:0]+[(x,z) for x,z in L_]+[(-x,z) for x,z in L_[::-1][1:]]
q=platte(lebkf(),-.028,.028,lebk); P=[q]+[sph(.016,(s*.038,.030,.235),guss,8,(1,.6,1)) for s in(-1,1)]+[sph(.018,(0,.030,z),(rotl,gruen,rotl)[i],8,(1,.6,1)) for i,z in enumerate((.05,-.02,-.09))]+[rod((.05*math.sin(a)-.0,.030,.195-.035*math.cos(a)),(.05*math.sin(a+.4),.030,.195-.035*math.cos(a+.4)),.008,guss,5) for a in(-1.,-.6,-.2,.2,.6)]
for s in(-1,1): P+=[rod((s*.205+.012*k,.030,.125-.03*k),(s*.225+.012*k,.030,.02+.0*k),.007,guss,5) for k in(-1,0)]+[rod((s*.15,.030,-.235),(s*.075,.030,-.25),.007,guss,5)]
join(P,'Lebkuchen')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'WINTER'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Snowboard':(-8,-9,.6),'Bob':(-5.6,-8.4,0),'Sessel':(-2.8,-7.6,2.6),'Schneemobil':(-.2,-8.6,0),'Mobilski':(1.6,-9.6,0),'Pistenraupe':(5.6,-4.4,0),'Schneemann_1':(1.9,-10,0),'Schneemann_2':(2.9,-10,0),'Schneemann_3':(3.9,-10,0),'Schneemann_platt':(5.2,-10,0),'Yeti':(-6,1,0),'YetiArm':(-10.5,-2,3),'YetiLid':(-9.5,-4,3),'Weihnachtsbaum':(4.4,8,0),'Baumkugeln':(4.4,8,0),'Baumstern':(4.4,8,0),'Glocke':(-3.6,-9.6,3.6),'Tor_r':(-6.4,-10.6,0),'Tor_b':(-7.6,-6.6,0),'Fahne_r':(9.6,-7,0),'Eisplatte':(13,1,0),'Zapfen':(-1.6,-10,3.7),'Schneekanone':(7.6,-9.2,0),'Feuerwerk':(9.2,-10,0),'Schneekugel':(-1.8,-13,1.2),'GoldYeti':(-1.0,-13,1.2),'Lebkuchen':(-.2,-13,1.2),'Letter_W':(.8,-13,1.3),'Zuender':(6.4,-10.6,0)}
rz={'Snowboard':1.2,'Bob':2.4,'Sessel':2.7,'Schneemobil':2.4,'Mobilski':2.2,'Pistenraupe':2.5,'Yeti':2.9,'YetiArm':2.7,'Schneemann_1':3.1,'Schneemann_2':3.0,'Schneemann_3':3.2,'GoldYeti':2.9,'Lebkuchen':3.1,'Schneekugel':3.,'Schneekanone':2.4}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(1.1 if o.name=='Snowboard' else 0.,0,rz.get(o.name,0.))
    else: o.hide_render=True
for m,n in(('frot','fx_rot'),('fblau','fx_blau'),('gelb','px_gelb'),('fels','wx_fels'),('eis','wx_eis'),('gletscher','wx_gletscher'),('schnee','wx_schnee'),('blockholz','wx_block')):
    m=bpy.data.materials.get('T_'+m)
    if m: t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'/home/claude/dl/tex/{n}/1k/{n}_diff_1k.jpg'); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
nt=TANN.node_tree; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load('/home/claude/ski/cards/tanne.png'); nt.links.new(t.outputs[0],nt.nodes['Principled BSDF'].inputs['Base Color']); nt.links.new(t.outputs[1],nt.nodes['Principled BSDF'].inputs['Alpha'])
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-26,6.4) if not sys.argv[1:] else eval(sys.argv[1])").replace("c.data.lens=27","c.data.lens=34 if not sys.argv[1:] else float(sys.argv[2])"))
