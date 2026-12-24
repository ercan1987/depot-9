# ================= Gletscher mit Iglus und Eistürmen, Gipfelplateau mit Bergstation, Startshaus und Skiflugschanze
Zn('Gletscher')
def iglu(x,z,r,i):
    y=min(hh(x+dx*r,z+dz*r) for dx,dz in((1,0),(-1,0),(0,1),(0,-1)))-.1; lathe((x,0,z),[(r*math.cos(t),y+r*.86*math.sin(t)) for t in np.linspace(0,math.pi/2-.001,11)],'schnee',lambda p:(p[0]-x,.6,p[2]-z),seg=28,parts=4,dens=6,surf='snow'); K.disc((x,y+r*.86-.001,z),.02,'schnee',1,8,dens=2) if False else None
    for k in range(1,5): t=k/5*math.pi/2; q=r*math.cos(t)+.012; lathe((x,0,z),[(q,y+r*.86*math.sin(t)-.02),(q,y+r*.86*math.sin(t)+.02)],'schneeb',lambda p:(p[0]-x,.6,p[2]-z),seg=28,parts=1,dens=4,solid=False)
    return y+r*.86
IG=[iglu(x,z,r,i) for i,(x,z,r) in enumerate(((33.,-126.5,2.4),(27.6,-131.,2.0),(-20.,-104.5,2.0)))]
def serac(x,z,w,d,h,a,sd):
    g=np.random.default_rng(sd); c,s=math.cos(a),math.sin(a); y0=min(hh(x+u*w,z+v*d) for u in(-1,1) for v in(-1,1))-.6; N_=10; P=[]; B_=[(math.cos(q),math.sin(q)) for q in np.linspace(0,2*math.pi,N_+1)]; k=g.uniform(.78,1.12,N_); k=np.append(k,k[0]); kt=g.uniform(.45,.85,N_); kt=np.append(kt,kt[0])
    for i,(u,v) in enumerate(B_): P.append([(x+(u*w*k[i]*f)*c-(v*d*k[i]*f)*s,y0+(h+.6)*t,z+(u*w*k[i]*f)*s+(v*d*k[i]*f)*c) for t,f in((0,1.05),(.35,1.),(.7,.86*(.6+.4*kt[i])),(1.,kt[i]*.9))])
    L.patch(orient(P,lambda p:(p[0]-x,0,p[2]-z)),'gletscher',dens=6); L.patch(orient([[p[-1],(x,y0+h+.72,z)] for p in P],UP),'schnee',dens=6,surf='snow')
