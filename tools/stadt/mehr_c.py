# Hubschrauber, Boot, U-Bahn-Wagen, Eingang, Haltestelle, Rampen und Kleinkram (Blickrichtung -z)
def ei(s,c,R,col,glas=None,seg=14,rows=10,z0=-1,z1=1):   # Ellipsoid, glas(p) -> Farbe je Fläche
    A=np.linspace(0,math.tau,seg+1); W=np.linspace(-1,1,rows+1)*math.pi/2; f=lambda w,a:np.array([c[0]+R[0]*math.cos(w)*math.cos(a),c[1]+R[1]*math.cos(w)*math.sin(a),c[2]+R[2]*math.sin(w)])
    for w0,w1 in zip(W[:-1],W[1:]):
        for a0,a1 in zip(A[:-1],A[1:]): q=[f(w0,a0),f(w0,a1),f(w1,a1),f(w1,a0)]; m=np.mean(q,0); s.quad(*q,(glas(m) if glas else None) or col,n=m-np.array(c),solid=None)
s=neu('Heli'); ei(s,(0,1.55,-.3),(.98,1.05,2.05),LK,lambda m:GL if m[2]<-.55 and m[1]>1.25 or (-.5<m[2]<.75 and 1.55<m[1]<2.25 and abs(m[0])>.4) else None); s.rohr([(0,1.75,1.2),(0,1.95,3.2),(0,2.1,5.4)],.20,LK,10); s.box(-.05,.05,1.95,3.15,5.05,5.75,LK,skip='',solid=None); s.box(-.75,.75,2.05,2.12,4.6,4.95,LK,skip='',solid=None); s.dreh((0,2.45,-.1),[(.42,0),(.35,.28),(.10,.32),(.08,.62)],GR,12); s.box(-.30,.30,2.45,2.75,-.4,1.3,LK,skip='',solid=None)
for sx in(-1,1): s.rohr([(sx*.95,.32,-2.1),(sx*.95,.12,-1.8),(sx*.95,.10,1.4)],.05,SW,6); [s.rohr([(sx*.55,.75,z),(sx*.95,.12,z)],.04,SW,6) for z in(-1.0,.8)]
s.box(-.12,.12,.50,.62,-2.0,-1.85,FL,skip='',solid=None); s.box(-.04,.04,3.12,3.2,5.4,5.5,RL,skip='',solid=None)
s=neu('Rotor'); [s.box(min(0,x),max(0,x),-.02,.02,-.13,.13,SW,skip='',solid=None) if x else s.box(-.13,.13,-.02,.02,min(0,z),max(0,z),SW,skip='',solid=None) for x,z in((4.6,0),(-4.6,0),(0,4.6),(0,-4.6))]; s.dreh((0,-.1,0),[(.16,0),(.16,.2),(.01,.22)],GR,10)
s=neu('Heckrotor'); s.box(-.02,.02,-.75,.75,-.07,.07,SW,skip='',solid=None); s.box(-.02,.02,-.07,.07,-.75,.75,SW,skip='',solid=None)
s=neu('Boot'); K=[(-3.2,.02,.95,.05),(-2.4,.55,.90,-.10),(-1.2,.98,.82,-.30),(.4,1.12,.76,-.38),(2.7,1.05,.74,-.36)]
for a,b in zip(K[:-1],K[1:]):
    for sx in(-1,1):
        q=lambda k,t:(sx*k[1]*(1. if t else .35),k[2] if t else k[3],k[0]); s.quad(q(a,0),q(b,0),q(b,1),q(a,1),LK,n=(sx,-.2,0),solid=None); s.quad((0,a[3]-.12,a[0]),(0,b[3]-.12,b[0]),q(b,0),q(a,0),WE,n=(0,-1,0),solid=None); s.quad(q(a,1),q(b,1),(sx*b[1]*.86,b[2]+.03,b[0]),(sx*a[1]*.86,a[2]+.03,a[0]),HO,n=(0,1,0),solid=None); s.quad((sx*a[1]*.86,a[2]+.03,a[0]),(sx*b[1]*.86,b[2]+.03,b[0]),(sx*b[1]*.80,.18,b[0]),(sx*a[1]*.80,.18,a[0]),WE,n=(-sx,0,0),solid=None)
    s.quad((-a[1]*.8,.18,a[0]),(a[1]*.8,.18,a[0]),(b[1]*.8,.18,b[0]),(-b[1]*.8,.18,b[0]),HO,n=(0,1,0),solid=None)
