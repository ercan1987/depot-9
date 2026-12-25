# Straßenmöbel, Bäume und Fahrzeuge als kleine Netze mit Eckpunktfarben. Alpha: 0..0.6 = Rauheit, .7 = Lack (Wagenfarbe), .8 = Glas, .9 = Leuchtet nachts warm, 1. = Rücklicht rot, .95 = Scheinwerfer
from netz_c import *
r=np.random.default_rng(5); T={}
def neu(n): s=Netz(); T[n]=s; return s
def fertig(): 
    o={}
    for n,s in T.items():
        if hasattr(s,'LAUB'): o[n]=tuple(np.concatenate([k[i] for k in s.LAUB]) for i in range(4)); continue
        v=[a for k in s.V.values() for a in [k]]; o[n]=tuple(np.concatenate([np.concatenate(k[i]) for k in v]) for i in range(4))
    return o
F=lambda *c,a=.5:(*c,a)
SW=F(.03,.032,.036); GR=F(.22,.23,.24); HG=F(.55,.56,.56); RO=F(.55,.05,.04,a=.35); GE=F(.80,.52,.05); GN=F(.04,.16,.09); BL=F(.05,.14,.38); HO=F(.30,.19,.10); WE=F(.78,.77,.73); LK=(1.,1.,1.,.7); GL=(.02,.025,.03,.8); LW=(1.,.78,.45,.9); RL=(.7,.03,.02,1.); FL=(1.,.95,.82,.95); GU=F(.02,.02,.022,a=.6); CR=F(.55,.56,.58,a=.15)
# Laterne: gebogener Mast mit Leuchtkopf (Fuß im Ursprung, Kopf zeigt nach -z)
s=neu('Laterne'); s.dreh((0,0,0),[(.20,0),(.20,.12),(.13,.5),(.08,.8),(.065,6.2)],GN,10); s.rohr([(0,6.1,0),(0,6.9,-.12),(0,7.25,-.6),(0,7.3,-1.35)],.05,GN,6); s.dreh((0,7.02,-1.55),[(.05,.30),(.30,.18),(.34,.05)],GN,12); s.dreh((0,7.02,-1.55),[(.30,.06),(.24,-.04),(.01,-.08)],LW,12)
s=neu('Hydrant'); s.dreh((0,0,0),[(.17,0),(.17,.06),(.11,.08),(.11,.48),(.14,.50),(.14,.55),(.10,.62),(.03,.70),(.01,.76)],RO,12); s.rohr([(-.20,.38,0),(.20,.38,0)],.055,RO,8); s.rohr([(0,.36,0),(0,.36,.19)],.07,RO,8)
s=neu('Muell'); s.dreh((0,0,0),[(.26,.04),(.28,.86),(.30,.88),(.30,.94),(.24,.94)],GN,14); s.dreh((0,0,0),[(.24,.93),(.22,.70),(.01,.68)],SW,14); [s.box(.275*math.cos(a)-.012,.275*math.cos(a)+.012,.10,.84,.275*math.sin(a)-.012,.275*math.sin(a)+.012,SW,solid=None) for a in np.linspace(0,math.tau,13)[:-1]]
s=neu('Bank'); [s.box(-1.0,1.0,.42,.46,-.24+.12*i,-.15+.12*i,HO,skip='',solid=None) for i in range(4)]; [s.quad((-1,.55+.13*i,.27+.025*i),(1,.55+.13*i,.27+.025*i),(1,.65+.13*i,.29+.025*i),(-1,.65+.13*i,.29+.025*i),HO,n=(0,0,-1)) or s.quad((-1,.55+.13*i,.31+.025*i),(1,.55+.13*i,.31+.025*i),(1,.65+.13*i,.33+.025*i),(-1,.65+.13*i,.33+.025*i),HO,n=(0,0,1)) for i in range(3)]; [s.rohr([(x,0,-.22),(x,.42,-.20),(x,.44,.22),(x,.95,.33)],.028,SW,5) or s.rohr([(x,0,.26),(x,.44,.20)],.028,SW,5) for x in(-.85,.85)]
s=neu('Briefkasten'); s.box(-.26,.26,.22,1.02,-.25,.25,BL,solid=None); s.dreh((0,0,0),[(.01,0)]*2,BL,4) if False else None; A=np.linspace(0,math.pi,9); [s.quad((-.26,1.02+.25*math.sin(a),-.25*math.cos(a)),(.26,1.02+.25*math.sin(a),-.25*math.cos(a)),(.26,1.02+.25*math.sin(b),-.25*math.cos(b)),(-.26,1.02+.25*math.sin(b),-.25*math.cos(b)),BL,n=(0,math.sin((a+b)/2),-math.cos((a+b)/2))) for a,b in zip(A[:-1],A[1:])]; [s.tri([p for a,b in zip(A[:-1],A[1:]) for p in((x,1.02,0),(x,1.02+.25*math.sin(a),-.25*math.cos(a)),(x,1.02+.25*math.sin(b),-.25*math.cos(b)))],np.zeros((24,2)),BL,n=(np.sign(x),0,0),solid=None) for x in(-.26,.26)]; [s.box(x-.03,x+.03,0,.22,z-.03,z+.03,SW,solid=None) for x in(-.2,.2) for z in(-.2,.2)]
s=neu('Zeitung'); s.box(-.22,.22,.30,1.05,-.2,.2,RO,solid=None); s.box(-.17,.17,.62,.98,-.212,-.2,GL,solid=None); s.box(-.03,.03,0,.3,-.03,.03,SW,solid=None); s.box(-.16,.16,0,.03,-.16,.16,SW,solid=None)
s=neu('Parkuhr'); s.rohr([(0,0,0),(0,1.05,0)],.03,GR,6); s.dreh((0,1.02,0),[(.06,0),(.09,.08),(.09,.24),(.05,.33),(.01,.35)],GR,10)
s=neu('Ampel'); s.dreh((0,0,0),[(.16,0),(.16,.3),(.08,.4),(.07,4.6)],GR,10); s.rohr([(0,4.5,0),(0,5.4,-.4),(0,5.6,-1.6),(0,5.6,-5.2)],.055,GR,6)
for z in(-3.2,-5.1): s.box(-.17,.17,4.75,5.6,z-.15,z+.15,GE,skip='',solid=None)
s.box(-.15,.15,2.5,3.0,.08,.32,SW,skip='',solid=None)
s=neu('Poller'); s.dreh((0,0,0),[(.10,0),(.10,.75),(.12,.78),(.06,.90),(.01,.92)],SW,10)
s=neu('Imbiss'); s.box(-.95,.95,.45,1.15,-.55,.55,CR,skip='',solid=None); s.box(-1.0,1.0,1.15,1.19,-.6,.6,HG,skip='',solid=None); s.box(-.97,.97,.62,.98,-.57,-.55,RO,solid=None); s.rohr([(0,1.15,0),(0,2.55,0)],.03,CR,6); A=np.linspace(0,math.tau,17)
for i,(a,b) in enumerate(zip(A[:-1],A[1:])): c=[RO,GE][i%2]; P=[(0,2.75,0),(1.35*math.cos(a),2.25,1.35*math.sin(a)),(1.35*math.cos(b),2.25,1.35*math.sin(b))]; s.tri(P,np.zeros((3,2)),c,n=(0,1,0),solid=None); s.tri(P,np.zeros((3,2)),c,n=(0,-1,0),solid=None)
for x in(-.75,.75):
    for z in(-.6,.6): s.rohr([(x,.28,z-.035),(x,.28,z+.035)],.28,GU,14); s.tri([p for a,b in zip(A[:-1],A[1:]) for p in((x,.28,z+.04*np.sign(z)),(x+.27*math.cos(a),.28+.27*math.sin(a),z+.04*np.sign(z)),(x+.27*math.cos(b),.28+.27*math.sin(b),z+.04*np.sign(z)))],np.zeros((48,2)),HG,n=(0,0,np.sign(z)),solid=None)
