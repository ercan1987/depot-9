# Geometrie-Baukasten: jede Fläche ist ein Raster-Patch mit Material, Textur-UV und eigener Lichtkarten-Insel
import numpy as np, math
TILE=dict(floor=5.0,concrete=3.2,concwall=3.0,brick=2.6,plywood=2.2,steel=1.6,girder=1.5,rust=1.6,roof=2.4,asphalt=5.0,pool=3.0,tiles=1.2,planks=2.2,cont=2.6,wagon=2.2,paint=2.0,tread=1.4,plaster=3.0,cbrick=2.6,attic=2.4,cfloor=4.5)
class Lvl:
    def __init__(s): s.p=[]; s.grp=0; s.col=[]; s.rails=[]; s.colb=[]
    # P: (nu,nv,3) – Normale = dP/du x dP/dv
    def patch(s,P,mat,dens=10,uv=None,solid=True,surf=None,vis=True,uvrot=False,decal=None,light=True):
        P=np.asarray(P,float); nu,nv=P.shape[:2]
        du=np.linalg.norm(np.diff(P,axis=0),axis=2); dv=np.linalg.norm(np.diff(P,axis=1),axis=2)
        U=np.zeros((nu,nv)); W=np.zeros((nu,nv)); U[1:]=np.cumsum(du,0); W[:,1:]=np.cumsum(dv,1)
        lu=U[-1].max(); lv=W[:,-1].max()
        if uv is None:
            t=TILE.get(mat,2.0)
            uv=np.stack([U,W],2)/t
            # Weltversatz, damit Nachbarn nicht gleich aussehen
            o=P[0,0]; uv=uv+np.array([(o[0]*.37+o[1]*.21+o[2]*.13)%1,(o[2]*.31+o[0]*.17+o[1]*.4)%1])
            if uvrot: uv=uv[...,::-1]
        s.p.append(dict(P=P,mat=mat,uv=np.asarray(uv,float),lu=max(lu,.02),lv=max(lv,.02),U=U/max(lu,1e-6),W=W/max(lv,1e-6),dens=dens,vis=vis,light=light,decal=decal,grp=s.grp))
        if solid:
            a=P[:-1,:-1];b=P[1:,:-1];c=P[1:,1:];d=P[:-1,1:]
            T=np.concatenate([np.stack([a,b,c],2).reshape(-1,3,3),np.stack([a,c,d],2).reshape(-1,3,3)])
            ar=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1); s.col.append((surf or SURF.get(mat,'concrete'),T[ar>1e-7]))
    def quad(s,a,b,c,d,mat,n=(1,1),**k):
        a,b,c,d=[np.array(x,float) for x in (a,b,c,d)]
        u=np.linspace(0,1,n[0]+1)[:,None,None]; v=np.linspace(0,1,n[1]+1)[None,:,None]
        s.patch((a*(1-u)+b*u)*(1-v)+(d*(1-u)+c*u)*v,mat,**k)
    def flat(s,x0,x1,z0,z1,y,mat,up=True,**k):
        # Weltgebundene UV
        if up: s.quad((x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),mat,**k)
        else: s.quad((x0,y,z0),(x1,y,z0),(x1,y,z1),(x0,y,z1),mat,**k)
        t=TILE.get(mat,2); P=s.p[-1]['P']; s.p[-1]['uv']=np.stack([P[...,0]/t,P[...,2]/t],2)
        if k.get('uvrot'): s.p[-1]['uv']=s.p[-1]['uv'][...,::-1]
    def box(s,x0,x1,y0,y1,z0,z1,mat,skip='',top=None,**k):
        f=dict(k)
        if 't' not in skip: s.flat(x0,x1,z0,z1,y1,top or mat,**f)
        if 'b' not in skip: s.flat(x0,x1,z0,z1,y0,mat,up=False,**f)
        if 'n' not in skip: s.quad((x1,y0,z0),(x0,y0,z0),(x0,y1,z0),(x1,y1,z0),mat,**f)
        if 's' not in skip: s.quad((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),mat,**f)
        if 'w' not in skip: s.quad((x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(x0,y1,z0),mat,**f)
        if 'e' not in skip: s.quad((x1,y0,z1),(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),mat,**f)
    def beam(s,a,b,w,h,mat,up=(0,1,0),caps=False,**k):
        a=np.array(a,float);b=np.array(b,float);d=(b-a)/np.linalg.norm(b-a); up=np.array(up,float)
        if abs(d@up)>.98: up=np.array([1.,0,0])
        r=np.cross(d,up); r/=np.linalg.norm(r); u=np.cross(r,d); r=r*w/2;u=u*h/2
        q=[a+r+u,a-r+u,a-r-u,a+r-u]; e=[x+(b-a) for x in q]
        for i in range(4): 
            j=(i+1)%4; s.quad(q[i],e[i],e[j],q[j],mat,**k)
        if caps: s.quad(q[0],q[1],q[2],q[3],mat,**k); s.quad(e[1],e[0],e[3],e[2],mat,**k)
    def tube(s,pts,r,mat,seg=8,dens=8,solid=False,closed=False,**k):
        pts=np.array(pts,float); n=len(pts); T=np.gradient(pts,axis=0)
        if closed: T=np.roll(pts,-1,0)-np.roll(pts,1,0)
        T/=np.linalg.norm(T,axis=1)[:,None]; ring=[]
        for i in range(n):
            t=T[i]; up=np.array([0,1.,0]) if abs(t[1])<.95 else np.array([1.,0,0]); a=np.cross(t,up); a/=np.linalg.norm(a); b=np.cross(a,t)
            an=np.linspace(0,2*np.pi,seg+1); ring.append(pts[i]+r*(np.cos(an)[:,None]*a-np.sin(an)[:,None]*b))
        P=np.array(ring)[:,::-1]; 
        if closed: P=np.concatenate([P,P[:1]])
        s.patch(P,mat,dens=dens,solid=solid,**k)
    def rail(s,name,pts,kind='metal',out=None,lip=False,pts2=None,closed=False,group=None):
        s.rails.append(dict(name=name,pts=[[round(float(c),4) for c in p] for p in pts],kind=kind,out=out,lip=lip,closed=closed,group=group or name))
    # Quarterpipe: A->B Fußlinie, n = Richtung zur Wand
    def quarter(s,A,B,n,R,H,deck,mat,sides=(True,True),dmat=None,dens=16,seg=22,cop='rust',name='Quarter',back=False,side_mat=None,sweep=None):
        A=np.array(A,float);B=np.array(B,float);n=np.array(n,float); L=np.linalg.norm(B-A); t=(B-A)/L
        fm=math.acos(max(-1,1-min(H,R)/R)); ph=np.linspace(0,fm,seg+1); off=R*np.sin(ph); y=R*(1-np.cos(ph))
        if H>R+1e-3: off=np.append(off,off[-1]); y=np.append(y,H)
        up=np.array([0,1.,0]); m=max(1,int(L/3)); u=np.linspace(0,L,m+1)
        P=np.array([[A+t*uu+n*o+up*yy for o,yy in zip(off,y)] for uu in u])
        nn=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0]); 
        if nn[1]<0: P=P[::-1]
        s.patch(P,mat,dens=dens,surf='ramp_wood' if mat=='plywood' else 'ramp_concrete')
        e=off[-1]; top=A+n*e+up*H; tb=B+n*e+up*H
        if deck>0:
            a,b,c,d=top,tb,tb+n*deck,top+n*deck
            if np.cross(b-a,d-a)[1]<0: a,b,c,d=b,a,d,c
            s.quad(a,b,c,d,dmat or mat,dens=dens*.7)
        for k,(E,on) in enumerate(((A,sides[0]),(B,sides[1]))):
            if not on: continue
            o2=np.append(off,[e+deck]) if deck>0 else off; y2=np.append(y,[H]) if deck>0 else y
            Q=np.array([[E+n*o,E+n*o+up*yy] for o,yy in zip(o2,y2)])
            nq=np.cross(Q[-1,0]-Q[0,0],Q[-1,1]-Q[-1,0]); 
            if nq@(t*(-1 if k==0 else 1))<0: Q=Q[::-1]
            s.patch(Q,side_mat or mat,dens=dens*.6)
        if back:
            a,b=top+n*deck,tb+n*deck; c,d=b-up*H,a-up*H
            if np.cross(b-a,d-a)@n<0: a,b,c,d=b,a,d,c
            s.quad(a,b,c,d,side_mat or mat,dens=dens*.5)
        k=[top+up*.02-n*.015,tb+up*.02-n*.015]; s.tube([k[0],k[1]],.035,cop,seg=10,dens=dens*.7)
        s.rail(name,k,'coping',out=[float(n[0]),float(n[2])],lip=True)
        return top,tb
