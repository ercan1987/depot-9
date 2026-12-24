# ================= Trockener Burggraben: eine Halfpipe rund um den Palas, runde Ecken, drei Brücken
Zn('Graben'); GI=(-27.,27.,-37.,13.); gr=4.; GW=9.4; GR=3.0; GT_=2.7; gph=math.acos(1-GT_/GR); goff=GR*math.sin(gph)
def pfad(x0,x1,z0,z1,r,ds=3.0,na=9):   # Rechteck mit runden Ecken: Liste von (Art, [(Punkt, Normale nach außen)], Mitte)
    S=[]; E_=[((x1-r,z0+r),-90),((x1-r,z1-r),0),((x0+r,z1-r),90),((x0+r,z0+r),180)]; G_=[((x0+r,z0),(x1-r,z0),(0,-1)),((x1,z0+r),(x1,z1-r),(1,0)),((x1-r,z1),(x0+r,z1),(0,1)),((x0,z1-r),(x0,z0+r),(-1,0))]
    for (a,b,n),(c,w) in zip(G_,E_):
        k=max(1,int(math.dist(a,b)/ds)); S.append(('g',[((a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k),n) for i in range(k+1)],None))
        A=np.radians(np.linspace(w,w+90,na)); S.append(('e',[((c[0]+r*math.cos(q),c[1]+r*math.sin(q)),(math.cos(q),math.sin(q))) for q in A],c))
    return S
ph_=np.linspace(0,gph,12); PRI=[(goff-GR*math.sin(t),-GT_+GR*(1-math.cos(t))) for t in ph_[::-1]]; PRA=[(GW-goff+GR*math.sin(t),-GT_+GR*(1-math.cos(t))) for t in ph_]
BRK=[('s',5.2,11.2),('o',-12.,-8.),('n',-18.,-14.)]   # Brücken: Seite, von, bis
GP=pfad(*GI,gr)
for art,seg_,c in GP:
    st=6
    for i in range(0,len(seg_)-1,st):
        q=seg_[i:i+st+1]; F=lambda pr:[[(p[0]+n[0]*d,y,p[1]+n[1]*d) for d,y in pr] for p,n in q]; m=q[len(q)//2][1]
        L.patch(orient(F(PRI),lambda p,m=m:(m[0],1.2,m[1])),'glatt',dens=8,surf='ramp_concrete'); L.patch(orient(F(PRA),lambda p,m=m:(-m[0],1.2,-m[1])),'glatt',dens=8,surf='ramp_concrete'); L.patch(orient(F([(goff,-GT_),(GW/2,-GT_),(GW-goff,-GT_)]),UP),'glattm',dens=8,surf='ramp_concrete')
        L.patch(orient(F([(-.45,0.),(0.,0.)]),UP),'quader',dens=6); L.patch(orient(F([(GW,0.),(GW+.45,0.)]),UP),'quader',dens=6)
    # Kanten: an den Brücken unterbrochen
    for d,s in((0.,-1),(GW,1)):
        pts=[(p[0]+n[0]*d,.0,p[1]+n[1]*d) for p,n in seg_]; n0=seg_[0][1]; nm='Graben innen' if s<0 else 'Graben außen'
        L.tube(pts,.05,'eisen',seg=8,dens=5)
        if art=='g':
            ax=0 if n0[1] else 1; side={(0,-1):'n',(1,0):'o',(0,1):'s',(-1,0):'w'}[n0]; a,b=(pts[0][0],pts[-1][0]) if ax==0 else (pts[0][2],pts[-1][2]); lo,hi=sorted((a,b)); ls=[(lo,hi)]
            for k,u,v in BRK:
                if k==side: ls=[z for (l,h) in ls for z in((l,u-.5),(v+.5,h))]
            for l,h in ls:
                P=[(l,.05,pts[0][2]),(h,.05,pts[0][2])] if ax==0 else [(pts[0][0],.05,l),(pts[0][0],.05,h)]; o=(n0[0]*s,n0[1]*s); L.rail(nm,P,'coping',out=[float(o[0]),float(o[1])],lip=True,group='%s%s%.0f'%(nm,side,l))
        else:
            L.rail(nm,[(x,.05,z) for x,y,z in pts],'coping',lip=True,out='pool',group='%se%.0f%.0f'%(nm,c[0],c[1])); m=seg_[len(seg_)//2][1]; L.rails[-1]['c']=list(c) if s>0 else [c[0]+m[0]*60.,c[1]+m[1]*60.]
GA=(GI[0]-GW,GI[1]+GW,GI[2]-GW,GI[3]+GW); gra=gr+GW   # Außenkante
# Bermen zwischen Mauer und Graben
def eckb(c,w,r0,mat,innen_):   # Fläche zwischen Bogen und rechtwinkliger Ecke
    A=np.radians(np.linspace(w,w+90,13)); q=[]
    for a in A: d=np.array([math.cos(a),math.sin(a)]); m=max(abs(d[0]),abs(d[1])); q.append([(c[0]+d[0]*r0,0,c[1]+d[1]*r0),(c[0]+d[0]*r0/m,0,c[1]+d[1]*r0/m)])
    L.patch(orient(q,UP),mat,dens=6); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/geo.TILE[mat],Q[...,2]/geo.TILE[mat]],2)
