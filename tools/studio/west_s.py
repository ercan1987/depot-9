# ================= Westernstadt „Staubloch“ und Canyonrutsche
Zn('West')
WLX=-50.; WW=7.; K.ramp((WLX,RY,HZ1),(WLX,0,6.5),WW,'fels',b=.62,side='brett',th=.4,n=36,dens=8.5,surf='concrete')
wt=lambda z:RY*(1-((z-HZ1)/24.5*(1-.62)+(lambda t:t*t*(3-2*t))((z-HZ1)/24.5)*.62)); Z_=np.linspace(HZ1,6.5,37)
L.patch(orient([[(WLX+s*WW/2,wt(z)-.4,z) for s in(-1,1)] for z in Z_],DN),'brett',dens=4)
for s in(-1,1):   # Felswände als Rinne, oben Kante
    r2=np.random.default_rng(5+s); h_=.9+.5*r2.random(37); h_=np.convolve(np.pad(h_,2,'edge'),np.ones(5)/5,'valid'); h_[:2]=.9; h_[-3:]=[.7,.45,.25]; xi=WLX+s*(WW/2-.05); xo=WLX+s*(WW/2+.9)
    L.patch(orient([[(xi-s*.9,wt(z)+.01,z),(xi-s*.42,wt(z)+h*.22,z),(xi-s*.1,wt(z)+h*.62,z),(xi,wt(z)+h,z)] for z,h in zip(Z_,h_)],lambda p:(-s,1,0)),'fels',dens=9,surf='ramp_concrete'); L.patch(orient([[(xi,wt(z)+h,z),(xo-s*.25,wt(z)+h-.15,z)] for z,h in zip(Z_,h_)],UP),'fels',dens=8); L.patch(orient([[(xo-s*.25,wt(z)+h-.15,z),(xo,wt(z)*.55,z),(xo+s*.25,0,z)] for z,h in zip(Z_,h_)],lambda p:(s,.2,0)),'fels',dens=6)
    L.rail('Canyonkante',[(xi+s*.02,wt(z)+h+.03,z) for z,h in zip(Z_[1:-2],h_[1:-2])],'ledge',group='Canyonkante%+d'%s)
L.patch(orient([[(WLX-WW/2-.9,wt(z)-.4,HZ1+.45),(WLX+WW/2+.9,wt(z)-.4,HZ1+.45)] for z in(HZ1,)]*2,UP),'fels') if False else None
WN,WNT=-7.,2.; WSU,WSB=18.,28.; VY=3.3; HN=6.6
def fassade(x0,x1,z,s,h,mat,tuer=None,dick=.22,y0=0.):   # Scheinfassade mit Brettern, s = Richtung zur Straße
    hs=[(tuer[0]-x0,tuer[1]-x0,0,tuer[2])] if tuer else []; zz=z+s*dick
    wandl((x0,zz),(x1,zz),y0,h,(0,s),mat,hs,dens=8); wandl((x0,z),(x1,z),y0,h,(0,-s),'sperr',hs,dens=5)
    for x,n in((x0,-1),(x1,1)): K.wall((x,z),(x,zz),y0,h,(n,0),mat,dens=6)
    L.beam((x0-.15,h+.06,(z+zz)/2),(x1+.15,h+.06,(z+zz)/2),.42,.14,'planks',dens=7,caps=True); L.rail('Scheinfassade',[(x0,h+.15,(z+zz)/2),(x1,h+.15,(z+zz)/2)],'ledge',group='Scheinfassade%.0f%.0f'%(x0,z))
    if tuer:
        for x,n in((tuer[0],1),(tuer[1],-1)): K.wall((x,z),(x,zz),0,tuer[2],(n,0),'planks',dens=6)
        K.floor(tuer[0],tuer[1],*sorted((z,zz)),tuer[2],'planks',up=False,dens=5)
