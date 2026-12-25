# ================= Schreibtisch auf 16 m mit Heft-Halfpipe, Tastatur, Bildschirm, Lampe; Drehstuhl davor
Zn('Tisch'); T_=1.
K.floor(DX0,DX1,DZ0,DZ1,DY,'buche',dens=6.4,split=12); K.floor(DX0,DX1,DZ0,DZ1,DY-T_,'buche',up=False,dens=2.4,split=16); K.wall((DX0,DZ0),(DX0,DZ1),DY-T_,DY,(-1,0),'buche',dens=5); K.wall((DX0,DZ1),(DX1,DZ1),DY-T_,DY,(0,1),'buche',dens=5)
for a,b in((-53.,-52.8),(-47.2,-20.),(-13.,DZ1)): b-a>1 and kante((DX0,DY,a),(DX0,DY,b),'Tischkante','buche',.08)
for a,b in((DX0,53.8),(58.2,DX1)): kante((a,DY,DZ1),(b,DY,DZ1),'Tischkante','buche',.08)
# Rollcontainer mit Schubladen und zwei Tischbeine
CO=(42.,64.,-46.,-28.5); L.box(CO[0],CO[1],.6,DY-T_,CO[2],CO[3],'buche',skip='te',dens=4)
for i,(y0,y1) in enumerate(((1.2,5.4),(5.8,10.),(10.4,14.4))): L.box(CO[0]-.35,CO[0],y0,y1,CO[2]+.5,CO[3]-.5,('gelb','rot','tuerk')[i],skip='e',dens=5); L.tube([(CO[0]-.35,(y0+y1)/2,-39.4),(CO[0]-1.0,(y0+y1)/2,-39.4),(CO[0]-1.0,(y0+y1)/2,-35.4),(CO[0]-.35,(y0+y1)/2,-35.4)],.16,'stahl',seg=8,dens=4,solid=True)
for x in(41.2,62.8): L.box(x-.8,x+.8,0,DY-T_,5.6,7.2,'buche',skip='bt',dens=4)
# Aufstieg: zwei Lineale mit Absatz
auf((37.6,0,24.),(37.6,7.6,7.6),3.8,'Tischrampe','lineal',None,(1,-1),.5,'klb','klb'); deckk(35.7,39.5,3.4,7.6,7.6,'buche','buche',th=.4); auf((37.6,7.6,3.4),(37.6,DY,-14.4),3.8,'Tischrampe','lineal',None,(-1,1) if False else (1,),.5,'klr','klr'); deckk(35.7,DX0,-19.8,-14.4,DY,'buche','buche',th=.5)
gel((35.8,-19.7),(35.8,-14.4),DY,'Tischgeländer','rot'); gel((35.8,-19.7),(DX0,-19.7),DY,'Tischgeländer','rot')
for x,z,h,m in((37.6,5.5,7.2,'klg'),(36.1,-18.6,DY-.5,'klb'),(36.1,-6.6,11.6,'klr')): L.box(x-.45,x+.45,0,h,z-.45,z+.45,m,skip='tb',dens=4)
# Heft-Halfpipe: zwei hochgebogene Seiten
hx0,hx1=45.,60.
for z,n in((-11.2,-1),(-3.2,1)): L.quarter((hx0,DY,z),(hx1,DY,z),(0,0,n),2.7,2.4,1.3,'papier',name='Heft-Halfpipe',dmat='papier',side_mat='seiten',dens=9,cop='rot',back=True)
L.flat(hx0,hx1,-11.2,-3.2,DY+.012,'papier',solid=False,dens=6)
stift((42.6,DY+.38,-11.),(42.6,DY+.38,-2.),.38,'gelb')
# Tastatur als flacher Buckel, Bildschirm, Maus
kx0,kx1,kz0,kz1=47.,54.,-39.,-25.; L.patch(orient([[(x,DY+h,z) for z in np.linspace(kz0,kz1,8)] for x,h in((kx0,.05),(kx0+.6,.7),((kx0+kx1)/2,.95),(kx1-.8,1.2),(kx1,.05))],UP),'schwarz',dens=6,surf='ramp_wood')
for z,s in((kz0,-1),(kz1,1)): L.patch(orient([[(x,DY,z),(x,DY+h,z)] for x,h in((kx0,.05),(kx0+.6,.7),((kx0+kx1)/2,.95),(kx1-.8,1.2),(kx1,.05))],lambda p:(0,0,s)),'schwarz',dens=5)
L.quad((kx0+.7,DY+.73,kz0+.3),(kx0+.7,DY+.73,kz1-.3),(kx1-.9,DY+1.21,kz1-.3),(kx1-.9,DY+1.21,kz0+.3),'decal_tasten',uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=8)
if L.p[-1]['P'][0,0,1]>0 and np.cross(L.p[-1]['P'][1,0]-L.p[-1]['P'][0,0],L.p[-1]['P'][0,1]-L.p[-1]['P'][0,0])[1]<0: L.p[-1]['P']=L.p[-1]['P'][::-1]; L.p[-1]['uv']=L.p[-1]['uv'][::-1]
MON=(59.4,-43.,-21.,DY+3.4,DY+16.4); L.box(MON[0],MON[0]+1.,MON[3],MON[4],MON[1],MON[2],'schwarz',dens=4); L.box(59.8,60.8,DY,MON[3]+3.,-33.6,-30.4,'schwarz',skip='tb',dens=4); L.box(57.6,62.6,DY,DY+.45,-37.,-27.,'schwarz',skip='b',dens=5)
wd('schirm',(MON[0]-.03,MON[2]-.6),(MON[0]-.03,MON[1]+.6),MON[3]+.6,MON[4]-MON[3]-1.2,dens=5) if False else L.quad((MON[0]-.03,MON[3]+.6,MON[1]+.6),(MON[0]-.03,MON[3]+.6,MON[2]-.6),(MON[0]-.03,MON[4]-.6,MON[2]-.6),(MON[0]-.03,MON[4]-.6,MON[1]+.6),'decal_schirm',uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=5)
kante((MON[0]+.5,MON[4],MON[1]),(MON[0]+.5,MON[4],MON[2]),'Bildschirmkante','schwarz',.08)
ell((50.4,DY,-20.),(1.6,1.0,2.3),'rot',seg=18,dens=6,lo=0.,surf='ramp_wood')
# Stiftebecher, Buchstapel, Schreibtischlampe
BE=(44.6,-50.2 if False else -49.6 +6.0 if False else -45.4); lathe((BE[0],DY,BE[1]),[(1.7,0),(1.9,4.6),(1.7,4.6),(1.5,.4)],'tuerk',lambda p:(p[0]-BE[0],.2,p[2]-BE[1]),seg=24,parts=4,dens=5); K.disc((BE[0],DY+.4,BE[1]),1.5,'tuerk',1,20,dens=4)
for a,m,k in((20,'rot',8.4),(140,'gelb',7.6),(255,'gruen',9.)): r=math.radians(a); p=np.array([BE[0]+.5*math.cos(r),DY+.5,BE[1]+.5*math.sin(r)]); d=np.array([.17*math.cos(r),1.,.17*math.sin(r)]); d/=np.linalg.norm(d); L.tube([p,p+d*k],.32,m,seg=6,dens=4,solid=True); kegel(p+d*k,p+d*(k+1.1),.32,.05,'klw')
buch(55.4,62.6,2.4 if False else .2,5.6,DY,1.1,'lila','Bücherstapel','e') if False else None
buch(41.4,47.8,1.6,7.,DY,.9,'gruen','Bücherstapel','s'); buch(42.2,47.,2.2,6.6,DY+.9,.9,'rot','Bücherstapel','s'); K.ramp((52.6,DY,4.2),(47.8,DY+.9,4.2),3.4,'papier',b=.4,base=DY,side='seiten',dens=9)
LP=[(61.,DY+.5,-49.),(61.,DY+15.,-46.),(53.,DY+13.6,-33.)]; lathe((LP[0][0],DY,LP[0][2]),[(2.2,0),(2.1,.5),(.3,.8)],'rot',UP,seg=20,parts=2,dens=5); L.tube([LP[0],LP[1]],.28,'rot',seg=8,dens=4,solid=True); L.tube([LP[1],LP[2]],.28,'rot',seg=8,dens=5,solid=True); L.rail('Lampenarm',[(p[0],p[1]+.32,p[2]) for p in(LP[1],LP[2])],'metal')
ell(LP[1],(.55,.55,.55),'gelb',seg=12,dens=4); kegel((LP[2][0],LP[2][1]+.4,LP[2][2]),(LP[2][0]-.9,LP[2][1]-2.6,LP[2][2]+1.4),.5,2.3,'rot',seg=18); K.disc((LP[2][0]-.85,LP[2][1]-2.45,LP[2][2]+1.35),1.2,'neon_birne',-1,16,dens=1,solid=False,light=False)
# Linealbrücke zur Fensterbank
K.ramp((DX0,DY,-50.),(FX1,SY,-50.),5.,'lineal',b=.5,base=None,side='klg',und='klg',th=.25,dens=9)
for s in(-1,1): e=[(DX0+(FX1-DX0)*t,DY+3.*(t*.5+.5*t*t*(3-2*t))+.03,-50.+s*2.48) for t in np.linspace(0,1,9)]; L.rail('Linealbrücke',e,'ledge',group='LB%d'%s)
# Klappbrücke zum Jo-Jo-Aufzug
deckk(54.,58.,DZ1,LH[2],DY,'rot','rot',th=.4); gel((54.1,DZ1),(54.1,LH[2]),DY,'Buchbrücke','gelb'); gel((57.9,DZ1),(57.9,LH[2]),DY,'Buchbrücke','gelb')
# Drehstuhl: Fußkreuz und Säule, der Sitz dreht sich im Spiel
CH=(30.2,7.0,-13.6 if False else -7.); 
for a in range(0,360,72): r=math.radians(a+20); e=(CH[0]+4.6*math.cos(r),.75,CH[2]+4.6*math.sin(r)); L.tube([(CH[0],1.5,CH[2]),e],.34,'schwarz',seg=8,dens=4,solid=True); ell((e[0],.45,e[2]),(.45,.45,.45),'schwarz',seg=10,dens=4)
L.tube([(CH[0],1.2,CH[2]),(CH[0],CH[1]-.5,CH[2])],.55,'stahl',seg=12,dens=4,solid=True)
