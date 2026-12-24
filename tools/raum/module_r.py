# ================= Vier Module um den Kern
def aussenwand(x0,x1,z0,z1,hs={},y1=RY,zone='Dach'):   # Hülle außen, .4 m vor der Innenwand
    Zn('Feld'); e=.4
    for k,a,b,n in(('N',(x0-e,z0-e),(x1+e,z0-e),(0,-1)),('S',(x0-e,z1+e),(x1+e,z1+e),(0,1)),('W',(x0-e,z0-e),(x0-e,z1+e),(-1,0)),('E',(x1+e,z0-e),(x1+e,z1+e),(1,0))):
        if k in hs and hs[k] is None: continue
        wandl(a,b,-.05,y1,n,'huelle',[(p+e,q+e,r,s) for p,q,r,s in hs.get(k,[])],dens=5,split=14)
def tor2(ax,s0,s1,q0,q1,y0,h,mat='oranger',boden='tread'):   # Laibung zwischen zwei Ebenen q0<q1
    if ax=='x': K.wall((s0,q0),(s0,q1),y0,h,(1,0),mat,dens=6); K.wall((s1,q0),(s1,q1),y0,h,(-1,0),mat,dens=6); K.floor(s0,s1,q0,q1,h,mat,up=False,dens=6); K.floor(s0,s1,q0,q1,y0,boden,dens=6)
    else: K.wall((q0,s0),(q1,s0),y0,h,(0,1),mat,dens=6); K.wall((q0,s1),(q1,s1),y0,h,(0,-1),mat,dens=6); K.floor(q0,q1,s0,s1,h,mat,up=False,dens=6); K.floor(q0,q1,s0,s1,y0,boden,dens=6)
def kiste(x0,x1,z0,z1,y0,y1,mat,nm='Container',ed='nswe',dens=7):   # Kiste mit Grindkanten rundum
    L.box(x0,x1,y0,y1,z0,z1,mat,skip='b',dens=dens)
    for k,a,b in(('n',(x0,z0),(x1,z0)),('s',(x0,z1),(x1,z1)),('w',(x0,z0),(x0,z1)),('e',(x1,z0),(x1,z1))):
        if k in ed: L.beam((a[0],y1,a[1]),(b[0],y1,b[1]),.05,.05,'steel',solid=False,dens=5,caps=True); L.rail(nm,[(a[0],y1+.022,a[1]),(b[0],y1+.022,b[1])],'ledge',group='%s%s%.0f%.0f%.0f'%(nm,k,x0,z0,y0))
def kante(a,b,nm,mat='steel',r=.045): L.tube([a,b],r,mat,seg=8,dens=6); L.rail(nm,[(a[0],a[1]+r,a[2]),(b[0],b[1]+r,b[2])],'coping' if False else 'ledge',group=nm+'%.0f%.0f'%(a[0],a[2]))
def deckl(x0,x1,z0,z1,y,mat='gitter',und='wandd0',hs=(),th=.3): K.slab(x0,x1,z0,z1,y,mat,und,th=th,hs=hs,edge='oranger',dens=8,ud=4)
def decke(x0,x1,z0,z1,hs=(),mat='wandd0'):
    K.floor(x0,x1,z0,z1,CE,mat,hs,up=False,dens=3.5,split=14); z_,g_=L.zone,L.grp; Zn('Dach'); K.floor(x0-.4,x1+.4,z0-.4,z1+.4,RY,'huelle',hs,dens=6,split=14); Zn(z_)
    for h in hs: lochrand(h,CE,RY,'oranger')
