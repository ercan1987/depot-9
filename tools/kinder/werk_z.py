# ================= Maße und Werkzeuge des Kinderzimmers (x Osten, z Süden, y oben)
RX,RZ,CE=64.,54.,52.; BY,CK=-12.,-2.8; BTY=11.; DY=16.; SY=19.; R1,R2,R3=13.,24.,35.; WY=38.; FR=-60.
BX0,BX1,BZ0,BZ1=-64.,-36.,-48.,14.          # Bett
SHX0,SHX1,SHZ=-60.,-16.,42.                 # Regal
WX0,WX1,WZ0=24.,64.,26.                     # Kleiderschrank
DX0,DX1,DZ0,DZ1=40.,64.,-54.,8.             # Schreibtisch
PX0,PX1,PZ0,PZ1=-22.,14.,-42.,-28.          # Puppenhaus
TX0,TX1,TZ0,TZ1=-28.,18.,-20.,34.           # Spielteppich
FX0,FX1,FZ0=-28.,24.,-46.                   # Fensterbank
MX0,MX1,MZ0,MZ1=-6.,60.,14.,53.             # Mausgang
KX,KZ=26.,18.                               # Krakelland: halbe Breite und Tiefe
LF=(56.,20.5); LH=(LF[0]-1.45,LF[0]+1.45,LF[1]-1.45,LF[1]+1.45); AST=(-2.,4.,44.,49.)   # Jo-Jo-Aufzug, Astloch
exec(holf(_w,'gel','deckk','auf','saeule','balkend','tor2').replace("'eisen',st","'stahl',st"))
def gel(a,b,y,nm,mat='rot',st=2.8,h=.95): gelaender(a,b,y,nm,h,mat,st)
def deckk(x0,x1,z0,z1,y,mat='buche',und='buche',hs=(),th=.5,dens=8,edge=None): K.slab(x0,x1,z0,z1,y,mat,und,th=th,hs=hs,edge=edge or und,dens=dens,ud=4)
def auf(p0,p1,w,nm,mat='lineal',base=0,ra=(-1,1),b=.5,side='klw',und=None,rmat='rot',surf=None): K.ramp(p0,p1,w,mat,b=b,base=base,side=side,und=und or (side if base is None else None),dens=9,surf=surf or 'ramp_wood'); ra and ramprail(p0,p1,w,b,nm,.95,rmat,.05,ra)
def tubek(P,r,mat,nm=None,kind='ledge',seg=12,**k):
    L.tube(P,r,mat,seg=seg,dens=6,solid=k.pop('solid',True),**k)
    if nm: L.rail(nm,[(p[0],p[1]+r+.02,p[2]) for p in P],kind,group=nm+'%.0f%.0f%.0f'%tuple(P[0]))
def stift(a,b,r,mat,nm='Buntstift',spitze=True):
    """liegender Buntstift: Schaft als Schiene, Spitze aus Holz mit Mine"""
    a=np.array(a,float);b=np.array(b,float); d=(b-a)/np.linalg.norm(b-a); tubek([tuple(a),tuple(b)],r,mat,nm,seg=6)
    if spitze:
        for (p,q,r0,r1,m) in((b,b+d*r*2.6,r,r*.36,'klw'),(b+d*r*2.6,b+d*r*3.7,r*.36,.02,mat)): kegel(p,q,r0,r1,m)
    kegel(a,a-d*.02,r,.01,'klw')
def kegel(p,q,r0,r1,mat,seg=10,solid=True,dens=6):
    p=np.array(p,float);q=np.array(q,float); d=(q-p)/max(np.linalg.norm(q-p),1e-6); u=np.cross(d,(0,1,0) if abs(d[1])<.9 else (1,0,0)); u/=np.linalg.norm(u); v=np.cross(d,u); A=np.linspace(0,2*np.pi,seg+1)
    P=np.array([[p+r0*(math.cos(t)*u+math.sin(t)*v),q+r1*(math.cos(t)*u+math.sin(t)*v)] for t in A]); n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]); c=P[0,0]-p
    if n@c<0: P=P[::-1]
    L.patch(P,mat,dens=dens,solid=solid)
