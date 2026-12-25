# ================= Requisiten, Zettel, Lampen
KER,TAG,WAR=(1.,.62,.28),(1.,.95,.86),(1.,.80,.55)
def lampe(x,y,z,e=60,c=WAR): LAMPL.append([round(float(x),2),round(float(y),2),round(float(z),2),e,*c])
def zett(n,wand_,c,s,y,h,rot=0.):   # Zettel an einer Wand: k = Blickrichtung n/s/w/e, c = Ebene, s = Mitte
    from PIL import Image; w=h*(lambda i:i.size[0]/i.size[1])(Image.open(f'decal/{n}.png'))/2; a,b=dict(s=((s-w,c+.03),(s+w,c+.03)),n=((s+w,c-.03),(s-w,c-.03)),e=((c+.03,s+w),(c+.03,s-w)),w=((c-.03,s-w),(c-.03,s+w)))[wand_]; wd(n,a,b,y,h,7)
def schildz(n,x,z,a,y=1.5,h=1.1,y0=0.,mat='klr'):   # Zettel auf einem Buntstift-Pfosten
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); from PIL import Image; im=Image.open(f'decal/{n}.png'); w=h*im.size[0]/im.size[1]/2; f=lambda u,v:(x+u*c+v*s,z-u*s+v*c); L.tube([(x,y0,z),(x,y0+y+h*.5,z)],.13,mat,seg=6,dens=5,solid=True)
    Q=[f(-w,.10),f(w,.10),f(w,-.10),f(-w,-.10)]; wd(n,f(-w,.16),f(w,.16),y0+y,h,9); wd(n,f(w,-.16),f(-w,-.16),y0+y,h,9)
    for p,q,m in((f(-w-.06,.14),f(w+.06,.14),(s,c)),(f(w+.06,-.14),f(-w-.06,-.14),(-s,-c))): K.q((p[0],y0+y-.06,p[1]),(q[0],y0+y-.06,q[1]),(q[0],y0+y+h+.06,q[1]),(p[0],y0+y+h+.06,p[1]),(m[0],0,m[1]),'weiss',dens=5)
