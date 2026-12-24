# ================= Gelände: Höhenfeld in Kacheln, Öffnungen für Pipe, Spalte, See, Höhle
Zn('Berg'); LK=(-55.,-29.,30.,50.); LC=(-42.,40.); LRX,LRZ=12.,9.   # Eissee
HP=(36.,52.,PZ0,PZ1); HT=(41.,47.,-58.,PZ0); HS=(-14.,-6.,-116.,-111.); HG=(-54.,-48.,-10.,6.); HA=(6.,27.,43.,48.); HL=(-13.,-11.,37.,39.); HW=(-15.,-3.,11.,22.)
LOCH=[HP,HT,HS,LK,HG,HA,HL,HW]
def gel(x0,x1,z0,z1,step=1.,**k):
    a=np.linspace(x0,x1,int(round((x1-x0)/step))+1); b=np.linspace(z0,z1,int(round((z1-z0)/step))+1); A,B=np.meshgrid(a,b,indexing='ij'); P=np.stack([A,hh(A,B),B],-1); P=orient(P,UP); uv=np.stack([(P[...,0]-X0)/(X1-X0),(P[...,2]-Z0)/(Z1-Z0)],-1); L.patch(P,'gelaende',uv=uv,**k)
for a,b,c,d in holes(X0,X1,Z0,Z1,LOCH):
    nx=max(1,math.ceil((b-a)/14-.01)); nz=max(1,math.ceil((d-c)/20-.01)); cx=np.unique(np.round(np.linspace(a,b,nx+1))); cz=np.unique(np.round(np.linspace(c,d,nz+1)))
    for i in range(len(cx)-1):
        for j in range(len(cz)-1): e=min(abs(cx[i]),abs(cx[i+1])); gel(cx[i],cx[i+1],cz[j],cz[j+1],dens=3.4 if e<57 else 2.2)
# Eissee: Ufer, Eisfläche mit Loch in der Mitte (die Platte darüber bewegt sich im Spiel)
LR=4.0; ang=np.linspace(0,2*math.pi,65); EIY=-.22
for k_ in range(4): w_=[math.atan2(10,13),math.pi-math.atan2(10,13),math.pi+math.atan2(10,13),2*math.pi-math.atan2(10,13)][k_]; ang[np.argmin(np.abs(ang-w_))]=w_
P=[]
for a in ang:
    d=np.array([math.cos(a),math.sin(a)]); hx,hz=(LK[1]-LK[0])/2,(LK[3]-LK[2])/2; q=1/max(abs(d[0])/hx,abs(d[1])/hz); e=np.array([LRX*d[0],LRZ*d[1]]); o=d*q; P.append([(LC[0]+e[0],EIY,LC[1]+e[1]),(LC[0]+e[0]*1.05,EIY+.16,LC[1]+e[1]*1.05),(LC[0]+(e[0]*.5+o[0]*.5),.02,LC[1]+(e[1]*.5+o[1]*.5)),(LC[0]+o[0],0.,LC[1]+o[1])])
for i in range(0,64,16): L.patch(orient(P[i:i+17],UP),'schnee',dens=5)
P=[[(LC[0]+LR*math.cos(a),EIY,LC[1]+LR*math.sin(a)),(LC[0]+(LR+LRX*math.cos(a)*0+ (math.hypot(LRX*math.cos(a),LRZ*math.sin(a))-LR)*.5)*math.cos(math.atan2(LRZ*math.sin(a),LRX*math.cos(a))),EIY,LC[1]+(LR+(math.hypot(LRX*math.cos(a),LRZ*math.sin(a))-LR)*.5)*math.sin(math.atan2(LRZ*math.sin(a),LRX*math.cos(a)))),(LC[0]+LRX*math.cos(a),EIY,LC[1]+LRZ*math.sin(a))] for a in ang]
for i in range(0,64,16):
    L.patch(orient(P[i:i+17],UP),'eis',dens=6); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/5,Q[...,2]/5],2)
