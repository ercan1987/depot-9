# ================= Rohrpost: gläserne Röhre von der Promenade einmal um die Station und zurück
RT=1.5
RP_=[(11.4,1.62,30.2),(11.4,1.62,28.4),(11.2,2.0,25.6),(9.2,3.2,23.2),(4.6,5.2,22.6),(-1.6,7.4,22.6),(-8.,9.4,22.6),(-13.,10.25,22.6),(-18.2,10.3,22.6),(-25.,10.4,22.5),(-36.,10.7,22.3),(-47.,11.4,22.2),(-55.4,12.6,19.6),(-59.6,13.6,12.6),(-60.2,14.,4.),(-60.2,14.2,-7.),(-59.2,14.6,-17.),(-54.6,15.4,-26.),(-46.,16.4,-30.6),(-36.,17.5,-31.4),(-27.,18.6,-30.6),(-19.,19.6,-30.6),(-10.,21.,-32.6),(0.,22.2,-35.),(10.,23.2,-36.2),(20.,24.2,-35.6),(30.,24.4,-32.4),(39.,23.2,-26.6),(47.,21.4,-20.6),(54.,19.6,-14.),(57.8,18.2,-5.),(58.4,17.,6.),(58.4,15.6,18.),(58.2,13.8,30.),(57.8,12.,41.),(55.4,10.4,50.),(48.4,9.,55.2),(38.,7.6,56.2),(29.,6.2,54.6),(23.6,4.9,49.4),(21.9,3.7,43.),(21.6,2.8,37.),(20.6,2.2,33.),(18.4,2.05,31.75),(16.4,1.8,31.7),(14.6,1.62,31.7)]
TC=crv(RP_,.5,False,1.0); TT_=tang(TC,False); NT=len(TC); DSr=float(np.linalg.norm(np.diff(TC,axis=0),axis=1).mean()); TU_=np.zeros((NT,3)); u=np.array([0,1.,0])
for i in range(NT): h_=np.array([0,1.,0]); u=h_-TT_[i]*(h_@TT_[i]); TU_[i]=u/np.linalg.norm(u)
TR2=np.cross(TT_,TU_); print('Rohrpost %.0f m, %d Punkte'%(DSr*(NT-1),NT))
Zn('Bahn'); ix=np.arange(0,NT,2); T1,T2,T3=TC[ix],TT_[ix],TU_[ix]
for k,a in enumerate(np.radians((90,162,234,306,18))): rohr(T1,T2,T3,.045 if k else .07,(RT*math.cos(a),RT*math.sin(a)),'weissr' if k else 'oranger',5)
for i in range(0,NT,5):
    p=[TC[i]+(TR2[i]*math.cos(a)+TU_[i]*math.sin(a))*(RT+.03) for a in np.linspace(0,2*math.pi,17)[:-1]]; big=i<3 or i>NT-8 or i%25==0; L.tube(p,.09 if big else .05,'oranger' if big else 'weissr',seg=5,dens=3,closed=True)
sweep(TC[ix],TT_[ix],TU_[ix],ro(RT+.02,10),'steel',ref=lambda i,j:(TR2[ix][i]*math.cos(2*math.pi*(j+.5)/10)+TU_[ix][i]*math.sin(2*math.pi*(j+.5)/10)),vis=False,light=False,surf='metal')
L.rail('Rohrpost-Rücken',[tuple(TC[k]+TU_[k]*(RT+.09)) for k in range(6,NT-6,3)],'metal')
def basis_r(x,z,y):
    q=lambda h,m=.6:h[0]-m<x<h[1]+m and h[2]-m<z<h[3]+m
    if q((-NB_,NB_,SZ0,SZ1),.4): return None
    if math.hypot(x-SCH[0],z-SCH[1])<12.4 or q(SR2,1.) or q((22.,52.,27.4,48.),.5) or q((52.,62.,-13.,13.),0) or q((LH[0]-6,LH[1]+1,LH[2]-1,-16.),0): return None
    if q(FP[0]) or q(FP[1]) or q(FP[2]): return RY if y>RY+1.5 and not(-10<x<10 and z<-42) and not q((2.,15.,-30.,-24.),.4) else None
    if q(FP[3],.3) or q(FP[4],.3): return None
    return 0. if abs(x)<61.6 and abs(z)<57.6 else None
last=-99
for i in range(6,NT-6):
    c=TC[i]-TU_[i]*(RT+.05); g=basis_r(c[0],c[2],c[1])
    if g is None or (i-last)*DSr<11. or c[1]-g<1.: continue
    last=i; L.tube([(c[0],g,c[2]),tuple(c)],.13,'stahl',seg=8,dens=4,solid=True); L.box(c[0]-.4,c[0]+.4,g,g+.06,c[2]-.4,c[2]+.4,'oranger',skip='b',dens=5,solid=False)
nl=lambda q:int(np.argmin(np.linalg.norm(TC-np.array(q),axis=1)))
TRK=dict(pts=[[round(float(v),3) for v in p] for p in TC],ups=[[round(float(v),3) for v in p] for p in TU_],ds=round(DSr,5),r=RT,drop=nl((30.,24.4,-32.4)))
