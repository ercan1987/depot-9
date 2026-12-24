# ================= Funpark auf der Piste: Rails, Boxen, Kicker, eingeschneiter Skibus, Baumstämme, Regenbogenrail; Big Air über die Alm
Zn('Park'); PUT=lambda x,z,o=0.:(x,hh(x,z)+o,z)
def hangrail(x,z0,z1,h,nm,bogen=0.,mat='frot',r=.05,n=None,dx=0.,ein=1.4):
    n=n or max(4,int(abs(z1-z0)/1.6)); T=np.linspace(0,1,n+1); P=[(x+dx*t,hh(x+dx*t,z0+(z1-z0)*t)+h*min(1.,t*(z1-z0)/ein+.25)+bogen*4*t*(1-t),z0+(z1-z0)*t) for t in T]; handrail(P,nm,[(P[i],hh(P[i][0],P[i][2])-.2) for i in range(1,n+1,2)],r=r,mat=mat); return P
def hangbox(x0,x1,z0,z1,h,nm,mat='fblau',top='frot'):
    Z=np.linspace(z0,z1,max(3,int((z1-z0)/1.2))); y=np.array([hh((x0+x1)/2,z) for z in Z]); y=np.interp(Z,[Z[0],Z[-1]],[y[0],y[-1]])+h; g=[min(hh(x0,z),hh(x1,z))-.3 for z in Z]
    L.patch(orient([[(x0,a,z),(x1,a,z)] for a,z in zip(y,Z)],UP),top,dens=9,surf='metal')
    for x,s in((x0,-1),(x1,1)): L.patch(orient([[(x,b,z),(x,a,z)] for a,b,z in zip(y,g,Z)],lambda p:(s,0,0)),mat,dens=7); L.rail(nm,[(x,a+.03,z) for a,z in zip(y,Z)],'ledge',group=nm+'%.0f%+d'%(x0,s)); L.tube([(x,a,z) for a,z in zip(y,Z)],.03,'stahl',seg=6,dens=5)
    for k,n in((0,-1),(-1,1)): K.q((x0,g[k],Z[k]),(x1,g[k],Z[k]),(x1,y[k],Z[k]),(x0,y[k],Z[k]),(0,0,n),mat,dens=6)
def schneekicker(x,z,w,ln,h,nm='',c=.55,mat='schnee'):
    """Schneeschanze: Fuß bei z, Kante bei z+ln, h über dem Gelände an der Kante; seitlich und vorn auslaufend"""
    T=np.linspace(0,1,14); g0,g1=hh(x,z),hh(x,z+ln); y=[g0+(g1+h-g0)*t+h*c*(t*t-t) for t in T]; f=.55
    L.patch(orient([[(x+q*w/2,yy+.02,z+ln*t) for q in(-1,0,1)] for t,yy in zip(T,y)],UP),mat,dens=8,surf='snow')
    for s in(-1,1): L.patch(orient([[(x+s*w/2,yy+.02,z+ln*t),(x+s*(w/2+max(yy-hh(x+s*w/2,z+ln*t),0)*f+.05),hh(x+s*(w/2+max(yy-hh(x+s*w/2,z+ln*t),0)*f+.05),z+ln*t)-.05,z+ln*t)] for t,yy in zip(T,y)],lambda p:(s,.6,0)),mat,dens=6,surf='snow')
    yk=y[-1]+.02; e=(yk-g1)*f*.5; Q=[]
    for q in np.linspace(-1,1,7): xx_=x+q*(w/2+(abs(q)>.99)*(yk-hh(x+q*w/2,z+ln))*f*1.); Q.append([(x+q*w/2,yk,z+ln),(xx_,hh(xx_,z+ln+e)-.1,z+ln+e)])
    L.patch(orient(Q,lambda p:(0,.4,1)),'schneeb',dens=6,surf='snow')
    for s in(-1,1):
        xo=x+s*w/2; dy=max(yk-hh(xo,z+ln),0)*f+.05; a=(xo,yk,z+ln); b=(xo+s*dy,hh(xo+s*dy,z+ln)-.05,z+ln); xf=xo+s*(yk-hh(xo,z+ln))*f; c_=(xf,hh(xf,z+ln+e)-.1,z+ln+e); K.q(a,b,c_,c_,(s,.6,1),'schneeb',dens=6,surf='snow')
    L.beam((x-w/2,yk+.02,z+ln),(x+w/2,yk+.02,z+ln),.18,.03,'fblau' if mat=='schnee' else 'gelb',dens=6,solid=False); return yk
