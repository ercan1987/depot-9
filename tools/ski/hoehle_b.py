# ================= Eishöhle unter See und Dorf (Boden y -10), Eistunnel vom Gletscher, Eisrampe aus dem Wald, Stollen zum Dorfplatz
HX0,HX1,HZ0_,HZ1_=-60.,-6.,-6.,52.; HY,HC=-10.,-1.7; Zn('Hoehle')
def wellig(A,B,n,amp,sd,f=(3.2,2.2)):   # Versatz für Eiswände, am Rand null
    r=np.random.default_rng(sd); g=gaussian_filter(r.normal(size=A.shape),f); g/=g.std()+1e-9; u=np.linspace(0,1,A.shape[0])[:,None]; v=np.linspace(0,1,A.shape[1])[None]; m=np.clip(np.minimum(u,1-u)*8,0,1)*np.clip(np.minimum(v,1-v)*4,0,1); return (g*amp*.6+amp*.7)*m
def eiswand(a,b,n,y0=HY,y1=HC,amp=.8,sd=1,mat='gletscher',hs=(),dens=5):
    """Wand von a nach b, wellig nach innen; hs=[(s0,s1,ya,yb)] bleibt glatt und offen"""
    a=np.array(a,float);b=np.array(b,float); ln_=np.linalg.norm(b-a); d=(b-a)/ln_
    for s0,s1,ya,yb in holes(0.,ln_,y0,y1,hs):
        nu=max(3,int((s1-s0)/1.3)+1); nv=max(3,int((yb-ya)/1.1)+1); S,Y=np.meshgrid(np.linspace(s0,s1,nu),np.linspace(ya,yb,nv),indexing='ij'); w=wellig(S,Y,n,amp if (s1-s0)>4 and yb-ya>4 else 0.,sd); P=np.stack([a[0]+d[0]*S+n[0]*w,Y,a[1]+d[1]*S+n[1]*w],-1)
        for i in range(0,nu-1,11): L.patch(orient(P[i:i+12],lambda p:(n[0],0,n[1])),mat,dens=dens)
TNX=-22.; TNR=2.8; TNY=-7.2   # Tunnelmündung in der Nordwand
SPT=(43.2,47.8)               # Stollen in der Ostwand (z)
eiswand((HX0,HZ0_),(HX1,HZ0_),(0,1),hs=[(TNX-4.-HX0,TNX+4.-HX0,HY,-3.6),(5.4,12.6,-9.,HC)],sd=2); eiswand((HX0,HZ1_),(HX1,HZ1_),(0,-1),sd=3); eiswand((HX0,HZ0_),(HX0,HZ1_),(1,0),sd=4); eiswand((HX1,HZ0_),(HX1,HZ1_),(-1,0),hs=[(SPT[0]-HZ0_,SPT[1]-HZ0_,HY,-3.4)],sd=5)
K.floor(HX0,HX1,HZ0_,HZ1_,HY,'eis',dens=5,split=13.5)
# Decke mit Öffnungen: Seeloch, Anglerloch, Eisrampe
RG=(HG[0],HG[1],HZ0_,HG[3]); oef=[(LC[0]-LR,LC[0]+LR,LC[1]-LR,LC[1]+LR),HL,RG]
for a,b,c,d in holes(HX0,HX1,HZ0_,HZ1_,oef):
    nx=max(1,math.ceil((b-a)/13)); nz=max(1,math.ceil((d-c)/13))
    for i in range(nx):
        for j in range(nz):
            x0,x1,z0,z1=a+(b-a)*i/nx,a+(b-a)*(i+1)/nx,c+(d-c)*j/nz,c+(d-c)*(j+1)/nz; A,B=np.meshgrid(np.linspace(x0,x1,max(3,int((x1-x0)/1.4)+1)),np.linspace(z0,z1,max(3,int((z1-z0)/1.4)+1)),indexing='ij'); w=wellig(A,B,None,.75,int(x0*7+z0*13)%997) if min(x1-x0,z1-z0)>5 else 0*A; L.patch(orient(np.stack([A,HC-w,B],-1),DN),'gletscher',dens=4)
