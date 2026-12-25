# ================= Puppenhaus: zwei Etagen, Dachboden, Balkon, Satteldach; nach Süden offen
Zn('Puppen'); P1,P2,PF=7.,14.,20.6; pt=.45; xm=-4.; zb=PZ0
TRL=((-20.4,0,-40.),(-6.,P1,-40.)); TRR=((-2.4,P1,-40.),(12.,P2,-40.)); LL=(-14.4,-5.6,-41.55,-38.4); LR=(3.4,12.4,-41.55,-38.4)
def pwand(p,q_,y0,y1,n,mat,hs=()):   # doppelseitige dünne Wand
    p=np.array(p,float);q_=np.array(q_,float); m=np.array(n,float)*pt; wandl(p,q_,y0,y1,n,mat,hs,dens=5); wandl(p-m,q_-m,y0,y1,(-n[0],-n[1]),'weiss' if mat!='weiss' else 'lila',hs,dens=4)
for y0,y1,ma,mb in((0,P1-.4,'gelb','tuerk'),(P1,P2-.4,'lila','gruen')):
    wandl((PX0,zb),(xm-.2,zb),y0,y1,(0,1),ma,[(6.,9.,y0+1.6,y0+4.6)],dens=5); wandl((xm+.2,zb),(PX1,zb),y0,y1,(0,1),mb,[(5.,8.,y0+1.6,y0+4.6)],dens=5)
    K.wall((PX0,zb),(PX0,PZ1),y0,y1,(1,0),ma,dens=5); wandl((PX1,zb),(PX1,PZ1),y0,y1,(-1,0),mb,dens=5)
    for x,n,m in((xm-.2,-1,ma),(xm+.2,1,mb)): wandl((x,zb),(x,PZ1),y0,y1,(n,0),m,[(.4,3.8,y0,y0+4.4),(8.4,12.4,y0,y0+4.4)],dens=5)
    for z,a,b in((-41.6+.0,0,0),(-38.2,0,0),(-33.6,0,0),(-29.6,0,0)): pass
    for a,b in((-41.6,-38.2),(-33.6,-29.6)): K.floor(xm-.2,xm+.2,a,b,y0+4.4,'weiss',up=False,dens=4); [K.wall((xm-.2,z),(xm+.2,z),y0,y0+4.4,(0,s),'weiss',dens=4) for z,s in((a,1),(b,-1))]
    K.wall((xm-.2,PZ1),(xm+.2,PZ1),y0,y1,(0,1),'weiss',dens=4)
    for x0 in(PX0+6.,xm+.2+5.):   # Fensterlöcher in der Rückwand
        for x,s in((x0,1),(x0+3.,-1)): K.wall((x,zb-pt),(x,zb),y0+1.6,y0+4.6,(s,0),'weiss',dens=4)
        K.floor(x0,x0+3.,zb-pt,zb,y0+1.6,'weiss',dens=4); K.floor(x0,x0+3.,zb-pt,zb,y0+4.6,'weiss',up=False,dens=4); L.box(x0+1.4,x0+1.6,y0+1.6,y0+4.6,zb-.35,zb-.2,'weiss',skip='tb',dens=4)
