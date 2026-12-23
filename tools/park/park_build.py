# Level 2: Freizeitpark „Funkeltal“ – sechs Ebenen, alles aus Raster-Patches
import sys; sys.path.insert(0,'/home/claude/work')
import numpy as np, math, json, os
import geo; from geo import *
geo.TILE.update(pflaster=4.0,weg=5.0,steg=2.4,blau=2.4,weiss=2.4,schwarz=2.6,schiff=2.4,gras=4.0,rot=2.6,tuerkis=2.6,gelb=2.6,creme=2.6,dblau=2.6,lila=2.6,markise=2.0,markise2=2.0,markise3=2.0,rutsche=3.2,rutsche2=3.2,birne=1.0)
geo.SURF.update(pflaster='concrete',weg='asphalt',steg='wood',blau='wood',weiss='wood',schwarz='wood',schiff='wood',gras='asphalt',rot='metal',tuerkis='metal',gelb='metal',creme='metal',dblau='metal',lila='metal',markise='wood',markise2='wood',markise3='wood',rutsche='ramp_concrete',rutsche2='ramp_concrete',birne='metal')
rng=np.random.default_rng(12)
class PL(Lvl):
    zone='Platz'; bakeonly=False
    def patch(s,P,mat,**k):
        super().patch(P,mat,**k); s.p[-1]['zone']=s.zone; s.p[-1]['proxy']=s.bakeonly
L=PL(); K=X(L); BX,BZ=58.,44.; CY,CC,SY,TY,GH,GI=-8.0,-1.7,5.5,12.0,10.7,24.4
def Zn(z,g=None):
    L.zone=z; L.grp={'Platz':0,'Buden':0,'Haus':0,'Tunnel':1,'Geist':1,'Bahn':1,'Steg':1,'Turm':1}[z] if g is None else g
# ================= Werkzeuge
def orient(P,ref):
    """Patch so drehen, dass die Normale zu ref zeigt (ref: Funktion Mittelpunkt->Richtung)"""
    P=np.asarray(P,float); i,j=P.shape[0]//2,P.shape[1]//2; i=min(i,P.shape[0]-2); j=min(j,P.shape[1]-2); n=np.cross(P[i+1,j]-P[i,j],P[i,j+1]-P[i,j])
    if np.linalg.norm(n)<1e-9: n=np.cross(P[i+1,j+1]-P[i,j+1],P[i,j+1]-P[i,j])
    return P if n@np.asarray(ref(P[i,j]),float)>=0 else P[::-1]
def lathe(c,prof,mat,ref,seg=48,a0=0.,a1=360.,parts=4,uvs=None,**k):
    """Drehkörper: prof=[(r,y)], ref(p)=gewünschte Normalenrichtung"""
    c=np.array(c,float); n=max(1,int(round(seg*(a1-a0)/360))); parts=min(parts,n); A=np.radians(np.linspace(a0,a1,n+1)); P=np.array([[c+[r*math.cos(a),y,r*math.sin(a)] for r,y in prof] for a in A]); cut=np.linspace(0,n,parts+1).astype(int)
    for i,j in zip(cut[:-1],cut[1:]):
        L.patch(orient(P[i:j+1],ref),mat,**k)
        if uvs: Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/uvs,Q[...,2]/uvs],2)
UP=lambda p:(0,1,0); DN=lambda p:(0,-1,0)
def ring_sq(c,r,h,mat,ref,seg=48,uvs=None,hz=None,**k):
    """Fläche zwischen Kreis r und umschließendem Quadrat h"""
    c=np.array(c,float); hz=hz or h; A=np.linspace(0,2*math.pi,seg+1); P=[]
    for a in A: d=np.array([math.cos(a),0,math.sin(a)]); q=1/max(abs(d[0])/h,abs(d[2])/hz,1e-9); P.append([c+d*r,c+d*q])
    P=np.array(P)
    for i in range(4):
        q=seg//4; L.patch(orient(P[i*q:(i+1)*q+1],ref),mat,**k)
        if uvs: Q=L.p[-1]['P']; L.p[-1]['uv']=np.stack([Q[...,0]/uvs,Q[...,2]/uvs],2)
def ledge(x0,x1,z0,z1,y0,y1,name,mat='concwall',ax='x',dens=14,top=None,skip='b',edges=(0,1)):
    L.box(x0,x1,y0,y1,z0,z1,mat,skip=skip,dens=dens,top=top)
    for i in edges:
        if ax=='x': z=(z0,z1)[i]; a,b=(x0,y1,z),(x1,y1,z)
        else: x=(x0,x1)[i]; a,b=(x,y1,z0),(x,y1,z1)
        L.beam(a,b,.05,.05,'steel',solid=False,dens=7,caps=True); L.rail(name,[(a[0],y1+.022,a[2]),(b[0],y1+.022,b[2])],'ledge',group=name)