def auf(p0,p1,w,nm,mat='hex',base=0,ra=(-1,1),b=.5): K.ramp(p0,p1,w,mat,b=b,base=base,side='wandd',und='wandd' if base is None else None,dens=9); ra and ramprail(p0,p1,w,b,nm,.95,'gelb',.035,ra)
# ---------- WEST: Fracht
Zn('Fracht'); a_=WX0; T1=(12.-3.,12.+11.,0,6.)   # Tor zum Kern (z -7..7), Frachtschleuse nach Süden
FS=(-37.,-27.,0,6.)
wandl((WX1,-WB),(WX1,WB),0,CE,(-1,0),'wand',[(WB-7,WB+7,0,6.),(WB-15,WB-11.4,GY,GY+3.6)],dens=5.5); wandl((WX0,-WB),(WX0,WB),0,CE,(1,0),'wandd',dens=5.5)
wandl((WX0,-WB),(WX1,-WB),0,CE,(0,1),'wand',dens=5.5); wandl((WX0,WB),(WX1,WB),0,CE,(0,-1),'wand',[(FS[0]-WX0,FS[1]-WX0,0,6.)],dens=5.5)
K.floor(WX0,WX1,-WB,WB,0,'hex',dens=8,split=13); decke(WX0,WX1,-WB,WB); aussenwand(WX0,WX1,-WB,WB,dict(E=None,S=[(FS[0]-WX0,FS[1]-WX0,0,6.)])); Zn('Fracht'); tor2('x',FS[0],FS[1],WB,WB+.4,0,6.)
deckl(WX0,WX1,-WB,-11.,GY); deckl(-52.,-47.,-11.,-6.8,GY); auf((-29.,0,-8.9),(-47.,GY,-8.9),4.2,'Frachtrampe')
for a,b in(((-47.,-11.),(-34.,-11.)),((-30.,-11.),(WX1,-11.)),((WX0,-11.),(-52.,-11.)),((-52.,-11.),(-52.,-6.8))): gelaender(a,b,GY,'Frachtgalerie',.95,'gelb')
L.quarter((-55.,0,-5.),(-55.,0,13.),(-1,0,0),3.,2.9,.05,'schale',name='Fracht-Quarter',side_mat='wandd',dens=9,back=False)
kiste(-45.,-33.,8.6,12.6,0,2.6,'petrol'); kiste(-42.,-36.,8.6,12.6,2.6,5.2,'oranger'); kiste(-25.6,-21.4,-14.6,-9.2,0,2.6,'weissr') if False else None
kiste(-26.,-21.4,9.4,14.6,0,1.4,'weissr'); kiste(-24.4,-21.4,11.6,14.6,1.4,2.8,'petrol',ed='nw')
# Frachttisch: Auffahrt – Plateau – Abfahrt, Schiene obendrauf
for s,x in((-1,-46.),(1,-29.)): K.ramp((x,0,0.6),(x+(-s)*5.4,1.5,0.6),5.,'oranger',b=.45,base=0,side='wandd',dens=10,surf='ramp_concrete')
L.box(-40.6,-34.4,0,1.5,-1.9,3.1,'wandd',skip='bew',top='hex',dens=8); handrail([(-40.2,2.05,.6),(-34.8,2.05,.6)],'Frachtschiene',[((x,2.05,.6),1.5) for x in(-40.,-37.5,-35.)],r=.035,mat='gelb'); [kante((-40.6,1.52,z),(-34.4,1.52,z),'Frachttisch') for z in(-1.9,3.1)]
for z in(-9.,1.,11.): truss((WX0+.2,z),(WX1-.2,z),CE-.1)
# ---------- OST: Hangar
Zn('Hangar'); HT=(-12.,12.,0,9.6)
wandl((EX0,-WB),(EX0,WB),0,CE,(1,0),'wandt',[(WB-7,WB+7,0,6.),(WB+11.4,WB+15,GY,GY+3.6)],dens=5.5); wandl((EX1,-WB),(EX1,WB),0,CE,(-1,0),'wandd',[(WB-12,WB+12,0,9.6)],dens=5.5)
wandl((EX0,-WB),(EX1,-WB),0,CE,(0,1),'wandt',dens=5.5); wandl((EX0,WB),(EX1,WB),0,CE,(0,-1),'wandt',dens=5.5)
K.floor(EX0,EX1,-WB,WB,0,'hex',dens=8,split=13); decke(EX0,EX1,-WB,WB); aussenwand(EX0,EX1,-WB,WB,dict(W=None,E=[(WB-12,WB+12,0,9.6)])); Zn('Hangar'); tor2('z',-12.,12.,EX1,EX1+.4,0,9.6)
deckl(EX0,24.8,-WB,WB,GY); gelaender((24.8,-WB),(24.8,-6.),GY,'Hangarsteg',.95,'gelb'); gelaender((24.8,-2.),(24.8,WB),GY,'Hangarsteg',.95,'gelb')
for s in(-1,1): L.quarter((27.6,0,s*12.6),(48.4,0,s*12.6),(0,0,s),3.2,3.05,.25,'schale',name='Hangar-Quarter',side_mat='wandd',dens=9)
lathe((39.,.015,0),[(5.6,0),(6.2,0)],'petrol',UP,seg=40,parts=4,dens=8,solid=False)
p=[(24.8,GY+.05,-4.),(33.4,.75,-4.)]; L.tube(p,.045,'gelb',seg=8,dens=6,solid=True); L.rail('Hangar-Rohr',[(v[0],v[1]+.05,v[2]) for v in p],'metal'); L.tube([(33.4,0,-4.),(33.4,.75,-4.)],.05,'gelb',seg=6,dens=5,solid=True)
for x in(27.,36.,45.): truss((x,-WB+.2),(x,WB-.2),CE-.1)
# ---------- NORD: Labor (unten) und Oberlabor auf 7 m
Zn('Labor'); KR=(-15.2,-10.6,-46.,-26.)   # Rampe in den Keller
wandl((-NB_,NZ1),(NB_,NZ1),0,CE,(0,-1),'wandt',[(11.,25.,0,6.),(NB_-17.4,NB_-14.8,GY,GY+3.6)],dens=5.5); wandl((-NB_,NZ0),(NB_,NZ0),0,CE,(0,1),'wandt',[(NB_-3.,NB_+3.,0,4.6)],dens=5.5)
wandl((-NB_,NZ0),(-NB_,NZ1),0,CE,(1,0),'wandt',dens=5.5); wandl((NB_,NZ0),(NB_,NZ1),0,CE,(-1,0),'wandt',dens=5.5)
K.floor(-NB_,NB_,NZ0,NZ1,0,'labor',[KR],dens=8,split=12); decke(-NB_,NB_,NZ0,NZ1); aussenwand(-NB_,NB_,NZ0,NZ1,dict(S=None)); Zn('Labor')
K.ramp((-12.9,0,-26.),(-12.9,BY,-46.),4.6,'hex',b=.4,base=None,side='wandd',und='wandd',dens=9); lochrand(KR,CE*0-.5,0,'oranger')
for a,b in(((-10.6,-46.),(-10.6,-27.)),((-15.2,-46.),(-10.6,-46.)),((-15.2,-46.),(-15.2,-27.))): gelaender(a,b,0,'Kellerabgang',.95,'gelb')
deckl(-NB_,NB_,NZ0,-38.,GY,'labor'); deckl(-NB_,-14.6,-38.,NZ1,GY); auf((12.,0,-23.),(12.,GY,-38.),4.2,'Laborrampe')
gelaender((-14.6,-38.),(-14.6,NZ1),GY,'Laborsteg',.95,'gelb'); gelaender((-14.6,-38.),(-8.,-38.),GY,'Laborgalerie',.95,'gelb'); gelaender((-4.,-38.),(9.9,-38.),GY,'Laborgalerie',.95,'gelb'); gelaender((14.1,-38.),(NB_,-38.),GY,'Laborgalerie',.95,'gelb')
for i,z in enumerate((-30.,-35.4)): pult(-7.,3.,z-.55,z+.55,0,.62+i*.16,'Labortisch','weissr','steel' if False else 'petrol')
L.quarter((-15.4,GY,-52.),(-15.4,GY,-41.),(-1,0,0),2.3,2.1,.3,'schalet',name='Labor-Quarter',side_mat='wandd',dens=9)
pult(8.,15.,-53.2,-52.2,GY,.7,'Messpult','weissr','petrol')
for q in(-1,1): L.tube([(q*7.,GY*0,-46.),(q*7.,GY-.3,-46.)],.35,'stahl',seg=12,dens=5,solid=True)
PORT=[]   # Ringtore
def portal(nm,x,y,z,n,w=6.,h=4.6):   # Rahmen eines Energievorhangs in einer z-Wand; n = Richtung in den Raum
    for s in(-1,1): L.box(x+s*w/2-(.35 if s<0 else 0),x+s*w/2+(.35 if s>0 else 0),y,y+h+.35,min(z,z+n*.45),max(z,z+n*.45),'oranger',skip='b',dens=6)
    L.box(x-w/2,x+w/2,y+h,y+h+.35,min(z,z+n*.45),max(z,z+n*.45),'oranger',dens=6); PORT.append(dict(name=nm,p=[x,y,z],n=n,w=w,h=h))
