# ================= Gepäckförderanlage: Check-in -> Sammelband -> Rutsche in den Keller -> Röntgen -> Westseite -> Steigung -> Gepäckkarussell
Zn('Band'); BW=1.6; BLX=-12.6
def bogen_(P,R=2.5,ds=.5):   # Streckenzug (x,z) mit Kreisbögen an den Ecken
    P=[np.array(p,float) for p in P]; Q=[P[0]]
    for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); w=math.acos(np.clip(u@v,-1,1)); t=R/math.tan(w/2); m=b+(u+v)/np.linalg.norm(u+v)*R/math.sin(w/2); p,q=b+u*t,b+v*t; a0=math.atan2(*(p-m)[::-1]); a1=math.atan2(*(q-m)[::-1]); d=(a1-a0+math.pi)%(2*math.pi)-math.pi
        Q+=[m+R*np.array([math.cos(a0+d*k),math.sin(a0+d*k)]) for k in np.linspace(0,1,13)]
    Q.append(P[-1]); Q=np.array(Q); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); n=int(round(l[-1]/ds)); s=np.linspace(0,l[-1],n+1); return np.stack([np.interp(s,l,Q[:,k]) for k in(0,1)],1),s
_K2=[(-51.2,-45.9),(BLX,-45.9),(BLX,-18.4),(2.6,-18.4),(2.6,-37.3),(-46.4,-37.3),(-46.4,-23.),(-26.,-23.),(-26.,-25.6)]
XZ,S_=bogen_(_K2); at_=lambda x,z:float(S_[np.argmin(np.hypot(XZ[:,0]-x,XZ[:,1]-z))])
YK_=[(0,.42),(at_(BLX,-43.),.42),(at_(BLX,-40.),.03),(at_(BLX,-33.),.03),(at_(BLX,-21.),BY+.03),(at_(2.6,-21.5),BY+.03),(at_(2.6,-26.),BY+.45),(at_(-44.4,-23.),BY+.45),(at_(-31.6,-23.),.62),(at_(-28.4,-23.),.78),(S_[-1],1.0)]
yq=np.interp(S_,[k[0] for k in YK_],[k[1] for k in YK_])
_r=lambda s:BY*np.clip((s-at_(BLX,-33.))/12.,0,1)
# weiche Kuppen und Wannen; auf der Kellerrampe folgt das Band der vorhandenen Schräge
rz=lambda z:BY*(lambda t:(t*(1-.35)+(t*t*(3-2*t))*.35))(np.clip((z+33.)/12.,0,1))
yq2=gsm(yq[:,None],2.2,False)[:,0]; m_=(np.abs(XZ[:,0]-BLX)<.3)&(XZ[:,1]>-35.)&(XZ[:,1]<-20.6); yq2=np.where(m_,rz(XZ[:,1])+.05,yq2); yq2[yq2<BY+.04]=BY+.04
BP=np.stack([XZ[:,0],yq2,XZ[:,1]],1); BT=np.gradient(BP,axis=0); BT/=np.linalg.norm(BT,axis=1)[:,None]; BR=np.cross(BT,[0,1.,0]); BR/=np.linalg.norm(BR,axis=1)[:,None]; NB=len(BP)
grund=np.where(BP[:,1]>-.2,0.,BY); 
steig=(BP[:,0]>-45.4)&(BP[:,0]<-30.6)&(np.abs(BP[:,2]+23.)<.6); rutsch=(np.abs(BP[:,0]-BLX)<.4)&(BP[:,2]>-33.4)&(BP[:,2]<-20.6)
hoch=BP[:,1]-grund; ueber=np.hypot(BP[:,0]-KAR[0],BP[:,2]-KAR[2])<5.4; frei=ueber|steig&(hoch>.6)|steig&(BP[:,1]>-7.3)&(BP[:,1]<.55); rand=np.where((hoch>.25)|frei,.09,0.); rand=np.where(rutsch,.09,rand); rand=gsm(rand[:,None],1.2,False)[:,0]
print('Gepäckband %.0f m, %d Punkte'%(S_[-1],NB))
for i in range(0,NB-1,10):
    j=min(i+10,NB-1); I=range(i,j+1); up=lambda p:(0,1,0)
    L.patch(orient([[tuple(BP[k]+BR[k]*q) for q in(-BW/2,0,BW/2)] for k in I],up),'schwarz',dens=9,surf='metal')
    for s in(-1,1):
        a=lambda k,o,y:tuple(np.array([BP[k][0]+BR[k][0]*s*o,y,BP[k][2]+BR[k][2]*s*o])); w1,w2=BW/2,BW/2+.13; yt=lambda k:BP[k][1]+rand[k]
        yb=lambda k:(BP[k][1]-.34 if frei[k] else (BP[k][1]-.12 if rutsch[k] else grund[k]-.01)); aus=np.mean([BR[k] for k in I],0)*s
        L.patch(orient([[a(k,w1,yt(k)),a(k,w2,yt(k))] for k in I],up),'stahl',dens=8)
        if max(rand[k] for k in I)>.02: L.patch(orient([[a(k,w1,BP[k][1]-.01),a(k,w1,yt(k))] for k in I],lambda p:tuple(-aus)),'stahl',dens=6)
        L.patch(orient([[a(k,w2,yb(k)),a(k,w2,yt(k)-.0)] for k in I],lambda p:tuple(aus)),'stahl',dens=8)
    if any(frei[k] for k in I): L.patch(orient([[tuple(BP[k]+BR[k]*q-[0,.34,0]) for q in(-BW/2-.13,BW/2+.13)] for k in I],lambda p:(0,-1,0)),'schwarz',dens=5)
