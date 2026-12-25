# ================= Spielzeugeisenbahn rund ums Zimmer, Murmelbahn vom Regal zum Teppich
Zn('Boden')
def rundweg(P,r,ds):   # geschlossener Streckenzug mit Kreisbögen an den Ecken, gleichmäßig abgetastet
    P=[np.array(p,float) for p in P]; n=len(P); Q=[]
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]; u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); th=math.acos(np.clip(u@v,-1,1)); t=r/math.tan(th/2); m=b+(u+v)/np.linalg.norm(u+v)*(r/math.sin(th/2)); s,e=b+u*t,b+v*t; w0=math.atan2(*(s-m)[::-1]); w1=math.atan2(*(e-m)[::-1]); dw=(w1-w0+math.pi)%(2*math.pi)-math.pi; Q+=[m+r*np.array([math.cos(w0+dw*k/16),math.sin(w0+dw*k/16)]) for k in range(17)]
    Q=np.array(Q+[Q[0]]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; m=int(round(d[-1]/ds)); s=np.linspace(0,d[-1],m+1)[:-1]; return np.c_[np.interp(s,d,Q[:,0]),np.interp(s,d,Q[:,1])],d[-1]
GL,GLEN=rundweg([(-50.,-24.6),(48.,-24.6),(48.,18.6),(21.4,18.6),(21.4,38.2),(-50.,38.2)],6.5,1.); gn=len(GL); tgt=np.roll(GL,-1,0)-np.roll(GL,1,0); tgt/=np.linalg.norm(tgt,axis=1)[:,None]; nrm=np.c_[-tgt[:,1],tgt[:,0]]; gw=.72; print('Eisenbahn %.0f m'%GLEN)
def hoehe(p): return .16 if TX0+.5<p[0]<TX1-.5 and TZ0+.5<p[1]<TZ1-.5 else 0.
for i in range(0,gn,2):   # Schwellen
    p,t_,n=GL[i],tgt[i],nrm[i]; a=p-n*1.15; b=p+n*1.15; L.beam((a[0],.05,a[1]),(b[0],.05,b[1]),.42,.10,'klw',dens=3,solid=False)
for s in(-1,1):
    Q=[(p[0]+n[0]*gw*s,.17,p[1]+n[1]*gw*s) for p,n in zip(GL,nrm)]
    for i in range(0,gn,12): L.tube([Q[k%gn] for k in range(i,min(i+13,gn+1))],.065,'stahl',seg=6,dens=3)
    for i in range(0,gn,60): L.rail('Spielzeuggleis',[(q[0],q[1]+.07,q[2]) for q in(Q[k%gn] for k in range(i,min(i+61,gn+1)))],'metal',group='GL%d_%d'%(s,i))
# Fahrbett: unsichtbarer flacher Buckel, damit man über die Gleise rollt statt hängen zu bleiben
for i in range(0,gn,6):
    k=[j%gn for j in range(i,min(i+7,gn+1))]
    for a,b in(((-1.95,-.02),(-1.0,.215)),((-1.0,.215),(1.0,.215)),((1.0,.215),(1.95,-.02))): L.patch(orient([[(GL[j][0]+nrm[j][0]*a[0],a[1],GL[j][1]+nrm[j][1]*a[0]),(GL[j][0]+nrm[j][0]*b[0],b[1],GL[j][1]+nrm[j][1]*b[0])] for j in k],UP),'klw',vis=False,surf='wood',dens=2)
BHF=int(np.argmin(np.abs(GL[:,0]+8.)+np.abs(GL[:,1]-38.2)))   # Bahnhof südlich vom Teppich
klotz(-15.,-2.6 if False else -3.4,40.2,41.4,0,.7,'klr','Bahnsteig','nswe')
# Murmelbahn: Rinne als Halbrohr, Glasmurmel zum Mitfahren
def spline(P,ds):
    P=np.array(P,float); Pp=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(1,len(Pp)-2):
        a,b,c,d=Pp[i-1:i+3]
        for t in np.linspace(0,1,24,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.array(o+[P[-1]]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))]; m=int(s[-1]/ds); q=np.linspace(0,s[-1],m+1); return np.c_[[np.interp(q,s,o[:,k]) for k in range(3)]].T,s[-1]
