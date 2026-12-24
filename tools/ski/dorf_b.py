# ================= Dorf: Blockhäuser mit Schneedächern, Talstation, Bobbahnhof, Kapelle, Weihnachtsmarkt, Eissee, Wasserloch
Zn('Dorf'); LICHT=[]; FENS=[]
def fenster(c,n,w=.9,h=1.1,col='w',lad='brettr',dens=8):   # warm leuchtendes Sprossenfenster mit Läden, c=(x,y,z) Mitte an der Wand
    c=np.array(c,float); n=np.array([n[0],0,n[1]],float); r=np.array([n[2],0,-n[0]]); q=lambda u,v,d:tuple(c+r*u+np.array([0,v,0])+n*d)
    K.q(q(-w/2,-h/2,.03),q(w/2,-h/2,.03),q(w/2,h/2,.03),q(-w/2,h/2,.03),tuple(n),'neon_'+col,dens=2,solid=False)
    for u0,u1,v0,v1 in((-w/2-.07,-w/2,-h/2-.07,h/2+.07),(w/2,w/2+.07,-h/2-.07,h/2+.07),(-w/2,w/2,h/2,h/2+.07),(-w/2-.1,w/2+.1,-h/2-.12,-h/2),(-.025,.025,-h/2,h/2),(-w/2,w/2,-.025,.025)):
        K.q(q(u0,v0,.07),q(u1,v0,.07),q(u1,v1,.07),q(u0,v1,.07),tuple(n),'putz',dens=5,solid=False)
    if lad:
        for s in(-1,1): u0,u1=sorted((s*(w/2+.09),s*(w/2+.09+w*.48))); K.q(q(u0,-h/2,.06),q(u1,-h/2,.06),q(u1,h/2,.06),q(u0,h/2,.06),tuple(n),lad,dens=5,solid=False)
    FENS.append([*[round(float(v),2) for v in c+n*.5],w*h])
def tuer(c,n,w=1.1,h=2.1,mat='brettr'):
    c=np.array(c,float); n=np.array([n[0],0,n[1]],float); r=np.array([n[2],0,-n[0]]); q=lambda u,v,d:tuple(c+r*u+np.array([0,v,0])+n*d); K.q(q(-w/2,0,.05),q(w/2,0,.05),q(w/2,h,.05),q(-w/2,h,.05),tuple(n),mat,dens=7,solid=False)
    for u0,u1,v0,v1 in((-w/2-.1,-w/2,0,h+.1),(w/2,w/2+.1,0,h+.1),(-w/2,w/2,h,h+.1)): K.q(q(u0,v0,.08),q(u1,v0,.08),q(u1,v1,.08),q(u0,v1,.08),tuple(n),'brett',dens=5,solid=False)
    K.q(q(-w*.25,h*.55,.07),q(w*.25,h*.55,.07),q(w*.25,h*.85,.07),q(-w*.25,h*.85,.07),tuple(n),'neon_w',dens=2,solid=False)
