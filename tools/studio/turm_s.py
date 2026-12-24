# ================= Wasserturm (Umgang y 26), Aufzug, Kabelbrücken und Aufbauten auf den Dächern
Zn('Turm'); TC_=np.array([53.,0.,-36.]); TY=26.; TR_=6.6; T_=lambda p:(p[0]-TC_[0],0,p[2]-TC_[2])
for a in np.radians((45,135,225,315)):
    f=TC_+np.array([6.2*math.cos(a),0,6.2*math.sin(a)]); t=TC_+np.array([3.9*math.cos(a),TY-.4,3.9*math.sin(a)]); L.beam(tuple(f),tuple(t),.42,.42,'frot',dens=5,solid=True); L.box(f[0]-.6,f[0]+.6,0,.6,f[2]-.6,f[2]+.6,'concwall',skip='b',dens=7)
lg=lambda a,y:TC_+np.array([(6.2-2.3*y/(TY-.4))*math.cos(a),y,(6.2-2.3*y/(TY-.4))*math.sin(a)])
for y0 in(.8,7.,13.2,19.4):
    for k in range(4):
        a,b=math.radians(45+90*k),math.radians(135+90*k); L.tube([lg(a,y0),lg(b,min(y0+6.,TY-.5))],.05,'frot',seg=5,dens=3); L.tube([lg(b,y0),lg(a,min(y0+6.,TY-.5))],.05,'frot',seg=5,dens=3); L.tube([lg(a,y0+6.),lg(b,y0+6.)],.09,'frot',seg=6,dens=3)
L.tube([tuple(TC_),tuple(TC_+[0,TY,0])],.32,'frot',seg=10,dens=4,solid=True)
K.disc(tuple(TC_+[0,TY,0]),TR_,'steg',1,36,dens=8); K.disc(tuple(TC_+[0,TY-.35,0]),TR_,'brett',-1,36,dens=4); lathe(TC_,[(TR_,TY-.35),(TR_,TY)],'frot',T_,seg=36,parts=2,dens=6)
KW=3.8; lathe(TC_,[(KW,TY),(KW,TY+3.),(KW,TY+6.2)],'brettw',T_,seg=36,parts=4,dens=7)
for y in(.5,2.2,4.,5.7): lathe(TC_,[(KW+.03,TY+y-.07),(KW+.03,TY+y+.07)],'steel',T_,seg=36,parts=2,dens=5,solid=False)
TK=TY+6.2; lathe(TC_,[(KW+.5,TK-.1),(2.4,TK+1.2),(1.3,TK+1.75),(1.2,TK+1.8)],'wellblech',lambda p:(p[0]-TC_[0],3.,p[2]-TC_[2]),seg=36,parts=4,dens=8); lathe(TC_,[(KW,TK-.05),(KW+.5,TK-.1)],'schwarz',DN,seg=36,parts=2,dens=5); K.disc(tuple(TC_+[0,TK+1.8,0]),1.2,'steg',1,24,dens=9); TT=TK+1.8
G_=lambda a,y,r=TR_-.12:tuple(TC_+[r*math.cos(a),y,r*math.sin(a)])
# Geländer: Lücken im Westen (Rampe), Süden (Sprung) und Nordosten
for i,(g0,g1) in enumerate(((198,262),(278,345),(15,72),(108,163))): arc_=np.radians(np.linspace(g0,g1,9)); L.tube([G_(a,TY+.95) for a in arc_],.04,'gelb',seg=8,dens=7); L.rail('Turmgeländer',[G_(a,TY+.99) for a in arc_],'metal',group='Turmgeländer%d'%i); [L.tube([G_(a,TY),G_(a,TY+.95)],.022,'gelb',seg=5,dens=5) for a in arc_[::2]]
tramp('Dampfventil',tuple(TC_+[-.6,TY,5.2]),tuple(TC_+[-.2,TT,.3]),TT+3.,3.,'duese')
RTP=((22.6,RY,-35.),(46.9,TY,-35.)); K.ramp(*RTP,2.8,'steg',b=.3,und='brett',side='frot',th=.22,n=20,dens=9); ramprail(*RTP,2.8,.3,'Turmsteg',mat='gelb'); ty=lambda x:RY+(TY-RY)*(lambda t:t*.7+t*t*(3-2*t)*.3)((x-22.6)/24.3)
for x,y in((30.,RY),(37.,RY),(44.4,0.)): [L.box(x-.12,x+.12,y,ty(x)-.25,z-.12,z+.12,'frot',skip='tb',dens=4) for z in(-36.2,-33.8)]
# Aufzug außen an der Monsterhalle: Fundus, Hof, Dach
LFT=(44.25,-21.)
for x in(LFT[0]-1.35,LFT[0]+1.35):
    for z in(LFT[1]-1.35,LFT[1]+1.35): L.tube([(x,0,z),(x,RY+2.8,z)],.07,'frot',seg=6,dens=3,solid=True)