# --- Boden
Zn('Boden'); pr('ball',-9.6,0,46.6,30,20.); pr('zwerg',26.6 if False else 16.4,0,-31.8+6.4 if False else -31.6,200,5.5); pr('uke',-60.6,0,18.6 if False else 20.8,90,24.,0,-14) if False else None; pr('schlaeger',-14.,.62,50.6 if False else 47.9,80,16.) if False else None
pr('korb',37.6,0,-51. if False else -48.8,10,17.); pr('uke',60.6,0,11.6,-60,22.,-10); pr('ente',24.4,0,-31.6+0.,140,8.); pr('ente',-10.4,bh,.0,200,4.4); pr('karton',-60.4,0,19.4,20,13.)
schildz('z_bahn',-15.8,42.0 if False else 41.9,180,2.,1.3); schildz('z_murmel',16.6,30.6,-140,1.7,1.1,ty,'klb'); schildz('z_haus',-24.4,-26.8,10,1.8,1.2); schildz('z_krakel',-17.2,51.6,180,1.6,1.2,0,'klg')
Zn('Raum'); zett('p_rakete','e',-RX,26.,16.,16.); zett('p_skater','e',-RX,2.,24.,13.) ; zett('z_auf','n',RZ,19.4 if False else -10.8,14.,3.4 if False else 5.); zett('z_monster','e',-RX+.02,-4.,1.,2.2 if False else 2.6); pr('uhr',22.6 if False else -40.,44.,-RZ+.35 if False else -53.6,0,22.); pr('dart',63.6,30.,-8.,-90,20.) 
# --- unter dem Bett
Zn('Boden'); pr('tennis' if False else 'ball',-59.,0,-38.6,0,9.); pr('koffer',-40.6,0,-40.,90,6.); pr('ente',-58.6,0,-14.,70,5.4)
for x,z,r in((-60.,-30.,1.1),(-57.4,-28.4,.7),(-61.,-3.,1.3),(-44.,-34.,.9),(-60.,6.,.9),(-40.6,8.,1.0)): ell((x,r*.7,z),(r,r*.8,r),'wolle',seg=12,dens=4,rows=6)   # Staubmäuse
klotz(-61.,-56.,-24.,-19.4,0,.9,'pappe','Schuhkarton'); stift((-43.4,.4,-18.),(-43.4,.4,-4.),.4,'blau','Filzstift')
for x,z in((-46.8 if False else -57.,2.),): L.tube([(x,.75,z),(x+5.2,.75,z)],.62,'rot',seg=14,dens=5,solid=True); kegel((x+5.2,.75,z),(x+6.6,.75,z),.62,1.0,'gelb',seg=14); K.disc((x+6.62,.75,z),.94,'neon_birne',1,16,'x',dens=2,solid=False,light=False); SPOT.append([x+6.8,.8,z,x+16.,.6,z-1.,520.,*WAR,62])   # vergessene Taschenlampe
lampe(-50.,5.4,-36.,150,(.62,.74,1.)); lampe(-50.,5.4,-10.,120,(.62,.74,1.))
# --- Puppenhaus, Möbel im Maßstab des Skaters
Zn('Puppen'); pr('sofa2',-11.6,0,-30.2 if False else -40.4 +8.8 if False else -32.4,180,1.05) if False else pr('sofa2',-9.,0,-30.6,180,2.1); pr('ctisch',-9.4,0,-34.2,0,1.5); pr('sessel1',-14.4,0,-32.8,60,1.7); pr('schrankv',-5.6 if False else 6.,0,-41.4,0,1.6); pr('esst',5.2,0,-34.4,0,1.7); [pr('stuhlb',5.2+a,0,-34.4+b,0,1.7) for a,b in((-2.5,0),(2.5,0),(0,2.5))]; pr('pflanz2',12.4,0,-30.2,0,1.7); pr('topf',12.4,0,-40.4,0,1.7)
pr('bettg',-18.,P1,-31.8,90,1.6); pr('schaukel',-8.4,P1-.17,-31.,200,1.7); pr('komm',-20.8,P1,-37.4,90,1.6); pr('konsole',8.6,P1,-30.4,180,1.7); pr('truhe',12.,P1,-35.,-90,1.6); pr('pflanz4',1.4 if False else 0.,P1,-29.6,0,2.4); pr('truhe',-19.,P2,-38.8,30,1.6)
for x,y,z,e in((-13.,5.4,-34.6,170),(5.4,5.4,-34.6,170),(-13.,P1+5.2,-34.,150),(5.,P1+5.2,-34.,150),(-14.,P2+4.4,-35.,120),(4.,P2+4.4,-35.,120)): lampe(x,y,z,e,WAR); L.tube([(x,y+.25,z),(x,y+(1.2 if y<P2 else 1.4),z)],.03,'schwarz',seg=5,dens=3); kegel((x,y+.1,z),(x,y+.5,z),.46,.10,'gelb',seg=14,solid=False); K.disc((x,y+.12,z),.36,'neon_birne',-1,14,dens=2,solid=False,light=False)
# --- Bett
Zn('Bett'); schildz('z_katze',-52.,10.6,60 if False else 160,1.5,1.,by,'klb'); [pr('kissenp',-46.6,by,-33.8,30,10.)]; klotz(-41.,-37.6,8.4,11.8,by,.8,'einb' if False else 'gelb','Buch') if False else buch(-46.,-41.6,7.4,11.4,by+.02,.7,'blau','Gutenachtbuch','w')
# --- Tisch und Fensterbank
Zn('Tisch'); zett('z_haus2','w',MON[0]-.05,-24.2,MON[3]+9.6,2.4); pr('dosen',47.6,DY,-52.,0,14.); pr('dosen',51.6,DY,-52.4,120,14.); pr('pflanz4',20.6,SY,-51.4,0,16.); pr('topf2',-24.6,SY,-51.4,90,9.) if False else pr('pflanz4',-24.4,SY,-51.6,120,14.); pr('katzef',-6.,SY,-51.4,190,14.); pr('ente',4.,SY,-50.8,160,7.); pr('schach',61. if False else 57.4,DY,2.2 if False else 2.4,0,9.)
lampe(LP[2][0]-1.0,LP[2][1]-3.2,LP[2][2]+1.6,420,(1.,.86,.62)); lampe(MON[0]-2.6,MON[3]+6.,-32.,150,(.45,.65,1.))
# --- Regal
Zn('Regal'); pr('schiff',-43.,R3+2.*.42,50.6,0,.42) if False else None; pr('pferdk',-24.4,R1,52.4-1.6 if False else 47.,150,8.) if False else None; pr('korb',-56.4,R1,46.4,0,15.); pr('zwerg',-32.4,R2,45.4 if False else 51.8 -4.4 if False else 44.6,160,7.); pr('ente',-24.6,R3,51.6,200,8.); pr('vase2',-21.4,R2,45.4 if False else 44.2+2.4,0,6.) ; pr('pferdk',-54.,R3,51.6 if False else 45.2,130,9.); pr('krone' if False else 'ball',-59.,R3+1.95,46.,0,17.) if False else None
schildz('z_murmel',-20.4,46.6 if False else 47.2,90,1.6,1.1,R3,'klb')
for y in(R1+9.4,R2+9.4):   # Lichterkette unter den Böden
    for i in range(9): x=SHX0+3.+i*4.7; ell((x,y+.2+.35*(i%2),SHZ+.5),(.32,.42,.32),('neon_l1','neon_l2','neon_l3','neon_l4')[i%4],seg=8,rows=5,dens=2,solid=False,light=False)
    for i in range(3): lampe(SHX0+8.+i*14.,y-.6,SHZ+3.,240,((1.,.6,.35),(.6,.9,.6),(.6,.7,1.))[i])
