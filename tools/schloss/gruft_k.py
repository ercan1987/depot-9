# ================= Gruft auf -11 m: Pfeilerhalle, Taufbecken, Sargreihen, Schatzkammer, Beinhaus
Zn('Gruft'); BX0,BX1,BZ0,BZ1=-54.,26.,-44.,12.; SK=(-41.,-29.,-27.,-13.); BH_=(6.,20.,-14.,5.); SKT=(-22.4,-18.4); BHT=(-6.4,-2.4); BHN=(10.6,14.6)
GP_=(-17.,-7.,-9.,-2.); gr_,gh_=2.4,2.1; ge_=gr_*math.sin(math.acos(1-gh_/gr_)); GPL=(GP_[0]-ge_,GP_[1]+ge_,GP_[2]-ge_,GP_[3]+ge_)
K.floor(BX0,BX1,BZ0,BZ1,BY,'gruftb',[GPL],dens=6.5,split=13); wanne(*GP_,BY-gh_,gr_,gh_,'glattm','Gruftbecken',dens=9,fuell='gruftb',cop='eisen')
K.floor(BX0,BX1,BZ0,BZ1,CK,'gruftw',[GH,GRB,QB,LH],up=False,dens=3.6,split=14); lochrand(LH,CK,0,'gruftw')
_q=Ring=None
A_=np.linspace(0,2*math.pi,33)   # Ecken der Deckenöffnung unter dem runden Brunnenschacht
def rsq(c,r,h,y,mat,ref,uvs=4.):
    Q=[]
    for a in A_: d=np.array([math.cos(a),math.sin(a)]); m=max(abs(d[0]),abs(d[1])); Q.append([(c[0]+d[0]*r,y,c[1]+d[1]*r),(c[0]+d[0]*h/m,y,c[1]+d[1]*h/m)])
    for i in range(0,32,8): L.patch(orient(Q[i:i+9],ref),mat,dens=4); P=L.p[-1]['P']; L.p[-1]['uv']=np.stack([P[...,0]/uvs,P[...,2]/uvs],2)
rsq(BRU,BRR,2.6,CK,'gruftw',DN)
wandl((BX0,BZ0),(BX1,BZ0),BY,CK,(0,1),'gruftw',dens=5,split=13); wandl((BX0,BZ1),(BX1,BZ1),BY,CK,(0,-1),'gruftw',dens=5,split=13); wandl((BX0,BZ0),(BX0,BZ1),BY,CK,(1,0),'gruftw',dens=5,split=13); wandl((BX1,BZ0),(BX1,BZ1),BY,CK,(-1,0),'knochen',dens=5,split=13)
# Schatzkammer und Beinhaus: geschlossene Kammern mit Tür
def kammer(b,mi,ma,tueren):   # tueren: (Seite,s0,s1,h)
    x0,x1,z0,z1=b; t=.7
    for sd_,a,b_,n,ao,bo in(('n',(x0,z0),(x1,z0),(0,1),(x0-t,z0-t),(x1+t,z0-t)),('s',(x0,z1),(x1,z1),(0,-1),(x0-t,z1+t),(x1+t,z1+t)),('w',(x0,z0),(x0,z1),(1,0),(x0-t,z0-t),(x0-t,z1+t)),('e',(x1,z0),(x1,z1),(-1,0),(x1+t,z0-t),(x1+t,z1+t))):
        i=0 if sd_ in'ns' else 1; T=[q for q in tueren if q[0]==sd_]; wandl(a,b_,BY,CK,n,mi,[(q[1]-a[i],q[2]-a[i],BY,BY+q[3]) for q in T],dens=5,split=13); wandl(ao,bo,BY,CK,(-n[0],-n[1]),ma,[(q[1]-ao[i],q[2]-ao[i],BY,BY+q[3]) for q in T],dens=5,split=13)
        for q in T: l=sorted((a[1-i],ao[1-i])); tor2('x' if i==0 else 'z',q[1],q[2],l[0],l[1],BY,BY+q[3]); spitz('x' if i==0 else 'z',q[1],q[2],BY+q[3],[(l[0],-1),(l[1],1)],y0=BY)
kammer(SK,'quader','gruftw',[('e',*SKT,3.8)]); kammer(BH_,'knochen','gruftw',[('w',*BHT,3.8),('n',*BHN,3.8)])
# Pfeiler mit Gewölberippen
PFG=[(x,z) for x in(-47.,-37.,-27.,-17.,-7.,3.,13.) for z in(-33.4,) if abs(x+22.2)>3.]+[(-27.,z) for z in(-6.,4.)]+[(-37.,-6.),(-37.,3.),(-1.,-17.),(-13.,-17.),(1.6,5.4),(-22.,-10.6) if False else (-25.4 if False else -20.,5.2)]
for x,z in PFG:
    L.box(x-.6,x+.6,BY,BY+.7,z-.6,z+.6,'quader',skip='b',dens=5); saeule(x,z,BY+.7,CK,.42,'quader',kap=False); L.box(x-.7,x+.7,CK-.5,CK,z-.7,z+.7,'quader',skip='t',dens=4)
    for dx,dz in((1,0),(-1,0),(0,1),(0,-1)): L.tube([(x+dx*(.4+2.2*t*t),CK-2.2+2.2*math.sin(t*math.pi/2),z+dz*(.4+2.2*t*t)) for t in np.linspace(0,1,6)],.14,'quader',seg=6,dens=4)
