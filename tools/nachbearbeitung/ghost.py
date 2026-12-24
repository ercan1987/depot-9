import sys; from geo import *; from scipy.spatial import cKDTree; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
def comps(v,t):
    g=coo_matrix((np.ones(len(t)*2),(np.r_[t[:,0],t[:,1]],np.r_[t[:,1],t[:,2]])),shape=(len(v),len(v))); n,l=connected_components(g,False); return l[t[:,0]]
def ghosts(l):
    C,s,nm,d=solid(l); cm=trimesh.Trimesh(C.reshape(-1,3),np.arange(len(C)*3).reshape(-1,3),process=False); pts,_=trimesh.sample.sample_surface(cm,1800000,seed=1); T=cKDTree(pts); ray=RI(cm); nrm=cm.face_normals; res=[]
    for lv,f in((1,'level.glb'),(0,'props.glb')):
        for n,m,v,t in glb(D+P[l]+f):
            if m.startswith('decal') or m.startswith('karte') or m.startswith('neon'): continue
            if not lv: u,inv=np.unique(np.round(v,3),axis=0,return_inverse=True); v,t=u,inv.reshape(-1)[t]
            c=comps(v,t)
            o=np.argsort(c); cs,st=np.unique(c[o],return_index=True); 
            for idx in np.split(o,st[1:]):
                tri=v[t[idx]]; lo,hi=tri.reshape(-1,3).min(0),tri.reshape(-1,3).max(0); ar=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)/2; A=ar.sum()
                if A<.002: continue
                k=int(np.clip(A*60,24,500)); r=np.random.default_rng(1); f_=r.choice(len(tri),k,p=ar/A); w=r.dirichlet([1,1,1],k); q=(tri[f_]*w[...,None]).sum(1); res.append([lv,n,m,lo,hi,A,q,tri])
    Q=np.concatenate([r[6] for r in res]); own=np.repeat(np.arange(len(res)),[len(r[6]) for r in res]); dist=T.query(Q,workers=-1)[0]
    # Boden darunter?
    o=Q+[0,.02,0]; loc,ri,ti=ray.intersects_location(o,np.tile([0.,-1,0],(len(o),1)),multiple_hits=False); h=np.full(len(Q),99.); up=nrm[ti][:,1]>.55; h[ri[up]]=(o[ri]-loc)[up][:,1]
    out=[]
    for i,r in enumerate(res):
        m=own==i; di,hh=dist[m],h[m]; rc=(hh>.10)&(hh<1.65); free=(di>.10)
        if (rc&free).mean()>.0 and (rc&free).sum()>=max(3,.08*len(di)): out.append(dict(lv=r[0],n=r[1],m=r[2],lo=r[3],hi=r[4],A=r[5],cov=1-free.mean(),reach=(rc&free).mean(),hmin=hh.min(),hmax=hh[hh<90].max() if (hh<90).any() else 99,tri=r[7]))
    return out,res
if __name__=='__main__':
    for l in sys.argv[1:] or P:
        G,res=ghosts(l); print('=====',l,len(res),'Teile, ohne Kollision:',len(G)); from collections import Counter
        c=Counter(); ex={}
        for g in G: sz=g['hi']-g['lo']; k=(g['lv'],g['n'][:16],g['m'][:26]); c[k]+=1; ex.setdefault(k,[]).append((sz.round(2).tolist(),((g['lo']+g['hi'])/2).round(1).tolist()))
        for k,n in c.most_common(45): print(n,k,'z.B.',ex[k][0],ex[k][len(ex[k])//2])
