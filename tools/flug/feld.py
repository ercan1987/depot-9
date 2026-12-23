# ================= Vorfeld, Startbahn, Löschteich, Strahlschutz, Vorfeldbus, Fluggastbrücke
Zn('Feld'); BWL=(38.35,51.65,19.35,30.65)
HF=[CUT,SHAFT,BWL]
K.floor(KX0,KX1,TZ1,46.,0,'vorfeld',HF,dens=6.2,split=15.5); K.floor(KX0,TX0,KZ0,TZ1,0,'vorfeld',dens=5.5); K.floor(TX1,28.,KZ0,TZ1,0,'vorfeld',dens=6,split=15); K.floor(60.,KX1,KZ0,TZ1,0,'vorfeld',dens=5); K.floor(28.,60.,KZ0,-50.,0,'vorfeld',dens=5); K.floor(28.,60.,-50.,TZ1,0,'hboden',dens=6.5,split=12); K.floor(TX0,TX1,KZ0,TZ0-.4,0,'vorfeld',dens=4)
K.floor(KX0,KX1,46.,KZ1,0,'weg',dens=5.6,split=15.5)
wanne(41.,49.,22.,28.,-2.75,2.65,2.75,'pool','Löschteich',fuell='vorfeld',dens=9,cop='steel')
# Rand-Quarters unter freiem Himmel
L.quarter((57.9,0,-12.),(57.9,0,14.),(1,0,0),2.9,3.1,1.1,'concrete',name='Zaun-Quarter Ost',dmat='concrete',side_mat='concwall',back=True,dens=8)
L.quarter((-57.9,0,-10.),(-57.9,0,24.),(-1,0,0),2.8,2.9,1.1,'concrete',name='Zaun-Quarter West',dmat='concrete',side_mat='concwall',back=True,dens=8)
# Strahlschutzwand hinter dem rechten Triebwerk
L.quarter((-41.,0,24.6),(-41.,0,34.),(-1,0,0),2.9,3.15,0.,'fgrau',name='Strahlschutz',side_mat='zebra',back=True,dens=9)
for z in np.arange(25.4,34,2.): L.beam((-44.6,0,float(z)),(-43.6,2.9,float(z)),.12,.16,'kran',dens=4)
# Pyramide und Rails auf dem Ostfeld
PCX,PCZ=31.,7.; h=1.35; a,b=5.2,1.7
for s,ax in((1,'x'),(-1,'x'),(1,'z'),(-1,'z')):
    f=(lambda u,v:(PCX+u,v,PCZ)) ; Q=[(s*a,0,-b),(s*a,0,b),(s*b,h,b),(s*b,h,-b)] if ax=='x' else [(-b,0,s*a),(b,0,s*a),(b,h,s*b),(-b,h,s*b)]
    K.q(*[(PCX+x,y,PCZ+z) for x,y,z in Q],(s,1,0) if ax=='x' else (0,1,s),'concrete',dens=9)
for sx in(-1,1):
    for sz in(-1,1): K.q((PCX+sx*a,0,PCZ+sz*b),(PCX+sx*b,0,PCZ+sz*a),(PCX+sx*b,h,PCZ+sz*b),(PCX+sx*b,h,PCZ+sz*b),(sx,1,sz),'concrete',dens=9)
