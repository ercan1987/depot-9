# ================= Maße und Werkzeuge der Burg
GY,RY,BY,CE,CK=7.,15.,-11.,14.,-3.9; KX0,KX1,KZ0,KZ1=-62.,62.,-58.,58.
IX0,IX1,IZ0,IZ1=-24.,24.,-34.,10.; WD=.6; AX=8.2          # Palas innen, Mauerstärke, Achse des Haupttors
SX0,SX1,SZ0,SZ1=-7.6,24.,-18.,10.                        # Rittersaal
LX0,LX1=-24.,-8.                                          # Bibliothek (volle Länge)
NZ1=-18.4                                                 # Nordflügel: z IZ0..NZ1
TX0,TX1,TZ0,TZ1=12.,24.,-34.,-22.; TB,TC,TY=15.,24.,34.   # Uhrturm
LF=(21.8,-31.8); LH=(LF[0]-1.45,LF[0]+1.45,LF[1]-1.45,LF[1]+1.45)
HX0,HX1,HZ0,HZ1=-57.,57.,-53.,53.                         # Burghof (Innenseite der Ringmauer)
LOCH=(10.,17.,-13.,-6.)                                   # Loch im Saaldach
FR=-40.
def tor2(ax,s0,s1,q0,q1,y0,h,mat='quader',boden='gruftb'):   # Laibung zwischen zwei Ebenen q0<q1
    if ax=='x': K.wall((s0,q0),(s0,q1),y0,h,(1,0),mat,dens=6); K.wall((s1,q0),(s1,q1),y0,h,(-1,0),mat,dens=6); K.floor(s0,s1,q0,q1,h,mat,up=False,dens=6); K.floor(s0,s1,q0,q1,y0,boden,dens=6)
    else: K.wall((q0,s0),(q1,s0),y0,h,(0,1),mat,dens=6); K.wall((q0,s1),(q1,s1),y0,h,(0,-1),mat,dens=6); K.floor(q0,q1,s0,s1,h,mat,up=False,dens=6); K.floor(q0,q1,s0,s1,y0,boden,dens=6)
def spitz(ax,s0,s1,h,flaechen,mat='quader',r=.16,f=.62,rahmen=None,y0=0.):
    """macht aus einer Türöffnung einen Spitzbogen: Zwickel oben, Wulst rundum. flaechen=[(Ebene,Richtung)]"""
    w=(s1-s0)/2; m=(s0+s1)/2; hb=w*f*1.5; ys=h-hb; n=9; t=np.linspace(0,1,n); R_=(w*w+hb*hb)/(2*w)   # Kreisbogen vom Kämpfer zur Spitze
    U=[]; 
    for k in t: y=hb*k; x=w-(R_-math.sqrt(max(R_*R_-y*y,0))); U.append((x,ys+y))
    P=lambda u,y,q:(u,y,q) if ax=='x' else (q,y,u)
    for q,d in flaechen:
        for s in(-1,1): L.patch(orient([[P(m+s*x,y,q),P(m+s*w,y,q)] for x,y in U],lambda p:P(0,0,d)),mat,dens=6,solid=False)
        bogen=[P(m-w-r*.3,y0,q+d*r*.3),P(m-w-r*.3,ys,q+d*r*.3)]+[P(m-x-r*.2,y+r*.2,q+d*r*.3) for x,y in U[1:]]+[P(m+x+r*.2,y+r*.2,q+d*r*.3) for x,y in U[::-1][1:]]+[P(m+w+r*.3,y0,q+d*r*.3)]; L.tube(bogen,r,rahmen or mat,seg=6,dens=5)
    if len(flaechen)>1:
        q0,q1=sorted(q for q,_ in flaechen)
        for s in(-1,1): L.patch(orient([[P(m+s*x,y,q0),P(m+s*x,y,q1)] for x,y in U],lambda p:P(-s,-.5,0)),mat,dens=5,solid=False)
def zinnen(a,b,n,y,mat='mauer',h0=.62,h1=1.5,t=.6,bm=1.15,lu=.95,solid_=True):
    """Brüstung mit Zinnen von a nach b (x,z), n = nach außen; die Innenkante liegt auf der Linie a-b"""
    a=np.array(a,float);b=np.array(b,float); n=np.array(n,float); ln_=np.linalg.norm(b-a); d=(b-a)/ln_
    def kl(s0,s1,y0,y1,sk): p=a+d*s0; q=a+d*s1+n*t; x0,x1=sorted((p[0],q[0])); z0,z1=sorted((p[1],q[1])); L.box(x0,x1,y0,y1,z0,z1,mat,skip=sk,dens=5,solid=solid_)
    kl(0,ln_,y-.02,y+h0,'b'); k=max(1,int(round((ln_-bm)/(bm+lu)))); st=(ln_-bm)/k
    for i in range(k+1): kl(st*i,st*i+bm,y+h0,y+h1,'b')
def bruest(a,b,n,y,nm,mat='quader',h=.6,t=.5):   # glatte Brüstung, oben grindbar
    a=np.array(a,float);b=np.array(b,float); n=np.array(n,float); q=b+n*t; x0,x1=sorted((a[0],q[0])); z0,z1=sorted((a[1],q[1])); L.box(x0,x1,y-.02,y+h,z0,z1,mat,skip='b',dens=6); c=[(a[0],y+h,a[1]),(b[0],y+h,b[1])]; L.tube(c,.05,'eisen',seg=6,dens=5); L.rail(nm,[(p[0],p[1]+.05,p[2]) for p in c],'ledge',group=nm+'%.0f%.0f%.0f%.0f'%(a[0],a[1],b[0],b[1]))