def vordach(x0,x1,z,s,y=VY,t=2.4):   # Veranda: Bohlen, Pfosten, Dach mit Kante zur Straße
    a,b=sorted((z,z+s*t)); L.box(x0,x1,0,.16,a,b,'planks',skip='b',dens=9); K.slab(x0,x1,a,b,y,'planks','brett',th=.14,edge='brett',dens=9); n=max(2,round((x1-x0)/2.8)); zz=z+s*(t-.12)
    for i in range(n+1): x=x0+.15+(x1-x0-.3)*i/n; L.box(x-.09,x+.09,.16,y-.14,zz-.09,zz+.09,'brett',skip='tb',dens=5)
    L.beam((x0,y+.02,z+s*t),(x1,y+.02,z+s*t),.08,.08,'steel',dens=6,solid=False); L.rail('Vordachkante',[(x0+.1,y+.07,z+s*t),(x1-.1,y+.07,z+s*t)],'ledge',group='Vordach%.0f%.0f'%(x0,z)); L.rail('Veranda',[(x0,.18,z+s*t),(x1,.18,z+s*t)],'ledge',group='Veranda%.0f%.0f'%(x0,z))
def bau(x0,x1,z0,z1,h,mat,dach='planks',seiten='nswe',nm='Westerndach'):
    for k,a,b,n in(('n',(x0,z0),(x1,z0),(0,-1)),('s',(x0,z1),(x1,z1),(0,1)),('w',(x0,z0),(x0,z1),(-1,0)),('e',(x1,z0),(x1,z1),(1,0))):
        if k in seiten: K.wall(a,b,0,h,n,mat,dens=7)
    K.floor(x0,x1,z0,z1,h,dach,dens=8)
# Nordseite: Saloon (Durchfahrt), Bank (Fassade fällt im Spiel), Gefängnis
SAL=(-42.,-32.); BNK=(-30.,-22.); JAIL=(-20.,-13.)
x0,x1=SAL; wandl((x0,WN),(x1,WN),0,HN,(0,-1),'brettr',[(3.4,7.4,0,3.4)],dens=7); 
for x,n in((x0,-1),(x1,1)): K.wall((x,WN),(x,WNT),0,HN,(n,0),'brettr',dens=7); K.wall((x-n*.2,WN+.2),(x-n*.2,WNT),0,HN-.3,(-n,0),'brettg',dens=6)
wandl((x0+.2,WN+.2),(x1-.2,WN+.2),0,HN-.3,(0,1),'brettg',[(3.2,7.2,0,3.4)],dens=6); K.floor(x0+.2,x1-.2,WN+.2,WNT,HN-.3,'brett',up=False,dens=5); K.floor(x0,x1,WN,WNT,HN,'planks',dens=8); K.floor(x0,x1,WN,WNT,.02,'planks',dens=9)
for x,n in((x0+3.4,1),(x0+7.4,-1)): K.wall((x,WN),(x,WN+.2),0,3.4,(n,0),'planks',dens=6)
K.floor(x0+3.4,x0+7.4,WN,WN+.2,3.4,'planks',up=False,dens=5)
fassade(x0,x1,WNT,1,9.,'brettr',(x0+3.,x0+7.8,3.1)); vordach(x0,x1,WNT+.22,1)
pult(x0+1.2,x0+2.1,-5.6,.6,.02,1.05,'Tresen','brett','planks',ax='z'); pult(x1-2.6,x1-1.4,-4.,-1.,.02,.75,'Pokertisch','brettg','samt',ax='z')
x0,x1=BNK; bau(x0,x1,WN,WNT-.6,HN,'backstein'); 
fassade(*JAIL,WNT,1,8.2,'brettw'); bau(*JAIL,WN,WNT,5.4,'brettw',seiten='nwe'); vordach(*JAIL,WNT+.22,1)
K.box if False else None
# Südseite: Scheune mit Halfpipe, Kaufladen, Hotel
x0,x1,z0,z1=-45.,-32.,18.,28.; SMX=(x0+x1)/2; EH,FH=7.8,11.
for z,s in((z0,-1),(z1,1)):
    for o,n,m in((0.,s,'brettr'),(-s*.2,-s,'brett')): wandl((x0,z+o),(x1,z+o),0,EH,(0,n),m,[(3.3,9.7,0,5.6)],dens=7); L.patch(orient([[(x0+(x1-x0)*t,EH,z+o),(x0+(x1-x0)*t,EH+(FH-EH)*(1-abs(2*t-1))+.001,z+o)] for t in(0,.25,.5,.75,1)],lambda p:(0,0,n)),m,dens=6)
    for x,n in((x0+3.3,1),(x0+9.7,-1)): K.wall((x,z-s*.2),(x,z),0,5.6,(n,0),'weissm',dens=6)
    K.floor(x0+3.3,x0+9.7,*sorted((z-s*.2,z)),5.6,'weissm',up=False,dens=5)