K.floor(PCX-b,PCX+b,PCZ-b,PCZ+b,h,'concrete',dens=10); handrail([(PCX-1.5,h+.42,PCZ),(PCX+1.5,h+.42,PCZ)],'Pyramidenrail',[((PCX-1.3,h+.42,PCZ),h),((PCX+1.3,h+.42,PCZ),h)],r=.045,mat='rot')
handrail([(12.,.5,-2.4),(24.,.5,-2.4)],'Vorfeldrail',[((12.4,.5,-2.4),0),((18.,.5,-2.4),0),((23.6,.5,-2.4),0)],r=.045,mat='gelb'); pult(12.,19.,33.,33.9,0,.45,'Schlepperbord','concwall','steel'); pult(48.,54.,36.,36.9,0,.45,'Schlepperbord','concwall','steel'); pult(-54.,-47.,38.,38.8,0,.5,'Schlepperbord','concwall','steel')
handrail([(-34.,.55,37.),(-26.,.55,37.),(-22.,.3,37.)],'Pistenrail',[((-33.6,.55,37.),0),((-28.,.55,37.),0),((-22.6,.33,37.),0)],r=.045,mat='rot')
# Tankwagen: Rohr obendrauf als Rail
TWX,TWZ=20.,40.; L.box(TWX+.4,TWX+8.4,.55,.95,TWZ-1.2,TWZ+1.2,'schwarz',dens=7); L.box(TWX+8.6,TWX+10.8,.45,2.9,TWZ-1.2,TWZ+1.2,'orange',dens=8); L.box(TWX+10.82,TWX+10.84,1.6,2.5,TWZ-1.0,TWZ+1.0,'schwarz',skip='tbns',dens=6,solid=False)
A_=np.linspace(0,2*math.pi,25); 
for i in range(0,24,6): L.patch(orient([[(x,2.05+1.1*math.cos(q),TWZ+1.15*math.sin(q)) for x in(TWX+.5,TWX+4.4,TWX+8.3)] for q in A_[i:i+7]],lambda p:(0,p[1]-2.05,p[2]-TWZ)),'alu',dens=8)
for x,s in((TWX+.5,-1),(TWX+8.3,1)): K.disc((x,2.05,TWZ),1.12,'alu',s,24,axis='x',dens=7)
L.tube([(TWX+.8,3.2,TWZ),(TWX+8.,3.2,TWZ)],.06,'gelb',seg=8,dens=7); L.rail('Tankwagen',[(TWX+.8,3.26,TWZ),(TWX+8.,3.26,TWZ)],'metal'); K.ramp((TWX-6.6,0,TWZ),(TWX+.4,2.0,TWZ),2.2,'tread',b=.4,base=0,side='zebra',dens=10,surf='metal')
# Vorfeldbus: Dach befahrbar
UX0,UZ0=-24.,-15.6; L.box(UX0,UX0+11.5,.45,3.05,UZ0,UZ0+2.8,'fweiss',skip='b',dens=8,top='fweiss'); L.box(UX0+.6,UX0+10.9,1.35,2.5,UZ0-.012,UZ0+2.812,'schwarz',skip='tbwe',dens=6,solid=False); L.box(UX0-.012,UX0+11.512,.55,1.05,UZ0-.014,UZ0+2.814,'frot',skip='tb',dens=6,solid=False)
[L.rail('Busdach',[(UX0+.2,3.07,z),(UX0+11.3,3.07,z)],'ledge',group='Busdach%.0f'%z) for z in(UZ0+.05,UZ0+2.75)]; K.ramp((UX0+19.5,0,UZ0+1.4),(UX0+11.5,3.05,UZ0+1.4),2.6,'tread',b=.4,base=0,side='zebra',dens=10,surf='metal')
# Fluggastbrücke vom Gate zum Jumbo: Boden 6 -> 4,55, Dach 3 m darüber
Zn('Jumbo'); FBX=-2.; fz0,fz1=TZ1+.4,12.75; fy=lambda z:GY+(4.55-GY)*(z-TZ1)/(12.75-TZ1); w_=1.4; Z_=np.linspace(fz0,fz1,9)
L.patch(orient([[(x,fy(z),z) for x in(FBX-w_,FBX+w_)] for z in Z_],UP),'teppich2',dens=9); L.patch(orient([[(x,fy(z)-.35,z) for x in(FBX-w_-.12,FBX+w_+.12)] for z in Z_],DN),'fgrau',dens=5)
L.patch(orient([[(x,fy(z)+3.05,z) for x in(FBX-w_-.12,FBX+w_+.12)] for z in Z_],UP),'alu',dens=8); L.patch(orient([[(x,fy(z)+2.8,z) for x in(FBX-w_,FBX+w_)] for z in Z_],DN),'decke',dens=5)
for s in(-1,1):
    x=FBX+s*w_; xo=x+s*.12
    for y0,y1 in((0.,.95),(2.35,2.8)): L.patch(orient([[(x,fy(z)+y0,z),(x,fy(z)+y1,z)] for z in Z_],lambda p:(-s,0,0)),'weissm',dens=7)
    for y0,y1 in((-.35,.95),(2.35,3.05)): L.patch(orient([[(xo,fy(z)+y0,z),(xo,fy(z)+y1,z)] for z in Z_],lambda p:(s,0,0)),'fweiss',dens=6)
    for i in range(8): z0,z1=Z_[i],Z_[i+1]; glas((xo,fy(z0)+.95,z0),(xo,fy(z1)+.95,z1),(xo,fy(z1)+2.35,z1),(xo,fy(z0)+2.35,z0),1); L.beam((xo-s*.06,fy(z0)+.95,z0),(xo-s*.06,fy(z0)+2.35,z0),.12,.12,'stahl',dens=5)
    L.patch(orient([[(xo-s*.06,fy(z)+.9,z),(xo-s*.06,fy(z)+2.4,z)] for z in Z_],lambda p:(-s,0,0)),'fgrau',vis=False,light=False,surf='glass')
    L.beam((xo,fy(fz0)+3.08,fz0),(xo,fy(fz1)+3.08,fz1),.09,.09,'gelb',dens=5); L.rail('Fluggastbrücke',[(xo,fy(fz0)+3.13,fz0),(xo,fy(fz1)+3.13,fz1)],'metal',group='Fluggastbrücke%+d'%s)
for z in(-6.,6.): [L.box(FBX+s*1.0-.2,FBX+s*1.0+.2,0,fy(z)-.35,z-.2,z+.2,'fgrau',skip='tb',dens=6) for s in(-1,1)]; L.box(FBX-1.5,FBX+1.5,0,.5,z-.45,z+.45,'zebra',skip='b',dens=7)
# Bodenmarkierungen kommen als Schriften in deko_f