s.quad((-1.05,-.36,2.7),(1.05,-.36,2.7),(1.05,.76,2.7),(-1.05,.76,2.7),LK,n=(0,0,1),solid=None); s.box(-.75,.75,.18,.95,-.9,-.6,WE,skip='',solid=None); s.quad((-.85,.95,-.85),(.85,.95,-.85),(.75,1.45,-.55),(-.75,1.45,-.55),GL,n=(0,.3,-1),solid=None); s.quad((-.85,.95,-.85),(.85,.95,-.85),(.75,1.45,-.55),(-.75,1.45,-.55),GL,n=(0,-.3,1),solid=None)
for z in(.2,1.5): s.box(-.7,.7,.18,.55,z,z+.5,WE,skip='',solid=None); s.box(-.7,.7,.55,1.0,z+.42,z+.55,(.45,.06,.05,.5),skip='',solid=None)
s.box(-.22,.22,.1,1.05,2.65,3.0,SW,skip='',solid=None); s.box(-.08,.08,-.8,.2,2.75,2.95,GR,skip='',solid=None); s.box(-.10,.10,.90,.98,-3.0,-2.8,FL,skip='',solid=None)
# U-Bahn-Wagen, 18 m, innen begehbar gezeichnet; Türen an beiden Seiten (offen im Netz, Türflügel extra)
s=neu('UWagen'); L=9.; w=1.45; TUE=[(-6.,1.3),(0.,1.3),(6.,1.3)]; EDL=F(.80,.81,.82,a=.18); IN=F(.70,.69,.64); BO=F(.16,.165,.17)
s.box(-w,w,.95,1.05,-L,L,SW,skip='',solid=None); s.quad((-w+.06,1.06,-L+.05),(w-.06,1.06,-L+.05),(w-.06,1.06,L-.05),(-w+.06,1.06,L-.05),BO,n=(0,1,0),solid=None); s.quad((-w+.1,3.3,-L),(w-.1,3.3,-L),(w-.1,3.3,L),(-w+.1,3.3,L),IN,n=(0,-1,0),solid=None); s.box(-.16,.16,3.24,3.30,-L+.4,L-.4,(1.,.97,.9,.99),skip='',solid=None)
zz=[-L]; [zz.extend([z-b/2,z+b/2]) for z,b in TUE]; zz.append(L)
for sx in(-1,1):
    for i in range(0,len(zz),2):
        a,b=zz[i],zz[i+1]; X=sx*w; Y=X-sx*.06
        for x,n in((X,sx),(Y,-sx)): c=EDL if n==sx else IN; s.quad((x,1.0,a),(x,1.0,b),(x,1.95,b),(x,1.95,a),c,n=(n,0,0),solid=None); s.quad((x,2.72,a),(x,2.72,b),(x,3.3,b),(x,3.3,a),c,n=(n,0,0),solid=None); [s.quad((x,1.95,p),(x,1.95,q),(x,2.72,q),(x,2.72,p),c,n=(n,0,0),solid=None) for p,q in((a,a+.18),(b-.18,b))]
        s.box(min(X,X+sx*.01),max(X,X+sx*.01),1.42,1.56,a,b,(.05,.16,.42,.35),skip='',solid=None); 
        if b-a>2: s.box(min(Y,Y-sx*.50),max(Y,Y-sx*.50),1.42,1.52,a+.2,b-.2,(.62,.30,.05,.4),skip='',solid=None); s.box(min(Y,Y-sx*.08),max(Y,Y-sx*.08),1.52,2.0,a+.2,b-.2,(.62,.30,.05,.4),skip='',solid=None)
    for z,b in TUE: s.quad((sx*w,3.05,z-b/2),(sx*w,3.05,z+b/2),(sx*w,3.3,z+b/2),(sx*w,3.3,z-b/2),EDL,n=(sx,0,0),solid=None); [s.rohr([(sx*.75,1.06,z+k),(sx*.75,3.3,z+k)],.018,CR,6) for k in(-.9,.9)]
    A=np.linspace(0,math.pi/2,5); [s.quad((sx*(w-.35+.35*math.cos(a)),3.3+.30*math.sin(a),-L),(sx*(w-.35+.35*math.cos(a)),3.3+.30*math.sin(a),L),(sx*(w-.35+.35*math.cos(b)),3.3+.30*math.sin(b),L),(sx*(w-.35+.35*math.cos(b)),3.3+.30*math.sin(b),-L),EDL,n=(sx*math.cos(a),math.sin(a),0),solid=None) for a,b in zip(A[:-1],A[1:])]