def handrail(pts,name,posts,r=.028,mat='steel',group=None,rail=True):
    L.tube(pts,r,mat,seg=8,dens=9)
    for p,y0 in posts: L.tube([(p[0],y0,p[2]),(p[0],p[1],p[2])],.02,mat,seg=6,dens=6)
    if rail: L.rail(name,[(p[0],p[1]+r,p[2]) for p in pts],'metal',group=group)
def gelaender(a,b,y,name,h=.92,mat='gelb',step=2.6,mid=True,rail=True):
    """gerades Geländer mit Pfosten und Mittelstange auf Höhe y"""
    a=np.array(a,float);b=np.array(b,float); n=max(1,int(round(np.linalg.norm(b-a)/step))); P=[a+(b-a)*i/n for i in range(n+1)]
    handrail([(p[0],y+h,p[1]) for p in(P[0],P[-1])],name,[((p[0],y+h,p[1]),y) for p in P],mat=mat,rail=rail)
    if mid: L.tube([(a[0],y+h*.5,a[1]),(b[0],y+h*.5,b[1])],.016,mat,seg=5,dens=5)
def kicker(p,d,ln,w,h,mat='plywood',side='planks',curve=.35):
    """Absprungrampe ab p in Richtung d=(x,z)"""
    p=np.array(p,float); d=np.array([d[0],0,d[1]],float); d/=np.linalg.norm(d); r=np.array([-d[2],0,d[0]])*w/2; t=np.linspace(0,1,12); y=h*(t*(1-curve)+curve*t*t); C=[p+d*ln*a+np.array([0,b,0]) for a,b in zip(t,y)]
    L.patch(orient([[c+r,c-r] for c in C],UP),mat,dens=16,uvrot=True)
    for g in(-1,1): L.patch(orient([[np.array([c[0],p[1],c[2]])+r*g,c+r*g] for c in C],lambda q:r*g),side,dens=8)
    e=C[-1]; b=np.array([e[0],p[1],e[2]]); L.patch(orient([[b+r,e+r],[b-r,e-r]],lambda q:d),side,dens=8)
def treppe(p,d,ln,w,H,n,mat='concwall',tread='concrete'):
    """Treppe abwärts ab Oberkante p=(x,y,z) in Richtung d, mit schräger Kollisionsfläche"""
    p=np.array(p,float); d=np.array([d[0],0,d[1]],float); r=np.array([-d[2],0,d[0]])*w/2
    for i in range(n):
        a=p+d*ln*i/n; y1=p[1]-H*i/n; y0=p[1]-H*(i+1)/n; f=lambda q,y:np.array([q[0],y,q[2]]); L.patch(orient([[f(a+r,y0),f(a+r,y1)],[f(a-r,y0),f(a-r,y1)]],lambda q:d),mat,dens=9,solid=False)
        b=p+d*ln*(i+1)/n
        if i<n-1: L.patch(orient([[f(a+r,y0),f(b+r,y0)],[f(a-r,y0),f(b-r,y0)]],UP),tread,dens=9,solid=False)
        L.beam(f(a+r,y1),f(a-r,y1),.045,.03,'steel',dens=4,solid=False)
    a=p+d*0; b=p+d*ln-np.array([0,H,0]); L.patch(orient([[a+r,b+r],[a-r,b-r]],UP),mat,vis=False,light=False,surf='stairs')
    for g in(-1,1):   # Seitenwangen
        base=np.array([p[0],p[1]-H,p[2]]); L.patch(orient([[base+r*g,p+r*g],[b+r*g,b+r*g+[0,.001,0]]],lambda q:r*g),mat,dens=8)
def solid(x0,x1,y0,y1,z0,z1,surf='concrete'): L.box(x0,x1,y0,y1,z0,z1,'concrete',vis=False,light=False,surf=surf)
def sweep(C,T,U,prof,mat,ref=None,closed=False,step=48,**k):
    """Querschnitt prof=[(seitlich,hoch)] entlang der Bahn C mit Rahmen T,U ziehen, in Stücke geteilt"""
    R=np.cross(T,U); P=C[:,None,:]+R[:,None,:]*np.array([q[0] for q in prof])[None,:,None]+U[:,None,:]*np.array([q[1] for q in prof])[None,:,None]
    if closed: P=np.concatenate([P,P[:1]])
    if ref is not None:
        i=len(P)//2; j=len(prof)//2-(1 if len(prof)>2 else 0); n=np.cross(P[i+1,j]-P[i,j],P[i,j+1]-P[i,j]); f=np.asarray(ref(i%len(C),j)); P=P if n@f>=0 else P[:,::-1]
    for a in range(0,len(P)-1,step): L.patch(P[a:min(a+step,len(P)-1)+1],mat,**k)
