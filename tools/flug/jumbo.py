# ================= Jumbo „Käpt'n Bodennebel“: Rumpf längs x (Bug Ost x 18, Heck West x -44), Achse z 16; Kabine begehbar, Tragflächen und Rücken befahrbar
Zn('Jumbo'); JZ=16.; JR=3.3; JC=5.7; JF=4.5; NX,HX=18.,-44.; IR=3.05
aD=lambda y,r=JR:math.acos((y-JC)/r); A1,A2=aD(7.0),aD(JF)
def jprof(x):
    r,cy=JR,JC
    if x>8.5: u=(x-8.5)/(NX-8.5); r=JR*math.sqrt(max(0.,1-u**2.3)); cy=JC-.75*u**2
    if x<-31.: u=min(1.,(-31.-x)/(-31.-HX)); r=JR*(1-.86*u**1.35); cy=JC+1.75*u**1.4
    return r,cy
hump=lambda x:1.35*(math.sin(math.pi*min(1.,max(0.,(x+4.)/18.)))**1.4 if -4<x<14 else 0.)
def JP(x,a,k=1.):
    r,cy=jprof(x); c=math.cos(a); return (x,cy+r*k*c+(hump(x)*max(0.,c)**2.2 if k==1. else 0.),JZ+r*k*math.sin(a))
DOORS=[(-3.2,-.8,-1),(6.8,9.2,1),(-13.4,-10.6,-1),(-13.4,-10.6,1),(-31.2,-28.8,-1)]   # Türen: x0, x1, Seite (-1 Nord)
AR=[(-A1,-A1/3,'fweiss'),(-A1/3,A1/3,'fweiss'),(A1/3,A1,'fweiss'),(A1,A2,'fweiss'),(A2,2.42,'frot'),(2.42,3.4,'fgrau'),(3.4,2*math.pi-2.0-.42+.0,'fgrau') if False else (2.42,2*math.pi-2.42,'fgrau'),(-2.42,-A2,'frot'),(-A2,-A1,'fweiss')]
AR=[q for i,q in enumerate(AR) if i!=5]
ends=[HX,-37.5,-31.2,-28.8,-25.,-19.,-13.4,-10.6,-6.8,-3.2,-.8,3.,6.8,9.2,12.,15.,17.,17.8,NX-.02]
for x0,x1 in zip(ends[:-1],ends[1:]):
    X_=np.linspace(x0,x1,max(2,int((x1-x0)/1.0)+1))
    for a0,a1,m in AR:
        s=1 if a0==A1 else (-1 if a1==-A1 else 0)
        if s and any(abs(d[0]-x0)<.01 and d[2]==s for d in DOORS): continue
        A_=np.linspace(a0,a1,max(3,int((a1-a0)/.16)+1)); L.patch(orient([[JP(x,a) for a in A_] for x in X_],lambda p:(0,p[1]-JC,p[2]-JZ)),m,dens=6.5 if m!='fgrau' else 4.5)
L.patch(orient([[(HX,JP(HX,0)[1]*0+jprof(HX)[1]+r*math.cos(a),JZ+r*math.sin(a)) for r in(.02,jprof(HX)[0])] for a in np.linspace(0,2*math.pi,17)],lambda p:(-1,0,0)),'schwarz',dens=6)
for x0,x1,s in DOORS:   # Türrahmen
    A_=np.linspace(A1,A2,9)*s
    for x,n in((x0,1),(x1,-1)): L.patch(orient([[JP(x,a,k) for k in(IR/JR,1.)] for a in A_],lambda p:(n,0,0)),'stahl',dens=8)
    for a,ny in((A1*s,-1),(A2*s,1)): L.patch(orient([[JP(x,a,k) for k in(IR/JR-.02,1.)] for x in(x0,x1)],lambda p:(0,ny,0)),'stahl',dens=8)
# Kabine
Zn('Jumbo'); cx0,cx1=-32.5,12.; AI=np.array([aD(7.0,IR),aD(JF,IR)])
ei=[cx0,-31.2,-28.8,-25.,-19.,-13.4,-10.6,-6.8,-3.2,-.8,3.,6.8,9.2,cx1]
def ip(x,a): r=min(IR,jprof(x)[0]*IR/JR); return (x,jprof(x)[1]*0+JC+r*math.cos(a),JZ+r*math.sin(a))
for x0,x1 in zip(ei[:-1],ei[1:]):
    X_=np.linspace(x0,x1,max(2,int((x1-x0)/1.5)+1))
    for a0,a1 in((-AI[0],0.),(0.,AI[0]),(AI[0],AI[1]),(-AI[1],-AI[0])):
        s=1 if a0==AI[0] else (-1 if a1==-AI[0] else 0)
        if s and any(abs(d[0]-x0)<.01 and d[2]==s for d in DOORS): continue
        L.patch(orient([[ip(x,a) for a in np.linspace(a0,a1,7)] for x in X_],lambda p:(0,JC-p[1],JZ-p[2])),'kabine',dens=6.5)
