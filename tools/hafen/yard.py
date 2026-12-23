# ================= Containerterminal: Dächer auf 2,6 / 5,2 / 7,8 m, dazwischen Gassen, Rampen und Lücken
Zn('Yard'); CH_,CW=2.6,2.5; CN=0
def cont(x,z,k,ln=12.2,ax='x',col=None,rails=True,logo=True,y=0.,zone=None,dens=9):
    """Containerstapel: Ecke (x,z), k Lagen; Dachkanten sind Ledges"""
    global CN
    w,d=(ln,CW) if ax=='x' else (CW,ln)
    for j in range(k):
        c=(col[j%len(col)] if isinstance(col,(list,tuple)) else col) or CO_[(CN*3+j*2)%7]; y0=y+j*CH_; top=j==k-1; L.box(x,x+w,y0+.02,y0+CH_,z,z+d,c,skip='b' if top else 'tb',top=c,dens=dens); CN+=1
        for px in(x,x+w): 
            for pz in(z,z+d): L.box(px-.05,px+.05,y0,y0+CH_,pz-.05,pz+.05,c,skip='tb',dens=3,solid=False)
        if ax=='x':
            for s_ in(z,z+d): L.beam((x,y0+CH_-.06,s_),(x+w,y0+CH_-.06,s_),.10,.12,c,solid=False,dens=3); L.beam((x,y0+.10,s_),(x+w,y0+.10,s_),.10,.14,c,solid=False,dens=3)
        if logo:
            nm='logo%d'%((CN*5+j)%8); b=.9; h=1.35; l=h*4.2
            if ax=='x' and ln>8: wd(nm,(x+w*.5-l/2,z+d+.012),(x+w*.5+l/2,z+d+.012),y0+.65,h,8); wd(nm,(x+w*.5+l/2,z-.012),(x+w*.5-l/2,z-.012),y0+.65,h,8)
            elif ax!='x' and ln>8: wd(nm,(x+w+.012,z+d*.5+l/2),(x+w+.012,z+d*.5-l/2),y0+.65,h,8); wd(nm,(x-.012,z+d*.5-l/2),(x-.012,z+d*.5+l/2),y0+.65,h,8)
    yt=y+k*CH_
    if rails:
        for i,(a,b) in enumerate((((x,z),(x+w,z)),((x,z+d),(x+w,z+d))) if ax=='x' else (((x,z),(x,z+d)),((x+w,z),(x+w,z+d)))): L.rail('Containerkante',[(a[0],yt+.03,a[1]),(b[0],yt+.03,b[1])],'metal',group='Containerkante %d%d'%(CN,i))
    return yt
def rampe(a,b,w,mat='tread',base=None,side='girder',**k): K.ramp(a,b,w,mat,b=.45,base=base,side=side,und=None if base is not None else 'girder',th=.16,dens=10,surf='metal',**k)
def steg_(a,b,w=2.2,ax='x'):   # Planke zwischen zwei Dächern
    x0,x1=sorted((a[0],b[0])); K.slab(x0,x1,a[2]-w/2,a[2]+w/2,a[1],'steg','steg',th=.10,dens=9) if ax=='x' else K.slab(a[0]-w/2,a[0]+w/2,*sorted((a[2],b[2])),a[1],'steg','steg',th=.10,dens=9)