def satteldach(x0,x1,z0,z1,ye,rise,ov=.9,ax='x',nm='Schneedach',snow=.38,licht=True,step=6):
    """Dach mit Schneelast: First längs ax, Traufe auf Höhe ye an der Wand; Trauf- und Firstkante grindbar"""
    a0,a1=(x0-ov*.7,x1+ov*.7) if ax=='x' else (z0-ov*.7,z1+ov*.7); m=(z0+z1)/2 if ax=='x' else (x0+x1)/2; hb=(z1-z0)/2 if ax=='x' else (x1-x0)/2; sl=rise/hb; e=hb+ov; yr=ye+rise; P3=lambda a,o,y:(a,y,m+o) if ax=='x' else (m+o,y,a); nA=max(1,int((a1-a0)/step)); AA=np.linspace(a0,a1,nA+1)
    prof=[(0.,yr+snow+.02),(.5,yr+snow-.5*sl+.02)]+[(o,yr+snow-o*sl) for o in np.linspace(1.,e-.35,5)]+[(e-.12,yr+snow-(e-.12)*sl-.05),(e+.03,yr+snow*.55-e*sl),(e+.02,yr+.02-e*sl)]
    for s in(-1,1):
        L.patch(orient([[P3(a,s*o,y) for o,y in prof] for a in AA],lambda p:(0,1,.3*s) if ax=='x' else (.3*s,1,0)),'schnee',dens=6,surf='snow'); L.patch(orient([[P3(a,0,yr-.14),P3(a,s*e,yr-.14-e*sl)] for a in AA],DN),'planks',dens=4); L.patch(orient([[P3(a,s*(e+.01),yr-.16-e*sl),P3(a,s*(e+.01),yr+.03-e*sl)] for a in AA],lambda p:(0,0,s) if ax=='x' else (s,0,0)),'brett',dens=5)
        ty_=yr+snow-(e-.10)*sl+.02; L.rail(nm+' Traufe',[P3(a0+.2,s*(e-.05),ty_),P3(a1-.2,s*(e-.05),ty_)],'ledge',group='%s%.0f%.0f%+d'%(nm,x0,z0,s))
        for a,n in((a0,-1),(a1,1)): L.patch(orient([[P3(a,s*o,y),P3(a,s*o,yr-.15-o*sl)] for o,y in prof[:-1]],lambda p:(n,0,0) if ax=='x' else (0,0,n)),'schnee',dens=5); L.beam(P3(a+n*.03,0,yr-.06),P3(a+n*.03,s*e,yr-.06-e*sl),.05,.26,'brettr',dens=5,solid=False)
        if licht:
            n_=int((a1-a0)/.55); [LICHT.append([*[round(float(v),2) for v in P3(a0+(a1-a0)*(i+.5)/n_,s*(e+.05),yr-.10-e*sl-.10*(i%2))],i%5]) for i in range(n_)]
    L.rail(nm+' First',[P3(a0+.2,0,yr+snow+.05),P3(a1-.2,0,yr+snow+.05)],'ledge',group='%s First%.0f%.0f'%(nm,x0,z0)); return yr+snow
def haus(x0,x1,z0,z1,y0,hw,rise,ax='x',mat='blockholz',ov=.9,nm='Schneedach',sockel=True,seiten='nswe',tueren=(),fen=True,lad='brettr',licht=True,ogr=2.6):
    """Blockhaus: Wände, Giebel, Fensterreihen je Stockwerk, Dach"""
    for k,a,b,n in(('n',(x0,z0),(x1,z0),(0,-1)),('s',(x0,z1),(x1,z1),(0,1)),('w',(x0,z0),(x0,z1),(-1,0)),('e',(x1,z0),(x1,z1),(1,0))):
        g=(ax=='x' and k in'we') or (ax=='z' and k in'ns')
        if sockel: K.wall(a,b,y0-.6,y0+.55,n,'concwall',dens=5)
        K.wall(a,b,y0+(.55 if sockel else -.6),y0+hw,n,mat,dens=7)
        A=np.array(a,float);B_=np.array(b,float); ln_=np.linalg.norm(B_-A); d=(B_-A)/ln_
        if g: L.patch(orient([[(A[0]+d[0]*ln_*t,y0+hw,A[1]+d[1]*ln_*t),(A[0]+d[0]*ln_*t,y0+hw+rise*(1-abs(2*t-1))+.001,A[1]+d[1]*ln_*t)] for t in(0,.25,.5,.75,1)],lambda p:(n[0],0,n[1])),'schalung' if False else 'schindel',dens=6)
        if fen and k in seiten:
            m=max(1,int((ln_-1.2)/2.6))
            for f in range(max(1,int(hw/ogr))):
                for i in range(m):
                    s=(i+.5)*ln_/m; p=A+d*s; y=y0+1.55+f*ogr
                    if y+.7>y0+hw or any(t[0]==k and abs(t[1]-s)<1.3 and f==0 for t in tueren): continue
                    fenster((p[0],y,p[1]),n,lad=lad)
            if g and rise>2.2: p=A+d*ln_/2; fenster((p[0],y0+hw+rise*.36,p[1]),n,.8,.9,lad=None)
        for t in tueren:
            if t[0]==k: p=A+d*t[1]; tuer((p[0],y0+.02,p[1]),n)
    return satteldach(x0,x1,z0,z1,y0+hw,rise,ov,ax,nm,licht=licht)