s.quad((-w+.35,3.6,-L),(w-.35,3.6,-L),(w-.35,3.6,L),(-w+.35,3.6,L),EDL,n=(0,1,0),solid=None)
for sz in(-1,1):
    z=sz*L
    for n,zz_ in((sz,z),(-sz,z-sz*.06)): c=EDL if n==sz else IN; s.quad((-w,1.0,zz_),(w,1.0,zz_),(w,2.0,zz_),(-w,2.0,zz_),c,n=(0,0,n),solid=None); s.quad((-w,2.85,zz_),(w,2.85,zz_),(w,3.55,zz_),(-w,3.55,zz_),c,n=(0,0,n),solid=None); [s.quad((x0,2.0,zz_),(x1,2.0,zz_),(x1,2.85,zz_),(x0,2.85,zz_),c,n=(0,0,n),solid=None) for x0,x1 in((-w,-1.2),(-.5,.5),(1.2,w))]; [s.quad((x0,2.0,zz_),(x1,2.0,zz_),(x1,2.85,zz_),(x0,2.85,zz_),GL,n=(0,0,n),solid=None) for x0,x1 in((-1.2,-.5),(.5,1.2))]
    [s.box(x-.12,x+.12,1.25,1.45,z-.01 if sz>0 else z-.03,z+.03 if sz>0 else z+.01,(.95,.93,.85,.99) if sz<0 else (.9,.03,.02,.99),skip='',solid=None) for x in(-1.0,1.0)]; s.box(-.45,.45,3.0,3.25,min(z,z+sz*.02),max(z,z+sz*.02),(1.,.55,.10,.99),skip='',solid=None)
for z in(-6.2,6.2): s.box(-1.1,1.1,.45,.95,z-1.2,z+1.2,SW,skip='',solid=None); [s.rohr([(x-.06,.42,z+d),(x+.06,.42,z+d)],.42,GR,12) for x in(-.75,.75) for d in(-.9,.9)]
s=neu('UTuer'); s.quad((0,1.0,-.33),(0,1.0,.33),(0,3.06,.33),(0,3.06,-.33),EDL,n=(1,0,0),solid=None); s.quad((0,1.0,-.33),(0,1.0,.33),(0,3.06,.33),(0,3.06,-.33),EDL,n=(-1,0,0),solid=None); s.box(-.012,.012,1.9,2.75,-.2,.2,GL,skip='',solid=None)
# Haltestellen- und Bahnhofsschild, Baustellenabsperrung, Kegel, Ziel-Säule, Basketball, Graffiti-Dose, Angel
s=neu('Haltestelle'); s.rohr([(0,0,0),(0,2.9,0)],.04,GR,6); s.box(-.32,.32,2.35,2.95,-.025,.025,BL,skip='',solid=None); s.box(-.22,.22,2.52,2.78,-.03,.03,(.9,.9,.86,.95),skip='',solid=None)
s=neu('UKugel'); s.rohr([(0,0,0),(0,2.6,0)],.05,GN,6); ei(s,(0,2.85,0),(.22,.22,.22),(.25,.95,.40,.95),None,10,8)
s=neu('Sperre'); [s.box(-1.2,1.2,h,h+.22,-.03,.03,c,skip='',solid=None) for h,c in((.35,RO),(.75,WE),(.97,RO))]; [s.box(x-.05,x+.05,0,1.25,-.25,.25,GE,skip='',solid=None) for x in(-1.,1.)]
s=neu('Kegel'); s.box(-.19,.19,0,.03,-.19,.19,SW,skip='',solid=None); s.dreh((0,0,0),[(.15,.03),(.095,.28)],(.85,.22,.03,.5),12); s.dreh((0,0,0),[(.095,.28),(.065,.42)],WE,12); s.dreh((0,0,0),[(.065,.42),(.025,.62),(.01,.63)],(.85,.22,.03,.5),12)
s=neu('Ball'); ei(s,(0,0,0),(.12,.12,.12),(.75,.28,.06,.5),lambda m:SW if abs(m[0])<.012 or abs(m[1])<.012 else None,16,12)
s=neu('Paket'); s.box(-.22,.22,-.16,.16,-.18,.18,(.50,.34,.18,.55),skip='',solid=None); s.box(-.035,.035,-.165,.165,-.185,.185,(.75,.62,.40,.4),skip='',solid=None)
s=neu('Taube'); ei(s,(0,.12,0),(.055,.055,.11),(.30,.32,.36,.5),None,8,6); ei(s,(0,.20,-.09),(.03,.035,.035),(.16,.22,.24,.5),None,6,5); s.box(-.008,.008,.195,.205,-.15,-.12,GE,skip='',solid=None); [s.rohr([(x,0,0),(x,.08,0)],.006,RO,3) for x in(-.02,.02)]; s.box(-.03,.03,.10,.12,.08,.18,(.20,.22,.25,.5),skip='',solid=None)