# Reihe A (direkt am Dock-Nordkai), z -26.5..-24
cont(-34.,-27.,1); cont(-20.4,-27.,1); cont(2.,-27.,2); 
# Reihe B
cont(-36.,-33.5,2); cont(-22.4,-33.5,1,6.1); cont(-14.,-33.5,1); cont(0.6,-33.5,3); cont(15.4,-33.5,1)
# Reihe C
cont(-34.,-40.5,3); cont(-20.4,-40.5,2) ; cont(9.,-40.5,2); cont(23.,-40.5,1,6.1)
# Nordrand als Kulisse und oberste Ebene
cont(-46.,-48.,2); cont(-32.4,-48.,3); cont(3.2,-48.,3); cont(16.8,-48.,2)
# Auffahrten: Boden -> 1 Lage, 1 -> 2, 2 -> 3
rampe((-8.2+7.6,0,-25.75),(-8.2,CH_,-25.75),2.4,base=0)
rampe((22.6,0,-25.75),(14.2,2*CH_,-25.75),2.4) if False else None
steg_((-21.8,CH_,-25.75),(-20.4,CH_,-25.75)); steg_((-23.8,2*CH_,-32.25),(-23.7,2*CH_,-32.25)) if False else None
rampe((-16.3,CH_,-32.25),(-23.8,2*CH_,-32.25),2.2) if False else None
# kleiner Block als Zwischenstufe, dann Stahlrampen in die nächste Lage
rampe((-10.6,CH_,-25.75),(-10.6,CH_,-25.76),2.,) if False else None
K.ramp((-31.,CH_,-27.),(-31.,2*CH_,-31.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal')   # A1 -> B2 (Süd nach Nord)
K.ramp((-28.,2*CH_,-33.5),(-28.,3*CH_,-38.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal')   # B2 -> C3
K.ramp((-8.,CH_,-33.5),(-10.,2*CH_,-38.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal') if False else K.ramp((-12.6,CH_,-33.5),(-12.6,2*CH_,-38.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal')   # B1 -> C2
K.ramp((5.,2*CH_,-27.),(5.,3*CH_,-31.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal')   # A2 -> B3
rampe((29.4,0,-32.25),(21.5+6.1,CH_*.0,-32.25),2.4) if False else rampe((35.6,0,-32.25),(27.6,CH_,-32.25),2.4,base=0)   # Osten -> B1
K.ramp((18.,CH_,-33.5),(18.,2*CH_,-38.),2.4,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal')   # B1 -> C2 Ost
K.ramp((-24.,3*CH_,-40.5),(-24.,3*CH_,-45.5),2.2,'steg',b=0,und='steg',th=.10,dens=9); 
# Planken über die Gassen
for x0,x1,y,z in((-23.8,-22.4,2*CH_,-32.25),): pass
steg_((-22.,CH_,-32.25),(-22.4,CH_,-32.25)) if False else None
steg_((-16.3,CH_,-32.25),(-14.,CH_,-32.25)); steg_((-1.8,CH_,-32.25),(.6,CH_,-32.25)) if False else None
steg_((-21.8,2*CH_,-39.25),(-20.4,2*CH_,-39.25)); steg_((12.8,3*CH_,-39.),(12.8,3*CH_,-45.)) if False else None
# Kicker auf den Dächern
kicker((-24.6,CH_,-25.75),(1,0),2.4,2.0,.55,'plywood','planks'); kicker((-11.4,CH_,-25.75),(1,0),2.6,2.,.7,'plywood','planks') if False else None
kicker((8.6,2*CH_,-25.75),(1,0),2.8,2.,.75,'plywood','planks'); kicker((-22.4+3.2,CH_,-32.25),(1,0),2.2,2.,.5,'plywood','planks'); kicker((-11.1,2*CH_,-39.25),(1,0),2.8,2.,.8,'plywood','planks')
kicker((-25.4,3*CH_,-46.75),(1,0),2.8,2.,.8,'plywood','planks')
# Megarampe: vom Dreierstapel bis hinunter an die Dockkante
MX=-38.6; K.ramp((MX,0,-20.4),(MX,3*CH_,-38.),3.6,'plywood',b=.75,base=0,side='planks',n=26,dens=10); L.box(MX-1.8,MX+1.8,3*CH_-.2,3*CH_,-40.8,-38.,'planks',skip='',dens=10); K.slab(MX+1.8,-34.,-40.8,-38.6,3*CH_,'steg','steg',th=.10,dens=9)
for s in(-1,1): L.tube([(MX+s*1.75,3*CH_+.95,-40.6),(MX+s*1.75,3*CH_+.95,-38.2)],.035,'gelb',seg=6,dens=6)
for z in(-40.4,-38.4):
    for s in(-1,1): L.box(MX+s*1.6-.12,MX+s*1.6+.12,0,3*CH_-.2,z-.12,z+.12,'girder',skip='tb',dens=4)
wd('mega',(MX+1.82,-29.),(MX+1.82,-35.),.5,1.6,8)
# Offener Container (Open Top) als Miniramp
OX,OZ=9.4,-20.8; 
# Zwei Quarter an der Yard-Ostseite und im Westen, freier Himmel
L.quarter((-53.2,0,-45.4),(-53.2,0,-30.),(-1,0,0),2.6,2.7,.6,'concrete',name='Yard-Quarter West',dmat='concrete',back=True,side_mat='concwall',dens=8)
# Flache Hindernisse im Yard und auf der Fahrspur
pult(-52.,-44.,-21.6,-20.9,0,.44,'Schienenstoß','steel','steel') if False else None
handrail([(-6.,.55,-21.4),(4.,.55,-21.4)],'Zollrail',[((-5.6,.55,-21.4),0),((-1.,.55,-21.4),0),((3.6,.55,-21.4),0)],r=.045,mat='gelb')
L.box(8.,14.4,0,.55,-22.6,-20.2,'planks',skip='bew',dens=11,top='plywood'); kicker((5.6,0,-21.4),(1,0),2.4,2.4,.55,'plywood','planks'); kicker((16.8,0,-21.4),(-1,0),2.4,2.4,.55,'plywood','planks'); handrail([(8.4,1.05,-21.4),(14.,1.05,-21.4)],'Palettenrail',[((8.8,1.05,-21.4),.55),((13.6,1.05,-21.4),.55)],r=.04,mat='rot')
pult(-28.,-22.,-22.,-21.3,0,.42,'Betonleitwand','concwall','steel'); pult(-46.,-41.,-29.2,-28.5,0,.5,'Betonleitwand','concwall','steel')
# ================= Speicher 7 (Nordwesten): Halle 10 m hoch, Tor 8 x 6 m, Dach befahrbar
SX0,SX1,SZ0,SZ1,SH=-62.,-56.4,-52.,-30.,9.
# Brandmauer und Fassade nur als Block mit Dach, damit nichts unter einer Decke klemmt
Zn('Yard'); L.box(SX0,SX1,0,SH,SZ0,SZ1,'backstein',skip='bt',dens=5); K.floor(SX0,SX1,SZ0,SZ1,SH,'roof',dens=6); L.beam((SX1,SH+.0,SZ0),(SX1,SH+.0,SZ1),.2,.2,'concwall',dens=6); L.rail('Speicherkante',[(SX1,SH+.11,SZ0+.4),(SX1,SH+.11,SZ1-.4)],'ledge')
for z in np.arange(-49.5,-31,4.4): wd('speicherfenster',(SX1+.02,z+1.),(SX1+.02,z-1.),4.8,2.8,8)
wd('speicher7',(SX1+.03,-36.6),(SX1+.03,-46.),7.75,1.1,9)
K.ramp((-46.,2*CH_,-46.75),(-54.6,3*CH_,-46.75),2.2,'tread',b=.4,und='girder',th=.16,dens=10,surf='metal') if False else None
K.slab(-56.4,-46.,-48.,-45.8,2*CH_,'steg','girder',th=.14,dens=9); K.ramp((-55.6,2*CH_,-47.),(-55.6,SH,-47.),2.,'steg') if False else None
tramp('Kranwinde',(-52.6,2*CH_,-46.9),(-59.2,SH,-45.),12.4,4.,'dampf')
# Zaun- und Wandabschluss Norden
K.wall((-56.4,KZ0),(62.,KZ0),0,3.2,(0,1),'concwall',dens=5,split=16); L.beam((-56.4,3.2,KZ0),(62.,3.2,KZ0),.2,.12,'concwall',dens=4)