wandl((PX0-pt,zb-pt),(PX1+pt,zb-pt),0,P2,(0,-1),'weiss',[(6.+pt,9.+pt,1.6,4.6),(xm+5.2-PX0+pt,xm+8.2-PX0+pt,1.6,4.6),(6.+pt,9.+pt,P1+1.6,P1+4.6),(xm+5.2-PX0+pt,xm+8.2-PX0+pt,P1+1.6,P1+4.6)],dens=3.5)
K.wall((PX0-pt,zb-pt),(PX0-pt,PZ1),0,P2,(-1,0),'weiss',dens=3.5); K.wall((PX1+pt,zb-pt),(PX1+pt,PZ1),0,P2,(1,0),'weiss',dens=3.5)
for x0,x1 in((PX0-pt,PX0),(PX1,PX1+pt)): K.wall((x0,PZ1),(x1,PZ1),0,P2,(0,1),'weiss',dens=4)
K.slab(PX0,PX1,zb,PZ1,P1,'diele','weiss',th=.4,hs=[LL],edge='weiss',dens=8,ud=4); K.slab(PX0-pt,PX1+pt,zb-pt,PZ1,P2,'diele','weiss',th=.4,hs=[LR],edge='weiss',dens=8,ud=4)
auf(*TRL,2.9,'Puppentreppe','klw',0,(1,),.5,'weiss'); auf(*TRR,2.9,'Puppentreppe','klw',P1,(1,),.5,'weiss')
gel((-14.4,-38.3),(-5.8,-38.3),P1,'Puppengeländer','weiss'); gel((3.4,-38.3),(12.2,-38.3),P2,'Puppengeländer','weiss')
kante((PX0,P1,PZ1),(PX1,P1,PZ1),'Puppenhauskante','rot',.06); kante((PX0,P2,PZ1),(PX1,P2,PZ1),'Puppenhauskante','rot',.06)
# Satteldach: First entlang x, Traufe Nord und Süd
zf=(PZ0+PZ1)/2; zn_,zs_=PZ0-1.4,PZ1+1.4; dx0,dx1=PX0-1.2,PX1+.2; ye=P2-.2; GAU=(-9.,-1.)   # Gaube: Loch in der Südseite
sl=(PF-ye)/(zs_-zf); yd=lambda z:PF-sl*abs(z-zf)
def dachs(x0,x1,z0,z1,s): P=[[(x,yd(z),z) for x in np.linspace(x0,x1,max(2,int((x1-x0)/6)+1))] for z in(z0,z1)]; L.patch(orient(P,lambda p:(0,1,s)),'nopr',dens=7,surf='ramp_wood'); L.patch(orient([[(a,b-.35,c) for a,b,c in r] for r in P],lambda p:(0,-1,-s)),'klw',dens=4)
zg=zf+2.6; dachs(dx0,dx1,zn_,zf,-1); dachs(dx0,GAU[0],zf,zs_,1); dachs(GAU[1],dx1,zf,zs_,1); dachs(GAU[0],GAU[1],zf,zg,1)
for x,s in((GAU[0],1),(GAU[1],-1)): L.patch(orient([[(x,yd(z)-.35,z),(x,yd(z),z)] for z in(zg,zs_)],lambda p:(s,0,0)),'weiss',dens=5)
for x,s in((dx0,-1),(dx1,1)): L.patch(orient([[(x,yd(z)-.35,z),(x,yd(z),z)] for z in(zn_,zf,zs_)],lambda p:(s,0,0)),'weiss',dens=5)
for z,s in((zn_,-1),(zs_,1)):
    for a,b in(((dx0,dx1),) if s<0 else ((dx0,GAU[0]),(GAU[1],dx1))): K.q((a,ye-.35,z),(b,ye-.35,z),(b,ye,z),(a,ye,z),(0,0,s),'weiss',dens=5); kante((a,ye,z),(b,ye,z),'Dachrinne','weiss',.08)
K.q((GAU[0],yd(zg)-.35,zg),(GAU[1],yd(zg)-.35,zg),(GAU[1],yd(zg),zg),(GAU[0],yd(zg),zg),(0,0,1),'weiss',dens=5)
kante((dx0,PF,zf),(dx1,PF,zf),'Puppenhausfirst','gelb',.09)
L.patch(orient([[(PX0,P2,zb),(PX0,yd(zb)-.35,zb)],[(PX0,P2,zf),(PX0,PF-.35,zf)],[(PX0,P2,PZ1),(PX0,yd(PZ1)-.35,PZ1)]],lambda p:(1,0,0)),'gruen',dens=4); L.patch(orient([[(PX0-pt,P2,zb),(PX0-pt,yd(zb)-.35,zb)],[(PX0-pt,P2,zf),(PX0-pt,PF-.35,zf)],[(PX0-pt,P2,PZ1),(PX0-pt,yd(PZ1)-.35,PZ1)]],lambda p:(-1,0,0)),'weiss',dens=4)
KAMI=(-17.,-38.6); klotz(KAMI[0]-1.1,KAMI[0]+1.1,KAMI[1]-1.1,KAMI[1]+1.1,yd(KAMI[1]-1.2)-.6,21.4-yd(KAMI[1]-1.2),'klr','Schornstein')
# Balkon im Osten und Brettrampe zur Fensterbank
deckk(PX1+pt,19.8,-42.4,PZ1,P2,'klw','weiss',th=.4); [L.tube([(x,0,z),(x,P2-.4,z)],.22,'weiss',seg=8,dens=4,solid=True) for x,z in((19.3,-28.6),(19.3,-41.8))]
gel((19.7,-42.4),(19.7,PZ1),P2,'Balkongeländer','weiss'); gel((PX1+pt,PZ1-.1),(19.7,PZ1-.1),P2,'Balkongeländer','weiss')
auf((17.2,P2,-30.6),(17.2,SY,FZ0),3.4,'Eisstiel','klw',P2 if False else None,(),.5,'klw','klw')
L.quarter((-18.9,0,-37.2),(-18.9,0,-29.2),(-1,0,0),2.6,2.2,.35,'tuerk',name='Wohnzimmer-Quarter',dmat='klw',side_mat='weiss',dens=9,cop='gelb')
