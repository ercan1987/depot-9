# ================= Bibliothek: Regalwände, Lesegrube, Bücherrampe, Geheimgang in die Gruft
Zn('Bib'); B1=(-28.,-24.,0.,4.4); B2=(-28.,-25.,GY,GY+3.6); LG=(-19.4,-14.6,-9.8,-1.8); GH=(-23.8,-20.6,-34.,-13.4)
rb_=2.6; hb_=2.3; eb_=rb_*math.sin(math.acos(1-hb_/rb_)); LGO=(LG[0]-eb_,LG[1]+eb_,LG[2]-eb_,LG[3]+eb_)
innen((LX1,IZ0),(LX1,IZ1),(-1,0),[(D[0]-IZ0,D[1]-IZ0,D[2],D[3]) for D in(D1,D2,B1,B2)],mu='taefer'); innen((LX0,IZ0),(LX0,IZ1),(1,0),[],mu='taefer')
MB=(-13.4,-9.4,0.,4.4); innen((LX0,IZ1),(LX1,IZ1),(0,-1),[(MB[0]-LX0,MB[1]-LX0,0,MB[3])],mu='taefer'); innen((LX0,IZ0),(LX1,IZ0),(0,1),[(LN[0]-LX0,LN[1]-LX0,0,LN[3])],mu='taefer')
K.floor(LX0,LX1,IZ0,IZ1,0,'parkett',[LGO,GH],dens=8,split=12); K.floor(LX0,LX1,IZ0,IZ1,CE,'eiche',up=False,dens=3.5,split=14); balkend(LX0,LX1,IZ0,IZ1,CE,'x',4.4)
wanne(*LG,-hb_,rb_,hb_,'glatt','Lesegrube',dens=9,fuell='parkett',fmat='teppich',cop='eisen')
tor2('x',LN[0],LN[1],ez0,IZ0,0,LN[3]); spitz('x',LN[0],LN[1],LN[3],[(ez0,-1),(IZ0,1)])
for D in(B1,B2): tor2('z',D[0],D[1],LX1,SX0,D[2],D[3]); spitz('z',D[0],D[1],D[3],[(LX1,-1),(SX0,1)],y0=D[2])
# Galerie: Westseite, Nordende, Lesebrücke, Ostabsatz
deckk(LX0,-20.4,-29.,IZ1,GY); deckk(LX0,LX1,IZ0,-29.,GY); deckk(-20.4,-12.,-18.,-15.,GY); deckk(-12.,LX1,-18.,-12.8,GY); deckk(-12.,LX1,-29.,-24.,GY)
auf((-10.,0,3.4),(-10.,GY,-12.8),3.6,'Bücherrampe','diele',0,(-1,),.5,'taefer')
for a,b in(((-20.4,-15.),(-20.4,2.)),((-20.4,6.),(-20.4,IZ1)),((-20.4,-29.),(-20.4,-18.)),((-20.4,-29.),(-12.,-29.)),((-20.4,-18.),(-12.,-18.)),((-20.4,-15.),(-12.,-15.)),((-12.,-18.),(-8.,-18.)),((-12.,-15.),(-12.,-12.8)),((-12.,-29.),(-12.,-24.)),((-12.,-24.),(-8.,-24.))): gel(a,b,GY,'Büchergalerie')
for x,z in((-20.2,-15.2),(-20.2,-28.8),(-12.2,-28.8),(-12.2,-24.2),(-20.2,3.4 if False else 4.6)): L.box(x-.2,x+.2,0,GY-.35,z-.2,z+.2,'eiche',skip='tb',dens=5)
# Regale an den Wänden (Buchrücken als Textur) und freistehend
def regal(x0,x1,z0,z1,y0,h,seiten,nm=None,dens=7):
    q=dict(n=(0,-1),s=(0,1),w=(-1,0),e=(1,0)); L.box(x0,x1,y0,y0+h,z0,z1,'eiche',skip='b'+seiten,dens=5)
    for k in seiten:
        a,b=dict(n=((x0,z0),(x1,z0)),s=((x0,z1),(x1,z1)),w=((x0,z0),(x0,z1)),e=((x1,z0),(x1,z1)))[k]; K.wall(a,b,y0,y0+h,q[k],'buch',dens=dens); P=L.p[-1]['P']; u=P[...,0] if k in 'ns' else P[...,2]; L.p[-1]['uv']=np.stack([u/3.5,(P[...,1]-y0)/3.5],2)
    if nm:
        if x1-x0>z1-z0: [kante((x0,y0+h,z),(x1,y0+h,z),nm) for z in(z0,z1)]
        else: [kante((x,y0+h,z0),(x,y0+h,z1),nm) for x in(x0,x1)]
regal(LX0,LX0+.5,-13.2,IZ1,0,3.5,'e'); regal(LX0,LX0+.5,-24.,IZ1,GY,3.5,'e'); regal(LX1-.45,LX1,-12.6,-1. if False else 9.9,GY+.0,3.5,'w') if False else None
regal(LX1-.5,LX1,4.2,9.9,0,3.5,'w'); regal(LX1-.5,LX1,-23.8,-17.8,0,3.5,'w'); regal(-20.,-18.4,IZ0,IZ0+.5,0,3.5,'s'); regal(-13.6,-8.,IZ0,IZ0+.5,0,3.5,'s'); regal(-20.,-8.,IZ0,IZ0+.5,GY,3.5,'s')
for x0,x1,z,h in((-19.4,-13.4,-20.4,.85),(-19.4,-13.4,-23.6,1.15)): regal(x0,x1,z-.35,z+.35,0,h,'ns','Bücherregal')   # umgekippte und niedrige Regale
regal(-19.,-12.6,4.4 if False else 3.6,4.3,0,.7,'ns','Bücherregal')
L.quarter((-22.8,0,6.9),(-14.6,0,6.9),(0,0,1),2.6,2.4,.35,'glatt',name='Bücher-Quarter',dmat='eiche',side_mat='buch',dens=9)
spiegelr('bib',(MB[0]+MB[1])/2,0,IZ1,-1,4.,4.4); nische((MB[0]+MB[1])/2,0,IZ1,-1,4.,4.4,.55)
# Geheimgang: steile Rutsche hinter dem Drehregal
K.ramp((-22.2,0,-13.4),(-22.2,BY,-34.),3.2,'gruftb',b=.35,base=None,side='gruftw',und='gruftw',dens=8); lochrand(GH,CK,0,'gruftw'); GHT=(-22.2,0,-13.4)
gel((-20.5,-33.8),(-20.5,-13.6),0,'Geheimgang-Geländer')
