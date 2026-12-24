# ================= Superpipe: 44 m lang, 18 Grad Gefälle, 5,4 m hohe Wände, Einfahrt von der Alm
Zn('Pipe'); ph_=np.linspace(0,math.pi/2,15); off_=[PR*math.sin(a) for a in ph_]+[PR]; hoe=[PR*(1-math.cos(a)) for a in ph_]+[PH]
zz_=np.linspace(PZ0,PZ1,45)
for s in(-1,1):
    for i in range(0,44,11): L.patch(orient([[(PX+s*(PW+o),float(pf(z))+h,z) for o,h in zip(off_,hoe)] for z in zz_[i:i+12]],lambda p,s=s:(-s,.5,0)),'schnee',dens=6,surf='ramp_snow')
    lip=[(PX+s*(PW+PR)-s*.01,float(pf(z))+PH+.02,z) for z in zz_]; L.tube(lip,.05,'eis',seg=8,dens=4); L.rail('Superpipe',[tuple(np.array(p)+[0,.03,0]) for p in lip],'coping',out=[float(s),0.],lip=True,group='Superpipe%+d'%s)
for i in range(0,44,11): L.patch(orient([[(PX+u,float(pf(z)),z) for u in(-PW,0,PW)] for z in zz_[i:i+12]],UP),'schnee',dens=6,surf='ramp_snow')
# Stirnseiten: oben (Bergseite) und unten
for z,n in((PZ1,1),(PZ0,-1)):
    for s in(-1,1): L.patch(orient([[(PX+s*(PW+o),float(pf(z))+0*h,z),(PX+s*(PW+o),float(pf(z))+h,z)] for o,h in zip(off_,hoe)],lambda p,n=n:(0,0,-n)),'schneeb',dens=4,solid=False) if False else None
for s in(-1,1):   # Schneewände neben der Einfahrt (Blick nach oben) und Damm am unteren Ende
    P=[]
    for o,h in zip(off_,hoe): x=PX+s*(PW+o); P.append([(x,float(pf(PZ0))+h,PZ0),(x,hh(x,PZ0),PZ0)])
    L.patch(orient(P,lambda p:(0,0,1)),'schneeb',dens=5)
K.ramp((PX,hh(PX,-58.),-58.),(PX,float(pf(PZ0)),PZ0),6.,'schnee',b=.72,base=None,side='schneeb',th=.02,n=20,dens=7,surf='ramp_snow')
rl=lambda x,z:float(pf(PZ0))-.2
for x,n in((HT[0],1),(HT[1],-1)): saum((x,HT[2]),(x,HT[3]),rl,(n,0))
