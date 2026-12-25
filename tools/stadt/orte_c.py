# Spielorte: Park, Plätze, Schulhof, Kirche, Museum, Skatepark, Baustelle, Lagerhof, Garten, Ufer
def pt(*p): return np.array(p,float)
def coping(name,pts,out=None,closed=False,c=None,lay='metall'):
    M.rohr(pts if not closed else [*pts,pts[0]],.035,lay,8); M.R.append(dict(name=name,p=[[round(float(v),3) for v in p] for p in pts],k='coping',lip=True,c=closed,out=out,m=c))
def quarter(A,B_,n,R,H,deck=1.2,lay='holz',seite='holz',name='Quarterpipe',seg=14,back=True,surf='ramp_wood',dl=None):
    A,B_,n=pt(*A),pt(*B_),pt(n[0],0,n[1]); f=math.acos(max(-1,1-min(H,R)/R)); ph=np.linspace(0,f,seg+1); off=R*np.sin(ph); y=R*(1-np.cos(ph)); up=pt(0,1,0); t=(B_-A)/np.linalg.norm(B_-A); L=np.linalg.norm(B_-A); s=np.r_[0,np.cumsum(np.hypot(np.diff(off),np.diff(y)))]
    for i in range(seg): a,b=A+n*off[i]+up*y[i],B_+n*off[i]+up*y[i]; c,d=B_+n*off[i+1]+up*y[i+1],A+n*off[i+1]+up*y[i+1]; M.quad(a,b,c,d,lay,uv=[(0,s[i]/2),(L/2,s[i]/2),(L/2,s[i+1]/2),(0,s[i+1]/2)],n=up*.4-n,solid=surf)
    e=off[-1]; top,tb=A+n*e+up*H,B_+n*e+up*H
    if deck: M.quad(top,tb,tb+n*deck,top+n*deck,dl or lay,n=up,sc=2.,solid='wood' if 'wood' in surf else 'concrete')
    for E_,sg_ in((A,-1),(B_,1)):
        P=[E_+n*o+up*yy for o,yy in zip(off,y)]+([E_+n*(e+deck)+up*H] if deck else []); u=[E_+n*o for o in off]+([E_+n*(e+deck)] if deck else [])
        for i in range(len(P)-1): M.quad(u[i],u[i+1],P[i+1],P[i],seite,n=t*sg_,sc=2.)
    if deck and back: M.quad(A+n*(e+deck),B_+n*(e+deck),tb+n*deck,top+n*deck,seite,n=n,sc=2.)
    coping(name,[top+up*.02-n*.015,tb+up*.02-n*.015],[float(n[0]),float(n[2])]); return e+deck
def rampe(a,b,w,lay='beton',seite='beton',surf='ramp_concrete',basis=None,vis=True):   # von a (unten) nach b (oben), Breite quer
    a,b=pt(*a),pt(*b); d=b-a; d[1]=0; L=np.linalg.norm(d); d/=L; q=pt(-d[2],0,d[0])*w/2; M.quad(a-q,a+q,b+q,b-q,lay,n=(0,1,0),sc=3.,solid=surf,vis=vis); g=a[1] if basis is None else basis
    if vis:
        for s in(-1,1): A,B2=a+q*s,b+q*s; M.tri([A,B2,(B2[0],g,B2[2])] if abs(a[1]-g)<.01 else [A,B2,(B2[0],g,B2[2]),A,(B2[0],g,B2[2]),(A[0],g,A[2])],np.zeros((3 if abs(a[1]-g)<.01 else 6,2))+[[0,0],[1,0],[1,1]]*(1 if abs(a[1]-g)<.01 else 2),seite,n=q*s)
        M.quad((b-q)[[0,1,2]]*[1,0,1]+[0,g,0],(b+q)*[1,0,1]+[0,g,0],b+q,b-q,seite,n=d,sc=3.)