for x,n in((x0,-1),(x1,1)): K.wall((x,z0),(x,z1),0,EH,(n,0),'brettr',dens=7); K.wall((x-n*.2,z0+.2),(x-n*.2,z1-.2),0,EH,(-n,0),'brett',dens=6)
for s in(-1,1):
    e=SMX+s*(x1-x0)/2; g=.6; P=[(SMX,FH),(e+s*g,EH-(FH-EH)/((x1-x0)/2)*g)]
    K.q((P[0][0],P[0][1]+.14,z0-.5),(P[0][0],P[0][1]+.14,z1+.5),(P[1][0],P[1][1]+.14,z1+.5),(P[1][0],P[1][1]+.14,z0-.5),(s*.4,1,0),'wellblech',dens=8,surf='metal'); K.q((P[0][0],P[0][1],z0-.5),(P[0][0],P[0][1],z1+.5),(P[1][0],P[1][1],z1+.5),(P[1][0],P[1][1],z0-.5),(-s*.4,-1,0),'brett',dens=5)
    L.beam((P[1][0],P[1][1]+.08,z0-.5),(P[1][0],P[1][1]+.08,z1+.5),.1,.18,'weissm',dens=6); L.rail('Scheunentraufe',[(P[1][0],P[1][1]+.19,z0-.3),(P[1][0],P[1][1]+.19,z1+.3)],'ledge',group='Scheunentraufe%+d'%s)
    L.quarter((SMX+s*2.3,0,19.6),(SMX+s*2.3,0,26.6),(s,0,0),2.5,2.6,1.3,'plywood',name='Scheunen-Halfpipe',dmat='planks',side_mat='planks',dens=11)