def treppchen(x,z,w,d,ax,s): pass
# Chalets im Osten, Hotel und Skiverleih im Süden, Fischerhütte am See
haus(36.,46.,33.,42.,0.,5.2,3.4,'x',tueren=(('w',4.5),),nm='Chalet Edelweiß'); haus(50.,59.,30.,41.,0.,5.2,3.2,'z',mat='schalung',tueren=(('w',5.5),),nm='Chalet Zirbel',lad='brett')
haus(30.,46.,51.,60.,0.,7.8,3.6,'x',tueren=(('n',8.),),nm='Hotel Lawinchen',mat='putz'); haus(-24.,-10.,55.6,62.4,0.,3.,2.6,'x',tueren=(('n',7.),),nm='Skiverleih'); haus(-64.,-57.6,39.,46.,.0,2.6,2.4,'z',tueren=(('e',3.5),),nm='Fischerhütte')
[K.slab(30.5+i*0,45.5,49.7,51.,y,'planks','brett',th=.14,dens=7) for i,y in enumerate((2.9,5.5))]; [gelaender((30.6,49.8),(45.4,49.8),y,'Hotelbalkon',mat='brett',step=1.6) for y in(2.9,5.5)]; [L.box(x-.09,x+.09,0,5.4,49.74,49.92,'brett',skip='tb',dens=4) for x in(30.7,35.6,40.4,45.3)]
K.ramp((23.,0,50.4),(30.5,2.9,50.4),2.0,'planks',b=.3,und='brett',side='brett',th=.16,dens=8)
# Kapelle mit Turm (Glocke im Spiel)
haus(50.,57.,47.,58.,0.,4.6,3.8,'z',mat='putz',nm='Kapelle',tueren=(('n',3.5),),licht=False,lad=None)
TW_=(51.8,55.2,44.2,47.6); 
for y0,y1,m in((-.5,9.,'putz'),): [K.wall(a,b,y0,y1,n,m,dens=6) for a,b,n in(((TW_[0],TW_[2]),(TW_[1],TW_[2]),(0,-1)),((TW_[0],TW_[3]),(TW_[1],TW_[3]),(0,1)),((TW_[0],TW_[2]),(TW_[0],TW_[3]),(-1,0)),((TW_[1],TW_[2]),(TW_[1],TW_[3]),(1,0)))]
K.floor(TW_[0]-.2,TW_[1]+.2,TW_[2]-.2,TW_[3]+.2,9.,'planks',dens=7); K.floor(TW_[0]-.2,TW_[1]+.2,TW_[2]-.2,TW_[3]+.2,8.8,'brett',up=False,dens=4); [L.box(x-.2,x+.2,9.,11.4,z-.2,z+.2,'brett',skip='tb',dens=5) for x in(TW_[0]+.1,TW_[1]-.1) for z in(TW_[2]+.1,TW_[3]-.1)]
kx,kz=(TW_[0]+TW_[1])/2,(TW_[2]+TW_[3])/2; tuer((kx,0.02,TW_[2]),(0,-1),1.4,2.6); [fenster((kx,y,TW_[2]),(0,-1),.7,1.2,lad=None) for y in(4.6,7.2)]
P=[(2.5,11.3),(2.2,11.9),(1.0,14.),(.25,17.2),(.0,17.6)]; lathe((kx,0,kz),[(r_*1.,y) for r_,y in P],'kupfer',lambda p:(p[0]-kx,1.,p[2]-kz),seg=8,parts=4,dens=6); K.floor(kx-1.75,kx+1.75,kz-1.75,kz+1.75,11.35,'brett',up=False,dens=4); L.tube([(kx,17.4,kz),(kx,18.6,kz)],.04,'gelb',seg=6,dens=5)
# Talstation des Sessellifts: offenes Dach auf Pfosten; Bobbahnhof mit Bahnsteigen
def offenes_dach(x0,x1,z0,z1,h,rise,nm,ax='x',ps=None):
    r_=satteldach(x0,x1,z0,z1,h,rise,.8,ax,nm)
    for x in(x0+.2,x1-.2):
        for z in np.linspace(z0+.3,z1-.3,ps or 3): L.box(x-.14,x+.14,-.4,h+.05,z-.14,z+.14,'brett',skip='tb',dens=5)
    for x in(x0+.2,x1-.2): L.beam((x,h-.1,z0),(x,h-.1,z1),.2,.26,'brett',dens=5)
    return r_