# Stirnseiten am Anfang und über dem Karussell
for k,s in((0,-1),(NB-1,1)):
    p=BP[k]; r_=BR[k]*(BW/2+.13); K.q(tuple(p-r_+[0,-p[1]+(0 if s<0 else p[1]-.34),0]),tuple(p+r_+[0,-p[1]+(0 if s<0 else p[1]-.34),0]),tuple(p+r_),tuple(p-r_),tuple(BT[k]*s),'stahl',dens=8)
# Kanten zum Grinden, in Stücken wo das Band erhöht läuft
def kanten():
    k=0
    while k<NB:
        if rand[k]<.06: k+=1; continue
        j=k
        while j+1<NB and rand[j+1]>=.06: j+=1
        if j-k>8:
            for s in(-1,1): L.rail('Gepäckband',[(BP[i][0]+BR[i][0]*s*(BW/2+.065),BP[i][1]+rand[i]+.02,BP[i][2]+BR[i][2]*s*(BW/2+.065)) for i in range(k+1,j,2)],'metal',group='Gepäckband%d%+d'%(k,s))
        k=j+1
kanten()
for k in range(NB):   # Stützen unter der Steigung
    if frei[k] and k%7==0 and hoch[k]>1. and BP[k][1]<-.7 and BP[k][0]<-33.:
        for s in(-1,1): q=BP[k]+BR[k]*s*.7; L.tube([(q[0],BY,q[2]),(q[0],q[1]-.33,q[2])],.07,'stahl',seg=8,dens=5,solid=True); L.box(q[0]-.16,q[0]+.16,BY,BY+.04,q[2]-.16,q[2]+.16,'gelb',skip='b',dens=6,solid=False)
# Kofferklappe am Check-in: hier kommen die Koffer heraus
def kasten(x0,x1,z,y0,h,w,mat,mat2):   # Tunnelkasten über dem Band (Band läuft in x)
    for s in(-1,1): L.box(x0,x1,y0,y0+h,z+s*w/2-(0 if s>0 else .22),z+s*w/2+(.22 if s>0 else 0),mat,skip='b',dens=8)
    L.box(x0,x1,y0+h,y0+h+.3,z-w/2-.22,z+w/2+.22,mat2,dens=8)
kasten(-53.2,-51.,-45.9,0,1.55,2.0,'fblau','fblau'); K.wall((-53.2,-46.9),(-53.2,-44.9),0,1.55,(1,0),'schwarz',dens=6); K.floor(-53.2,-51.2,-46.9,-44.9,.40,'schwarz',dens=7,surf='metal')
# Röntgengerät im Keller
RX=(-20.4,-15.6); kasten(*RX,-37.3,BY,2.75,2.3,'fweiss','fblau'); L.box(RX[0]+.5,RX[1]-.5,BY+3.05,BY+3.5,-38.0,-36.6,'fgrau',dens=7); [L.box(x-.05,x+.05,BY+.9,BY+2.4,-36.0,-35.9,'gelb',dens=6,solid=False) for x in(RX[0]+.12,RX[1]-.12)]
# Holzkeil zum Auffahren am Sammelband
K.ramp((-45.6,0,-42.75),(-45.6,.43,-44.9),3.0,'plywood',b=0.,base=0,side='planks',dens=10,surf='wood')
TRK=dict(pts=[[round(float(v),3) for v in p] for p in BP],ups=[[0,1,0]]*NB,ds=round(float(S_[-1]/(NB-1)),5),w=BW,v=4.4,scan=at_(sum(RX)/2,-37.3),disc=float(S_[-1]))