def ro(r,n=6,o=(0,0)): return [(o[0]+r*math.cos(a),o[1]+r*math.sin(a)) for a in np.linspace(0,2*math.pi,n+1)]
def rohr(C,T,U,r,o,mat,n=6,**k): sweep(C,T,U,ro(r,n,o),mat,ref=lambda i,j:(np.cross(T,U)[i]*math.cos(2*math.pi*(j+.5)/n)+U[i]*math.sin(2*math.pi*(j+.5)/n)),**{**dict(dens=4,solid=False),**k})
def crv(P,ds,closed=False,smooth=1.2):
    """Catmull-Rom nach Sehnenlänge, gleichmäßig abgetastet und leicht geglättet"""
    P=np.array(P,float); n=len(P)
    if not closed: P=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); n0,n1=1,n-1+1
    else: P=np.concatenate([P[-1:],P,P[:2]]); n0,n1=1,n+1
    out=[]
    for i in range(n0,n1):
        p0,p1,p2,p3=P[i-1:i+3]; t0=0; t1=t0+np.linalg.norm(p1-p0)**.5; t2=t1+np.linalg.norm(p2-p1)**.5; t3=t2+np.linalg.norm(p3-p2)**.5
        for t in np.linspace(t1,t2,40,endpoint=False):
            A1=(t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1;A2=(t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2;A3=(t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3; B1=(t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2;B2=(t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3; out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    out.append(P[1] if closed else P[-2]); Q=np.array(out)
    def res(Q,m=None): s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]); m=m or int(round(s[-1]/ds)); u=np.linspace(0,s[-1],m+1); return np.stack([np.interp(u,s,Q[:,k]) for k in range(3)],1)
    Q=res(Q); w=int(3*smooth/ds); g=np.exp(-.5*(np.arange(-w,w+1)*ds/smooth)**2); g/=g.sum()
    if closed: q=Q[:-1]; E=np.concatenate([q[-w:],q,q[:w]]); q=np.stack([np.convolve(E[:,k],g,'valid') for k in range(3)],1); Q=res(np.concatenate([q,q[:1]])); return Q[:-1]
    a=2*Q[0]-Q[1:w+1][::-1]; b=2*Q[-1]-Q[-w-1:-1][::-1]; E=np.concatenate([a,Q,b]); return res(np.stack([np.convolve(E[:,k],g,'valid') for k in range(3)],1))
def tang(C,closed): T=(np.roll(C,-1,0)-np.roll(C,1,0)) if closed else np.gradient(C,axis=0); return T/np.linalg.norm(T,axis=1)[:,None]
def nrm(v): return v/np.linalg.norm(v,axis=-1,keepdims=True)
def gsm(a,s,closed):
    w=int(3*s); g=np.exp(-.5*(np.arange(-w,w+1)/s)**2); g/=g.sum(); E=np.concatenate([a[-w:],a,a[:w]]) if closed else np.concatenate([np.repeat(a[:1],w,0),a,np.repeat(a[-1:],w,0)]); return np.stack([np.convolve(E[:,k],g,'valid') for k in range(a.shape[1])],1)
exec(open('bahn.py').read())
exec(open('bauten.py').read())
exec(open('geist.py').read())
exec(open('deko.py').read())
exec(open('inhalt.py').read())
if __name__=='__main__':
    for p in L.p: p['dens']*=(1.5 if p['grp']==0 else 2.2)*(1.0 if p['zone']!='Bahn' else .8)
    for g in(0,1):
        for _ in range(12):
            try: pack(L,2048,g); break
            except Exception as e:
                for p in L.p:
                    if p['grp']==g: p['dens']*=.97
    os.makedirs('lvl',exist_ok=True); V=[p for p in L.p]
    np.savez_compressed('lvl/patches.npz',n=len(V),**{f'P{i}':p['P'] for i,p in enumerate(V)},**{f'u{i}':p['uv'] for i,p in enumerate(V)},**{f'l{i}':p.get('uv2',np.zeros(p['P'].shape[:2]+(2,))) for i,p in enumerate(V)})
    json.dump([dict(mat=p['mat'],vis=bool(p['vis']),grp=p['grp'],zone=p['zone'],proxy=p['proxy']) for p in V],open('lvl/patches.json','w'))
    by={}
    for s,T in L.col: by.setdefault(s,[]).append(T)
    cj={}
    with open('lvl/collision.bin','wb') as f:
        off=0
        for s,T in by.items(): T=np.concatenate(T).astype('<f4'); f.write(T.tobytes()); cj[s]=[off,len(T)]; off+=len(T)
    game['rails']=L.rails; game['collision']=cj; json.dump(game,open('lvl/level.json','w'),ensure_ascii=False); json.dump(dict(props=PROPL,cards=CARDS,lamps=LAMPL,neon=NEONL),open('lvl/deko.json','w'))
    tri={}
    for p in V:
        if p['vis']: tri[p['zone']]=tri.get(p['zone'],0)+(p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2
    print('Patches',len(V),'Kollisionsdreiecke',off,'Rails',len(L.rails),'Sichtdreiecke',tri,sum(tri.values()))