hangrail(-4.,-57.,-44.,.55,'Park-Rail'); hangbox(3.6,4.9,-55.,-46.,.45,'Park-Box'); hangrail(9.,-56.,-46.,.5,'Kinked Rail',dx=1.6,mat='gelb')
KS=[schneekicker(-17.,-40.,4.,4.6,1.5),schneekicker(-6.,-41.,4.6,5.6,2.3),schneekicker(6.,-42.,5.2,6.6,3.1)]
RB=hangrail(-17.,-24.,-12.,.5,'Regenbogenrail',bogen=1.7,mat='frot',r=.06,n=12)
# Baumstamm und Holzstapel
P=[PUT(-7.6,-23.,.7),PUT(-7.6,-13.,.75)]; L.tube([P[0],P[1]],.36,'brett',seg=12,dens=7,solid=True); L.rail('Baumstamm',[tuple(np.array(p)+[0,.38,0]) for p in P],'wood'); [K.disc(P[i],.36,'planks',s,12,axis='z',dens=6) for i,s in((0,-1),(1,1))]
for p in P: L.box(p[0]-.6,p[0]+.6,hh(p[0],p[2])-.2,p[1]-.3,p[2]-.15+(1 if p is P[0] else -1),p[2]+.15+(1 if p is P[0] else -1),'brett',skip='b',dens=6)
# Eingeschneiter Skibus quer zum Hang, hangseitig zugeschneit
BUS=(1.,13.,-17.6,-14.9); by1=hh(7.,-17.6)+2.5; by0=hh(7.,-14.9)-.4; bh=by1+.0
L.box(BUS[0],BUS[1],by0,bh,BUS[2],BUS[3],'frot',skip='bt',dens=7); K.floor(BUS[0],BUS[1],BUS[2],BUS[3],bh,'alu',dens=9)
L.box(BUS[0]+.4,BUS[1]-.4,bh-1.25,bh-.45,BUS[3]-.01,BUS[3]+.02,'schwarz',skip='tbwe',dens=5,solid=False); [L.box(x-.05,x+.05,bh-1.3,bh-.4,BUS[3]-.01,BUS[3]+.035,'frot',skip='tb',dens=4,solid=False) for x in np.linspace(BUS[0]+.5,BUS[1]-.5,8)]
for x,s in((BUS[0],-1),(BUS[1],1)): K.q((x+s*.02,bh-1.5,BUS[2]+.3),(x+s*.02,bh-1.5,BUS[3]-.3),(x+s*.02,bh-.4,BUS[3]-.3),(x+s*.02,bh-.4,BUS[2]+.3),(s,0,0),'schwarz',dens=5,solid=False)
[L.rail('Skibus',[(BUS[0]+.1,bh+.03,z),(BUS[1]-.1,bh+.03,z)],'ledge',group='Skibus%.0f'%(z*10)) for z in BUS[2:]]
T=np.linspace(0,1,9); L.patch(orient([[(x,(1-t*t*(3-2*t))*hh(x,-24.5)+t*t*(3-2*t)*(bh+.02) if t<1 else bh+.02,-24.5+t*(BUS[2]+24.5)) for x in np.linspace(BUS[0]+.6,BUS[1]-.6,5)] for t in T],UP),'schnee',dens=8,surf='snow')
for x,s in((BUS[0]+.6,-1),(BUS[1]-.6,1)):
    yk=lambda t:(1-t*t*(3-2*t))*hh(x,-24.5)+t*t*(3-2*t)*(bh+.02); L.patch(orient([[(x,yk(t),-24.5+t*(BUS[2]+24.5)),(x+s*max(yk(t)-hh(x,-24.5+t*(BUS[2]+24.5)),0)*.8,hh(x+s*max(yk(t)-hh(x,-24.5+t*(BUS[2]+24.5)),0)*.8,-24.5+t*(BUS[2]+24.5))-.05,-24.5+t*(BUS[2]+24.5))] for t in T],lambda p:(s,.7,0)),'schnee',dens=6,surf='snow')
# Schneewand zum Wallride und Tonnen
hangrail(-21.4,-37.,-26.,.5,'Buckel-Rail',bogen=.5,mat='gelb',r=.05)
# Big Air: Anlauf vom Gletscher, Schanze über die Sonnenterrasse
BA=-12.; YK=schneekicker(BA,-97.5,7.,11.5,4.6,'Big Air',1.35); BAZ=-86.; print('Big Air Kante',YK,'über Terrasse',YK-24.)