bi=.45; I_=(GI[0]+bi,GI[1]-bi,GI[2]+bi,GI[3]-bi); ri=gr-bi
for x0,x1,z0,z1 in((I_[0]+ri,I_[1]-ri,ez1,I_[3]),(I_[0]+ri,I_[1]-ri,I_[2],ez0),(I_[0],ex0,I_[2]+ri,I_[3]-ri),(ex1,I_[1],I_[2]+ri,I_[3]-ri)): K.floor(x0,x1,z0,z1,0,'erde2',[(OT[0],OT[1],IZ1,20.)] if z0==ez1 else [],dens=6,split=13)
K.floor(OT[0],OT[1],ez1,I_[3]+.45,0,'kopf',dens=7)
for sx,sz,w in((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)):   # Bermenecken: Viertelkreis bis zur Mauerecke
    c=((I_[1]-ri) if sx>0 else (I_[0]+ri),(I_[3]-ri) if sz>0 else (I_[2]+ri)); A=np.radians(np.linspace(w,w+90,13)); L.patch(orient([[(c[0],0,c[1]),(c[0]+ri*math.cos(a),0,c[1]+ri*math.sin(a))] for a in A],UP),'erde2',dens=6); Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/5.,Q[...,2]/5.],2)
# Brücken
def bruecke(ax,s0,s1,q0,q1,mat,seite,nm,w_=.35):
    y=.0
    if ax=='z': K.floor(s0,s1,q0-.45,q1+.45,.012,mat,dens=8); K.floor(s0,s1,q0-.2,q1+.2,-w_,seite,up=False,dens=5); [K.wall((s,q0-.45),(s,q1+.45),-w_,.012,(d,0),seite,dens=6) for s,d in((s0,-1),(s1,1))]
    else: K.floor(q0-.45,q1+.45,s0,s1,.012,mat,dens=8); K.floor(q0-.2,q1+.2,s0,s1,-w_,seite,up=False,dens=5); [K.wall((q0-.45,s),(q1+.45,s),-w_,.012,(0,d),seite,dens=6) for s,d in((s0,-1),(s1,1))]
bruecke('z',OT[0],OT[1],GI[3],GA[3],'torholz','eiche','Zugbrücke'); bruecke('x',OD[0],OD[1],GI[1],GA[1],'pflast','quader','Steinbrücke'); bruecke('z',LN[0],LN[1],GA[2],GI[2],'diele','eiche','Nordsteg')
for s in(OD[0],OD[1]): q=.4; L.box(GI[1]-.4,GA[1]+.4,0,.62,s-(q if s==OD[0] else 0),s+(0 if s==OD[0] else q),'quader',skip='b',dens=6); L.rail('Steinbrücke',[(GI[1]-.3,.66,s),(GA[1]+.3,.66,s)],'ledge',group='Steinbr%.0f'%s); L.tube([(GI[1]-.3,.62,s),(GA[1]+.3,.62,s)],.04,'eisen',seg=6,dens=5)
for x in(OT[0]-.05,OT[1]+.05):   # Zugketten: von der Brücke hinauf zur Mauer, grindbar
    p=[(x,.5,GA[3]-.6),(x,7.4,ez1+.25)]; L.tube(p,.075,'eisen',seg=8,dens=6,solid=True); L.rail('Zugkette',[(v[0],v[1]+.075,v[2]) for v in p],'metal',group='Zugkette%.0f'%x); L.box(x-.14,x+.14,0,.5,GA[3]-.75,GA[3]-.45,'eisen',skip='b',dens=5)
for x in LN[:2]: gel((x,GA[2]),(x,GI[2]),0,'Nordsteg-Geländer')
# Brückenpfeiler im Graben
# Die Brücken spannen frei über den Graben: kein Pfeiler in der Fahrspur
