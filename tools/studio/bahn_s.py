# ================= Studio-Express: Bahnhof -> Lifthügel -> Hallendächer -> Sturz vor Quakors Maul -> Hallentor -> Looping -> Fundus -> Graben -> Westerndächer -> Wassertank -> Bahnhof
XL=-59.3
A_=[(XL,1.55,33.),(XL,1.55,28.),(XL,1.55,22.),(XL,1.55,16.),(XL,1.7,10.),(XL,3.2,4.),(XL,6.2,-3.),(XL,9.8,-11.),(XL,13.6,-19.5),(XL,17.2,-27.5),(XL,19.6,-34.),(-59.,20.5,-40.),(-56.4,20.6,-45.2),(-51.,20.3,-48.),(-44.,19.6,-48.5),(-36.,18.9,-48.5),(-26.,18.2,-48.5),(-16.,17.7,-48.3),(-7.,17.6,-47.),(-.6,17.9,-44.2),(4.,17.9,-41.4),(8.4,16.8,-39.),(12.4,14.8,-36.8),(16.4,12.9,-34.6),(20.6,11.4,-32.8),(25.4,10.0,-31.9),(30.4,8.9,-31.6),(34.6,7.9,-30.),(36.,6.9,-26.9),(33.6,5.9,-24.6),(28.8,4.7,-24.2),(24.8,3.9,-22.4),(22.9,3.5,-18.6),(22.6,3.35,-13.),(22.6,3.2,-8.)]
R_=4.0; th=np.linspace(0,2*math.pi,25); LP=[(22.6+4.0*(a/(2*math.pi)),3.1+R_*(1-math.cos(a)),-2.+R_*.94*math.sin(a)*(1-.10*math.cos(a))+1.0*a/(2*math.pi)) for a in th]
B_=[(26.8,3.05,5.),(27.6,2.9,11.),(30.,2.6,16.6),(34.2,2.2,20.),(38.8,1.7,20.4),(41.6,1.1,17.6),(41.8,-.2,13.),(41.8,-2.4,7.),(41.8,-4.7,.6),(41.8,-6.7,-5.4),(41.6,-7.3,-10.),(40.4,-7.35,-14.4),(36.6,-7.35,-17.),(31.,-7.35,-17.8),(27.4,-7.35,-18.6),(20.4,-7.3,-19.4),(15.,-7.35,-19.3),(9.6,-7.35,-17.8),(4.4,-7.35,-17.2),(-1.,-7.35,-16.),(-6.,-7.3,-14.),(-10.4,-6.85,-13.9),(-15.,-4.4,-13.9),(-20.,-1.5,-13.9),(-24.4,1.1,-13.8),(-28.,3.4,-13.),(-32.4,6.2,-11.4),(-37.,8.6,-9.6),(-41.4,10.1,-6.4),(-44.,10.7,-1.2),(-44.4,10.9,6.),(-43.2,11.6,13.),(-40.,12.6,18.4),(-34.6,12.9,23.),(-28.6,11.6,27.4),(-24.8,8.7,32.4),(-24.6,6.6,38.),(-27.6,5.3,43.4),(-33.4,4.6,47.6),(-40.,4.1,50.4),(-47.,3.7,51.6),(-53.,3.1,49.8),(-57.4,2.3,45.4),(XL,1.65,39.)]
TC=crv(A_+LP+B_,.5,True,1.0); TT_=tang(TC,True); NT=len(TC); TL=np.linalg.norm(np.diff(np.concatenate([TC,TC[:1]]),axis=0),axis=1).sum(); DSr=TL/NT
kap=(np.roll(TT_,-1,0)-np.roll(TT_,1,0))/(2*DSr); kap=gsm(kap,3,True); ytop=TC[:,1].max(); v2=np.clip(2*9.81*(ytop-TC[:,1])*.55+16,16,240)
nl=lambda q:int(np.argmin(np.linalg.norm(TC-np.array(q),axis=1)))
i_l0,i_l1=nl(LP[0]),nl(LP[-1]); inl=np.zeros(NT); inl[i_l0:i_l1+1]=1
kh=kap.copy(); kh[:,1]=0; kv=np.where(inl[:,None]>0,kap,kh*.6); a_=np.array([0,9.81,0])+kv*v2[:,None]; TU_=nrm(a_-(a_*TT_).sum(1)[:,None]*TT_); TU_=nrm(gsm(TU_,5,True)); TU_=nrm(TU_-(TU_*TT_).sum(1)[:,None]*TT_); TR2=np.cross(TT_,TU_)
out_=np.ones(NT,bool); out_[max(0,i_l0-8):i_l1+9]=False
print('Studio-Express %.0f m, Punkte %d, Höhe %.1f, min Hoch.y %.2f'%(TL,NT,ytop,TU_[out_][:,1].min()))
Zn('Bahn'); ix=[k for k in range(NT) if k%2==0 or i_l0-6<k<i_l1+6]; T1,T2,T3=TC[ix],TT_[ix],TU_[ix]
for o_,r_,n_ in(((-.55,0),.055,5),((.55,0),.055,5),((0,-.36),.13,6)): rohr(T1,T2,T3,r_,o_,'schiene',n_,closed=True)
for i in range(0,NT,4):
    c,u,r=TC[i],TU_[i],TR2[i]
    for s in(-1,1): L.beam(c+r*s*.55-u*.03,c-u*.34+r*s*.05,.05,.07,'schiene',up=TT_[i],solid=False,dens=3)
