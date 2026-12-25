# ================= Bett: Matratze auf 11 m, Deckental, Kissen, Teddy, Katze; Lineal hinauf, Rutsche hinunter
Zn('Bett'); by=BTY
L.box(BX1-.9,BX1,4.6,by-.7,BZ0,BZ1,'holzw',skip='',dens=4); L.box(BX0,BX1-.9,4.6,by-.7,BZ1-.9,BZ1,'holzw',skip='e',dens=4)
for x in(BX0+1.,BX1-1.): L.box(x-1.,x+1.,0,by-.7 if x>-50 else 7.,BZ1-2.,BZ1,'holzw',skip='bt',dens=4)
for x in(BX0+1.,BX1-1.): L.box(x-1.,x+1.,0,7.,BZ0,BZ0+2.,'holzw',skip='bt',dens=4)
K.floor(BX0,BX1-.9,BZ0,BZ1-.9,7.,'kiefer',up=False,dens=2.6,split=16)
for z in np.arange(BZ0+4.,BZ1-3.,6.): L.box(BX0,BX1-.9,6.5,7.,z-.7,z+.7,'kiefer',skip='twe',dens=2.5)
K.wall((BX1-.02 if False else BX1-.5,BZ0),(BX1-.5,BZ1-.4),by-.7,by,(1,0),'laken',dens=5); K.wall((BX0,BZ1-.4),(BX1-.5,BZ1-.4),by-.7,by,(0,1),'laken',dens=5)
K.floor(BX0,BX1-.5,BZ0,-24.,by,'laken',dens=6.4,split=12); K.floor(BX0,BX1-.5,-24.,BZ1-.4,by,'decke',dens=6.4,split=12)
kante((BX1-.5,by,-14.) if False else (BX1-.5,by,-13.),(BX1-.5,by,BZ1-.4),'Bettkante','holzw',.1); kante((BX1-.5,by,BZ0),(BX1-.5,by,-20.),'Bettkante','holzw',.1)
# umgeschlagener Deckenrand als Wulst
tubek([(BX0+.2,by+.28,-24.),(-42.5,by+.28,-24.)],.42,'laken','Deckenrand')
# Kopfteil mit Sprossen
L.box(BX0,BX1,0,8.,BZ0-1.2,BZ0,'holzw',skip='b',dens=3); L.box(BX0,BX1,17.6,19.2,BZ0-1.2,BZ0,'holzw',dens=4); kante((BX0,19.2,BZ0-.6),(BX1,19.2,BZ0-.6),'Kopfteil','holzw',.1)
for x in np.arange(BX0+.8,BX1,3.4): L.box(x-.45,x+.45,8.,17.6,BZ0-.9,BZ0-.3,'holzw',skip='bt',dens=3)
# Deckental: zwei große Falten, quer übers Bett
bx0,bx1=-62.,-42.
for z,n in((-14.,-1),(-3.,1)): L.quarter((bx0,by,z),(bx1,by,z),(0,0,n),2.8,2.4,1.4,'decke',name='Deckental',dmat='decke',side_mat='decke',dens=9,cop='gelb')
gq=2.8*math.sin(math.acos(1-2.4/2.8))
for z,n in((-14.,-1),(-3.,1)): e=z+n*(gq+1.4); K.ramp(((bx0+bx1)/2,by,e+n*5.2),((bx0+bx1)/2,by+2.4,e),bx1-bx0,'decke',b=.7,base=by,side='decke',dens=8,surf='ramp_wood')
# Kissen
def kissen(x,z,rx,rz,h,mat='kissen'):
    N_=17; U=np.linspace(-1,1,N_); f=lambda u,v:(x+rx*u*(1-.06*v*v),by-.02+h*max(0.,(1-abs(u)**2.6))**.55*max(0.,(1-abs(v)**2.6))**.55,z+rz*v*(1-.06*u*u)); P=[[f(u,v) for v in U] for u in U]; L.patch(orient(P,UP),mat,dens=7,surf='ramp_wood')