offenes_dach(22.4,33.6,13.,20.,4.8,2.2,'Talstation'); offenes_dach(-28.4,-19.6,16.,31.,4.4,2.2,'Bobbahnhof','z',4)
for x0,x1,e_ in((-22.6,-20.2,0),(-27.8,-25.4,1)):
    L.box(x0,x1,-.3,.82,16.,31.,'planks',skip='b',top='steg',dens=8); x=(x0,x1)[1-e_] if False else (x1 if e_==0 else x0); L.rail('Bahnsteigkante',[(x,.85,16.2),(x,.85,30.8)],'ledge',group='Bobsteig%d'%e_); K.ramp(((x0+x1)/2,0,35.4),((x0+x1)/2,.82,31.),2.3,'planks',b=.2,base=-.2,side='brett',dens=8)
K.ramp((-16.4,0,23.),(-20.2,.82,23.),3.4,'planks',b=.2,base=-.2,side='brett',dens=8)
# Garage der Pistenraupe
haus(48.,60.,13.6,19.6,0.,4.4,2.,'x',mat='schalung',nm='Garage',fen=False); K.q((50.,0,19.63),(58.,0,19.63),(58.,3.8,19.63),(50.,3.8,19.63),(0,0,1),'alu',dens=6,solid=False)
# Weihnachtsmarkt: Buden rund um den Baum
BUD=[]
def bude(x,z,a,mat,i):
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); q=lambda u,y,v:(x+u*c+v*s,y,z-u*s+v*c); W2,D2=1.5,1.05   # Front zeigt nach +v
    N=lambda u,v:(u*c+v*s,0,-u*s+v*c)
    for u0,v0,u1,v1,y1,n in((-W2,-D2,W2,-D2,2.35,(0,-1)),(-W2,-D2,-W2,D2,2.35,(-1,0)),(W2,-D2,W2,D2,2.35,(1,0)),(-W2,D2,W2,D2,1.0,(0,1))): K.q(q(u0,-.2,v0),q(u1,-.2,v1),q(u1,y1,v1),q(u0,y1,v0),N(*n),mat,dens=7)
    K.q(q(-W2-.1,1.0,D2-.25),q(W2+.1,1.0,D2-.25),q(W2+.1,1.0,D2+.3),q(-W2-.1,1.0,D2+.3),(0,1,0),'planks',dens=8); K.q(q(-W2+.1,1.05,-D2+.06),q(W2-.1,1.05,-D2+.06),q(W2-.1,2.2,-D2+.06),q(-W2+.1,2.2,-D2+.06),N(0,1),'brett',dens=5,solid=False); K.q(q(-W2,1.,D2-.3),q(W2,1.,D2-.3),q(W2,1.,-D2),q(-W2,1.,-D2),(0,1,0),'brett',dens=4,solid=False)
    [L.beam(q(u,1.0,D2-.05),q(u,2.4,D2-.05),.1,.1,'brett',dens=5) for u in(-W2+.05,W2-.05)]
    R=[(-D2-.35,2.3),(-.1,3.05),(.1,3.05),(D2+.75,2.12),(D2+.78,1.95)]; Q=[[q(u,y,v) for v,y in R] for u in(-W2-.35,0,W2+.35)]; L.patch(orient(Q,UP),'schnee',dens=7,surf='snow'); L.patch(orient([[q(u,y-.22,v) for v,y in(R[0],R[1],R[2],R[3])] for u in(-W2-.35,W2+.35)],DN),'brettr',dens=5)
    for u in(-W2-.35,W2+.35): sg=1 if u>0 else -1; L.patch(orient([[q(u,y,v),q(u,y-.24,v)] for v,y in R[:4]],lambda p:N(sg,0)),'schnee',dens=5,solid=False)
    p0,p1=q(-W2-.3,2.16,D2+.72),q(W2+.3,2.16,D2+.72); L.rail('Budendach',[p0,p1],'ledge',group='Bude%d'%i); [LICHT.append([*[round(float(v),2) for v in np.array(q(-W2-.3+(2*W2+.6)*(j+.5)/8,1.88-.06*(j%2),D2+.8))],j%5]) for j in range(8)]; LAMPL.append([*[round(float(v),2) for v in q(0,2.0,.3)],26,1.,.66,.34]); BUD.append([x,z,a])
