# Flächen, die man von hinten sehen kann, bekommen eine Rückseite (gleiche Textur, gleiches Licht)
import sys,os,glob,pickle; from geo import *; from blick import *; from fix import OUT; from pygltflib import GLTF2
def gruppen(T,M):   # zusammenhängend, gleiches Material, gleiche Ebene
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]; d=(N*T[:,0]).sum(1); _,m=np.unique(M,return_inverse=True); key=np.c_[np.round(N*20),np.round(d*20),m]; return np.unique(key,axis=0,return_inverse=True)[1]
def seen(l,files):
    T,M=lade(l); tm=trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); ray=RI(tm); cnt=np.zeros(len(T))
    for f in files:
        c=np.loadtxt(f,delimiter=','); 
        for a in range(0,len(c),1500):
            O,Dd,k=fan(c[a:a+1500],40,22); loc,ri,ti=ray.intersects_location(O,Dd,multiple_hits=False); b=(N[ti]*Dd[ri]).sum(1)>0; np.add.at(cnt,ti[b],1)
    return T,M,cnt
def glb_dreiecke(f):   # wie blick.lade für level.glb, dazu Herkunft (Primitiv, Dreieck)
    out=[]
    for i,(n,m,v,t) in enumerate(glb(f)): out.append((i,m.split('.')[0],v[t]))
    return out
def run(l):
    src=OUT[l]+'level.glb'; tgt=D+P[l]+'level.glb'; import shutil; shutil.copy(src,tgt)
    T,M,cnt=seen(l,sorted(glob.glob(f'/tmp/bk_{l}_*.txt'))+[f'/tmp/blick_{l}.txt'])
    # Zuordnung: lade() überspringt Decals, danach folgen Requisiten; nur Level-Dreiecke bekommen Rückseiten
    L=glb_dreiecke(tgt); idx=[(i,k) for i,m,t in L if not m.startswith('decal') for k in range(len(t))]; nl=len(idx); Tl,Ml,c=T[:nl],M[:nl],cnt[:nl]; skip=np.array([m.startswith(('neon','birne','schirm','glas')) for m in Ml])
    g=gruppen(Tl,Ml); hit=np.bincount(g,weights=c); want=(hit[g]>=12)&~skip
    # schon doppelt gezeichnete Flächen auslassen
    tm=trimesh.Trimesh(Tl.reshape(-1,3),np.arange(nl*3).reshape(-1,3),process=False); ray=RI(tm); N=np.cross(Tl[:,1]-Tl[:,0],Tl[:,2]-Tl[:,0]); N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]; w=np.nonzero(want)[0]; o=Tl[w].mean(1)-N[w]*.05; lo,ri,ti=ray.intersects_location(o,N[w],multiple_hits=True); d=np.linalg.norm(lo-o[ri],axis=1); dop=np.unique(ri[(d<.0505)&((N[ti]*N[w][ri]).sum(1)<-.9)]); want[w[dop]]=False
    per={}; [per.setdefault(idx[j][0],[]).append(idx[j][1]) for j in np.nonzero(want)[0]]
    G=GLTF2().load(tgt); buf=bytearray(G.binary_blob()); prims=[p for nd in G.nodes if nd.mesh is not None for p in G.meshes[nd.mesh].primitives]; S={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
    from pygltflib import Accessor,BufferView
    def arr(i):
        a=G.accessors[i]; v=G.bufferViews[a.bufferView]; n=S[a.type]; t=np.dtype(CT[a.componentType]); s=v.byteStride or t.itemsize*n; b=np.frombuffer(bytes(buf[(v.byteOffset or 0)+(a.byteOffset or 0):][:s*(a.count-1)+t.itemsize*n]),np.uint8); b=np.r_[b,np.zeros(s-t.itemsize*n,np.uint8)].reshape(a.count,s)[:,:t.itemsize*n]; return np.frombuffer(b.tobytes(),t).reshape(a.count,n)
    def put(x,old,target):
        while len(buf)%4: buf.append(0)
        a=G.accessors[old]; b=x.tobytes(); isz=x.shape[1]*x.dtype.itemsize if x.ndim>1 else x.dtype.itemsize; G.bufferViews.append(BufferView(buffer=0,byteOffset=len(buf),byteLength=len(b),target=target)); buf.extend(b); ct={v:k for k,v in CT.items()}[x.dtype.type]; G.accessors.append(Accessor(bufferView=len(G.bufferViews)-1,componentType=ct,normalized=a.normalized,count=len(x),type=a.type if x.ndim>1 else 'SCALAR',**(dict(min=x.min(0).tolist(),max=x.max(0).tolist()) if target==34962 and x.shape[1]==3 else {}))); return len(G.accessors)-1
    n=0
    for i,ks in per.items():
        p=prims[i]; A={k:arr(j) for k,j in p.attributes.__dict__.items() if isinstance(j,int)}; ix=arr(p.indices).reshape(-1,3).astype(np.int64); t=ix[sorted(ks)]; u,inv=np.unique(t.ravel(),return_inverse=True); nn=A['NORMAL'][u]; nv=len(A['POSITION']); new={}
        for k,x in A.items():
            y=x[u].copy()
            if k=='POSITION': y=(y-nn*.008).astype('f4')
            if k=='NORMAL': y=-y
            new[k]=np.r_[x,y]
        f=np.r_[ix,inv.reshape(-1,3)[:,::-1]+nv].ravel(); f=f.astype('<u4' if nv+len(u)>65534 else '<u2'); n+=len(t)
        for k,x in new.items(): setattr(p.attributes,k,put(x,getattr(p.attributes,k),34962))
        p.indices=put(f,p.indices,34963)
    # nicht mehr gebrauchte Puffer entfernen
    used=sorted({j for p in prims for j in [p.indices]+[q for q in p.attributes.__dict__.values() if isinstance(q,int)]}); nb=bytearray(); bv=[]; mp={}
    for j in used:
        a=G.accessors[j]; x=arr(j); 
        while len(nb)%4: nb.append(0)
        b=x.tobytes(); bv.append(BufferView(buffer=0,byteOffset=len(nb),byteLength=len(b),target=34963 if a.type=='SCALAR' else 34962)); nb.extend(b); mp[j]=len(mp); a.bufferView=len(bv)-1; a.byteOffset=0
    G.accessors=[G.accessors[j] for j in used]; G.bufferViews=bv
    for p in prims:
        p.indices=mp[p.indices]
        for k,q in list(p.attributes.__dict__.items()):
            if isinstance(q,int): setattr(p.attributes,k,mp[q])
    G.buffers[0].byteLength=len(nb); G.set_binary_blob(bytes(nb)); G.save_binary(tgt); import collections
    print(l,'Dreiecke',nl,'neue Rückseiten',n,collections.Counter(Ml[want]).most_common(6),'Größe',os.path.getsize(src),os.path.getsize(tgt),flush=True)
if __name__=='__main__':
    for l in sys.argv[1:] or P: run(l)