# Seeloch: Ring in der Decke und Schacht
ring_sq((LC[0],HC,LC[1]),LR,LR,'gletscher',DN,seg=32,dens=5); lathe((LC[0],0,LC[1]),[(LR,HC),(LR,EIY)],'gletscher',lambda p:(LC[0]-p[0],0,LC[1]-p[2]),seg=32,dens=6)
for a,b,n in(((HL[0],HL[2]),(HL[1],HL[2]),(0,1)),((HL[0],HL[3]),(HL[1],HL[3]),(0,-1)),((HL[0],HL[2]),(HL[0],HL[3]),(1,0)),((HL[1],HL[2]),(HL[1],HL[3]),(-1,0))): K.wall(a,b,HC,0.,n,'gletscher',dens=6)
# Eisrampe aus der Waldrinne
RX=(HG[0]+HG[1])/2; r0=hh(RX,HG[2])-.02; r1z=20.; rgy=lambda z:r0+(HY-r0)*(lambda t:t*.7+t*t*(3-2*t)*.3)(np.clip((z-HG[2])/(r1z-HG[2]),0,1))
K.ramp((RX,r0,HG[2]),(RX,HY,r1z),6.,'schnee',b=.3,und='gletscher',side='gletscher',th=.5,n=24,dens=6,surf='snow')
for x,n in((HG[0],1),(HG[1],-1)):   # Schachtwände bis zum Gelände (nur wo die Decke offen ist)
    P=[[(x,max(float(rgy(z))-.5,HC) if z>=HZ0_ else float(rgy(z))-.5,z),(x,hh(x,z),z)] for z in np.linspace(HG[2],HG[3],17)]; L.patch(orient(P,lambda p:(n,0,0)),'schneeb',dens=6)
K.q((HG[0],HC,HG[3]),(HG[1],HC,HG[3]),(HG[1],hh(HG[1],HG[3]),HG[3]),(HG[0],hh(HG[0],HG[3]),HG[3]),(0,0,-1),'schneeb',dens=6); saum((HG[0],HG[2]),(HG[1],HG[2]),lambda x,z:r0-.3,(0,1),dens=5)
for x in(HX0+5.4,HX0+12.6): K.wall((x,HG[2]),(x,HZ0_),-9.,HC,(1 if x<RX else -1,0),'gletscher',dens=5)
for x0,x1 in((HX0+5.4,HG[0]),(HG[1],HX0+12.6)): K.floor(x0,x1,HG[2],HZ0_,HC,'gletscher',up=False,dens=4); K.floor(x0,x1,HG[2],HZ0_,-9.,'eis',dens=4); K.wall((x0,HG[2]),(x1,HG[2]),-9.,HC,(0,1),'gletscher',dens=4)
# Stollen nach Osten: überdeckt bis x=6, dann offener Graben zum Dorfplatz
sty=lambda x:HY-HY*(lambda t:t*.75+t*t*(3-2*t)*.25)(np.clip((x+6.)/(HA[1]+6.),0,1)); SZ=(HA[2]+HA[3])/2
K.ramp((HX1,HY,SZ),(HA[1],0.,SZ),5.,'schnee',b=.25,und=None,side='schneeb',th=.02,n=28,dens=6,surf='snow')
for z,n in((HA[2],1),(HA[3],-1)):
    X_=np.linspace(HX1,HA[1],34); L.patch(orient([[(x,float(sty(x))-.02,z),(x,min(float(sty(x))+4.6,0.) if x<=HA[0] else 0.,z)] for x in X_ if x<=HA[0]+.01]+[[(HA[0],float(sty(HA[0]))-.02,z),(HA[0],min(float(sty(HA[0]))+4.6,0.),z)]],lambda p:(0,0,n)),'gletscher',dens=5); L.patch(orient([[(x,float(sty(x))-.02,z),(x,0.,z)] for x in np.linspace(HA[0],HA[1],24)],lambda p:(0,0,n)),'schneeb',dens=6)
    pult(HA[0]-.3,HA[1]-1.,z-.4 if n>0 else z,z if n>0 else z+.4,0,.42,'Stollenkante','eis','eis',edges=(0,1),dens=8)