def sims(x0,x1,z0,z1,y,h,lay='granit',name='Kante',edges='nswe',top=None,kind='ledge'):   # Kasten mit Grindkanten
    M.box(x0,x1,y,y+h,z0,z1,lay,top=top,sc=3.); c=[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
    for k,(i,j) in dict(n=(0,1),e=(1,2),s=(2,3),w=(3,0)).items(): k in edges and M.rail(name,[(c[i][0],y+h+.02,c[i][1]),(c[j][0],y+h+.02,c[j][1])],kind)
def stange(name,P,r_=.045,lay='metall',st=2.2,fuss=None,kind='metal'):   # Geländer mit Pfosten bis zum Boden
    P=[pt(*p) for p in P]; M.rohr(P,r_,lay,8); M.rail(name,[(p[0],p[1]+r_+.01,p[2]) for p in P],kind)
    for a,b in zip(P[:-1],P[1:]):
        L=np.linalg.norm(b-a); k=max(1,round(L/st))
        for i in range(k+1): p=a+(b-a)*i/k; g=fuss(p) if fuss else p[1]-.8; M.rohr([(p[0],g,p[2]),p],r_*.8,lay,6)
def treppe_(x0,x1,z0,z1,y0,y1,n,ax='z',lay='granit',hand=(),name='Handlauf'):   # Stufen von (z0,y0) nach (z1,y1); Rampe unsichtbar
    for i in range(n):
        a,b=i/n,(i+1)/n; h=y0+(y1-y0)*(i+1)/n
        if ax=='z': za,zb=z0+(z1-z0)*a,z0+(z1-z0)*b; M.quad((x0,h,za),(x1,h,za),(x1,h,zb),(x0,h,zb),lay,n=(0,1,0),sc=2.,solid=None); M.quad((x0,h-(y1-y0)/n,za),(x1,h-(y1-y0)/n,za),(x1,h,za),(x0,h,za),lay,n=(0,0,-np.sign(z1-z0)),sc=2.,solid=None)
        else: za,zb=x0+(x1-x0)*a,x0+(x1-x0)*b; M.quad((za,h,z0),(za,h,z1),(zb,h,z1),(zb,h,z0),lay,n=(0,1,0),sc=2.,solid=None); M.quad((za,h-(y1-y0)/n,z0),(za,h-(y1-y0)/n,z1),(za,h,z1),(za,h,z0),lay,n=(-np.sign(x1-x0),0,0),sc=2.,solid=None)
    if ax=='z': rampe(((x0+x1)/2,y0,z0),((x0+x1)/2,y1,z1),x1-x0,vis=False,surf='ramp_concrete')
    else: rampe((x0,y0,(z0+z1)/2),(x1,y1,(z0+z1)/2),z1-z0,vis=False)
    for h in hand:
        P=[(h,y0+.85,z0-.6*np.sign(z1-z0)),(h,y0+.85,z0),(h,y1+.85,z1),(h,y1+.85,z1+.6*np.sign(z1-z0))] if ax=='z' else [(x0-.6*np.sign(x1-x0),y0+.85,h),(x0,y0+.85,h),(x1,y1+.85,h),(x1+.6*np.sign(x1-x0),y1+.85,h)]; stange(name,P)
def becken(cx,cz,rx,rz,y,R,H,lay='beton',name='Pool',boden='beton',seg=9,ns=36,eck=4.):   # versenktes Becken mit runden Ecken; rx,rz: halbe Maße am Rand
    def ring(ins): g=sg.box(cx-rx,cz-rz,cx+rx,cz+rz).buffer(-eck).buffer(eck-ins if eck>ins else .01,quad_segs=6) if ins<eck else sg.box(cx-rx,cz-rz,cx+rx,cz+rz).buffer(-ins,join_style='mitre'); return g
    e=R*math.sin(math.acos(max(-1,1-H/R))); assert eck>e+.3
    def pts(o): q=np.array([(cx+sx*(rx-eck)+ (eck-o)*math.cos(w),cz+sz*(rz-eck)+(eck-o)*math.sin(w)) for sx,sz,w0 in((1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)) for w in np.radians(np.linspace(w0,w0+90,seg))]); return q
    ph=np.linspace(0,math.acos(1-H/R),11); off=e-R*np.sin(ph); hh=y-H+R*(1-np.cos(ph)); A=[pts(o) for o in off]; n=len(A[0]); c=np.array([cx,cz])
    for i in range(10):
        for j in range(n):
            k=(j+1)%n; a,b,d,f=[(p[0],h,p[1]) for p,h in((A[i][j],hh[i]),(A[i][k],hh[i]),(A[i+1][k],hh[i+1]),(A[i+1][j],hh[i+1]))]; m=(A[i][j]+A[i][k])/2; v=np.clip(m,[cx-rx+eck,cz-rz+eck],[cx+rx-eck,cz+rz-eck])-m; v=v/max(np.linalg.norm(v),1e-6); M.quad(a,b,d,f,lay,n=(v[0],.35,v[1]),sc=2.,solid='ramp_concrete')
    M.poly(sg.Polygon(A[0]),y-H,boden,3.,solid='concrete'); coping(name,[(p[0],y+.02,p[1]) for p in A[-1]],'pool',True,[cx,cz],'weiss'); return sg.Polygon(A[-1])
def zaun(P,h=3.,lay='metall',luecke=()):   # Maschendraht vereinfacht: Pfosten und waagerechte Rohre, fest
    for a,b in zip(P[:-1],P[1:]):
        a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); u=(b-a)/L; k=max(1,round(L/2.4))
        for i in range(k+1): p=a+(b-a)*i/k; M.rohr([(p[0],GY,p[1]),(p[0],GY+h,p[1])],.035,lay,5)
        for y in(.15,h): M.rohr([(a[0],GY+y,a[1]),(b[0],GY+y,b[1])],.028,lay,5)
        GITTER.append([[a[0],GY+.1,a[1]],[b[0],GY+.1,b[1]],h-.1]); n=np.array([-u[1],u[0]]); M.quad((a[0],GY,a[1]),(b[0],GY,b[1]),(b[0],GY+h,b[1]),(a[0],GY+h,a[1]),lay,n=(n[0],0,n[1]),vis=False,solid='metal'); M.quad((a[0],GY,a[1]),(b[0],GY,b[1]),(b[0],GY+h,b[1]),(a[0],GY+h,a[1]),lay,n=(-n[0],0,-n[1]),vis=False,solid='metal')
GITTER=[]; WASSER=[]; ORTE={}
ORT=lambda n,x,z,y=GY,yaw=0.: ORTE.__setitem__(n,[round(float(x),2),round(float(y),2),round(float(z),2),yaw])
blk={b['s']:b for b in BL if b['s']}
# Böden der Sonderblöcke wurden in boden_c als Gehweg gelegt; versenkte Teile brauchen Löcher -> LOCH wird dort abgezogen
exec(open('orte2_c.py').read())