# --- Schrank
Zn('Schrank'); schildz('z_schrank',44.9,24.4,180,2.4,1.3,0,'klr'); schildz('z_flug',31.4,37.4,200,1.7,1.2,WY,'klb'); pr('koffer',29.,WY+.34*17.,53. if False else 47.6 -14. if False else 31.4,0,1.) if False else None; pr('ente',47.,WY,30.,40,9.); pr('koffer',52.4,WY,30.6,8,6.); lampe(34.,24.,36.,520,WAR); lampe(34.,8.,50.,150,(.7,.8,1.)); pr('korb',29.,.8,31.6,0,11.)
# --- Mausgang
Zn('Maus'); zett('z_maus','n',RZ,16.2 if False else 24.4 +0. if False else 20.5,4.7,1.2); pr('ratte',50.,BY,24.,200,15.); pr('ratte',16.,BY,44.6 if False else 40.,-60,9.); pr('ratte',2.6,BY,22.,80,8.)
def garn(x,z,r=1.3,h=1.7,m='rot'):   # Garnrolle als Tisch
    for y0,y1 in((0,.28),(h-.28,h)): lathe((x,BY+y0,z),[(r,0),(r,y1-y0),(.02,y1-y0+.01)],'klw',lambda p:(p[0]-x,.2,p[2]-z),seg=20,parts=2,dens=6)
    K.cyl((x,BY+.28,z),r*.72,h-.56,m,20,dens=5)
for q in((44.,30.,1.3,1.7,'rot'),(27.,31.4,1.2,1.6,'blau'),(36.,44.6,1.3,1.9,'gruen')): garn(*q)
for x,y,z,e in((44.,BY+2.4,30.,200),(27.,BY+2.3,31.4,190),(36.,BY+2.6,44.6,190),(-3.4,BY+4.,20.,150),(56.,BY+3.2,46.,170),(2.,BY+5.,40.,150),(16.,BY+6.,18.,160)): lampe(x,y,z,e*3.6,KER)
KZN=[(44.,BY+1.7,30.),(27.,BY+1.6,31.4),(36.,BY+1.9,44.6),(57.6,BY+1.5,37.2),(-4.6,BY,45.6),(20.2,BY,22.6),(33.2 if False else 35.6,BY,20.4)]
for x,y,z in KZN: L.tube([(x,y,z),(x,y+.62,z)],.15,'weiss',seg=8,dens=5); ell((x,y+.80,z),(.09,.20,.09),'neon_kerze',seg=6,rows=5,dens=2,solid=False,light=False)
for x in(24.6,33.,41.): lampe(x,3.6-(x-24.)*.55,RZ+4.4,240,KER)
lampe(49.,BY+3.4,RZ+3.4,340,KER)
# --- Krakelland: gleichmäßig hell wie Papier
for x in(-17.,0.,17.):
    for z in(-9.,9.): LAMPL.append([x,FR+15.,z,1500,1.,.98,.93])
Zn('Raum'); lampe(9.,2.4,RZ-1.,60,WAR)
BORD=[[0,26.,-RZ-2.2,130,60,.6],[0,26.,RZ+6.,130,60,.6],[-RX-.5,26.,0.,.6,60,122],[RX+.5,26.,0.,.6,60,122]]
print('Requisiten',len(PROPL),'Lampen',len(LAMPL))