for y in np.arange(4.6,RY+3,4.): L.tube([(LFT[0]+1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]+1.35)],.05,'frot',seg=6,dens=3); L.tube([(LFT[0]-1.35,y,LFT[1]-1.35),(LFT[0]+1.35,y,LFT[1]-1.35)],.05,'frot',seg=6,dens=3)
K.slab(42.4,LFT[0]-1.27,-22.3,-19.7,RY,'tread','stahl',dens=9)
Zn('Dach')
# Kabelbrücke und Sprungkanten über der Gasse
K.slab(M1+.4,Q0-.4,-40.2,-37.3,RY,'tread','stahl',dens=9); [gelaender((M1+.6,z),(Q0-.6,z),RY,'Kabelbrücke') for z in(-40.1,-37.4)]
K.slab(M1+.4,-12.2,-30.4,-25.6,RY,'tread','stahl',dens=9); K.slab(-3.8,Q0-.4,-30.4,-25.6,RY,'tread','stahl',dens=9)
kicker((-15.4,RY,-28.),(1,0),3.0,4.2,.8,'plywood','planks'); kicker((-.6,RY,-28.),(-1,0),3.0,4.2,.8,'plywood','planks')
L.quarter((-52.9,RY,-41.),(-52.9,RY,-26.),(-1,0,0),2.4,2.5,.5,'concrete',name='Dach-Quarter',dmat='concrete',side_mat='concwall',dens=8.5); L.quarter((20.,RY,-46.9),(38.,RY,-46.9),(0,0,-1),2.4,2.5,.6,'concrete',name='Dach-Quarter',dmat='concrete',side_mat='concwall',dens=8.5)
def rand(h,nm):
    a0,a1,b0,b1=h[0]-.25,h[1]+.25,h[2]-.25,h[3]+.25
    for p,q in(((a0,b0),(a1,b0)),((a0,b1),(a1,b1)),((a0,b0),(a0,b1)),((a1,b0),(a1,b1))):
        x0,x1=sorted((p[0],q[0])); z0,z1=sorted((p[1],q[1])); L.box(x0-.25,x1+.25,RY,RY+.4,z0-.25,z1+.25,'stahl',skip='b',dens=7); L.rail(nm,[(p[0],RY+.42,p[1]),(q[0],RY+.42,q[1])],'ledge',group='%s%.0f%.0f'%(nm,p[0]+q[0],p[1]+q[1]))
rand(SKY,'Oberlicht'); rand(HATCH,'Raketenluke'); rand(COH,'Bahnluke')
# Riesenbuchstaben-Wand auf dem Dach
LOG=(-41.,-19.,-19.6,17.4,22.4); L.box(LOG[0],LOG[1],LOG[3],LOG[4],LOG[2]-.25,LOG[2]+.25,'schwarz',dens=6); [L.box(x-.12,x+.12,RY,LOG[3],LOG[2]-.12,LOG[2]+.12,'stahl',skip='tb',dens=5) for x in np.linspace(LOG[0]+.5,LOG[1]-.5,6)]; [L.beam((x,RY,LOG[2]-2.4),(x,LOG[3]+2.6,LOG[2]-.2),.1,.1,'stahl',dens=4) for x in np.linspace(LOG[0]+1.,LOG[1]-1.,5)]; L.rail('Studioschriftzug',[(LOG[0],LOG[4]+.03,LOG[2]),(LOG[1],LOG[4]+.03,LOG[2])],'ledge')
L.tube([(-45.,RY+.55,-22.6),(-45.,RY+.55,-33.),(-41.,RY+.55,-36.),(-28.,RY+.55,-36.)],.30,'alu',seg=14,dens=7,solid=True); L.rail('Lüftungsrohr',[(-45.,RY+.86,-22.8),(-45.,RY+.86,-33.),(-41.,RY+.86,-36.),(-28.2,RY+.86,-36.)],'metal')
for x0,z0 in((-34.,-28.),(26.,-26.),(0.,-46.6)): L.box(x0,x0+4.,RY,RY+.95,z0-1.1,z0+1.1,'alu',skip='b',dens=8); [L.rail('Klimakasten',[(x0,RY+.97,z),(x0+4.,RY+.97,z)],'ledge',group='Klimakasten%.0f%.0f'%(x0,z)) for z in(z0-1.1,z0+1.1)]
pult(18.,24.,-21.6,-20.8,RY,.5,'Scheinwerferkiste','schwarz','stahl')
# Seile: Lichterketten vom Turm
Zn('Turm')
def seil(nm,a,b,n=14,durch=.35):
    P=[(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t-durch*4*t*(1-t),a[2]+(b[2]-a[2])*t) for t in np.linspace(0,1,n)]; L.tube(P,.045,'schwarz',seg=6,dens=3); L.rail(nm,[(x,y+.045,z) for x,y,z in P],'metal'); return P
SE1=seil('Lichterkette zum Tor',G_(math.radians(100),TY+.98),(33.5,9.6,TZ_-.2),40,1.6); SE2=seil('Seil zum Hallendach',G_(math.radians(170),TY+.98,TR_-.1),(26.,RY+.95,-22.),18,.5); SE3=seil('Wäscheleine',(-16.,8.35,WNT+.1),(-26.,7.55,WSU-.1),12,.45); SE4=seil('Kabel zum Regieturm',(6.,RY+.5,HZ1+.2),(RTX-1.,RTY+.98,RTZ-2.5),16,.4)
BORD=[]
# Hof am Turm
Zn('Feld'); L.quarter((47.4,0,-47.6),(58.4,0,-47.6),(0,0,-1),2.8,2.9,.8,'concrete',name='Turmhof-Quarter',dmat='concrete',side_mat='concwall',back=True,dens=8.5)
