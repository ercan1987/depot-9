# Bausteine der Stadt: Netz je Kachel mit Lagen-Nummer, Kollision je Untergrund, Schienen, Höhenkarte
import numpy as np,json,math,struct,shapely,shapely.geometry as sg; from shapely import affinity; from collections import defaultdict
LAG=json.load(open('tex/lagen.json')); LI={n:i for i,n in enumerate(LAG)}
X0,X1,Z0,Z1=-512.,512.,-352.,352.; RES=.5; KA=128.   # Welt und Kachelgröße
class Netz:
    def __init__(s): s.V=defaultdict(lambda:[[],[],[],[]]); s.K=defaultdict(list); s.R=[]; s.cut=False
    def tri(s,P,UV,lay,n=None,seed=.5,ao=1.,solid='concrete',vis=True,par=0.,cut=False,licht=0.):   # P (k,3) Dreiecksliste
        P=np.asarray(P,'f4').reshape(-1,3); UV=np.asarray(UV,'f4').reshape(-1,2); T=P.reshape(-1,3,3); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); l=np.linalg.norm(N,axis=1); ok=l>1e-6
        if not ok.all(): T=T[ok]; UV=UV.reshape(-1,3,2)[ok].reshape(-1,2); N=N[ok]; l=l[ok]; ao=ao if np.isscalar(ao) else np.asarray(ao).reshape(-1,3)[ok].reshape(-1)
        if not len(T): return
        N=np.repeat(N/l[:,None],3,0); P=T.reshape(-1,3)
        if n is not None:   # Umlaufsinn an gewünschte Seite anpassen
            f=np.repeat((N.reshape(-1,3,3)[:,0]@np.asarray(n,'f4'))<0,1); q=P.reshape(-1,3,3).copy(); u=UV.reshape(-1,3,2).copy(); q[f]=q[f][:,::-1]; u[f]=u[f][:,::-1]; P=q.reshape(-1,3); UV=u.reshape(-1,2); N=N*np.where(np.repeat(f,3)[:,None],-1,1)
            if not np.isscalar(ao): a=np.asarray(ao,'f4').reshape(-1,3).copy(); a[f]=a[f][:,::-1]; ao=a.reshape(-1)
        if vis:
            C=np.empty((len(P),4),'f4')
            if isinstance(lay,str): C[:,0]=(LI[lay]+.25)/255.; C[:,1]=ao; C[:,2]=seed; C[:,3]=licht
            else: C[:]=lay; C[:,:3]*=np.asarray(ao).reshape(-1,1) if not np.isscalar(ao) else ao
            c=P.reshape(-1,3,3).mean(1); kx=np.floor((c[:,0]-X0)/KA).astype(int); kz=np.floor((c[:,2]-Z0)/KA).astype(int); key=kx*100+kz
            for k in np.unique(key):
                m=np.repeat(key==k,3); b=s.V[((cut if isinstance(cut,str) else 'C') if cut else 'S',int(k))]; b[0].append(P[m]); b[1].append(N[m]); b[2].append(UV[m]); b[3].append(C[m])
        if solid: s.K[solid].append(P.reshape(-1,3,3))
    def quad(s,a,b,c,d,lay,uv=None,n=None,sc=None,**k):   # uv: vier Ecken, sonst Meter/sc
        P=np.array([a,b,c,d],'f4')
        if uv is None:
            sc=sc or 4.; e1=P[1]-P[0]; L=np.linalg.norm(e1); e1=e1/max(L,1e-6); w=P-P[0]; nn=np.cross(P[1]-P[0],P[3]-P[0]); nn=nn/max(np.linalg.norm(nn),1e-6); e2=np.cross(nn,e1); uv=np.c_[w@e1/sc,-(w@e2)/sc]
        uv=np.asarray(uv,'f4'); ao=k.pop('ao',1.); ao=ao if np.isscalar(ao) else np.asarray(ao)[[0,1,2,0,2,3]]; s.tri(P[[0,1,2,0,2,3]],uv[[0,1,2,0,2,3]],lay,n=n,ao=ao,**k)
    def poly(s,g,y,lay,sc=4.,up=1,solid='concrete',**k):   # waagerechte Fläche aus Shapely-Polygon
        if g.is_empty: return
        for q in getattr(g,'geoms',[g]):
            if q.geom_type!='Polygon' or q.area<.02: continue
            t=shapely.constrained_delaunay_triangles(q); T=np.array([np.array(z.exterior.coords)[:3] for z in t.geoms]).reshape(-1,2)
            s.tri(np.c_[T[:,0],np.full(len(T),y),T[:,1]],T/sc,lay,n=(0,up,0),solid=solid,**k)
    def box(s,x0,x1,y0,y1,z0,z1,lay,top=None,sc=4.,yaw=None,c=None,skip='b',solid='concrete',**k):
        q=np.array([[x0,z0],[x1,z0],[x1,z1],[x0,z1]],float); m=q.mean(0) if c is None else np.array(c)
        if yaw: w=math.radians(yaw); R=np.array([[math.cos(w),math.sin(w)],[-math.sin(w),math.cos(w)]]); q=(q-m)@R.T+m
        s.prisma(q,y0,y1,lay,top or lay,sc,skip,solid,**k)
    def prisma(s,q,y0,y1,lay,top=None,sc=4.,skip='b',solid='concrete',**k):
        q=np.asarray(q,float); n=len(q); a=sum(q[i-1][0]*q[i][1]-q[i][0]*q[i-1][1] for i in range(n)); q=q if a>0 else q[::-1]
        if 'w' not in skip:
            for i in range(n):
                a_,b_=q[i],q[(i+1)%n]; e=b_-a_; s.quad((a_[0],y0,a_[1]),(b_[0],y0,b_[1]),(b_[0],y1,b_[1]),(a_[0],y1,a_[1]),lay,n=(e[1],0,-e[0]),sc=sc,solid=solid,**k)
        g=sg.Polygon(q)
        if 't' not in skip: s.poly(g,y1,top or lay,sc,1,solid,**k)
        if 'b' not in skip: s.poly(g,y0,lay,sc,-1,solid,**k)
    def rohr(s,P,r,lay,seg=6,solid=None,sc=1.,**k):
        P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; up=np.array([0,1.,0]) if abs(T[0][1])<.9 else np.array([1.,0,0]); A=[]
        for p,t in zip(P,T): a=np.cross(t,up); a/=np.linalg.norm(a); b=np.cross(a,t); A.append([p+r*(a*math.cos(w)+b*math.sin(w)) for w in np.linspace(0,math.tau,seg+1)])
        A=np.array(A); o=[]; u=[]
        for i in range(len(P)-1):
            for j in range(seg): q=[A[i,j],A[i,j+1],A[i+1,j+1],A[i+1,j]]; o+=[q[k_] for k_ in(0,1,2,0,2,3)]; u+=[(j/seg,i),((j+1)/seg,i),((j+1)/seg,i+1),(j/seg,i),((j+1)/seg,i+1),(j/seg,i+1)]
        o=np.array(o); m=np.repeat(P[:-1],seg*6,0)+0; T_=o.reshape(-1,3,3); N=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); c=T_.mean(1)-(m.reshape(-1,3,3)[:,0]+np.repeat(P[1:],seg*2,0))/2; f=(N*c).sum(1)<0; T_=T_.copy(); T_[f]=T_[f][:,::-1]; s.tri(T_.reshape(-1,3),np.array(u)*sc,lay,solid=solid,**k)
    def dreh(s,c,prof,lay,seg=12,solid=None,sc=1.,**k):   # Drehkörper um y: prof [(r,y)…]
        A=np.linspace(0,math.tau,seg+1); o=[]; u=[]; nn=[]
        for (r0,y0),(r1,y1) in zip(prof[:-1],prof[1:]):
            for j in range(seg):
                f=lambda r,y,a:(c[0]+r*math.cos(a),c[1]+y,c[2]+r*math.sin(a)); q=[f(r0,y0,A[j]),f(r0,y0,A[j+1]),f(r1,y1,A[j+1]),f(r1,y1,A[j])]; o+=[q[i] for i in(0,1,2,0,2,3)]; h=seg*.5; u+=[(j/h,-y0),((j+1)/h,-y0),((j+1)/h,-y1),(j/h,-y0),((j+1)/h,-y1),(j/h,-y1)]
        T_=np.array(o).reshape(-1,3,3); N=np.cross(T_[:,1]-T_[:,0],T_[:,2]-T_[:,0]); b=T_.mean(1); b=b-[c[0],b[:,1].mean(),c[2]]; dy=np.repeat([(y1-y0,r0-r1) for (r0,y0),(r1,y1) in zip(prof[:-1],prof[1:])],seg*2,0); w=N[:,0]*b[:,0]*dy[:,0]+N[:,2]*b[:,2]*dy[:,0]+N[:,1]*dy[:,1]; f=w<0; T_[f]=T_[f][:,::-1]; s.tri(T_.reshape(-1,3),np.array(u)*sc,lay,solid=solid,**k)
    def rail(s,name,pts,kind='ledge',lip=False,closed=False): s.R.append(dict(name=name,p=[[round(float(v),3) for v in p] for p in pts],k=kind,lip=lip,c=closed))