inr=lambda x,z,h,m=.5:h[0]-m<x<h[1]+m and h[2]-m<z<h[3]+m
def basis(x,z,y):   # tragfähiger Boden unter einem Punkt, None = keine Stütze
    if y<-.4:
        if BX0<x<BX1 and BZ0<z<BZ1: return BY
        return None
    if any(inr(x,z,h,.4) for h in(RUT,GRA,SHA,LSH,CUT,BW2)): return None
    for q0,q1,hs in((M0,M1,[HATCH]),(Q0,Q1,[SKY,COH])):
        if q0-.5<x<q1+.5 and HZ0-.5<z<HZ1+.5:
            if y>RY: return RY if q0+.6<x<q1-.6 and not any(inr(x,z,h,.7) for h in hs) and not(z<-46.5 and 19<x<39) else None
            if not(q0+.4<x<q1-.4 and HZ0+.4<z<HZ1-.4): return None
            if -30.4<z<-23.6 or 15.6<x<26.4 and z>-24 or 17<x<20.4 or abs(x-30)<2.6 or z>-22.8: return None
            return 0.
    for a,b,c,d,h in((*SAL,WN-3,WNT+3,None),(*BNK,WN-3,WNT+3,None),(*JAIL,WN-3,WNT+3,None),(-46.,-31.,16.,29.,None),(*LAD,14.,WSB,5.4),(*HOT,14.,WSB,HN),(-54.6,-45.4,HZ1,7.,None),(-13.6,-2.,-9.8,-7.2,None),(-26.,-3.,-9.8,-7.2,None),(-58.,-53.,13.6,34.4,None)):
        if a<=x<=b and c<=z<=d: return h
    if -1<=z<=17 and -47<x<-12: return None
    if 10.4<x<21. and -37.2<z<-31.6 or -14.<x<-2. and z<-20.: return None   # Hochstraßen-Auffahrt und Gassen-Halfpipe bleiben frei
    if x<-61.6 or z>53.6 and x<-15: return None
    return 0.
last=-99; ohne=0
for i in range(NT):
    c=TC[i]-TU_[i]*.38; x,z=c[0],c[2]; g=basis(x,z,c[1]) if TU_[i][1]>.55 else None
    if g is None or (i-last)*DSr<7.0 or c[1]-g<.8 or inl[i]: continue
    last=i; w=.13 if c[1]-g>7 else .10; L.tube([(x,g,z),(x,c[1],z)],w,'stahl',seg=8,dens=4,solid=True)
    if c[1]-g>7 and g==0.:
        d=TR2[i]*[1,0,1]; d/=np.linalg.norm(d)
        for s in(-1,1):
            f=np.array([x,g,z])+d*s*2.0
            if basis(f[0],f[2],1.)==0. and -61.4<f[0]: L.tube([tuple(f),(x,g+(c[1]-g)*.7,z)],w*.8,'stahl',seg=6,dens=3,solid=True)
L.rail('Achterbahn',[tuple(TC[k]+TU_[k]*.055) for k in range(0,NT,2)],'metal',closed=True); L.rails[-1]['ups']=[[round(float(c),3) for c in TU_[k]] for k in range(0,NT,2)]
TRK=dict(pts=[[round(float(v),3) for v in p] for p in TC],ups=[[round(float(v),3) for v in p] for p in TU_],ds=round(float(DSr),5),dock=nl((XL,1.55,22.)),lift=[nl((XL,1.7,10.)),nl((-59.,20.5,-40.))],loop=[i_l0,i_l1],brake=nl((-47.,3.7,51.6)),drop=nl((8.4,16.8,-39.)))