# Straßenbaum: Stamm, Äste, Laubballen aus verformten Kugeln mit heller Oberseite
def ball(s,c,R,col,seed,seg=9,rows=6,fl=.85):
    q=np.random.default_rng(seed); U=np.linspace(0,math.tau,seg+1); W=np.linspace(-.5*math.pi,.5*math.pi,rows+1); k=1+q.normal(0,.13,(rows+1,seg+1)); k[:,-1]=k[:,0]; k[0]=k[0].mean(); k[-1]=k[-1].mean(); P=np.array([[(c[0]+R*k[i,j]*math.cos(w)*math.cos(u),c[1]+R*k[i,j]*fl*math.sin(w),c[2]+R*k[i,j]*math.cos(w)*math.sin(u)) for j,u in enumerate(U)] for i,w in enumerate(W)])
    for i in range(rows):
        for j in range(seg):
            h=.55+.45*(math.sin((W[i]+W[i+1])/2)*.5+.5)+q.uniform(-.09,.09); d=np.mean([P[i,j],P[i+1,j+1]],0)-c; s.quad(P[i,j],P[i,j+1],P[i+1,j+1],P[i+1,j],(col[0]*h,col[1]*h,col[2]*h,.6),n=d,solid=None)
for k,(col,H,B_) in enumerate((((.13,.22,.045),5.2,1.),((.17,.24,.05),6.4,1.15),((.24,.20,.04),4.6,.95))):
    s=neu('Baum_%d'%k); q=np.random.default_rng(40+k); s.dreh((0,0,0),[(.17,0),(.12,.5),(.10,H*.5),(.06,H*.8)],F(.13,.095,.065,a=.6),7)
    for i in range(5): a=i*2.4+k; e=(math.cos(a)*1.3*B_,H*(.68+.05*i),math.sin(a)*1.3*B_); s.rohr([(0,H*(.42+.04*i),0),(e[0]*.5,H*(.55+.05*i),e[2]*.5),e],.035,F(.13,.095,.065,a=.6),4)
    L=neu('Laub_%d'%k); C=[(math.cos(i*2.4)*[0,1.2][i>0]*B_*q.uniform(.75,1.15),H*.86+q.uniform(-.45,.95),math.sin(i*2.4)*[0,1.2][i>0]*B_*q.uniform(.75,1.15),q.uniform(1.0,1.4)*B_) for i in range(9)]
    for c in C:   # Blattbüschel als Karten rund um jeden Ballen, Normalen nach außen für weiches Licht
        for _ in range(9):
            d=q.normal(size=3); d/=np.linalg.norm(d); d[1]=abs(d[1])*.8+d[1]*.2 if d[1]<-.5 else d[1]; p=np.array(c[:3])+d*c[3]*.78*[1,.85,1]; f=d*.8+q.normal(size=3)*.45; f/=np.linalg.norm(f); u=np.cross(f,[0,1,.01]); u/=np.linalg.norm(u); v=np.cross(u,f); w=q.uniform(0,math.tau); u,v=u*math.cos(w)+v*math.sin(w),v*math.cos(w)-u*math.sin(w); g=c[3]*q.uniform(.62,.82)
            h=(.62+.38*np.clip((p[1]-H*.6)/(H*.62),0,1))*q.uniform(.85,1.12); cc=(col[0]*1.5*h,col[1]*1.5*h,col[2]*1.5*h,.6); P=np.array([p-u*g-v*g,p+u*g-v*g,p+u*g+v*g,p-u*g+v*g],'f4'); kk=int(q.integers(4)); uv=np.array([(0,1),(1,1),(1,0),(0,0)],'f4')*.5+[(kk%2)*.5,(kk//2)*.5]
            n=(p-np.array([0,H*.72,0])); n/=np.linalg.norm(n); L.LAUB=getattr(L,'LAUB',[]); L.LAUB.append((P[[0,1,2,0,2,3]],np.repeat([n],6,0).astype('f4'),uv[[0,1,2,0,2,3]].astype('f4'),np.repeat([cc],6,0).astype('f4')))
# ---- Fahrzeuge: Blickrichtung -z, Ursprung Mitte Boden
def rad(s,x,z,R,b=.22,felge=CR):
    sg_=np.sign(x); A=np.linspace(0,math.tau,17); o=x+sg_*b/2
    P=[(R*.62,-b/2),(R*.94,-b/2),(R,-b/2+.03),(R,b/2-.03),(R*.94,b/2),(R*.62,b/2)]
    for (r0,x0),(r1,x1) in zip(P[:-1],P[1:]):
        for a,c in zip(A[:-1],A[1:]): f=lambda rr,xx,w:(x+xx,R+rr*math.sin(w),z+rr*math.cos(w)); n=(x0-x1 and 0,0,0); m=f((r0+r1)/2,(x0+x1)/2,(a+c)/2); dn=((x1-x0==0)*0+((r1-r0)*0),0,0); nn=np.array([-(r1-r0),(x1-x0)*math.sin((a+c)/2),(x1-x0)*math.cos((a+c)/2)]); s.quad(f(r0,x0,a),f(r0,x0,c),f(r1,x1,c),f(r1,x1,a),GU,n=nn,solid=None)
    for a,c in zip(A[:-1],A[1:]): s.tri([(o-sg_*.05,R,z),(o-sg_*.03,R+R*.64*math.sin(a),z+R*.64*math.cos(a)),(o-sg_*.03,R+R*.64*math.sin(c),z+R*.64*math.cos(c))],np.zeros((3,2)),felge,n=(sg_,0,0),solid=None)
    for i in range(5): a=i*math.tau/5; s.rohr([(o-sg_*.03,R,z),(o-sg_*.02,R+R*.55*math.sin(a),z+R*.55*math.cos(a))],.03,GR,4)
def karosse(s,S,lack=LK,dach=LK,glasv=True):   # S: (z,halbe Breite,Unterkante,Schulterhöhe,Dachhöhe,halbe Dachbreite)
    pr=lambda z,w,u,sch,d,dw:[(0,u,z),(w*.94,u,z),(w,u+.16,z),(w,(u+sch)/2+.05,z),(w*.965,sch,z),(dw,d-.035 if d>sch+.05 else d,z),(dw*.86,d+.01,z),(0,d+.035,z)]
    for A_,B_ in zip(S[:-1],S[1:]):
        a,b=pr(*A_),pr(*B_); ka,kb=A_[4]>A_[3]+.05,B_[4]>B_[3]+.05
        for i in range(7):
            c=lack
            if i==0: c=SW
            elif i==1: c=SW
            elif ka and kb: c=GL if i==4 and glasv else dach if i>4 else lack
            elif (ka or kb) and i>=4: c=GL
            for sx in(-1,1): f=lambda p:(p[0]*sx,p[1],p[2]); m=np.mean([a[i],a[i+1],b[i],b[i+1]],0); n=np.cross(np.array(a[i+1])-a[i],np.array(b[i])-a[i])+np.cross(np.array(b[i])-b[i+1],np.array(a[i+1])-b[i+1]); n=n*np.sign((n@(m-[0,(A_[2]+A_[4])/2,m[2]])) or 1); s.quad(f(a[i]),f(a[i+1]),f(b[i+1]),f(b[i]),c,n=(n[0]*sx,n[1],n[2]),solid=None)
    for q,sn in((S[0],-1),(S[-1],1)):
        a=pr(*q)
        for sx in(-1,1): P=[(p[0]*sx,p[1],p[2]) for p in a]; s.tri([v for i in range(1,7) for v in(P[0],P[i],P[i+1])],np.zeros((18,2)),lack,n=(0,0,sn),solid=None)
def anbau(s,w,L,h0,h1,R,ax,lh=.68,sp=(1.02,.95),spy=1.0):   # Räder, Lichter, Stoßstangen, Spiegel, Griffe
    for z in ax: [rad(s,sx*(w-.10),z,R) for sx in(-1,1)]; [s.rohr([(sx*(w+.006),R+(R+.07)*math.sin(a),z+(R+.07)*math.cos(a)) for a in np.linspace(-.12,math.pi+.12,13)],.030,SW,4) for sx in(-1,1)]
    for sx in(-1,1): s.box(min(sx*(w-.16),sx*(w-.52)),max(sx*(w-.16),sx*(w-.52)),lh-.08,lh+.07,-L-.015,-L+.1,FL,skip='',solid=None); s.box(min(sx*(w-.12),sx*(w-.46)),max(sx*(w-.12),sx*(w-.46)),lh-.02,lh+.13,L-.1,L+.015,RL,skip='',solid=None); s.box(min(sx*w,sx*(w+.17)),max(sx*w,sx*(w+.17)),spy,spy+.13,-L*.30-.05,-L*.30+.05,SW,skip='',solid=None)
    s.box(-w*.96,w*.96,h0+.02,h0+.24,-L-.07,-L+.05,SW,skip='',solid=None); s.box(-w*.96,w*.96,h0+.02,h0+.24,L-.05,L+.07,SW,skip='',solid=None); s.box(-w*.50,w*.50,lh-.13,lh+.03,-L-.012,-L+.02,SW,skip='',solid=None); s.box(-.26,.26,lh-.16,lh-.04,L,L+.02,WE,skip='',solid=None)
def saeulen(s,Z,w,sch,d,dw,c=LK):
    for z0,z1 in Z: [s.rohr([(sx*w*.965,sch,z0),(sx*dw*.985,d-.03,z1)],.035,c,4) for sx in(-1,1)]
def limo(n,L=2.25,w=.91,dach=1.44,hb=.93,taxi=False,pol=False):
    s=neu(n); karosse(s,[(-L,w*.86,.24,.66,.66,w*.80),(-L+.12,w*.95,.22,.76,.76,w*.86),(-.98,w,.20,hb,hb,w*.86),(-.28,w,.20,hb+.02,dach-.03,w*.74),(.55,w,.20,hb+.02,dach,w*.74),(1.02,w,.20,hb+.02,dach-.06,w*.72),(1.62,w*.99,.21,hb+.02,hb+.02,w*.84),(L-.06,w*.93,.24,hb-.04,hb-.04,w*.82),(L,w*.88,.26,hb-.14,hb-.14,w*.80)],dach=LK if not pol else WE); anbau(s,w,L,.20,hb,.33,(-1.38,1.36)); saeulen(s,[(-.95,-.28),(.16,.16),(1.58,1.02)],w,hb,dach,w*.74)
    if taxi: s.box(-.32,.32,dach+.04,dach+.22,-.05,.12,LW,skip='',solid=None); [s.box(sx*w+(-.004 if sx<0 else -.004),sx*w+.004,.58+.06*(k%2),.64+.06*(k%2),-1.0+.07*k,-.93+.07*k,SW,skip='',solid=None) for sx in(-1,1) for k in range(28)]
    if pol: s.box(-.55,0,dach+.04,dach+.16,-.05,.15,(.1,.2,1.,.95),skip='',solid=None); s.box(0,.55,dach+.04,dach+.16,-.05,.15,(1.,.05,.05,.95),skip='',solid=None); [s.box(min(sx*w,sx*(w+.008)),max(sx*w,sx*(w+.008)),.42,.88,-.75,.95,WE,skip='',solid=None) for sx in(-1,1)]
limo('Limousine'); limo('Taxi',2.35,.92,1.47,.94,taxi=True); limo('Polizei',2.35,.92,1.47,.94,pol=True)
s=neu('Sport'); L,w=2.15,.95; karosse(s,[(-L,w*.88,.18,.50,.50,w*.80),(-L+.2,w*.97,.16,.62,.62,w*.88),(-.75,w,.15,.80,.80,w*.86),(.10,w,.15,.84,1.16,w*.68),(.55,w,.15,.86,1.17,w*.66),(1.45,w,.16,.92,.92,w*.80),(L,w*.92,.24,.86,.86,w*.80)]); anbau(s,w,L,.16,.8,.34,(-1.32,1.32),.56,spy=.86); s.box(-.8,.8,1.06,1.10,1.85,2.08,LK,skip='',solid=None); [s.box(x-.03,x+.03,.88,1.06,1.92,2.0,SW,skip='',solid=None) for x in(-.6,.6)]; saeulen(s,[(-.73,.10)],w,.82,1.16,w*.68)
s=neu('Gelaendewagen'); L,w=2.4,1.0; karosse(s,[(-L,w*.90,.34,.86,.86,w*.86),(-L+.1,w*.97,.32,1.02,1.02,w*.90),(-1.15,w,.30,1.12,1.12,w*.90),(-.62,w,.30,1.14,1.80,w*.80),(1.9,w,.30,1.14,1.84,w*.80),(L-.05,w*.97,.32,1.12,1.60,w*.78),(L,w*.93,.36,1.05,1.05,w*.78)]); anbau(s,w,L,.32,1.1,.40,(-1.48,1.46),.88,spy=1.22); saeulen(s,[(-1.1,-.62),(.3,.3),(1.3,1.3),(2.33,2.2)],w,1.12,1.83,w*.80); [s.rohr([(x,1.90,-.4),(x,1.90,1.8)],.025,SW,5) for x in(-.7,.7)]
s=neu('Lieferwagen'); L,w=2.9,1.04; karosse(s,[(-L,w*.90,.32,.92,.92,w*.86),(-L+.1,w*.97,.30,1.08,1.08,w*.90),(-2.1,w,.28,1.22,1.22,w*.92),(-1.35,w,.28,1.24,2.42,w*.90),(-.55,w,.28,1.24,2.55,w*.92)]); s.box(-w,w,.30,2.60,-.55,L,LK,skip='',solid=None); s.box(-w-.004,w+.004,1.0,1.9,-.2,L-.3,WE,skip='',solid=None); anbau(s,w,L,.28,1.1,.37,(-1.95,1.75),.86,spy=1.35)
s=neu('Bus'); L,w=5.9,1.27; s.box(-w,w,.35,1.15,-L,L,LK,skip='',solid=None); s.box(-w+.02,w-.02,1.15,2.35,-L+.02,L-.02,GL,skip='',solid=None); s.box(-w,w,2.35,3.05,-L,L,WE,skip='',solid=None); [s.box(sx*w-.03,sx*w+.03,1.15,2.35,z-.05,z+.05,WE,skip='',solid=None) for sx in(-1,1) for z in np.linspace(-L+.05,L-.05,9)]; [s.box(x-.05,x+.05,1.15,2.35,z-.03,z+.03,WE,skip='',solid=None) for x in(-w+.06,0,w-.06) for z in(-L+.02,L-.02)]; s.box(-.8,.8,2.48,2.82,-L-.02,-L+.05,(1.,.55,.10,.95),skip='',solid=None); anbau(s,w,L,.33,1.,.48,(-3.7,3.5),.80,spy=2.0); s.box(-.9,.9,3.05,3.25,-1.5,2.5,HG,skip='',solid=None)
exec(open('mehr_c.py').read())
teile=fertig(); from leute_c import mensch
for i in range(3): teile['Mensch_%d'%i]=mensch(i)
n=glb('out/dinge.glb',teile); print({k:len(v[0])//3 for k,v in teile.items()})