def glb(fn,teile):   # teile: {Name: (P,N,UV,C)} mit gemeinsamem Index
    J=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[])],nodes=[],meshes=[],accessors=[],bufferViews=[],materials=[dict(name='m')],buffers=[]); B=bytearray()
    def acc(a,typ,ct,mm=False,norm=False,target=34962):
        while len(B)%4: B.append(0)
        o=len(B); b=a.tobytes(); B.extend(b); J['bufferViews'].append(dict(buffer=0,byteOffset=o,byteLength=len(b),target=target)); d=dict(bufferView=len(J['bufferViews'])-1,componentType=ct,count=len(a) if typ!='SCALAR' else a.size,type=typ)
        if mm: d.update(min=a.min(0).tolist(),max=a.max(0).tolist())
        if norm: d['normalized']=True
        J['accessors'].append(d); return len(J['accessors'])-1
    n=0
    for name,(P,N,U,C) in teile.items():
        q=np.c_[np.round(P,3),np.round(N,3),np.round(U,4),np.round(C,4)].astype('f4'); u,ix=np.unique(q,axis=0,return_inverse=True); ix=ix.ravel().astype('u4'); n+=len(ix)//3
        at=dict(POSITION=acc(u[:,:3].copy(),'VEC3',5126,True),NORMAL=acc(u[:,3:6].copy(),'VEC3',5126),TEXCOORD_0=acc(u[:,6:8].copy(),'VEC2',5126),COLOR_0=acc(u[:,8:12].copy(),'VEC4',5126)); J['meshes'].append(dict(name=name,primitives=[dict(attributes=at,indices=acc(ix,'SCALAR',5125,target=34963),material=0)])); J['nodes'].append(dict(name=name,mesh=len(J['meshes'])-1)); J['scenes'][0]['nodes'].append(len(J['nodes'])-1)
    while len(B)%4: B.append(0)
    J['buffers']=[dict(byteLength=len(B))]; j=json.dumps(J,separators=(',',':')).encode(); j+=b' '*(-len(j)%4); open(fn,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(B))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B)); return n
