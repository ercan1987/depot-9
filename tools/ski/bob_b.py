# ================= Bobbahn: Station im Dorf -> Schleppstrecke zum Gipfel -> Eiskanal an der Ostflanke -> Brücke -> Spirale um den Weihnachtsbaum -> Station
XB=-24.; TRC=(6.,34.); TRR=8.6
up_=[(XB,1.05,z) for z in(34.,30.,24.,18.,12.)]+[(XB,hh(XB,z)+.95,z) for z in range(5,-142,-7)]+[(-23.4,54.6,-147.),(-19.5,54.7,-152.2),(-13.,54.75,-154.9),(-4.,54.8,-155.6),(8.,54.8,-155.7),(20.,54.7,-155.4)]
dn_=[tuple(p) for p in BOBP[2::6]]; e_=BOBP[-1]
br_=[(62.4,e_[1]+.0,2.5),(60.,10.7,9.5),(54.5,10.4,16.5),(46.,10.2,21.6),(35.,10.1,24.6),(22.,10.0,25.4),(12.,9.95,25.4)]
TW=2.25; he_=[(TRC[0]-TRR*math.sin(a),9.9-6.5*a/(TW*2*math.pi),TRC[1]-TRR*math.cos(a)) for a in np.linspace(0,TW*2*math.pi,37)]
ex_=[(-2.9,3.2,41.),(-6.,2.8,47.4),(-12.,2.3,51.4),(-18.2,1.8,50.8),(-22.4,1.4,46.4),(XB,1.1,40.)]
TC=crv(up_+dn_+br_+he_+ex_,.5,True,1.0); TT_=tang(TC,True); NT=len(TC); TL=np.linalg.norm(np.diff(np.concatenate([TC,TC[:1]]),axis=0),axis=1).sum(); DSr=TL/NT
nl=lambda q:int(np.argmin(np.linalg.norm(TC-np.array(q),axis=1)))
kap=(np.roll(TT_,-1,0)-np.roll(TT_,1,0))/(2*DSr); kap=gsm(kap,4,True); iT=nl((20.,54.7,-155.4)); iK0=nl(BOBP[2]); iK1=nl(BOBP[-4]); i_l0=nl((XB,1.05,12.))
v2=np.full(NT,60.); v2[iT:]=np.clip(2*9.81*(TC[iT,1]-TC[iT:,1])*.20+36,36,150); kh=kap*[1,0,1]; a_=np.array([0,9.81,0])+kh*v2[:,None]; TU_=nrm(a_-(a_*TT_).sum(1)[:,None]*TT_); TU_=nrm(gsm(TU_,6,True)); TU_=nrm(TU_-(TU_*TT_).sum(1)[:,None]*TT_); TR2=np.cross(TT_,TU_)
print('Bobbahn %.0f m, Kanal %.0f m, min Hoch.y %.2f'%(TL,(iK1-iK0)*DSr,TU_[:,1].min()))
Zn('Bob'); offen=np.ones(NT,bool); offen[iK0:iK1]=False
def strecke(i0,i1):   # Schienenstück (nur wo kein Kanal ist)
    ix=[k%NT for k in range(i0,i1+1,2)]; T1,T2,T3=TC[ix],TT_[ix],TU_[ix]
    for o_,r_,n_ in(((-.55,0),.055,5),((.55,0),.055,5),((0,-.36),.12,6)): rohr(T1,T2,T3,r_,o_,'schiene',n_)
    for i in range(i0,i1,4):
        i%=NT; c,u,r=TC[i],TU_[i],TR2[i]
        for s in(-1,1): L.beam(c+r*s*.55-u*.03,c-u*.34+r*s*.05,.05,.07,'schiene',up=TT_[i],solid=False,dens=3)
strecke(iK1-3,NT+iK0+3)
# Eiskanal: Querschnitt mit hohen Wänden, außen Schnee
C_=TC[iK0:iK1]-TU_[iK0:iK1]*.10; T_c,U_c=TT_[iK0:iK1],TU_[iK0:iK1]
PRF=[(-1.62,1.35),(-1.58,1.0),(-1.42,.62),(-1.12,.28),(-.70,.08),(0,0),(.70,.08),(1.12,.28),(1.42,.62),(1.58,1.0),(1.62,1.35)]
sweep(C_,T_c,U_c,PRF,'eis',ref=lambda i,j:U_c[i],step=24,dens=4.5,surf='ramp_ice')
for s in(-1,1):
    sweep(C_,T_c,U_c,[(s*1.62,1.35),(s*1.81,1.345),(s*2.0,1.33)],'schnee',ref=lambda i,j:U_c[i],step=24,dens=4)
    R_c=np.cross(T_c,U_c); P=[]
    for c,u,r in zip(C_,U_c,R_c): q=c+r*s*2.0+u*1.33; P.append([tuple(q),(q[0]+r[0]*s*.7,min(q[1]-.3,hh(q[0]+r[0]*s*.7,q[2]+r[2]*s*.7)-.15),q[2]+r[2]*s*.7)])
    for i in range(0,len(P)-1,24): L.patch(orient(P[i:i+25],lambda p,s=s,k=min(i+12,len(P)-1):tuple(R_c[k]*s+[0,.3,0])),'schneeb',dens=3)
    L.rail('Eiskanal-Kante',[tuple(c+r*s*1.64+u*1.38) for c,u,r in list(zip(C_,U_c,R_c))[::3]],'ledge',group='Eiskanal%+d'%s)
for k,n in((0,-1),(-1,1)):   # Stirnseiten
    c,u,r,t=C_[k],U_c[k],np.cross(T_c[k],U_c[k]),T_c[k]; L.patch(orient([[tuple(c+r*a+u*b),tuple(c+r*a+u*-.9)] for a,b in PRF],lambda p:tuple(t*n)),'schneeb',dens=4)
last=-99
for i in range(NT):
    if not offen[i]: continue
    c=TC[i]-TU_[i]*.38; x,z=c[0],c[2]; g=hh(x,z)
    if (i-last)*DSr<(9.5 if x>-22 else 5.5) or c[1]-g<.45: continue
    if any(h[0]-.5<x<h[1]+.5 and h[2]-.5<z<h[3]+.5 for h in LOCH if h is not LK): continue
    last=i; L.tube([(x,g-.3,z),(x,c[1],z)],.13 if c[1]-g>5 else .09,'stahl',seg=8,dens=4,solid=True)
    if c[1]-g>5 and math.hypot(x-TRC[0],z-TRC[1])>12:
        d=TR2[i]*[1,0,1]; d/=np.linalg.norm(d); [L.tube([(x+d[0]*s*1.8,g-.3,z+d[2]*s*1.8),(x,g+(c[1]-g)*.72,z)],.08,'stahl',seg=6,dens=3,solid=True) for s in(-1,1)]
rl_=[k for k in range(iK1,NT+iK0,2)]; L.rail('Bobschiene',[tuple(TC[k%NT]+TU_[k%NT]*.055) for k in rl_],'metal'); 
TRK=dict(pts=[[round(float(v),3) for v in p] for p in TC],ups=[[round(float(v),3) for v in p] for p in TU_],ds=round(float(DSr),5),dock=nl((XB,1.05,24.)),lift=[nl((XB,1.05,12.)),iT],loop=[0,0],brake=nl((-12.,2.3,51.4)),drop=iK0,kanal=[iK0,iK1])
