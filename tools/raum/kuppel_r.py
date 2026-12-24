# ================= Gewächskuppel auf dem Dach der Promenade
Zn('Kuppel'); KC=(0.,RY,37.4); KRD=16.4; KDH=11.6; SEG=32
A32=np.linspace(0,2*math.pi,SEG+1)+math.pi/SEG
# Boden: Rasen, Kiesweg rundum, Loch der Rampe; der Sockel liegt 2 cm über dem Dach
KP=(-13.,1.6,29.6,45.2); PH=2.4
def rund(q0,q1,mat,y,hs,uvs,dens=8):   # Kreisring in Kacheln, Löcher ausgespart
    for x0,x1,z0,z1 in holes(-18.,18.,20.5,54.3,hs):
        nx=max(1,math.ceil((x1-x0)/2.2)); nz=max(1,math.ceil((z1-z0)/2.2)); X=np.linspace(x0,x1,nx+1); Z=np.linspace(z0,z1,nz+1); P=np.array([[(x,y,z) for z in Z] for x in X]); L.patch(orient(P,UP),mat,dens=dens); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/uvs,Q[...,2]/uvs],2)
GP=[KL,(KP[0],KP[1],KP[2],KP[3]),(-6.4,-3.,23.8,KP[2]),(-6.4,-3.,KP[3],51.)]
rund(0,0,'gras',RY+.02,GP+[(-18.,18.,35.6,39.2)],4.); K.floor(-18.,KP[0],35.6,39.2,RY+.02,'kies',[],dens=8); K.floor(KP[1],KL[0],35.6,39.2,RY+.02,'kies',dens=8); K.floor(KL[1],18.,35.6,39.2,RY+.02,'kies',dens=8); K.floor(KL[0],KL[1],35.6,39.2,RY+.02,'kies',[KL],dens=8)
lochrand(KL,RY-.02,RY+.02,'oranger')
for a,b in(((KL[0],34.),(KL[0],KL[3])),((KL[1],34.),(KL[1],KL[3])),((KL[0],KL[3]),(KL[1],KL[3]))): gelaender(a,b,RY,'Kuppelgeländer',.95,'gelb')
# Pflanzenbecken: trockener Teich auf einem Podest
TB=(-8.6,-2.8,34.,40.8); rb=2.3; hb=2.2; eb=rb*math.sin(math.acos(1-hb/rb)); TO=(TB[0]-eb,TB[1]+eb,TB[2]-eb,TB[3]+eb)
wanne(*TB,RY+PH-hb,rb,hb,'schalet','Trockener Teich',dens=9,fuell='parkett',fmat='schale'); K.floor(KP[0],KP[1],KP[2],KP[3],RY+PH,'parkett',[TO],dens=8,split=10)
for a,b,n,hs in(((KP[0],KP[2]),(KP[1],KP[2]),(0,-1),[(6.6,10.,0,9)]),((KP[0],KP[3]),(KP[1],KP[3]),(0,1),[(6.6,10.,0,9)]),((KP[0],KP[2]),(KP[0],KP[3]),(-1,0),[]),((KP[1],KP[2]),(KP[1],KP[3]),(1,0),[])): wandl(a,b,RY,RY+PH,n,'fels',hs,dens=7)
K.ramp((-4.7,RY,23.8),(-4.7,RY+PH,KP[2]),3.4,'parkett',b=.4,base=RY,side='fels',dens=10); K.ramp((-4.7,RY,51.),(-4.7,RY+PH,KP[3]),3.4,'parkett',b=.4,base=RY,side='fels',dens=10)
for a,b in(((KP[0],KP[2]),(-6.4,KP[2])),((-3.,KP[2]),(KP[1],KP[2])),((KP[0],KP[3]),(-6.4,KP[3])),((-3.,KP[3]),(KP[1],KP[3])),((KP[1],KP[2]),(KP[1],KP[3]))): L.beam((a[0],RY+PH,a[1]),(b[0],RY+PH,b[1]),.05,.05,'steel',solid=False,dens=5,caps=True); L.rail('Podestkante',[(a[0],RY+PH+.022,a[1]),(b[0],RY+PH+.022,b[1])],'ledge',group='Podest%.0f%.0f%.0f'%(a[0],a[1],b[0]))
for x0,x1,z0,z1 in((3.4,5.2,46.,50.6),(11.8,13.4,28.,34.),(3.,8.,25.4,26.6)): kiste(x0,x1,z0,z1,RY,RY+.6,'parkett','Hochbeet','ns' if x1-x0>z1-z0 else 'we')
# Glashülle: Rippen aus Stahl, Türen im Osten, Westen und Norden
def kp(a,t): return np.array([KC[0]+KRD*math.cos(t)*math.cos(a),RY+.5+KDH*math.sin(t),KC[2]+KRD*math.cos(t)*math.sin(a)])
TS=np.radians([0,16.5,33,50,67,84]); TUER={0,8,16,24}   # Segmentmitte bei 0°, 90° …
TUER={i for i in range(SEG) if min(abs((A32[i]+A32[i+1])/2%(2*math.pi)-w) for w in(0,math.pi,1.5*math.pi,2*math.pi))<.02}
for i in range(SEG):
    a,b=A32[i],A32[i+1]; t=i in TUER
    if not t:
        P=np.array([[KC+np.array([KRD*math.cos(q),y,KRD*math.sin(q)]) for y in(0.,.5)] for q in(a,b)]); m=(a+b)/2
        for s in(1,-1): L.patch(orient(P*1+np.array([math.cos(m),0,math.sin(m)])*(.08*s),lambda p,s=s:(s*math.cos(m),0,s*math.sin(m))),'oranger',dens=6)
        P=np.array([[KC+np.array([(KRD+o)*math.cos(q),.5,(KRD+o)*math.sin(q)]) for o in(-.08,.08)] for q in(a,b)]); L.patch(orient(P,UP),'oranger',dens=5)
    for j in range(0,5):
        if t and j==0: continue
        glas(kp(a,TS[j]),kp(b,TS[j]),kp(b,TS[j+1]),kp(a,TS[j+1]))
for i in range(SEG):
    if i%2==0 or i in TUER or(i-1)%SEG in TUER: L.tube([kp(A32[i],t) for t in np.radians(np.linspace(0,84,12))],.07 if i%4 else .11,'weissr',seg=6,dens=3); L.tube([kp(A32[i],0)-[0,.5,0],kp(A32[i],0)],.09,'weissr',seg=6,dens=4,solid=True)
for j,t in enumerate(TS[1:]): L.tube([kp(a,t) for a in A32[:-1]],.06,'weissr',seg=6,dens=3,closed=True)