X_=np.linspace(HX1,HA[0],14); L.patch(orient([[(x,float(sty(x))+4.6,z) for z in(HA[2],SZ,HA[3])] for x in X_],DN),'gletscher',dens=5)
K.q((HA[0],float(sty(HA[0]))+4.6,HA[2]),(HA[0],float(sty(HA[0]))+4.6,HA[3]),(HA[0],0.,HA[3]),(HA[0],0.,HA[2]),(1,0,0),'schneeb',dens=6); pult(HA[0]-.4,HA[0],HA[2]-.4,HA[3]+.4,0,.42,'Stollenkante','eis','eis',ax='z',edges=(0,1),dens=8)
for z0,z1 in((SPT[0]-.001,HA[2]),(HA[3],SPT[1]+.001)): pass
for y0,y1,z0,z1 in((HY,-3.4,SPT[0],HA[2]),(HY,-3.4,HA[3],SPT[1])):
    if z1-z0>.01: K.wall((HX1,z0),(HX1,z1),y0,y1,(-1,0),'gletscher',dens=5)
# ---------- Eistunnel
Zn('Tunnel'); TPK=[(-10.,33.,-111.),(-10.,29.6,-105.),(-11.6,24.6,-95.),(-13.6,19.6,-83.),(-9.,15.4,-70.),(-6.6,11.8,-57.),(-10.4,7.4,-43.),(-17.,2.4,-29.),(-21.4,-2.9,-16.5),(TNX,-6.2,-9.),(TNX,TNY,HZ0_)]
TP=crv(TPK,1.0,False,1.6); TP[-1]=[TNX,TNY,HZ0_]; TPT=tang(TP,False); TPT[0]=[0,0,1]; TPT[-1]=[0,0,1]; TPU=nrm(np.array([0,1.,0])-TPT[:,1:2]*TPT); TPR=np.cross(TPT,TPU); cl=min(hh(p[0],p[2])-p[1]-TNR for p in TP[3:-2]); print('Eistunnel %.0f m, Mindestüberdeckung %.1f m'%(len(TP),cl))
for a0,a1,m,sf in((-200,20,'eis','ramp_ice'),(20,160,'gletscher','ice')):
    AN=np.radians(np.linspace(a0,a1,14 if a0<0 else 9)); P=TP[:,None]+TNR*(TPR[:,None]*np.cos(AN)[None,:,None]+TPU[:,None]*np.sin(AN)[None,:,None])
    for i in range(0,len(P)-1,14): L.patch(orient(P[i:i+15],lambda p,i=i:tuple(TP[min(i+7,len(TP)-1)]-np.array(p))),m,dens=5,surf=sf)
def kreiswand(c,z,n,x0,x1,y0,y1,top=None,mat='gletscher',inv=False):   # Wand mit runder Öffnung bei z
    A=np.linspace(0,2*math.pi,49); P=[]
    for a in A:
        ca,sa=math.cos(a),math.sin(a); xr=(x1-c[0]) if ca>0 else (c[0]-x0); yt=((top(c[0]) if top else y1)-c[1]) if sa>0 else (c[1]-y0); q=1/max(abs(ca)/xr,abs(sa)/yt,1e-9); X_=c[0]+q*ca; Y_=c[1]+q*sa
        if top and sa>0 and abs(sa)/yt>=abs(ca)/xr: Y_=top(X_)
        P.append([(c[0]+TNR*ca,c[1]+TNR*sa,z),(X_,Y_,z)])
    for i in range(0,48,12): L.patch(orient(P[i:i+13],lambda p:(0,0,n)),mat,dens=5)