SURF=dict(floor='concrete',concrete='concrete',concwall='concrete',brick='concrete',plywood='wood',planks='wood',steel='metal',girder='metal',rust='metal',roof='metal',asphalt='asphalt',pool='concrete',tiles='concrete',cont='metal',wagon='metal',tread='metal',plaster='concrete',paint='concrete',cbrick='concrete',attic='wood',cfloor='concrete')
def pack(L,size,grp=0):
    # Regalpackung der Lichtkarten-Inseln
    it=[]
    for i,p in enumerate(L.p):
        if not p['light'] or not p['vis'] or p['grp']!=grp: continue
        w=max(3,int(math.ceil(p['lu']*p['dens']))+1); h=max(3,int(math.ceil(p['lv']*p['dens']))+1); r=h>w
        if r: w,h=h,w
        it.append([i,w,h,r])
    pad=3; it.sort(key=lambda a:(-a[2],-a[1])); shelves=[]; y=1
    for a in it:
        i,w,h,r=a; best=None
        assert w+pad<size,(L.p[i]['mat'],w,h)
        for s in shelves:
            if s[2]>=h and s[0]+w+pad<=size and (best is None or s[2]<best[2]): best=s
        if best is None or best[2]>h*1.6 and y+h+pad<size:
            if y+h+pad>size:
                if best is None: raise Exception('Atlas voll bei %d von %d'%(it.index(a),len(it)))
            else: best=[1,y,h]; shelves.append(best); y+=h+pad
        x=best[0]; best[0]+=w+pad; p=L.p[i]
        U,W=p['U'],p['W']; 
        if r: U,W=W,U
        p['uv2']=np.stack([(x+.5+U*(w-1))/size,1-(best[1]+.5+W*(h-1))/size],2)
    print('Atlas',grp,': Höhe',y,'von',size,'Inseln',len(it),'Fläche',sum(a[1]*a[2] for a in it)/size**2)