for i,(x,z,w,d,h,a) in enumerate(((-21.,-117.,1.6,1.1,3.4,.3),(2.,-119.,1.2,1.,2.6,1.),(30.,-119.6,1.9,1.2,4.2,.2),(46.,-122.,1.6,1.3,3.6,.8),(33.6,-99.6,1.3,1.,2.8,.5),(-22.4,-96.,1.2,.9,2.4,1.2),(15.,-99.,1.,.9,2.,.1) if False else (47.6,-101.,1.5,1.1,3.,.4))): serac(x,z,w,d,h,a,40+i)
def eisbalken(x0,x1,z,h,nm='Eiskante'): y=max(hh(x0,z),hh(x1,z)); L.box(x0,x1,min(hh(x0,z),hh(x1,z))-.5,y+h,z-.35,z+.35,'gletscher',skip='b',top='eis',dens=7); [L.rail(nm,[(x0+.1,y+h+.03,z+s*.35),(x1-.1,y+h+.03,z+s*.35)],'ledge',group='%s%.0f%+d'%(nm,x0,s)) for s in(-1,1)]
eisbalken(-3.,5.,-117.4,.5); eisbalken(8.,16.,-113.,.55)
SBR=(1.,4.)   # Schneebrücke über die Spalte bei z -108
P=[[(x,hh(x,-111.)+(hh(x,-105.)-hh(x,-111.))*t+.10*math.sin(math.pi*t),-111.+6.*t) for x in SBR] for t in np.linspace(0,1,9)]; L.patch(orient(P,UP),'schnee',dens=7,surf='snow'); [L.patch(orient([[p[k],(p[k][0],p[k][1]-.4,p[k][2])] for p in P],lambda q:(s,0,0)),'schneeb',dens=5) for k,s in((0,-1),(1,1))]
Zn('Gipfel'); GY=53.5
haus(33.6,48.,-151.4,-142.6,GY,4.2,2.6,'x',mat='schalung',nm='Bergstation',tueren=(('s',4.),),lad=None); L.box(33.,34.2,GY-.5,GY+.3,-150.,-144.,'concwall',skip='b',dens=5) if False else None
# Starthaus des Torlaufs mit Rampe
SH=(13.4,20.6,-146.4,-141.4); offenes=[L.box(x-.12,x+.12,GY-.3,GY+3.3,z-.12,z+.12,'brett',skip='tb',dens=5) for x in(SH[0]+.2,SH[1]-.2) for z in(SH[2]+.2,SH[3]-.2)]; satteldach(*SH,GY+3.2,1.7,.7,'z','Starthaus'); L.box(SH[0]+.2,SH[1]-.2,GY-.2,GY+.16,SH[2]+.2,SH[3],'planks',skip='b',top='steg',dens=8); K.ramp((17.,GY+.16,SH[3]),(17.,hh(17.,-137.6),-137.6),6.2,'schnee',b=.2,base=None,side='schneeb',th=.4,dens=7,surf='snow')
# Skiflugschanze: Turm mit Aufzug, Anlaufspur, Schanzentisch über dem Westhang
FX=-46.; FT_=62.4; FZ0,FZ1,FZT=-155.4,-150.6,-121.6
K.slab(FX-3.,FX+3.,FZ0,FZ1,FT_,'steg','stahl',th=.25,dens=8); [L.box(FX+a-.16,FX+a+.16,GY-.5,FT_-.2,z-.16,z+.16,'frot',skip='tb',dens=4) for a in(-2.7,2.7) for z in(FZ0+.3,FZ1-.3)]
for a,b in(((-2.7,FZ0+.3),(2.7,FZ0+.3)),((-2.7,FZ1-.3),(-2.7,FZ0+.3)),((2.7,FZ0+.3),(2.7,FZ1-.3))): L.tube([(FX+a[0],GY,a[1]),(FX+b[0],FT_-.3,b[1])],.05,'frot',seg=5,dens=3); L.tube([(FX+a[0],FT_-.3,a[1]),(FX+b[0],GY,b[1])],.05,'frot',seg=5,dens=3)
gelaender((FX-2.9,FZ0+.1),(FX-2.9,FZ1-.1),FT_,'Turmgeländer',mat='frot'); gelaender((FX-2.9,FZ0+.1),(FX+2.9,FZ0+.1),FT_,'Turmgeländer',mat='frot')
ylip=hh(FX,FZT)+3.0; f_=PchipInterpolator([0,.08,.35,.70,.90,1.],[FT_,FT_-1.2,FT_-(FT_-ylip)*.45,FT_-(FT_-ylip)*.88,ylip+.35,ylip]); T=np.linspace(0,1,40); anl=lambda t:float(f_(t)); AW=3.0
Pz=[FZ1+(FZT-FZ1)*t for t in T]; Py=[max(anl(t),hh(FX,z)+.25) for t,z in zip(T,Pz)]; Py[-1]=ylip; print('Schanzentisch',ylip,'über Hang',ylip-hh(FX,FZT),'Winkel letzte 3 m',math.degrees(math.atan2(Py[-1]-Py[-4],Pz[-1]-Pz[-4])))
for i in range(0,39,13):
    L.patch(orient([[(FX+q*AW/2,y,z) for q in(-1,0,1)] for y,z in zip(Py[i:i+14],Pz[i:i+14])],UP),'eis',dens=6,surf='snow'); L.patch(orient([[(FX+q*AW/2,y-.3,z) for q in(-1,1)] for y,z in zip(Py[i:i+14],Pz[i:i+14])],DN),'stahl',dens=3)
    for s in(-1,1): L.patch(orient([[(FX+s*AW/2,y-.32,z),(FX+s*AW/2,y+.5,z)] for y,z in zip(Py[i:i+14],Pz[i:i+14])],lambda p:(s,0,0)),'fblau',dens=6); L.patch(orient([[(FX+s*(AW/2-.02),y,z),(FX+s*(AW/2-.02),y+.5,z)] for y,z in zip(Py[i:i+14],Pz[i:i+14])],lambda p:(-s,0,0)),'fblau',dens=6)
