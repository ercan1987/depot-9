import json,numpy as np,trimesh,sys,os
from pygltflib import GLTF2
D='/home/claude/depot-9/assets/'
P={'halle':'','park':'park/','mall':'mall/','hafen':'hafen/','flug':'flug/','studio':'studio/','ski':'ski/','raum':'raum/','schloss':'schloss/','kinder':'kinder/'}
CT={5120:np.int8,5121:np.uint8,5122:np.int16,5123:np.uint16,5125:np.uint32,5126:np.float32}
def glb(f):   # -> Liste (Knoten, Material, Punkte, Dreiecke)
    g=GLTF2().load(f); b=g.binary_blob(); out=[]
    def acc(i):
        a=g.accessors[i]; v=g.bufferViews[a.bufferView]; n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a.type]; t=CT[a.componentType]; o=(v.byteOffset or 0)+(a.byteOffset or 0); s=v.byteStride or 0; sz=np.dtype(t).itemsize*n
        if s and s!=sz: raw=np.frombuffer(b,np.uint8,count=s*(a.count-1)+sz,offset=o); return np.stack([np.frombuffer(raw[k*s:k*s+sz].tobytes(),t) for k in range(a.count)])
        return np.frombuffer(b,t,count=a.count*n,offset=o).reshape(a.count,n)
    for nd in g.nodes:
        if nd.mesh is None: continue
        m=g.meshes[nd.mesh]; M=np.eye(4)
        if nd.matrix: M=np.array(nd.matrix).reshape(4,4).T
        else:
            if nd.scale: M[:3,:3]=np.diag(nd.scale)
            if nd.rotation: x,y,z,w=nd.rotation; R=trimesh.transformations.quaternion_matrix([w,x,y,z])[:3,:3]; M[:3,:3]=R@M[:3,:3]
            if nd.translation: M[:3,3]=nd.translation
        for p in m.primitives:
            v=acc(p.attributes.POSITION).astype('f8')@M[:3,:3].T+M[:3,3]; t=acc(p.indices).reshape(-1,3).astype(np.int64) if p.indices is not None else np.arange(len(v)).reshape(-1,3); out.append((nd.name or m.name,g.materials[p.material].name if p.material is not None else '',v,t))
    return out
def solid(l):
    d=json.load(open(D+P[l]+'level.json')); a=np.fromfile(D+P[l]+'collision.bin','f4').reshape(-1,3,3); s=np.zeros(len(a),int); names=[]
    for i,(k,(o,n)) in enumerate(d['collision'].items()): s[o:o+n]=i; names.append(k)
    return a.astype('f8'),s,names,d