kissen(-54.,-40.,8.4,5.6,2.5); kissen(-54.,-30.4,5.,2.4 if False else 2.8,1.5,'samt')
# Teddy: sitzt am Kopfende
TE=(-40.6,by,-43.6); wm='wolle'; ell((TE[0],by+2.5,TE[2]),(2.7,3.0,2.4),wm,seg=20,dens=5,lo=-.85); ell((TE[0],by+6.4,TE[2]+.2),(2.2,2.0,2.0),wm,seg=20,dens=5); ell((TE[0],by+5.9,TE[2]+2.0),(1.0,.8,.8),'kissen',seg=12,dens=5); ell((TE[0],by+6.25,TE[2]+2.75),(.36,.28,.2),'schwarz',seg=10,dens=4)
for s in(-1,1):
    ell((TE[0]+s*1.75,by+8.0,TE[2]),(.85,.85,.45),wm,seg=12,dens=5); ell((TE[0]+s*2.7,by+3.6,TE[2]+1.0),(.8,1.7,1.0),wm,seg=12,dens=5); ell((TE[0]+s*1.7,by+.9,TE[2]+3.2),(1.0,.95,2.0),wm,seg=12,dens=5,lo=-.9); ell((TE[0]+s*1.7,by+1.0,TE[2]+5.1),(.62,.66,.2),'kissen',seg=12,dens=5); ell((TE[0]+s*.78,by+6.95,TE[2]+1.86),(.22,.26,.16),'schwarz',seg=8,dens=4)
# Katze: Kollision, sichtbar ist das bewegte Modell
KTZ=(-57.6,by,7.6); L.patch(orient([[(KTZ[0]+5.2*math.cos(p)*math.cos(a),by-.1+2.7*math.sin(p),KTZ[2]+4.4*math.cos(p)*math.sin(a)) for p in np.linspace(0,math.pi/2-.02,8)] for a in np.linspace(0,2*math.pi,21)],lambda p:(p[0]-KTZ[0],1.5,p[2]-KTZ[2])),'wolle',vis=False,surf='asphalt')
# Lineal vom Boden aufs Bett, daneben Absatz
LIN=((-33.2,0,14.6),(-33.2,by,-13.)); auf(*LIN,4.4,'Lineal','lineal',None,(1,),.5,'klw','klw'); deckk(BX1-.5,-30.9,-20.,-13.,by,'buche','buche',th=.5); gel((-31.,-20.),(-31.,-13.),by,'Linealgeländer','rot'); gel((BX1-.5,-20.),(-31.,-20.),by,'Linealgeländer','rot')
for z,h in((-19.,by-.5),(-14.,by-.5),(-2.,4.6)): L.box(-31.8,-30.9 if z<-10 else -31.2,0,h,z-.45,z+.45,'klg' if z<-10 else 'klb',skip='tb',dens=4)
# Rutsche vom Fußende
K.ramp((-50.,0.,33.6),(-50.,by,BZ1-.4),3.6,'gelb',b=.75,base=None,side='gelb',und='gelb',th=.3,dens=9)
ramprail((-50.,0.,33.6),(-50.,by,BZ1-.4),3.8,.75,'Rutschenrand',.55,'rot',.14,(-1,1))
for z in(18.5,24.): y=by*( (1-(z-13.6)/20.) ); [L.tube([(-50.+s*1.9,0,z),(-50.+s*1.7,max(y-1.,1.),z)],.2,'rot',seg=8,dens=3,solid=True) for s in(-1,1)]
# Rennbahn-Brücke zum Regal
AUFB=((-38.4,by,BZ1-.4),(-38.4,R1,SHZ)); K.ramp(*AUFB,3.4,'rot',b=.6,base=None,side='rot',und='rot',th=.25,dens=9)
for s in(-1,1): e=[(-38.4+s*1.72,by+(R1-by)*(t*.4+.6*t*t*(3-2*t))+.32,BZ1-.4+(SHZ-BZ1+.4)*t) for t in np.linspace(0,1,13)]; L.tube(e,.12,'gelb',seg=8,dens=5,solid=True); L.rail('Rennbahnkante',[(p[0],p[1]+.12,p[2]) for p in e],'metal',group='RB%d'%s)
for z in(23.,33.): L.box(-39.,-37.8,0,by+(R1-by)*((z-13.6)/28.4)-.3,z-.6,z+.6,'klr' if z<30 else 'klb',skip='tb',dens=4)