Zn('Hoehle'); kreiswand((TNX,TNY),HZ0_,1,TNX-4.,TNX+4.,HY,-3.6)
# Gletscherspalte: Schacht mit schräger Sohle, Tunnel in der Südwand
Zn('Gletscher'); SPY0,SPY1=33.6,30.3; spy=lambda x,z:SPY0+(SPY1-SPY0)*(z-HS[2])/(HS[3]-HS[2])
saum((HS[0],HS[2]),(HS[1],HS[2]),spy,(0,1),'gletscher'); saum((HS[0],HS[2]),(HS[0],HS[3]),spy,(1,0),'gletscher'); saum((HS[1],HS[2]),(HS[1],HS[3]),spy,(-1,0),'gletscher'); spc=lambda x:33.-math.sqrt(max(TNR**2-min(abs(x+10.),2.62)**2,0))+max(abs(x+10.)-2.62,0)*.15   # Sohle läuft als Trichter in die Tunnelröhre
_ez=lambda t:(lambda q:q*q*(3-2*q))(min(max((t-.25)/.75,0),1)); L.patch(orient([[(x,(1-_ez(t))*(SPY0+(SPY1-SPY0)*t)+_ez(t)*spc(x),HS[2]+(HS[3]-HS[2])*t) for x in np.concatenate([np.linspace(HS[0],-12.62,4)[:-1],np.linspace(-12.62,-7.38,13),np.linspace(-7.38,HS[1],4)[1:]])] for t in np.linspace(0,1,9)],lambda p:(0,1,0)),'eis',dens=7,surf='ramp_ice'); kreiswand((-10.,33.),HS[3],-1,HS[0],HS[1],SPY1,37.,top=lambda x:hh(min(max(x,HS[0]),HS[1]),HS[3]))
# ---------- Einbauten der Höhle (alles mit mehr als 5 m Luft über den Kanten)
Zn('Hoehle')
L.quarter((-44.,HY,49.2),(-10.,HY,49.2),(0,0,1),2.6,2.7,.0,'schnee',name='Eishöhlen-Quarter',side_mat='schneeb',dens=7,cop='eis'); L.quarter((-34.6,HY,-3.2) if False else (-18.2,HY,-3.2),(-8.6,HY,-3.2),(0,0,-1),2.6,2.7,.0,'schnee',name='Eishöhlen-Quarter',side_mat='schneeb',dens=7,cop='eis'); L.quarter((-8.8,HY,6.),(-8.8,HY,38.),(1,0,0),2.6,2.7,.0,'schnee',name='Eishöhlen-Quarter',side_mat='schneeb',dens=7,cop='eis')
for s in(-1,1): L.quarter((-31.+s*.0,HY,8.),(-31.+s*.0,HY,20.),(-s,0,0),2.2,2.3,.0,'schnee',name='Eisrücken',side_mat='schneeb',dens=7,cop='eis') if False else None
def ruecken(x,z0,z1,h,b,nm):   # Schneerücken mit Eiskante (Spine)
    for s in(-1,1): L.quarter((x+s*b,HY,z0),(x+s*b,HY,z1),(-s,0,0),b-.12,h,.0,'schnee',name=nm,side_mat='schneeb',dens=7,cop='eis')
    L.box(x-.12,x+.12,HY+h-.05,HY+h,z0,z1,'eis',skip='b',dens=6)