for s in(-1,1): L.rail('Anlaufbande',[(FX+s*(AW/2-.01),y+.53,z) for y,z in zip(Py[::2],Pz[::2])],'metal',group='Anlaufbande%+d'%s); L.tube([(FX+s*(AW/2-.01),y+.5,z) for y,z in zip(Py[::2],Pz[::2])],.03,'gelb',seg=6,dens=4); [LICHT.append([round(FX+s*(AW/2+.03),2),round(y+.25,2),round(z,2),3]) for y,z in list(zip(Py,Pz))[1::2]]
for z in(-146.,-139.,-132.): t=(z-FZ1)/(FZT-FZ1); y=float(np.interp(z,Pz,Py)); [L.box(FX+s*1.2-.14,FX+s*1.2+.14,hh(FX+s*1.2,z)-.5,y-.3,z-.14,z+.14,'frot',skip='tb',dens=4) for s in(-1,1) if y-.3>hh(FX+s*1.2,z)]
K.q((FX-AW/2,ylip-3.4,FZT),(FX+AW/2,ylip-3.4,FZT),(FX+AW/2,ylip,FZT),(FX-AW/2,ylip,FZT),(0,0,1),'fblau',dens=6)
SPW=[]   # Weitenlinien im Aufsprunghang
LFT=(-51.6,-153.); FTX=[K.slab(LFT[0]+1.27,FX-3.,-154.2,-151.8,FT_,'tread','stahl',dens=8)]
for x in(LFT[0]-1.35,LFT[0]+1.35):
    for z in(LFT[1]-1.35,LFT[1]+1.35): L.tube([(x,GY-.5,z),(x,FT_+2.8,z)],.07,'frot',seg=6,dens=3,solid=True)
for y in np.arange(GY+3.,FT_+3,3.): L.tube([(LFT[0]-1.35,y,LFT[1]-1.35),(LFT[0]-1.35,y,LFT[1]+1.35)],.05,'frot',seg=6,dens=3); L.tube([(LFT[0]-1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]-1.35)],.05,'frot',seg=6,dens=3)
# Kiosk am Gipfel, Rails auf dem Plateau, Schneewehe als Quarter
handrail([(-14.,GY+.55,-144.),(-7.,GY+.55,-144.),(-3.,GY+.3,-144.)],'Gipfel-Rail',[((-13.6,GY+.55,-144.),GY),((-7.4,GY+.55,-144.),GY),((-3.4,GY+.33,-144.),GY)],r=.05,mat='gelb'); pult(-34.,-28.,-143.6,-142.9,GY,.5,'Gipfelbank','gletscher','eis')
L.quarter((-40.,GY,-149.4) if False else (-64.,GY,-146.),(-64.+.0,GY,-138.6) if False else (-64.,GY,-141.),(-1,0,0),2.4,2.5,.6,'schnee',name='Gipfel-Quarter',side_mat='schneeb',dens=6,cop='eis') if False else None
BORD=[[0,60.,Z0-.3,150,140,.6],[0,40.,Z1+.3,150,100,.6],[X0-.3,60.,-47.,.6,140,224],[X1+.3,60.,-47.,.6,140,224]]