portal('labor',0.,0.,NZ0,1)
def nische(x,y,z,n,w,h,t=1.6,mat='wandd'):   # kurzer dunkler Gang hinter dem Vorhang
    q=z-n*t; lo,hi=min(z,q),max(z,q); K.wall((x-w/2,lo),(x-w/2,hi),y,y+h,(1,0),mat,dens=4); K.wall((x+w/2,lo),(x+w/2,hi),y,y+h,(-1,0),mat,dens=4); K.floor(x-w/2,x+w/2,lo,hi,y,'tread',dens=5); K.floor(x-w/2,x+w/2,lo,hi,y+h,mat,up=False,dens=4); K.wall((x-w/2,q),(x+w/2,q),y,y+h,(0,n),mat,dens=3,solid=False)
# ---------- SÜD: Promenade mit Mensa
Zn('Prom'); KL=(6.1,10.9,32.6,44.2)   # Durchbruch zur Kuppel
wandl((-NB_,SZ0),(NB_,SZ0),0,CE,(0,1),'wand',[(11.,25.,0,6.),(NB_+14.8,NB_+17.4,GY,GY+3.6)],dens=5.5); wandl((-NB_,SZ1),(NB_,SZ1),0,CE,(0,-1),'wand',[(NB_-3.,NB_+3.,0,4.6)],dens=5.5)
RP=(9.6,12.6,.4,3.8); RQ=(.6,3.4,8.6,12.)   # Rohrpost-Durchbrüche: Abstand ab z SZ0, Höhe
wandl((-NB_,SZ0),(-NB_,SZ1),0,CE,(1,0),'wand',[RQ],dens=5.5); wandl((NB_,SZ0),(NB_,SZ1),0,CE,(-1,0),'wand',[RP],dens=5.5)
K.floor(-NB_,NB_,SZ0,SZ1,0,'labor' if False else 'parkett',dens=8,split=12); decke(-NB_,NB_,SZ0,SZ1,[KL]); aussenwand(-NB_,NB_,SZ0,SZ1,dict(N=None,W=[RQ],E=[RP])); Zn('Prom')
for s,R_ in((-1,RQ),(1,RP)): tor2('z',SZ0+R_[0],SZ0+R_[1],*sorted((s*NB_,s*(NB_+.4))),R_[2],R_[3])
deckl(-NB_,NB_,41.,SZ1,GY,'hex'); deckl(14.6,NB_,SZ0,41.,GY); auf((-15.4,0,24.4),(-15.4,GY,41.),4.4,'Promenadenrampe'); auf((8.5,GY,51.4),(8.5,RY,32.6),4.4,'Kuppelrampe','hex',None)
gelaender((14.6,SZ0),(14.6,41.),GY,'Promenadensteg',.95,'gelb'); gelaender((-13.2,41.),(-6.,41.),GY,'Promenadengalerie',.95,'gelb'); gelaender((-2.,41.),(14.6,41.),GY,'Promenadengalerie',.95,'gelb')
portal('prom',0.,0.,SZ1,-1); nische(0.,0.,NZ0,1,6.,4.6); nische(0.,0.,SZ1,-1,6.,4.6)
for s in(-1,1): L.quarter((-7.,0,30.6+s*1.55 if False else 30.6-s*2.3),(5.,0,30.6-s*2.3),(0,0,s),2.4,2.0,.0,'schalet',name='Promenaden-Spine',side_mat='wand',dens=9)
L.box(-7.,5.,1.86,2.0,30.44,30.76,'steel',skip='b',dens=6)
for x0,x1,z in((-11.,-5.,47.),(5.,10.4,46.6)): pult(x0,x1,z-.5,z+.5,0,.72,'Mensatisch','weissr','oranger')
for q in(-1,1): L.tube([(q*7.,0,46.),(q*7.,GY-.3,46.)],.35,'stahl',seg=12,dens=5,solid=True)
kiste(-3.6,1.6,23.4,24.6,0,.55,'petrol','Pflanzkasten','ns')