L.box(SMX-.12,SMX+.12,FH+.1,FH+.3,z0-.5,z1+.5,'weissm',skip='b',dens=6); L.rail('Scheunenfirst',[(SMX,FH+.33,z0-.3),(SMX,FH+.33,z1+.3)],'ledge')
L.flat(SMX-2.3,SMX+2.3,18.2,27.8,.014,'planks',dens=10,solid=False)
LAD=(-30.,-22.); HOT=(-20.,-13.)
fassade(*LAD,WSU,-1,7.4,'brettb'); bau(*LAD,WSU,WSB,5.4,'brettb',seiten='swe'); vordach(*LAD,WSU-.22,-1)
fassade(*HOT,WSU,-1,9.,'brettw'); bau(*HOT,WSU,WSB,HN,'brettw',seiten='swe'); vordach(*HOT,WSU-.22,-1)
# Aufgänge: Ostende auf die Vordächer, Rückseite auf die Dächer, Bohlen dazwischen
K.ramp((-4.6,0,3.42),(-13.,VY,3.42),2.2,'planks',b=.35,und='brett',side='brett',th=.18,dens=10); K.ramp((-4.6,0,16.58),(-13.,VY,16.58),2.2,'planks',b=.35,und='brett',side='brett',th=.18,dens=10)
K.ramp((-3.6,0,-8.5),(-20.4,HN,-8.5),2.4,'planks',b=.3,und='brett',side='brett',th=.2,dens=9); K.slab(-26.,-20.4,-9.7,WN,HN,'planks','brett',dens=9); ramprail((-3.6,0,-8.5),(-20.4,HN,-8.5),2.4,.3,'Westernaufgang',mat='brett',s_=(1,)); [L.box(x-.1,x+.1,0,HN-.2,-9.6,-9.4,'brett',skip='tb',dens=4) for x in(-25.8,-20.6)]
def bohle(a,b,y0,y1,z,w=1.6): L.patch(orient([[(a,y0+.03,z-w/2),(a,y0+.03,z+w/2)],[(b,y1+.03,z-w/2),(b,y1+.03,z+w/2)]],UP),'planks',dens=10); L.patch(orient([[(a,y0-.07,z-w/2),(a,y0-.07,z+w/2)],[(b,y1-.07,z-w/2),(b,y1-.07,z+w/2)]],DN),'brett',dens=5); [L.patch(orient([[(a,y0-.07,z+s*w/2),(a,y0+.03,z+s*w/2)],[(b,y1-.07,z+s*w/2),(b,y1+.03,z+s*w/2)]],lambda p:(0,0,s)),'brett',dens=5) for s in(-1,1)]
bohle(-32.4,-29.6,HN,HN,-3.); bohle(-22.4,-19.6,HN,5.4,-3.); bohle(-22.4,-19.6,5.4,HN,23.)
# vom Hoteldach über die Straße: Wäscheleine
# Bahnhof der Studiobahn
STA=(-57.2,-53.6,14.,34.); L.box(STA[0],STA[1],0,.95,STA[2],STA[3],'brett',skip='b',top='planks',dens=9); L.rail('Bahnsteigkante',[(STA[1],.98,STA[2]+.3),(STA[1],.98,STA[3]-.3)],'ledge',group='BahnsteigO'); L.rail('Bahnsteigkante',[(STA[0],.98,STA[2]+.3),(STA[0],.98,STA[3]-.3)],'ledge',group='BahnsteigW')
K.ramp((-55.4,0,41.4),(-55.4,.95,34.),3.2,'planks',b=.2,base=0,side='brett',dens=10); K.ramp((-50.6,0,24.),(STA[1],.95,24.),4.,'planks',b=.2,base=0,side='brett',dens=10)
K.slab(-57.,-53.4,18.,30.,4.6,'wellblech','brett',th=.16,edge='brettr',dens=8); [L.box(x-.1,x+.1,.95,4.44,z-.1,z+.1,'brettr',skip='tb',dens=5) for x in(-56.6,-53.8) for z in(18.4,24.,29.6)]; L.rail('Bahnhofsdach',[(-53.4,4.66,18.2),(-53.4,4.66,29.8)],'ledge')
# Requisiten der Straße: Tränke, Galgen für Schilder, Heuwagen als Auflage der Bankfassade
pult(-41.,-37.,14.3,14.9,0,.6,'Pferdetränke','brett','steel'); pult(-19.,-15.,5.6,6.2,0,.6,'Pferdetränke','brett','steel')
handrail([(-29.6,.95,15.),(-24.,.95,15.)],'Anbindebalken',[((-29.2,.95,15.),0),((-26.8,.95,15.),0),((-24.4,.95,15.),0)],r=.06,mat='brett')
HWA=(-29.4,-22.6,11.7,13.3); L.box(HWA[0],HWA[1],.75,1.75,HWA[2],HWA[3],'brett',top='planks',dens=9); [L.rail('Heuwagen',[(HWA[0]+.1,1.78,z),(HWA[1]-.1,1.78,z)],'ledge',group='Heuwagen%.0f'%(z*10)) for z in HWA[2:]]
for x in(-28.,-24.):
    for z in(HWA[2]-.12,HWA[3]+.12):
        L.tube([(x+.62*math.cos(a),.66+.62*math.sin(a),z) for a in np.linspace(0,2*math.pi,17)[:-1]],.05,'brett',seg=5,dens=5,closed=True); [L.tube([(x-.6*math.cos(a),.66-.6*math.sin(a),z),(x+.6*math.cos(a),.66+.6*math.sin(a),z)],.03,'brett',seg=4,dens=4) for a in np.linspace(0,math.pi,5)[:-1]]; solid(x-.5,x+.5,0,1.2,z-.06,z+.06,'wood')