hw_=IR*math.sin(AI[1]); K.floor(cx0,cx1,JZ-hw_-.3,JZ+hw_+.3,JF,'teppich2',dens=8.5,split=12)
for x,n in((cx0,1),(cx1,-1)): K.wall((x,JZ-3.1),(x,JZ+3.1),JF,8.8,(n,0),'kabine',dens=7)
for x0,x1 in((-27.6,-14.6),(-9.6,-4.2),(.2,5.6)):   # Sitzreihen als Bänke links und rechts
    for s in(-1,1): z0,z1=sorted((JZ+s*1.5,JZ+s*2.35)); L.box(x0,x1,JF,JF+.48,z0,z1,'fblau',skip='b',top='fblau',dens=9); z=JZ+s*1.5; L.beam((x0,JF+.48,z),(x1,JF+.48,z),.06,.06,'stahl',dens=7); L.rail('Sitzreihe',[(x0,JF+.52,z),(x1,JF+.52,z)],'metal',group='Sitzreihe%.0f%d'%(x0,s))
kicker((-24.6,JF,JZ),(1,0),2.4,1.7,.5,'plywood','planks'); pult(-20.6,-17.4,JZ-.55,JZ+.55,JF,.5,'Trolley','stahl','stahl')
for x in(-30.,-22.,-16.,-12.,-6.5,-2.,3.,8.): neon((x-.7,8.55,JZ),(x+.7,8.55,JZ),(1.,.88,.70),26)
# Tragflächen
def wing(s):
    n=9; t=np.linspace(0,1,n); wt=lambda u:JZ+s*(2.9+19.1*u); le=lambda u:-5.+(-17.3+5.)*u; te=lambda u:-20.+(-22.6+20.)*u; yy=lambda u:4.42+1.1*u; th=lambda u:.95-.6*u; c=np.linspace(0,1,7)
    top=lambda u,q:(le(u)+(te(u)-le(u))*q,yy(u)-.55*(q-.45)**2*(1-u)*.8,wt(u)); bot=lambda u,q:(le(u)+(te(u)-le(u))*q,yy(u)-th(u)*(1-.55*q)-.0,wt(u))
    for i in range(0,n-1,2):
        for j in(0,3): L.patch(orient([[top(u,q) for q in c[j:j+4]] for u in t[i:i+3]],UP),'fgrau',dens=8)
        L.patch(orient([[bot(u,q) for q in c[::3]] for u in t[i:i+3]],DN),'fgrau',dens=4.5)
        for q,nx in((0.,1),(1.,-1)): L.patch(orient([[bot(u,q),top(u,q)] for u in t[i:i+3]],lambda p:(nx,0,0)),'frot' if nx>0 else 'fgrau',dens=6)
    for q,nm in((0.,'Vorderkante'),(1.,'Hinterkante')): e=[top(u,q) for u in t]; L.tube([(a,b+.0,c_) for a,b,c_ in e],.05,'stahl',seg=8,dens=6); L.rail('Tragfläche '+nm,[(a,b+.05,c_) for a,b,c_ in e],'metal',group='Tragfläche%d%s'%(s,nm))
    z=JZ+s*22.; y=yy(1.); L.quarter((-17.4,y,z),(-22.5,y,z),(0,0,s),2.3,2.35,.0,'fweiss',name='Winglet',side_mat='frot',back=True,dens=10); K.floor(-22.5,-17.4,*sorted((z,z+s*2.3)),y-.02,'fgrau',up=False,dens=5)
    # Triebwerk
    ez,ey=JZ+s*9.5,2.25; pr_=[(-13.,.55),(-12.2,1.0),(-10.6,1.45),(-8.,1.62),(-6.2,1.60),(-5.6,1.5),(-5.45,1.38)]; A_=np.linspace(0,2*math.pi,25)
    for i in range(0,24,6): L.patch(orient([[(x,ey+r*math.cos(a),ez+r*math.sin(a)) for x,r in pr_] for a in A_[i:i+7]],lambda p:(0,p[1]-ey,p[2]-ez)),'fblau',dens=7)
    K.disc((-5.75,ey,ez),1.42,'schwarz',1,24,axis='x',dens=6); K.disc((-13.,ey,ez),.56,'schwarz',-1,16,axis='x',dens=6); L.box(-13.2,-8.4,ey+1.3,4.6,ez-.16,ez+.16,'fgrau',skip='tb',dens=6)
    L.rail('Triebwerk',[(-12.,ey+1.12,ez),(-10.6,ey+1.47,ez),(-8.,ey+1.65,ez),(-6.,ey+1.60,ez)],'metal',group='Triebwerk%d'%s)
    # Höhenleitwerk
    q=[(-37.6,7.55,JZ+s*1.6),(-41.,7.9,JZ+s*8.2),(-43.4,7.9,JZ+s*8.2),(-43.2,7.55,JZ+s*.9)]; K.q(*q,(0,1,0),'fweiss',dens=7); K.q(*[(a,b-.22,c_) for a,b,c_ in q],(0,-1,0),'fgrau',dens=5)
    for i in range(4): a,b=np.array(q[i]),np.array(q[(i+1)%4]); m=(a+b)/2-np.array([-41.,7.7,JZ+s*4.5]); K.q(a-[0,.22,0],b-[0,.22,0],b,a,(m[0],0,m[2]),'frot',dens=6)
    L.rail('Höhenleitwerk',[(q[3][0],q[3][1]+.03,q[3][2]),(q[2][0],q[2][1]+.03,q[2][2])],'metal',group='Höhenleitwerk%d'%s)
