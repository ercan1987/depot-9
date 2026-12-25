# U-Bahn: Ringlinie unter den Straßen mit sechs begehbaren Bahnhöfen, Tunnel zum Durchskaten. Teil 1: Lage und Schächte, Teil 2: Netz
UBW=[('Backstein',-300.,20.,'z',-1),('Park',-100.,-60.,'x',1),('Nordseite',180.,-140.,'z',-1),('Werft',300.,-40.,'z',1),('Kreuzung',240.,60.,'x',-1),('Banken',100.,240.,'x',-1)]
UPT=[(-300.,-60.),(180.,-60.),(180.,-240.),(300.,-240.),(300.,60.),(180.,60.),(180.,240.),(-300.,240.)]   # Ecken der Ringlinie, im Uhrzeigersinn der Fahrt
PY,GYL,DY=-5.2,-6.3,-1.0; SL=32.   # Bahnsteig, Gleisbett, Decke, halbe Bahnhofslänge
def uhalb(ax): return 12.2 if ax=='z' else 8.9
UE=[]   # Schächte: Bahnhof, Mitte, Achse, Seite, Richtung der Treppe (abwärts)
for n,x,z,ax,r in UBW:
    for s in(-1,1):
        q=10.5 if ax=='z' else 7.35; a0,a1=s*(SL-7.),s*(SL-18.)   # oben, unten
        UE.append(dict(b=n,ax=ax,s=s,q=s*q,o=a0,u=a1,x=x,z=z))