def gel(a,b,y,nm,st=2.4): gelaender(a,b,y,nm,.95,'eisen',st)
def deckk(x0,x1,z0,z1,y,mat='diele',und='eiche',hs=(),th=.35,dens=8): K.slab(x0,x1,z0,z1,y,mat,und,th=th,hs=hs,edge='eiche',dens=dens,ud=4)
def auf(p0,p1,w,nm,mat='diele',base=0,ra=(-1,1),b=.5,side='quader',und=None): K.ramp(p0,p1,w,mat,b=b,base=base,side=side,und=und or ('eiche' if base is None else None),dens=9); ra and ramprail(p0,p1,w,b,nm,.95,'eisen',.04,ra)
def saeule(x,z,y0,y1,r,mat='quader',seg=12,kap=True):
    L.tube([(x,y0,z),(x,y1,z)],r,mat,seg=seg,dens=5,solid=True)
    if kap:
        for y,s in((y0,1),(y1,-1)): lathe((x,y,z),[(r*1.5,0),(r*1.5,s*.22),(r*1.02,s*.5)],mat,lambda p:(p[0]-x,s*.3,p[2]-z),seg=seg,parts=1,dens=5)
def balkend(x0,x1,z0,z1,y,ax='x',step=4.,h=.5,b=.36,mat='eiche'):   # Deckenbalken
    if ax=='x':
        for z in np.arange(z0+step/2,z1,step): L.box(x0,x1,y-h,y,z-b/2,z+b/2,mat,skip='twe',dens=4,solid=False)
    else:
        for x in np.arange(x0+step/2,x1,step): L.box(x-b/2,x+b/2,y-h,y,z0,z1,mat,skip='tns',dens=4,solid=False)
def fenster(k,c,s,y,w=1.7,h=3.6,licht='neon_fen',n=1,off=.03):
    """bleiverglastes Spitzbogenfenster: k = Blickrichtung n/s/w/e, c = Ebene, s = Mitte entlang, y = Unterkante"""
    d={'s':(0,1),'n':(0,-1),'e':(1,0),'w':(-1,0)}[k]; P=lambda u,yy,o:(u,yy,c+d[1]*o) if d[1] else (c+d[0]*o,yy,u); hb=w*.86; R_=(w*w/4+hb*hb)/w; U=[(w/2-(R_-math.sqrt(max(R_*R_-(hb*t)**2,0))),h-hb+hb*t) for t in np.linspace(0,1,7)]; U=[(w/2,0.)]+U
    L.patch(orient([[P(s-x,y+yy,off*.5),P(s+x,y+yy,off*.5)] for x,yy in U],lambda p:(d[0],0,d[1])),licht,dens=2,solid=False,light=False)
    uv=np.array([[(.5-x/w,yy/h),(.5+x/w,yy/h)] for x,yy in U]); Q=np.array([[P(s-x,y+yy,off),P(s+x,y+yy,off)] for x,yy in U]); m=np.cross(Q[1,0]-Q[0,0],Q[0,1]-Q[0,0])
    if m@np.array([d[0],0,d[1]])<0: Q=Q[::-1]; uv=uv[::-1]
    L.patch(Q,'decal_blei%d'%n,uv=uv,solid=False,dens=5)
    B=[P(s-w/2-.1,y,.08)]+[P(s-x-.08,y+yy+.05,.08) for x,yy in U[1:]]+[P(s+x+.08,y+yy+.05,.08) for x,yy in U[::-1][1:-1]]+[P(s+w/2+.1,y,.08)]; L.tube(B,.11,'quader',seg=5,dens=4); a_,b_=P(s-w/2-.25,y-.12,.12),P(s+w/2+.25,y-.12,.12); L.beam(a_,b_,.26,.2,'quader',dens=4,solid=False,caps=True)
PORT=[]
def spiegelr(nm,x,y,z,n,w,h):   # goldener Rahmen eines Spiegels, durch den man fahren kann; n = Richtung in den Raum
    for s in(-1,1): L.box(x+s*w/2-(.35 if s<0 else 0),x+s*w/2+(.35 if s>0 else 0),y,y+h+.35,min(z,z+n*.4),max(z,z+n*.4),'gold',skip='b',dens=6)
    L.box(x-w/2,x+w/2,y+h,y+h+.35,min(z,z+n*.4),max(z,z+n*.4),'gold',dens=6); L.tube([(x-w/2-.2,y+h+.4,z+n*.2),(x-w/4,y+h+.95,z+n*.2),(x,y+h+1.25,z+n*.2),(x+w/4,y+h+.95,z+n*.2),(x+w/2+.2,y+h+.4,z+n*.2)],.13,'gold',seg=8,dens=5); PORT.append(dict(name=nm,p=[x,y,z],n=n,w=w,h=h))
def nische(x,y,z,n,w,h,t=1.6,mat='gruftw'):
    q=z-n*t; lo,hi=min(z,q),max(z,q); K.wall((x-w/2,lo),(x-w/2,hi),y,y+h,(1,0),mat,dens=4); K.wall((x+w/2,lo),(x+w/2,hi),y,y+h,(-1,0),mat,dens=4); K.floor(x-w/2,x+w/2,lo,hi,y,'diele',dens=5); K.floor(x-w/2,x+w/2,lo,hi,y+h,mat,up=False,dens=4); K.wall((x-w/2,q),(x+w/2,q),y,y+h,(0,n),mat,dens=3,solid=False)