ruecken(-32.,10.,24.,2.1,2.3,'Eisrücken')
def block(x0,x1,z0,z1,y0,h,nm,mat='gletscher',ax='x'): pult(x0,x1,z0,z1,y0,h,nm,mat,'eis',ax=ax,dens=9)
block(-20.,-12.,20.,21.2,HY,.6,'Eisblock'); block(-26.4,-25.2,28.,37.,HY,.7,'Eisblock',ax='z'); block(-52.,-50.8,28.,36.,HY,.6,'Eisblock',ax='z')
K.ramp((-24.,HY,42.),(-18.,HY+1.5,42.),4.,'schnee',b=.2,base=HY,side='schneeb',dens=8); K.ramp((-9.6,HY,42.),(-14.4,HY+1.5,42.),4.,'schnee',b=.2,base=HY,side='schneeb',dens=8); K.floor(-18.,-14.4,40.,44.,HY+1.5,'eis',dens=8); [K.wall((-18.,z),(-14.4,z),HY,HY+1.5,(0,n),'gletscher',dens=6) for z,n in((40.,-1),(44.,1))]; handrail([(-19.6,HY+1.55,42.),(-18.,HY+2.,42.),(-14.4,HY+2.,42.),(-12.8,HY+1.55,42.)],'Eisbox-Rail',[((-17.4,HY+2.,42.),HY+1.5),((-15.,HY+2.,42.),HY+1.5)],r=.045,mat='frot')
# Eissäulen, Kristalle, gefrorener Wasserfall
def saeule(x,z,r=.9,sd=0):
    g=np.random.default_rng(sd); P=[(r*(1.5-.5*math.sin(math.pi*t))*g.uniform(.86,1.14),HY+t*(HC-HY)) for t in np.linspace(0,1,9)]; P[0]=(r*1.75,HY); P[-1]=(r*1.75,HC); lathe((x,0,z),P,'gletscher',lambda p:(p[0]-x,0,p[2]-z),seg=16,parts=2,dens=6)
for i,(x,z,r) in enumerate(((-43.,10.,.9),(-30.,3.,.8),(-23.,14.,1.),(-37.,30.,.85),(-54.,42.,1.1),(-28.6,45.,.9),(-13.,31.,.7))): saeule(x,z,r,i+3)
KRI=[]
def kristall(x,y,z,k,col,sd,up=1):
    g=np.random.default_rng(sd)
    for i in range(6):
        a=g.uniform(0,6.28); t=g.uniform(.1,.65); h=k*g.uniform(.6,1.5); r=k*g.uniform(.10,.2); d=nrm(np.array([math.cos(a)*t,up,math.sin(a)*t])); o=np.array([x+math.cos(a)*.35*k,y,z+math.sin(a)*.35*k]); u=nrm(np.cross(d,[.3,.2,.9])); v=np.cross(d,u); R=[o+(u*math.cos(q)+v*math.sin(q))*r for q in np.linspace(0,2*math.pi,7)]; Q=[p+d*h*.72 for p in R]; S=o+d*h; L.patch(orient([[tuple(p),tuple(q),tuple(S)] for p,q in zip(R,Q)],lambda p:tuple(np.array(p)-o)),'neon_'+col,dens=2,solid=False,light=False)
    solid(x-.3*k,x+.3*k,min(y,y+up*.8*k),max(y,y+up*.8*k),z-.3*k,z+.3*k,'ice'); KRI.append([x,y+up*.5*k,z,k,col])
for i,(x,z,k,c) in enumerate(((-57.6,12.,1.6,'k'),(-57.,30.,1.2,'p'),(-46.,49.,.9,'k') if False else (-49.6,50.6,1.2,'p'),(-34.,-4.4,1.5,'k'),(-26.8,-4.2,.0001,'p') if False else (-38.6,-4.6,1.1,'p'),(-7.6,2.6,1.3,'k'),(-24.6,20.,.9,'p'),(-41.,18.,1.,'k'),(-8.,40.6,1.,'p'))): kristall(x,HY,z,k,c,i+20)
g=np.random.default_rng(6); ZAP=[]
for i in range(120):
    x,z=g.uniform(HX0+2,HX1-2),g.uniform(HZ0_+2,HZ1_-2)
    if any(a-1<x<b+1 and c-1<z<d+1 for a,b,c,d in oef): continue
    h=g.uniform(.5,2.2)*(1.4 if g.random()<.15 else 1); r=.05+h*.07; P=[(r*(1-t)**.8+.004,HC-.1-h*t) for t in np.linspace(0,1,5)]; lathe((x,0,z),P[::1],'gletscher',lambda p,x=x,z=z:(p[0]-x,-.2,p[2]-z),seg=6,parts=1,dens=3,solid=False)
