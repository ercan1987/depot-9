# ================= Kleiderschrank: offene Schiebetür, Kleiderwald innen, Koffer-Quarter und Hutschachtel-Bowl obenauf
Zn('Schrank'); wi=.8; SO=(25.4,43.); sm='schrankw'
wandl((WX0,WZ0),(WX1,WZ0),0,WY-.8,(0,-1),sm,[(SO[0]-WX0,SO[1]-WX0,.8,34.)],dens=3.6); K.wall((WX0,WZ0),(WX0,RZ),0,WY-.8,(-1,0),sm,dens=3.4)
L.box(SO[1],WX1-.4,1.,35.,WZ0-.7,WZ0,sm,skip='s',dens=3); L.tube([(45.,15.,WZ0-.9),(45.,21.,WZ0-.9)],.3,'gold',seg=8,dens=4,solid=True)   # aufgeschobenes Türblatt
K.slab(WX0-.6,WX1,WZ0-.9,RZ,WY,sm,sm,th=.9,edge=sm,dens=6,ud=2); kante((WX0-.6,WY,WZ0-.9),(53.8,WY,WZ0-.9),'Schrankkante',sm,.1); kante((58.2,WY,WZ0-.9),(WX1,WY,WZ0-.9),'Schrankkante',sm,.1); kante((WX0-.6,WY,WZ0-.9),(WX0-.6,WY,RZ),'Schrankkante',sm,.1)
ix0,ix1,iz0,iz1=WX0+wi,44.6,WZ0+wi,RZ-.4
K.floor(ix0,ix1,iz0,iz1,.8,'kiefer',dens=6,split=12); K.floor(ix0,ix1,iz0,iz1,34.6,'kiefer',up=False,dens=1.6); K.wall((ix0,iz0),(ix0,iz1),.8,34.6,(1,0),'kiefer',dens=2.4); K.wall((ix1,iz0),(ix1,iz1),.8,34.6,(-1,0),'kiefer',dens=2.4); K.wall((ix0,iz1),(ix1,iz1),.8,34.6,(0,-1),'kiefer',dens=2.4)
wandl((ix0,iz0),(ix1,iz0),.8,34.6,(0,1),'kiefer',[(SO[0]-ix0,SO[1]-ix0,.8,34.)],dens=2); 
for x,s in((SO[0],1),(SO[1],-1)): K.wall((x,WZ0),(x,iz0),.8,34.,(s,0),sm,dens=3)
K.floor(SO[0],SO[1],WZ0,iz0,.8,sm,dens=4); K.q((SO[0],0,WZ0-2.2),(SO[1],0,WZ0-2.2),(SO[1],.8,WZ0),(SO[0],.8,WZ0),(0,1,-.3),'lineal',dens=7,surf='ramp_wood')
for x,s in((SO[0],-1),(SO[1],1)): L.patch(orient([[(x,0,WZ0-2.2),(x,.0,WZ0-2.2)],[(x,0,WZ0),(x,.8,WZ0)]],lambda p:(s,0,0)),'lineal',dens=5)
# Kleiderstange und hängende Kleider: Gassen zum Durchfahren
L.tube([(ix0,30.,42.),(ix1,30.,42.)],.45,'stahl',seg=10,dens=3,solid=True)
def kleid(x,z0,z1,y0,mat,w=.55,sg=1):
    n=15; Z=np.linspace(z0,z1,n); P=lambda y,k,s:[(x+s*w/2+.32*math.sin(z*1.9+k)*(1. if y<20 else .4),y,z) for z in Z]
    for s in(-1,1): L.patch(orient([P(y,k,s) for y,k in((y0,.0),(y0+5.,.3),(y0+13.,.6),(28.4,.9))],lambda p:(s,0,0)),mat,dens=3,surf='asphalt')
    L.patch(orient([P(y0,0,-1),P(y0,0,1)],lambda p:(0,-1,0)),mat,dens=2); [L.patch(orient([[(x-w/2,y,z),(x+w/2,y,z)] for y in(y0,28.4)],lambda p:(0,0,s)),mat,dens=2) for z,s in((z0,-1),(z1,1))]
    L.tube([(x,28.4,42.),(x,30.6,42.)],.12,'stahl',seg=6,dens=2)
for x,a,b,y,m in((28.6,36.,48.,1.6,'rot'),(31.8,37.,47.,5.6,'gelb'),(35.0,36.,48.,2.2,'gruen'),(38.2,37.,47.,5.2,'lila'),(41.6,36.4,47.6,1.6,'tuerk')): kleid(x,a,b,y,m)
klotz(39.4,43.8,49.4,53.,.8,2.6,'pappe','Schuhkarton'); klotz(26.,29.4,50.,53.,.8,1.4,'pappe','Schuhkarton')
# Obenauf: Koffer-Quarter vor der Wand, Bowl in Hutschachteln
L.quarter((26.,WY,49.6),(44.,WY,49.6),(0,0,1),2.8,2.5,1.4,'lila',name='Koffer-Quarter',dmat='pappe',side_mat='pappe',dens=9,cop='gold')
HA=(46.6,63.4,33.4,50.2); hh_=2.5; hw=(52.2,57.8,39.,44.6); heh=2.6*math.sin(math.acos(1-(hh_-.1)/2.6)); HAO=(hw[0]-heh,hw[1]+heh,hw[2]-heh,hw[3]+heh)
K.floor(*HA,WY+hh_,'pappe',[HAO],dens=6.4,split=11); wanne(*hw,WY+.1,2.6,hh_-.1,'gelb','Hutschachtel-Bowl',dens=9,fuell='pappe',fmat='rot',cop='rot')
for a,b,n in(((HA[0],HA[2]),(HA[1],HA[2]),(0,-1)),((HA[0],HA[3]),(HA[1],HA[3]),(0,1)),((HA[0],HA[2]),(HA[0],HA[3]),(-1,0)),((HA[1],HA[2]),(HA[1],HA[3]),(1,0))): wandl(a,b,WY,WY+hh_,n,'pappe',[(5.4,11.4,0,99)] if n==(-1,0) else [],dens=5); kante((a[0],WY+hh_,a[1]),(b[0],WY+hh_,b[1]),'Hutschachtelkante','rot',.08) if n!=(-1,0) else None
K.ramp((39.6,WY,41.8),(46.6,WY+hh_,41.8),6.,'rot',b=.5,base=WY,side='pappe',dens=9); [kante((HA[0],WY+hh_,a),(HA[0],WY+hh_,b),'Hutschachtelkante','rot',.08) for a,b in((HA[2],38.6),(45.,HA[3]))]
deckk(54.,58.,LH[3],WZ0-.9,WY,'rot','rot',th=.4); gel((54.1,LH[3]),(54.1,WZ0-.9),WY,'Aufzugsteg','gelb'); gel((57.9,LH[3]),(57.9,WZ0-.9),WY,'Aufzugsteg','gelb')
