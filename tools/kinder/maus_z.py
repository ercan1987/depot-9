# ================= Mausgang: Loch in der Fußleiste, Rampe in der Wand, Mausewohnung unter den Dielen
Zn('Maus'); mw='ziegel'; ZW=RZ+5.2; mx0,mx1=17.6,52.4; MT=(46.4,51.6,BY,BY+4.6)
bogm=[(MH[0]-.05,MH[1]+.05)]
K.floor(MH[0],MH[1],RZ,RZ+.6,0,'balken',dens=5); [K.wall((x,RZ),(x,RZ+.6),0,MH[3],(s,0),'ziegel',dens=4) for x,s in((MH[0],1),(MH[1],-1))]; K.floor(MH[0],MH[1],RZ,RZ+.6,MH[3],'ziegel',up=False,dens=4)
wandl((mx0,RZ+.6),(mx1,RZ+.6),BY,4.8,(0,1),mw,[(MH[0]-mx0,MH[1]-mx0,0,MH[3]),(MT[0]-mx0,MT[1]-mx0,MT[2],MT[3])],dens=4.4); K.wall((mx0,ZW),(mx1,ZW),BY,4.8,(0,-1),mw,dens=4.4); K.wall((mx0,RZ+.6),(mx0,ZW),BY,4.8,(1,0),mw,dens=4); K.wall((mx1,RZ+.6),(mx1,ZW),BY,4.8,(-1,0),mw,dens=4)
K.floor(mx0,mx1,RZ+.6,ZW,4.8,'balken',up=False,dens=3); K.floor(mx0,24.,RZ+.6,ZW,0,'balken',dens=7); K.floor(45.6,mx1,RZ+.6,ZW,BY,'staub',dens=7)
K.ramp((45.6,BY,(RZ+.6+ZW)/2),(24.,0,(RZ+.6+ZW)/2),ZW-RZ-.6-.02,'balken',b=.5,base=BY,side='balken',dens=9)
tor2('x',MT[0],MT[1],MZ1,RZ+.6,BY,MT[3]-BY if False else MT[3],'ziegel','staub')
# Wohnung
ce=CK; wandl((MX0,MZ1),(MX1,MZ1),BY,ce,(0,-1),mw,[(MT[0]-MX0,MT[1]-MX0,BY,MT[3])],dens=4.4); K.wall((MX0,MZ0),(MX1,MZ0),BY,ce,(0,1),mw,dens=4.4); K.wall((MX0,MZ0),(MX0,MZ1),BY,ce,(1,0),mw,dens=4.4); K.wall((MX1,MZ0),(MX1,MZ1),BY,ce,(-1,0),mw,dens=4.4)
NU=(6.,14.,25.,33.); nh,nR=2.3,2.6; ne=nR*math.sin(math.acos(1-nh/nR)); NUO=(NU[0]-ne,NU[1]+ne,NU[2]-ne,NU[3]+ne)
K.floor(MX0,MX1,MZ0,MZ1,BY,'staub',[NUO],dens=7,split=12); K.floor(MX0,MX1,MZ0,MZ1,ce,'balken',[AST,LH],up=False,dens=2.6,split=16); lochrand(LH,ce,0,'balken')
wanne(*NU,BY-nh,nR,nh,'klw','Nussschale',dens=9,fuell='staub',fmat='gelb',cop='gold')
for x in np.arange(MX0+4.,MX1,7.):
    if not(AST[0]-.6<x<AST[1]+.6 or LH[0]-.6<x<LH[1]+.6): L.box(x-.5,x+.5,ce-1.,ce,MZ0,MZ1,'balken',skip='tns',dens=3,solid=False)
L.quarter((-2.8,BY,18.),(-2.8,BY,42.),(-1,0,0),2.6,2.3,.6,'pappe',name='Mause-Quarter',dmat='balken',side_mat='pappe',dens=9,cop='gold')
for x,z in((20.,20.),(34.,20.),(20.,38.),(34.,38.),(48.,30.)): L.box(x-.7,x+.7,BY,ce,z-.7,z+.7,'balken',skip='tb',dens=4)
# Käse als Rampe, Münzstapel, Garnrollentisch, Streichholzbahn
kicker((33.,BY,26.),(-1,0),5.4,5.,2.0,'gelb','gelb'); 
for x,z,n in((26.,44.,3),(29.4,45.,5),(42.,18.4,4)): [lathe((x,BY+.34*i,z),[(1.35,0),(1.35,.32),(.02,.33)],'gold',lambda p:(p[0]-x,.3,p[2]-z),seg=22,parts=1,dens=5) for i in range(n)]
stift((40.,BY+.3,36.4),(40.,BY+.3,47.),.3,'klw','Streichholz',False); ell((40.,BY+.3,47.3),(.46,.46,.62),'rot',seg=10,dens=5)
stift((24.,BY+.3,17.),(33.6 if False else 31.,BY+.3,17.),.3,'klw','Streichholz',False); ell((31.3,BY+.3,17.),(.62,.46,.46),'rot',seg=10,dens=5)
MB_=(52.,59.,36.,48.); L.box(MB_[0],MB_[1],BY,BY+1.5,MB_[2],MB_[3],'pappe',skip='b',dens=6); [kante(a,b,'Streichholzschachtel','blau',.07) for a,b in(((MB_[0],BY+1.5,MB_[2]),(MB_[0],BY+1.5,MB_[3])),((MB_[0],BY+1.5,MB_[2]),(MB_[1],BY+1.5,MB_[2])))]; kissenm=[(u,v) for u in(0,1) for v in(0,1)]; L.box(52.8,58.4,BY+1.5,BY+2.,42.,47.4,'samt',skip='b',dens=6)
K.ramp((46.6,BY,39.),(52.,BY+1.5,39.),4.,'papier',b=.4,base=BY,side='seiten',dens=9)
