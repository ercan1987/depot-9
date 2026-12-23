# ================= Kofferbahn: geschlossene Strecke Gepäckkeller -> Halle -> Looping -> Fassade -> Jumbo -> Vorfeld -> Rampe -> Keller
A_=[(-14.,-7.35,-37.3),(-20.,-7.35,-37.3),(-26.,-7.35,-37.3),(-32.,-7.35,-37.3),(-38.,-7.35,-37.3),(-43.8,-7.3,-36.4),(-47.,-7.1,-33.),(-47.4,-6.9,-29.),(-45.6,-6.4,-25.2),(-41.8,-4.9,-23.2),(-38.,-2.75,-23.),(-33.,.45,-23.),(-26.,5.0,-23.),(-19.,9.6,-23.),(-13.6,12.5,-23.2),(-9.,13.3,-24.6),(-5.,13.45,-28.6),(-4.1,13.3,-34.4),(-6.4,12.8,-40.4),(-11.6,11.6,-44.4),(-18.,9.9,-45.6),(-25.,8.95,-45.5)]
R_=2.85; th=np.linspace(0,2*math.pi,25); LP=[(-32.5-R_*.94*math.sin(a)*(1-.10*math.cos(a))-1.0*a/(2*math.pi),8.9+R_*(1-math.cos(a)),-45.4+3.6*(a/(2*math.pi))) for a in th]
B_=[(-40.5,8.9,-41.6),(-46.6,9.0,-40.2),(-51.2,9.3,-36.2),(-53.1,9.9,-30.),(-53.2,10.6,-24.),(-53.2,11.4,-18.),(-53.1,12.6,-10.),(-52.8,13.4,-1.),(-52.4,12.6,8.),(-52.,10.4,17.),(-51.6,8.0,26.),(-49.8,5.6,34.6),(-45.4,3.9,40.4),(-38.,3.2,43.3),(-28.,3.1,43.6),(-18.,3.6,43.6),(-6.,4.7,43.7),(6.,6.6,43.6),(17.,8.9,42.4),(27.4,10.9,37.6),(33.6,11.6,29.),(35.2,10.8,19.),(35.8,8.3,9.),(37.2,4.6,.4),(37.6,1.9,-6.),(34.6,.85,-11.),(29.4,.35,-12.35),(24.,-1.6,-12.45),(18.,-3.8,-12.45),(12.,-6.0,-12.45),(7.8,-7.15,-12.6),(4.3,-7.35,-14.),(2.6,-7.35,-17.6),(2.4,-7.35,-23.),(2.3,-7.35,-29.),(.9,-7.35,-33.8),(-3.,-7.35,-36.6),(-8.,-7.35,-37.3)]
TC=crv(A_+LP+B_,.5,True,1.0); TT_=tang(TC,True); NT=len(TC); TL=np.linalg.norm(np.diff(np.concatenate([TC,TC[:1]]),axis=0),axis=1).sum(); DSr=TL/NT
kap=(np.roll(TT_,-1,0)-np.roll(TT_,1,0))/(2*DSr); kap=gsm(kap,3,True); ytop=TC[:,1].max(); v2=np.clip(2*9.81*(ytop-TC[:,1])*.7+16,16,260)
nl=lambda q:int(np.argmin(np.linalg.norm(TC-np.array(q),axis=1)))
i_l0,i_l1=nl(LP[0]),nl(LP[-1]); inl=np.zeros(NT); inl[i_l0:i_l1+1]=1
kh=kap.copy(); kh[:,1]=0; kv=np.where(inl[:,None]>0,kap,kh*.6); a_=np.array([0,9.81,0])+kv*v2[:,None]; TU_=nrm(a_-(a_*TT_).sum(1)[:,None]*TT_); TU_=nrm(gsm(TU_,5,True)); TU_=nrm(TU_-(TU_*TT_).sum(1)[:,None]*TT_); TR2=np.cross(TT_,TU_)
print('Kofferbahn %.0f m, Punkte %d, Höhe %.1f, min Hoch.y %.2f'%(TL,NT,ytop,TU_[:,1].min()))
Zn('Bahn'); ix=[k for k in range(NT) if k%2==0 or i_l0-6<k<i_l1+6]; T1,T2,T3=TC[ix],TT_[ix],TU_[ix]
for o_,r_,n_ in(((-.55,0),.055,5),((.55,0),.055,5),((0,-.36),.13,6)): rohr(T1,T2,T3,r_,o_,'gelb',n_,closed=True)
for i in range(0,NT,4):
    c,u,r=TC[i],TU_[i],TR2[i]
    for s in(-1,1): L.beam(c+r*s*.55-u*.03,c-u*.34+r*s*.05,.05,.07,'gelb',up=TT_[i],solid=False,dens=3)
inr=lambda x,z,h,m=.5:h[0]-m<x<h[1]+m and h[2]-m<z<h[3]+m
def basis(x,z,y):
    if y<-.4: return BY if BX0<x<BX1 and BZ0<z<BZ1 else yr(x)
    if TX0<x<TX1 and TZ0<z<TZ1:
        if (z<AZ or x>AX): return None if (-.9<x<5.9 and z<-22) else GY
        return None if any(inr(x,z,h) for h in(LIFTH,CHUTE,BELTH)) or math.hypot(x-KAR[0],z-KAR[2])<5.6 or -26<x<-7 and -38.2<z<-34 else 0.
    if any(inr(x,z,h,.4) for h in(CUT,SHAFT,BWL)) or abs(x-PCX)<5.6 and abs(z-PCZ)<5.6 or x<-46+.6 and x>-46.6 and z<4: return None
    return 0.
last=-99
for i in range(NT):
    c=TC[i]-TU_[i]*.38; x,z=c[0],c[2]; g=basis(x,z,c[1]) if TU_[i][1]>.55 else None
    if g is None or (i-last)*DSr<7.5 or c[1]-g<1.0: continue
    if inl[i]: continue
    last=i; w=.13 if c[1]-g>7 else .10; L.tube([(x,g,z),(x,c[1],z)],w,'weissm',seg=8,dens=4,solid=True)
    if c[1]-g>7 and g==0.:
        d=TR2[i]*[1,0,1]; d/=np.linalg.norm(d)
        for s in(-1,1):
            f=np.array([x,g,z])+d*s*2.0
            if basis(f[0],f[2],1.)==0.: L.tube([tuple(f),(x,g+(c[1]-g)*.7,z)],w*.8,'weissm',seg=6,dens=3,solid=True)
L.rail('Achterbahn',[tuple(TC[k]+TU_[k]*.055) for k in range(0,NT,2)],'metal',closed=True); L.rails[-1]['ups']=[[round(float(c),3) for c in TU_[k]] for k in range(0,NT,2)]
TRK=dict(pts=[[round(float(v),3) for v in p] for p in TC],ups=[[round(float(v),3) for v in p] for p in TU_],ds=round(float(DSr),5),dock=nl((-20.,-7.35,-37.3)),lift=[nl((-45.6,-6.4,-25.2)),nl((-9.,13.3,-24.6))],loop=[i_l0,i_l1],brake=nl((12.,-6.,-12.45)),drop=nl((37.2,4.6,.4)))
