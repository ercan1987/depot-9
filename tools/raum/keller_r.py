# ================= Maschinendeck (y -8): Kühlbecken, Halfpipe, Windkanal, Rohre
Zn('Keller'); BX0,BX1,BZ0,BZ1=-18.,54.,-54.,-18.; CK=-.5; SR2=(45.2,49.8,-48.,-28.); LH=(LF[0]-1.45,LF[0]+1.45,LF[1]-1.45,LF[1]+1.45)
for a,b,n in(((BX0,BZ0),(BX1,BZ0),(0,1)),((BX0,BZ1),(BX1,BZ1),(0,-1)),((BX0,BZ0),(BX0,BZ1),(1,0)),((BX1,BZ0),(BX1,BZ1),(-1,0))): wandl(a,b,BY,CK,n,'wandd',dens=5.5)
KBQ=(2.,13.4,-41.6,-32.6); KR_=2.7; KH_=2.7; kb=KR_*math.sin(math.acos(max(-1,1-KH_/KR_))); KO=(KBQ[0]-kb,KBQ[1]+kb,KBQ[2]-kb,KBQ[3]+kb)
K.floor(BX0,BX1,BZ0,BZ1,BY,'dunkel',[KO],dens=7.5,split=12); K.floor(BX0,BX1,BZ0,BZ1,CK,'wandd0',[KR,SR2,LH],up=False,dens=3,split=14)
wanne(*KBQ,BY-KH_,KR_,KH_,'schale','Kühlbecken',dens=9,fuell='dunkel',fmat='schalet')
L.quarter((23.,BY,-46.4),(42.,BY,-46.4),(0,0,-1),3.1,3.,4.45,'schale',name='Turbinen-Halfpipe',side_mat='wandd',dmat='hex',dens=9)
L.quarter((23.,BY,-39.6),(42.,BY,-39.6),(0,0,1),3.1,3.,1.6,'schale',name='Turbinen-Halfpipe',side_mat='wandd',dmat='hex',dens=9,back=True)
K.ramp((18.4,BY,-37.),(23.,BY+3.,-35.7),2.,'hex') if False else None
kante((23.2,BY+3.02,-34.92),(41.8,BY+3.02,-34.92),'Halfpipe-Rückkante')
auf((14.6,BY,-51.8),(23.,BY+3.,-51.8),4.,'Halfpipe-Aufgang','hex',BY,(1,)); K.floor(23.,23.02,-53.8,-49.8,BY+3,'hex') if False else None
# Schacht-Rampe ins Freie
K.ramp((47.5,0,-28.),(47.5,BY,-48.),4.6,'hex',b=.4,base=None,side='wandd',und='wandd',dens=9); lochrand(SR2,CK,0,'oranger')
# Rohrleitungen zum Grinden
for y,z,x0,x1,nm in((BY+.7,-28.2,-9.,17.,'Kühlrohr'),(BY+1.2,-25.6,-9.,17.,'Heizrohr'),(BY+.8,-31.4,25.,42.,'Treibstoffrohr')):
    L.tube([(x0,y,z),(x1,y,z)],.16,'kupfer' if nm!='Treibstoffrohr' else 'oranger',seg=10,dens=7,solid=True); L.rail(nm,[(x0,y+.16,z),(x1,y+.16,z)],'metal'); [L.box(x-.1,x+.1,BY,y-.05,z-.1,z+.1,'stahl',skip='tb',dens=5) for x in np.linspace(x0+.6,x1-.6,4)]
# Windkanal an der Südwand: Rückwand mit Gebläse im Osten
for x0,x1 in((26.8,32.),(36.,46.)): L.box(x0,x1,BY,BY+2.4,-22.6,-22.2,'oranger',skip='b',dens=7); kante((x0,BY+2.42,-22.4),(x1,BY+2.42,-22.4),'Windkanal')
for x,h in((50.,BY+1.2),): kiste(50.6,54.,-34.,-30.,BY,BY+1.2,'petrol','Pumpe','nsw')
kiste(-18.,-14.,-24.6,-18.,BY,BY+1.1,'weissr','Schaltkasten','ne'); kiste(16.,19.6,-23.8,-20.4,BY,BY+1.4,'petrol','Pumpe','nswe')
for a,b,x in((-46.,-36.,-17.99),):   # Bank an der Westwand
    K.q((-15.,BY,a),(-15.,BY,b),(-18.,BY+2.,b),(-18.,BY+2.,a),(1,1,0),'petrol',dens=9,surf='ramp_concrete')
    for z,s in((a,-1),(b,1)): K.q((-15.,BY,z),(-18.,BY,z),(-18.,BY+2.,z),(-18.,BY+2.,z),(0,0,s),'petrol',dens=6)
for x in(-4.,19.6,36.):
    for z in(-19.2,): L.tube([(x,BY,z),(x,CK,z)],.4,'stahl',seg=12,dens=5,solid=True)
for z in(-22.,-28.,-36.,-44.): L.tube([(BX0+.1,CK-.6,z),(BX1-.1,CK-.6,z)],.22,'kupfer',seg=8,dens=3)