# ---------- Helfer für die Ausbaustufe
def holes(x0,x1,z0,z1,hs):
    """Rechteck minus Löcher -> Liste von Teilrechtecken"""
    hs=[h for h in hs if h[0]<x1 and h[1]>x0 and h[2]<z1 and h[3]>z0]; xs=sorted({x0,x1,*[min(max(v,x0),x1) for h in hs for v in h[:2]]}); out=[]
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a<1e-4: continue
        m=(a+b)/2; z=z0
        for h in sorted([h for h in hs if h[0]<m<h[1]],key=lambda h:h[2]):
            if h[2]>z+1e-4: out.append((a,b,z,min(h[2],z1)))
            z=max(z,h[3])
        if z1>z+1e-4: out.append((a,b,z,z1))
    return out
class X:
    """Erweiterte Bauteile"""
    def __init__(s,L): s.L=L
    def q(s,a,b,c,d,n,mat,**k):
        a,b,c,d=[np.array(v,float) for v in(a,b,c,d)]; m=np.cross(b-a,d-a)
        if np.linalg.norm(m)<1e-9: m=np.cross(c-b,a-b)
        if m@np.array(n,float)<0: a,b,c,d=b,a,d,c
        s.L.quad(a,b,c,d,mat,**k)
    def floor(s,x0,x1,z0,z1,y,mat,hs=(),up=True,split=16.,**k):
        for a,b,c,d in holes(x0,x1,z0,z1,hs):
            nx=max(1,math.ceil((b-a)/split)); nz=max(1,math.ceil((d-c)/split))
            for i in range(nx):
                for j in range(nz): s.L.flat(a+(b-a)*i/nx,a+(b-a)*(i+1)/nx,c+(d-c)*j/nz,c+(d-c)*(j+1)/nz,y,mat,up=up,**k)
    def wall(s,p,q_,y0,y1,n,mat,split=12.,**k):
        """senkrechte Wand von p=(x,z) nach q=(x,z), Normale n=(x,z)"""
        p=np.array(p,float);q_=np.array(q_,float); m=max(1,math.ceil(np.linalg.norm(q_-p)/split))
        for i in range(m):
            a=p+(q_-p)*i/m;b=p+(q_-p)*(i+1)/m; s.q((a[0],y0,a[1]),(b[0],y0,b[1]),(b[0],y1,b[1]),(a[0],y1,a[1]),(n[0],0,n[1]),mat,**k)
    def slab(s,x0,x1,z0,z1,y,mat,und,th=.2,hs=(),edge='steel',dens=12,ud=5):
        s.floor(x0,x1,z0,z1,y,mat,hs,dens=dens); s.floor(x0,x1,z0,z1,y-th,und,hs,up=False,dens=ud)
        for a,b,n in(((x0,z0),(x1,z0),(0,-1)),((x0,z1),(x1,z1),(0,1)),((x0,z0),(x0,z1),(-1,0)),((x1,z0),(x1,z1),(1,0))): s.wall(a,b,y-th,y,n,edge,dens=6)
        for h in hs:
            for a,b,n in(((h[0],h[2]),(h[1],h[2]),(0,1)),((h[0],h[3]),(h[1],h[3]),(0,-1)),((h[0],h[2]),(h[0],h[3]),(1,0)),((h[1],h[2]),(h[1],h[3]),(-1,0))): s.wall(a,b,y-th,y,n,edge,dens=6)
    def ramp(s,p0,p1,w,mat,b=.7,base=None,side='planks',und=None,th=.2,n=16,dens=14,surf=None):
        """geschwungene Auffahrt; base: Seiten bis zu dieser Höhe schließen, und: Unterseite"""
        p0=np.array(p0,float);p1=np.array(p1,float); h=p1-p0; h[1]=0; Ln=np.linalg.norm(h); d=h/Ln; r=np.array([-d[2],0,d[0]])*w/2; t=np.linspace(0,1,n+1); S=t*t*(3-2*t); y=p0[1]+(p1[1]-p0[1])*(t*(1-b)+S*b)
        C=[p0*[1,0,1]+d*Ln*tt+np.array([0,yy,0]) for tt,yy in zip(t,y)]; P=np.array([[c+r,c-r] for c in C]); m=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])
        if m[1]<0: P=P[:,::-1]
        s.L.patch(P,mat,dens=dens,uvrot=True,surf=surf)
        for g in(-1,1):
            lo=[np.array([c[0],(base if base is not None else c[1]-th),c[2]]) for c in C]; Q=np.array([[l+r*g,c+r*g] for l,c in zip(lo,C)]); m=np.cross(Q[n//2+1,1]-Q[n//2,1],Q[n//2,1]-Q[n//2,0]); 
            if m@(r*g)<0: Q=Q[::-1]
            s.L.patch(Q,side,dens=8)
        if und:
            P=np.array([[c+r-[0,th,0],c-r-[0,th,0]] for c in C]); m=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])
            if m[1]>0: P=P[:,::-1]
            s.L.patch(P,und,dens=5)
        return C
    def disc(s,c,r,mat,up=1,seg=24,axis='y',**k):
        a=np.linspace(0,2*np.pi,seg+1); c=np.array(c,float); e=dict(y=((1,0,0),(0,0,1)),x=((0,1,0),(0,0,1)),z=((1,0,0),(0,1,0)))[axis]; u,v=np.array(e[0],float),np.array(e[1],float)
        P=np.array([[c,c+r*(math.cos(q)*u+math.sin(q)*v)] for q in a]); n=np.cross(P[1,1]-P[0,1],P[0,1]-P[0,0]); ax=dict(y=1,x=0,z=2)[axis]
        if n[ax]*up<0: P=P[::-1]
        s.L.patch(P,mat,**k)
    def cyl(s,c,r,h,mat,seg=24,top=None,r2=None,**k):
        """stehender Zylinder ab Fußpunkt c"""
        r2=r if r2 is None else r2; a=np.linspace(0,2*np.pi,seg+1); c=np.array(c,float); ny=max(1,int(h/4))
        P=np.array([[c+[ (r+(r2-r)*j/ny)*math.cos(q),h*j/ny,(r+(r2-r)*j/ny)*math.sin(q)] for j in range(ny+1)] for q in a]); n=np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])
        if n[0]<0: P=P[::-1]
        for i in range(0,seg,seg//4): s.L.patch(P[i:i+seg//4+1],mat,**k)
        if top: s.disc(c+[0,h,0],r2,top,1,seg,**{**k,'solid':True})