wing(-1); wing(1)
# Seitenleitwerk mit Emblem
FQ=[(-33.4,8.6),(-40.2,17.6),(-44.6,17.6),(-43.6,8.2)]
for s in(-1,1): K.q(*[(x,y,JZ+s*.2) for x,y in FQ],(0,0,s),'fblau',dens=6)
for i in range(4): (x0,y0),(x1,y1)=FQ[i],FQ[(i+1)%4]; K.q((x0,y0,JZ-.2),(x1,y1,JZ-.2),(x1,y1,JZ+.2),(x0,y0,JZ+.2),((y1-y0)*-1,(x1-x0)*1,0) if False else ((x0+x1)/2+40.,(y0+y1)/2-13.,0),'frot',dens=6)
L.rail('Seitenleitwerk',[(-40.3,17.64,JZ),(-44.5,17.64,JZ)],'metal')
# Rücken als Grind-Linie, Fahrwerk, Notrutsche, Treppe
L.rail('Jumbo-Rücken',[tuple(np.array(JP(x,0.))+[0,.03,0]) for x in np.linspace(-32.5,14.5,48)],'metal')
def fahrwerk(x,z,r=.55,n=2):
    L.box(x-.14,x+.14,r,JC-2.6,z-.14,z+.14,'stahl',skip='tb',dens=6)
    for i in range(n):
        for s in(-1,1): xx=x+(i-(n-1)/2)*1.25; zz=z+s*.42; A_=np.linspace(0,2*math.pi,17); L.patch(orient([[(xx+r*math.cos(a),r+r*math.sin(a),zz+w) for w in(-.18,.18)] for a in A_],lambda p:(p[0]-xx,p[1]-r,0)),'schwarz',dens=5); [K.disc((xx,r,zz+w),r,'schwarz' if abs(w)<0 else 'stahl',1 if w>0 else -1,16,axis='z',dens=5) for w in(-.18,.18)]
fahrwerk(-15.,JZ-2.4); fahrwerk(-15.,JZ+2.4); fahrwerk(9.6,JZ,.5,1)
Zn('Jumbo'); K.ramp((-30.,JF,JZ-3.0),(-30.,0,2.6),2.2,'orange',b=.35,und='orange',side='orange',th=.5,dens=9,surf='metal'); ramprail((-30.,JF,JZ-3.0),(-30.,0,2.6),2.2,.35,'Notrutsche',h=.24,mat='orange',r=.20)
K.ramp((8.,0,31.6),(8.,JF,JZ+3.05),2.6,'tread',b=.12,und='weissm',side='weissm',th=.22,dens=9,surf='metal'); ramprail((8.,0,31.6),(8.,JF,JZ+3.05),2.6,.12,'Fluggasttreppe',mat='gelb')
for s in(-1,1): L.tube([(8.+s*1.1,0,21.),(8.+s*1.1,3.4,21.)],.08,'weissm',seg=8,dens=5,solid=True)
tramp('Triebwerksbö',(-15.,4.52,JZ+7.),(-15.5,9.02,JZ+.0),12.6,4.,'duese')