def buch(x0,x1,z0,z1,y,h,mat='rot',nm='Buch',ruecken='w',dens=7):
    """liegendes Buch: Deckel, Seitenblock leicht eingerückt, Rücken"""
    t=.16; e=.28; L.box(x0,x1,y,y+t,z0,z1,mat,skip='b',dens=dens); L.box(x0,x1,y+h-t,y+h,z0,z1,mat,dens=dens)
    a=dict(w=(0,e,e,e),e=(e,0,e,e),n=(e,e,0,e),s=(e,e,e,0))[ruecken]; L.box(x0+a[0],x1-a[1],y+t,y+h-t,z0+a[2],z1-a[3],'seiten',skip='tb'+ruecken,dens=5)
    g=dict(w=((x0,z0),(x0,z1),(-1,0)),e=((x1,z0),(x1,z1),(1,0)),n=((x0,z0),(x1,z0),(0,-1)),s=((x0,z1),(x1,z1),(0,1)))[ruecken]; K.wall(g[0],g[1],y+t,y+h-t,g[2],mat,dens=5)
    if nm:
        for p,q in((((x0,z0),(x1,z0)),((x0,z1),(x1,z1))) if x1-x0>=z1-z0 else (((x0,z0),(x0,z1)),((x1,z0),(x1,z1)))): kante((p[0],y+h,p[1]),(q[0],y+h,q[1]),nm,mat)
def buecher(x0,x1,z,y,hs,ry='s',seed=1,tiefe=6.,nm='Buchrücken'):
    """stehende Bücherreihe entlang x, Rücken bei z (Blick nach ry)"""
    r=np.random.default_rng(seed); x=x0; s=1 if ry=='s' else -1
    while x<x1-.7:
        w=min(float(r.uniform(.9,2.1)),x1-x); h=hs*float(r.uniform(.78,1.)); m=('rot','blau','gelb','gruen','lila','tuerk','weiss')[int(r.integers(0,7))]; a,b=sorted((z,z-s*tiefe)); L.box(x,x+w-.05,y,y+h,a,b,m,skip='b'+('n' if s>0 else 's'),dens=4)
        if w>1.3: q=.0 if s>0 else 0; F=lambda u,v:(x+w/2+u,y+v,z+s*.02); L.quad(*( [F(-w*.3,h*.55),F(w*.3,h*.55),F(w*.3,h*.8),F(-w*.3,h*.8)] if s>0 else [F(w*.3,h*.55),F(-w*.3,h*.55),F(-w*.3,h*.8),F(w*.3,h*.8)]),'gold',solid=False,dens=3)
        x+=w
def klotz(x0,x1,z0,z1,y,h,mat,nm='Bauklotz',ed='nswe',dens=7): kiste(x0,x1,z0,z1,y,y+h,mat,nm,ed,dens)
def wurf(c,r,mat,seg=18,k=1.,lo=-1.,solid=True): ell((c[0],c[1],c[2]),(r,r*k,r),mat,seg=seg,rows=9,lo=lo,dens=5,solid=solid)
PORT=[]
def rahmen(x,y,z,n,w,h,mat='gelb'):   # Papierrahmen einer Zeichnung, durch die man fahren kann; n = Richtung in den Raum
    lo,hi=min(z,z+n*.3),max(z,z+n*.3)
    for s in(-1,1): L.box(x+s*w/2-(.4 if s<0 else 0),x+s*w/2+(.4 if s>0 else 0),y,y+h+.4,lo,hi,mat,skip='b',dens=6)
    L.box(x-w/2,x+w/2,y+h,y+h+.4,lo,hi,mat,dens=6)
