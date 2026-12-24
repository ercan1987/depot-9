# ================= Kopfstehender Spiegelsaal hinter den Spiegeln: man fährt im Deckengewölbe, die Möbel hängen am Boden darüber
Zn('Spiegel'); PX,PZ=18.,11.; PF_,PR,PH_=1.9,3.8,3.4; PT_=FR+14.; po=PR*math.sin(math.acos(1-PH_/PR)); PD=FR+PH_
K.floor(-PX,PX,-PF_,PF_,FR,'putz',dens=9,split=12)
for s in(-1,1):
    L.quarter((-PX,FR,s*PF_),(PX,FR,s*PF_),(0,0,s),PR,PH_,PZ-PF_-po,'glatt',name='Spiegelgewölbe',dmat='gruftb',side_mat='putz',dens=9,cop='gold',back=False)
MA=(8.,PD,PZ); MBI=(-8.,PD,-PZ)
wandl((-PX,PZ),(PX,PZ),PD,PT_,(0,-1),'samt',[(MA[0]-2.6+PX,MA[0]+2.6+PX,PD,PD+4.7)],dens=5); wandl((-PX,-PZ),(PX,-PZ),PD,PT_,(0,1),'samt',[(MBI[0]-2.+PX,MBI[0]+2.+PX,PD,PD+4.4)],dens=5)
for s in(-1,1): wandl((s*PX,-PZ),(s*PX,PZ),FR,PT_,(-s,0),'samt',dens=5)
K.floor(-PX,PX,-PZ,PZ,PT_,'parkett',up=False,dens=5,split=13); K.floor(-9.,9.,-2.4,2.4,PT_-.012,'teppich',up=False,dens=6,solid=False)
for z,s in((PZ,-1),(-PZ,1)): L.box(-PX,PX,PT_-1.4,PT_,min(z,z+s*.12),max(z,z+s*.12),'taefer',skip='twe',dens=5,solid=False)
spiegelr('ahnen2',MA[0],PD,PZ,-1,5.2,4.7); nische(MA[0],PD,PZ,-1,5.2,4.7,.55); spiegelr('bib2',MBI[0],PD,-PZ,1,4.,4.4); nische(MBI[0],PD,-PZ,1,4.,4.4,.55)
for x in np.linspace(-13.5,13.5,4):   # Gewölberippen quer im Boden (flach, nur Zeichnung) und Stuckleisten an den Wänden
    for s in(-1,1): L.box(x-.25,x+.25,PD,PT_,min(s*PZ,s*(PZ-.25)),max(s*PZ,s*(PZ-.25)),'gold',skip='tb',dens=4,solid=False) if not(abs(x-MA[0])<3.2 and s>0) and not(abs(x-MBI[0])<2.6 and s<0) else None
pult(-15.,-9.,8.6,9.4,PD,.55,'Stuckbank','gold','gruftb'); pult(-3.,1.5,8.6,9.4,PD,.55,'Stuckbank','gold','gruftb'); pult(-1.,5.,-9.4,-8.6,PD,.55,'Stuckbank','gold','gruftb'); pult(9.,15.,-9.4,-8.6,PD,.55,'Stuckbank','gold','gruftb')