for i,(x,z,a,m) in enumerate(((-7.6,29.,90,'brettr'),(-8.6,34.6,80,'brettg'),(18.8,28.,270,'brettr'),(19.6,34.,265,'brettb'),(18.6,39.6,240,'brettg'),(1.,21.6,0,'brettb') if False else (30.,28.,215,'brettr'))): bude(x,z,a,m,i)
# Baumsockel: runde Bank zum Grinden
lathe((TRC[0],0,TRC[1]),[(2.6,-.1),(2.6,.5),(2.1,.5),(2.1,-.1)],'eis',lambda p:(p[0]-TRC[0],2.,p[2]-TRC[1]),seg=32,dens=7) if False else None
lathe((TRC[0],0,TRC[1]),[(2.7,-.1),(2.7,.48)],'gletscher',lambda p:(p[0]-TRC[0],0,p[2]-TRC[1]),seg=32,dens=7); ring=[(TRC[0]+2.68*math.cos(a),.5,TRC[1]+2.68*math.sin(a)) for a in np.linspace(0,2*math.pi,41)[:-1]]; K.disc((TRC[0],.48,TRC[1]),2.7,'schnee',1,32,dens=6); L.tube(ring,.05,'eis',seg=6,dens=6,closed=True); L.rail('Baumrand',[(x,.55,z) for x,_,z in ring],'ledge',closed=True)
# Schnee-Quarter am Dorfrand, Eisbar, Rails auf dem Platz
L.quarter((-6.,0,56.4),(23.,0,56.4),(0,0,1),3.0,3.2,1.6,'schnee',name='Dorf-Quarter',side_mat='schneeb',back=True,dens=6.5,cop='eis'); L.quarter((-55.6,0,53.) if False else (-54.,0,57.4),(-32.,0,57.4),(0,0,1),2.8,2.9,1.2,'schnee',name='See-Quarter',side_mat='schneeb',back=True,dens=6.,cop='eis')
pult(-17.,-11.,26.4,27.2,0,.5,'Eisbar','gletscher','eis'); pult(-17.,-11.,29.6,30.2,0,.72,'Eisbar','gletscher','eis'); handrail([(-1.,.5,49.6),(5.,.5,49.6),(10.,.3,49.6)],'Platz-Rail',[((-.6,.5,49.6),0),((4.6,.5,49.6),0),((9.4,.33,49.6),0)],r=.05,mat='frot'); schneekicker(28.6,38.,3.4,4.,1.2) if False else None
for (x,z,d) in((-14.,33.,(1,0)),(27.6,40.6,(-1,0))): kicker((x,0,z),d,3.0,3.,.85,'schnee','schneeb')
# Wasserloch zum Drübergleiten (Pond Skim): Mulde mit flachem Wasser
lochrand(HW,-.55,0.,'gletscher'); K.floor(*HW,-.55,'eis',dens=6); L.box(HW[0]-.3,HW[0],0,.25,HW[2],HW[3],'eis',skip='b',dens=6); L.box(HW[1],HW[1]+.3,0,.25,HW[2],HW[3],'eis',skip='b',dens=6); [L.rail('Wasserlochkante',[(x,.28,HW[2]+.2),(x,.28,HW[3]-.2)],'ledge',group='Wasserloch%.0f'%x) for x in(HW[0]-.15,HW[1]+.15)]
# Steg am Eissee
K.slab(-57.2,-52.4,40.6,42.6,.22,'planks','brett',th=.14,dens=9); L.rail('Bootssteg',[(-57.,.25,40.6),(-52.5,.25,40.6)],'ledge',group='Steg0'); L.rail('Bootssteg',[(-57.,.25,42.6),(-52.5,.25,42.6)],'ledge',group='Steg1')