# Särge als Kanten, offene Gräber, Kanäle
def sarg(x0,x1,z0,z1,h=.7,nm='Sarkophag'): L.box(x0,x1,BY,BY+h*.72,z0+.06,z1-.06,'gruftw',skip='b',dens=7); L.box(x0-.05,x1+.05,BY+h*.72,BY+h,z0-.02,z1+.02,'quader',dens=8); ax=x1-x0>z1-z0; [kante((x0,BY+h,z),(x1,BY+h,z),nm) if ax else None for z in(z0,z1)] if ax else [kante((x,BY+h,z0),(x,BY+h,z1),nm) for x in(x0,x1)]
for q in((-44.6,-41.,-41.,-39.8),(-34.6,-31.,-40.6,-39.4),(-12.,-8.4,-40.8,-39.6),(-3.,.6,-38.8,-37.6),(8.4,12.,-41.,-39.8),(-50.4,-49.2,-16.,-12.4),(-45.6,-44.4,-24.,-20.4),(-35.6,-32.,-9.2,-8.),(-46.,-42.4,-2.,-.8)): sarg(*q,h=.5+.1*(int(abs(q[0]))%3))
L.quarter((-32.,BY,7.6),(-3.,BY,7.6),(0,0,1),2.6,2.3,1.6,'glattm',name='Gruft-Quarter',dmat='gruftb',side_mat='gruftw',dens=9); L.quarter((-3.6,BY,-21.6),(3.4,BY,-21.6),(0,0,-1),2.6,2.2,1.,'glattm',name='Pfeiler-Quarter',dmat='gruftb',side_mat='gruftw',dens=9,back=True)
kicker((-20.6,BY,-39.2),(-1,0),2.8,2.6,.75,'eiche','quader'); kicker((-26.,BY,-39.2),(1,0),2.8,2.6,.75,'eiche','quader') if False else None; kicker((19.4,BY,-38.4),(-1,0),2.8,2.6,.75,'eiche','quader')
K.ramp((-52.,BY,-2.),(-52.,BY+1.3,3.),3.2,'eiche',b=.4,base=BY,side='quader',dens=9); L.box(-53.6,-50.4,BY,BY+1.3,3.,8.6,'quader',skip='b',top='gruftb',dens=7); kante((-50.4,BY+1.3,3.),(-50.4,BY+1.3,8.6),'Aufbahrung')   # Podest
# Goldhügel in der Schatzkammer (befahrbar), Knochensäule im Beinhaus
GO=(-36.6,-23.); gor,goh=3.8,1.35; goR=(gor**2+goh**2)/(2*goh); lathe((GO[0],BY,GO[1]),[(gor,-.02)]+[(d,math.sqrt(goR**2-d*d)-(goR-goh)) for d in(3.2,2.4,1.5,.7,.01)],'gold',UP,seg=24,parts=4,dens=7)
sarg(-33.,-30.4 if False else -29.8,-15.4,-14.2,.8,'Schatztruhe') if False else sarg(-39.6,-35.4,-15.4,-14.2,.7,'Schatzkiste')
KNS=(13.,-4.4); lathe((KNS[0],BY,KNS[1]),[(1.7,0),(1.5,.5),(1.1,1.4),(.95,3.4),(1.3,5.4),(2.4,7.1)],'knochen',lambda p:(p[0]-KNS[0],0,p[2]-KNS[1]),seg=16,parts=4,dens=6)
_b=[(KNS[0]+4.6*math.cos(a),BY+.7,KNS[1]+4.6*math.sin(a)) for a in np.radians(np.arange(20,161,12.))]; handrail(_b,'Rippenbogen',[(p,BY) for p in _b[::3]],r=.07,mat='knochen'); _b=[(KNS[0]+4.6*math.cos(a),BY+.7,KNS[1]+4.6*math.sin(a)) for a in np.radians(np.arange(-150,-29,12.))]; handrail(_b[:4],'Rippenbogen',[(p,BY) for p in _b[:4:3]],r=.07,mat='knochen',group='Rippe2')
handrail([(24.,BY+.8,-12.),(24.,BY+.8,6.)],'Kettengeländer',[((24.,BY+.8,z),BY) for z in(-12.,-6.,0.,6.)],r=.06,mat='eisen'); handrail([(-26. if False else -48.,BY+.75,-37.4),(-38.,BY+.75,-37.4)],'Kettengeländer',[((x,BY+.75,-37.4),BY) for x in(-48.,-43.,-38.)],r=.06,mat='eisen',group='Kette2')