Zn('Regal'); MRP=[(-17.,34.9,44.6),(-9.,34.3,43.2),(2.,32.2,38.5),(11.5,29.4,28.),(13.,26.6,14.),(5.,23.8,1.),(-9.,20.9,-9.),(-21.5,18.0,-10.5),(-27.4,15.2,-1.),(-27.6,12.5,11.),(-24.,9.9,22.),(-14.5,7.6,30.8),(-2.,5.4,32.6),(8.,3.0,32.6),(15.,1.0,32.6),(18.6,.42,32.6)]
MR,MLEN=spline(MRP,1.); mn_=len(MR); mr=1.55; T=np.gradient(MR,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; S_z=np.cross(T,(0,1,0)); S_z/=np.linalg.norm(S_z,axis=1)[:,None]; U_z=np.cross(S_z,T); print('Murmelbahn %.0f m'%MLEN)
W_=np.radians(np.linspace(-82,82,11)); prof=lambda i,r:[MR[i]+U_z[i]*(mr-r*math.cos(w))+S_z[i]*r*math.sin(w) for w in W_]
for i in range(0,mn_-1,8):
    k=range(i,min(i+9,mn_)); L.patch(orient([prof(j,mr) for j in k],lambda p,c=MR[i+min(4,mn_-1-i)]+U_z[i]*mr:tuple(c-p)),('rot','gelb','tuerk')[(i//24)%3],dens=6,surf='ramp_wood'); L.patch(orient([prof(j,mr+.12) for j in k],lambda p,c=MR[i+min(4,mn_-1-i)]+U_z[i]*mr:tuple(p-c)),('rot','gelb','tuerk')[(i//24)%3],dens=4)
MRR=[]
for s,w in((-1,W_[0]),(1,W_[-1])):
    e=[MR[i]+U_z[i]*(mr-(mr+.06)*math.cos(w))+S_z[i]*(mr+.06)*math.sin(w) for i in range(mn_)]; [L.tube(e[i:i+13],.11,'weiss',seg=6,dens=3,solid=True) for i in range(0,mn_-1,12)]; L.rail('Murmelbahnkante',[tuple(p+[0,.12,0]) for p in e[2:-1:2]],'metal',group='MBK%d'%s)
STZ=[]
for i in range(14,mn_-8,17):   # Stützen nur dort, wo sie niemandem im Weg stehen
    x,y,z=MR[i]
    for dx,dz in((0,0),(1.2,0),(-1.2,0)):
        X,Z_=x+dx*0,z; frei=not any(abs(X-a)<4.2 and SZ_[0]-3<Z_<SZ_[1]+3 for a in SX_) and not any(abs(Z_-b)<3.4 and SX_[0]-3<X<SX_[1]+3 for b in SZ_) and np.linalg.norm(GL-[X,Z_],axis=1).min()>2.4 and not(BA[0]-1<X<BA[1]+1 and BA[2]-8<Z_<BA[3]+8) and not(SHX0-1<X<SHX1+2 and Z_>SHZ-1) and not(PX0-3<X<20.5 and Z_<PZ1+3) and not(-36<X<-30.5)
    if frei: g=.16 if TX0<X<TX1 and TZ0<Z_<TZ1 else 0; L.box(X-.35,X+.35,g,y-.1,Z_-.35,Z_+.35,('klg','klb','klr')[len(STZ)%3],skip='tb',dens=3.5); STZ.append((X,Z_))
print('Stützen',len(STZ),[tuple(round(float(v)) for v in s) for s in STZ])