def ulok(e,q,l): return (e['x']+q,e['z']+l) if e['ax']=='z' else (e['x']+l,e['z']+q)
def ubox(e,q0,q1,l0,l1): a,b=ulok(e,q0,l0),ulok(e,q1,l1); return sg.box(min(a[0],b[0]),min(a[1],b[1]),max(a[0],b[0]),max(a[1],b[1]))
USCH=[ubox(e,e['q']-1.15,e['q']+1.15,e['o'],e['u']) for e in UE]; UFREI=unary_union([ubox(e,e['q']-2.2,e['q']+2.2,e['o']+math.copysign(3.,e['o']),e['u']-math.copysign(1.5,e['o'])) for e in UE])
def ubahn_netz():
    U=dict(licht=.5,cut='U'); G=dict(licht=.5,cut='T')
    for n,x,z,ax,r in UBW:
        W=uhalb(ax); L=lambda q,y,l:((x+q,y,z+l) if ax=='z' else (x+l,y,z+q)); nq=lambda s:((s,0,0) if ax=='z' else (0,0,s)); nl=lambda s:((0,0,s) if ax=='z' else (s,0,0)); es=[e for e in UE if e['b']==n]
        for s in(-1,1):
            g=sg.box(min(s*3.7,s*W),-SL,max(s*3.7,s*W),SL)
            def fl(p,y,lay,up,sc,solid='concrete'):   # Fläche in lokalen (q,l)
                for k in range(-2,2):
                    t=p.intersection(sg.box(-20,k*16,20,(k+1)*16)); 
                    for t in getattr(t,'geoms',[t]):
                        if t.is_empty or t.geom_type!='Polygon': continue
                        pg=sg.Polygon([(L(a,0,b)[0],L(a,0,b)[2]) for a,b in t.exterior.coords],[[(L(a,0,b)[0],L(a,0,b)[2]) for a,b in h.coords] for h in t.interiors]); M.poly(pg,y,lay,sc,up,solid=solid,**U)
            fl(g.difference(sg.box(min(s*3.7,s*4.3),-SL,max(s*3.7,s*4.3),SL)),PY,'granit',1,3.); fl(sg.box(min(s*3.7,s*4.3),-SL,max(s*3.7,s*4.3),SL),PY,'gelb',1,3.)
            loch=unary_union([sg.box(e['q']-1.15,min(e['o'],e['u']),e['q']+1.15,max(e['o'],e['u'])) for e in es if e['s']==s]); fl(sg.box(min(0,s*W),-SL,max(0,s*W),SL).difference(loch),DY,'weiss',-1,4.)
            for k in range(-4,4):
                a,b=k*8.,(k+1)*8.; M.quad(L(s*W,PY,a),L(s*W,PY,b),L(s*W,DY,b),L(s*W,DY,a),'fliesen',n=nq(-s),sc=2.,**U); M.quad(L(s*(W-.02),PY+2.3,a),L(s*(W-.02),PY+2.3,b),L(s*(W-.02),PY+2.75,b),L(s*(W-.02),PY+2.75,a),'gruen' if n in('Park','Nordseite') else 'rot' if n in('Backstein','Werft') else 'blau',n=nq(-s),sc=2.,solid=None,**U); M.quad(L(s*3.7,GYL,a),L(s*3.7,GYL,b),L(s*3.7,PY,b),L(s*3.7,PY,a),'beton',n=nq(-s),sc=3.,**U)
            M.rail('Bahnsteigkante',[L(s*3.7,PY+.02,-SL),L(s*3.7,PY+.02,SL)],'ledge')
            for l in np.arange(-SL+4,SL-3,8.):   # Stützen
                if any(abs(l-t)<0 for t in()): continue
                a,b=L(s*5.6-.16,0,l-.16),L(s*5.6+.16,0,l+.16); M.box(min(a[0],b[0]),max(a[0],b[0]),PY,DY,min(a[2],b[2]),max(a[2],b[2]),'gruen',sc=2.,skip='tb',solid='metal',**U)
            for sl in(-1,1):   # Stirnwände neben dem Tunnel
                M.quad(L(s*4.6,PY-1.1,sl*SL),L(s*W,PY-1.1,sl*SL),L(s*W,DY,sl*SL),L(s*4.6,DY,sl*SL),'fliesen',n=nl(-sl),sc=2.,**U)
            for a,b in zip(np.linspace(0,math.pi,9)[:-1],np.linspace(0,math.pi,9)[1:]): f=lambda w:(4.6*math.cos(w),-3.3+1.9*math.sin(w)); M.quad(L(f(a)[0],f(a)[1],s*SL),L(f(b)[0],f(b)[1],s*SL),L(f(b)[0],-1.4,s*SL),L(f(a)[0],-1.4,s*SL),'fliesen',n=nl(-s),sc=2.,**U)   # Zwickel über dem Tunnelmund
            if s*0==0:
                M.quad(L(-4.6,-1.4,s*SL),L(4.6,-1.4,s*SL),L(4.6,DY,s*SL),L(-4.6,DY,s*SL),'fliesen',n=nl(-s),sc=2.,**U)
            for k in range(-4,4): b0,b1=k*8+1.,k*8+7.; q0,q1=s*7.6-.14,s*7.6+.14; (abs((k*8+4)-0)>0) and M.quad(L(q0,DY-.05,b0),L(q1,DY-.05,b0),L(q1,DY-.05,b1),L(q0,DY-.05,b1),'weiss',n=(0,-1,0),solid=None,licht=1.,cut='U')
        for k in range(-4,4): M.quad(L(-3.7,GYL,k*8.),L(3.7,GYL,k*8.),L(3.7,GYL,k*8.+8),L(-3.7,GYL,k*8.+8),'beton',n=(0,1,0),sc=3.,**U)
        for e in es:   # Treppe, Schachtwände, Brüstung
            o,u,q=e['o'],e['u'],e['q']; k=30; d=(u-o)/k; h0,h1=GY,PY
            for i in range(k):
                y=h0+(h1-h0)*(i+1)/k; yo=h0+(h1-h0)*i/k; a,b=o+d*i,o+d*(i+1); M.quad(L(q-1.15,y,a),L(q+1.15,y,a),L(q+1.15,y,b),L(q-1.15,y,b),'granit',n=(0,1,0),sc=2.,solid=None,**U); M.quad(L(q-1.15,y,a),L(q+1.15,y,a),L(q+1.15,yo,a),L(q-1.15,yo,a),'granit',n=nl(np.sign(d)),sc=2.,solid=None,**U)
            M.quad(L(q-1.15,h0,o),L(q+1.15,h0,o),L(q+1.15,h1,u),L(q-1.15,h1,u),'granit',n=(0,1,0),solid='ramp_concrete',vis=False)
            for sg_ in(-1,1):   # Seitenwände: Schacht bis Decke, darunter Wange der Treppe
                X=q+sg_*1.15; yu=lambda l:h0+(h1-h0)*(l-o)/(u-o); lk=o+(DY-h0)/(h1-h0)*(u-o)
                M.tri([L(X,GY,o),L(X,GY,u),L(X,DY,u),L(X,GY,o),L(X,DY,u),L(X,DY,lk)],np.array([(0,0),(5,0),(5,.6),(0,0),(5,.6),(1,.6)]),'fliesen',n=nq(-sg_),**U)
                M.tri([L(X,DY,lk),L(X,PY,u),L(X,PY,lk)],np.array([(0,0),(4,2),(0,2)]),'fliesen',n=nq(sg_),**U); M.rohr([L(X-sg_*.06,yu(l)+.92,l) for l in(o,u)],.03,'metall',6,**U); M.rail('U-Bahn-Handlauf',[L(X-sg_*.06,yu(l)+.96,l) for l in(o,u)],'metal')
                M.quad(L(X,GY,o),L(X,GY,u),L(X,GY+1.,u),L(X,GY+1.,o),'gruen',n=nq(-sg_),sc=2.); Y=X+sg_*.14; M.quad(L(Y,GY,o),L(Y,GY,u),L(Y,GY+1.,u),L(Y,GY+1.,o),'gruen',n=nq(sg_),sc=2.); M.quad(L(X,GY+1.,o),L(Y,GY+1.,o),L(Y,GY+1.,u),L(X,GY+1.,u),'granit',n=(0,1,0),sc=2.); M.quad(L(X,GY,o),L(Y,GY,o),L(Y,GY+1.,o),L(X,GY+1.,o),'granit',n=nl(np.sign(o-u)),sc=2.); M.rail('U-Bahn-Brüstung',[L((X+Y)/2,GY+1.02,o),L((X+Y)/2,GY+1.02,u)],'ledge')
            M.quad(L(q-1.3,GY,u),L(q+1.3,GY,u),L(q+1.3,GY+1.,u),L(q-1.3,GY+1.,u),'gruen',n=nl(np.sign(o-u)),sc=2.); uu=u+math.copysign(.14,u-o); M.quad(L(q-1.3,GY,uu),L(q+1.3,GY,uu),L(q+1.3,GY+1.,uu),L(q-1.3,GY+1.,uu),'gruen',n=nl(np.sign(u-o)),sc=2.); M.quad(L(q-1.3,GY+1.,u),L(q+1.3,GY+1.,u),L(q+1.3,GY+1.,uu),L(q-1.3,GY+1.,uu),'granit',n=(0,1,0),sc=2.); M.quad(L(q-1.15,DY,u),L(q+1.15,DY,u),L(q+1.15,GY,u),L(q-1.15,GY,u),'fliesen',n=nl(np.sign(o-u)),sc=2.,**U)
            M.quad(L(q-1.15,PY,lk),L(q+1.15,PY,lk),L(q+1.15,DY,lk),L(q-1.15,DY,lk),'fliesen',n=nl(np.sign(o-u)),sc=2.,**U)
            for v in(-1.22,1.22): p=L(q+v,GY+1.,o); setz('UKugel',p[0],p[2],0.,y=GY+1.-1.6); LAMP.append((p[0],p[2],(.5,1.,.6),.5,5.))
            ORTE.setdefault('ueingang',[]).append([n,*[round(float(v),2) for v in L(q,GY,o+math.copysign(1.2,o-u))],*[round(float(v),2) for v in L(q,PY,u+math.copysign(1.5,u-o))]])
    # Ringlinie als geglätteter Streckenzug, Ecken mit 26 m Radius
    P=[]; n=len(UPT); R=26.
    for i in range(n):
        a,b,c=[np.array(UPT[(i+k)%n]) for k in(-1,0,1)]; d0=(b-a)/np.linalg.norm(b-a); d1=(c-b)/np.linalg.norm(c-b); m=b-d0*R+d1*R; s=d0[0]*d1[1]-d0[1]*d1[0]; w0=math.atan2(*(b-d0*R-m)[::-1]); 
        for t in np.linspace(0,1,13): w=w0+(math.pi/2*np.sign(s))*t; P.append(m+R*np.array([math.cos(w),math.sin(w)]))
    P=np.array(P); Q=[]
    for a,b in zip(P,np.roll(P,-1,0)): k=max(1,round(np.linalg.norm(b-a)/8.)); Q+=[a+(b-a)*i/k for i in range(k)]
    inb=[(sg.box(x-13,z-SL,x+13,z+SL) if ax=='z' else sg.box(x-SL,z-13,x+SL,z+13)) for _,x,z,ax,_ in UBW]; Q2=[]
    for a,b in zip(Q,Q[1:]+Q[:1]):   # Punkte genau an den Bahnhofsenden einfügen
        Q2.append(a); l=sg.LineString([a,b]); c=[]
        for g in inb:
            t=l.intersection(g.exterior)
            for q in getattr(t,'geoms',[t]):
                if not q.is_empty: c.append(np.array(q.coords[0]))
        Q2+=[q for q in sorted(c,key=lambda q:np.linalg.norm(q-a)) if np.linalg.norm(q-a)>.05 and np.linalg.norm(q-b)>.05]
    Q=np.array(Q2); T=np.roll(Q,-1,0)-np.roll(Q,1,0); T/=np.linalg.norm(T,axis=1)[:,None]; Nn=np.c_[-T[:,1],T[:,0]]; ORTE['ulinie']=[[round(float(v),3) for v in p] for p in Q]; ORTE['ubf']=[[b[0],b[1],b[2],b[3],b[4]] for b in UBW]
    A=np.linspace(0,math.pi,9); prof=[(-4.6,GYL),(4.6,GYL)]+[(4.6*math.cos(a),-3.3+1.9*math.sin(a)) for a in A]+[(-4.6,GYL)]   # Sohle, Gewölbe
    s=0.
    for i in range(len(Q)):
        j=(i+1)%len(Q); L_=np.linalg.norm(Q[j]-Q[i]); m=(Q[i]+Q[j])/2; f=lambda k,q,y:(Q[k][0]+Nn[k][0]*q,y,Q[k][1]+Nn[k][1]*q); drin=any(b.contains(sg.Point(*m)) for b in inb)
        for gl in(-2.1,2.1):
            for v in(-.72,.72): M.quad(f(i,gl+v-.05,GYL+.14),f(i,gl+v+.05,GYL+.14),f(j,gl+v+.05,GYL+.14),f(j,gl+v-.05,GYL+.14),'metall',n=(0,1,0),solid=None,**G); [M.quad(f(i,gl+v+o,GYL),f(j,gl+v+o,GYL),f(j,gl+v+o,GYL+.14),f(i,gl+v+o,GYL+.14),'rost',n=(Nn[i][0]*o,0,Nn[i][1]*o),solid=None,**G) for o in(-.05,.05)]
        if drin: s+=L_; continue
        for a,b in zip(prof[:-1],prof[1:]):
            if a==b: continue
            mp=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2]); nn=np.array([0,-3.6])-mp; M.quad(f(i,*a),f(i,*b),f(j,*b),f(j,*a),'beton',uv=[(0,s/4),(math.dist(a,b)/4,s/4),(math.dist(a,b)/4,(s+L_)/4),(0,(s+L_)/4)],n=(Nn[i][0]*nn[0],nn[1],Nn[i][1]*nn[0]),solid='concrete' if a[1]>GYL+.1 or b[1]>GYL+.1 else 'asphalt',**G)
        if i%2==0: [M.quad(f(i,q*4.45,-3.5),f(j,q*4.45,-3.5),f(j,q*4.40,-3.35),f(i,q*4.40,-3.35),'weiss',n=(-Nn[i][0]*q,-.3,-Nn[i][1]*q),solid=None,licht=1.,cut='T') for q in((-1,) if i%4 else (1,))]
        s+=L_
    for q in(-2.1-.72,2.1+.72): R_=[(Q[i][0]+Nn[i][0]*q,GYL+.16,Q[i][1]+Nn[i][1]*q) for i in range(len(Q))]; [M.rail('U-Bahn-Gleis',R_[k:k+24]+([R_[(k+24)%len(R_)]]),'metal') for k in range(0,len(R_),24)]
