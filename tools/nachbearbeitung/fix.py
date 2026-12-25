# Nachbearbeitung je Level: Requisiten bekommen Kollision, leichte Dinge werden einzeln umstoßbar, vergessene Bauteile fest
import sys,pickle,collections; from geo import *; from ghost import RI; from dinge import items,audit,W; import bau
from pygltflib import GLTF2,Accessor,BufferView,Buffer,Mesh,Primitive,Node,Scene,Material,Attributes
OUT={l:f'/home/claude/{W[l]}/out/' for l in W}
KICK=set('tyre pcrate carton kanister nass trash koffer bag spray ball kissen vase katze ukulele kiste2 hocker mono handk klappst korb entekl zwerg uke'.split())
if 'raum' in __import__('sys').argv: KICK|={'stuhl'}
if 'schloss' in __import__('sys').argv: KICK|={'stuhlg','vase','vase2','eimer','oel','bueste','schach'}
WOOD=set('stuhlg sessel schaukel schrank schrank2 regalb komm tischb tafel fassw fassg ctischg wcrate mcrate bank picknick wein fass karre carton kiste2 parkett wfass regalw schiff bett truhe stuhl sessel sofa1 sofa2 lounge ctisch konsole sitz pcrate'.split()); PLANT=set('pflanze1 pflanze2 pachira pflanze4 palme palme2'.split()); SKIP=set('lamp crane kamera segler shutter kl1 kl3 kl4 leuchter aeste stier pferdk spiegelk'.split())
if 'kinder' in __import__('sys').argv: KICK={'stuhlb'}; SKIP=SKIP-{'pferdk'}   # Riesenspielzeug bleibt stehen
def hull(q):
    q=np.unique(np.round(q/.03)*.03,axis=0)
    if len(q)<4 or (np.ptp(q,axis=0)<.02).any(): return np.zeros((0,3,3))
    try: h=trimesh.convex.convex_hull(q); h.fix_normals(); return h.triangles
    except Exception: return np.zeros((0,3,3))
def sample(tri,n=5000):
    a=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1); r=np.random.default_rng(2); f=r.choice(len(tri),n,p=a/a.sum()); w=r.dirichlet([1,1,1],n); return np.r_[(tri[f]*w[...,None]).sum(1),tri.reshape(-1,3)]
def cyl(c,r,h,n=10):
    a=np.linspace(0,2*np.pi,n,endpoint=False); q=np.c_[np.cos(a)*r,np.zeros(n),np.sin(a)*r]+c; return trimesh.convex.convex_hull(np.r_[q,q+[0,h,0]]).triangles
def slabs(q,st=.5):
    lo,hi=q[:,1].min(),q[:,1].max(); n=max(1,round((hi-lo)/st)); e=np.linspace(lo,hi,n+1); out=[]
    for i in range(n):
        s=q[(q[:,1]>=e[i]-.01)&(q[:,1]<=e[i+1]+.01)]
        # getrennte Teile (Beine, Masten) einzeln einhüllen
        if len(s)<4: continue
        g=np.round(s[:,[0,2]]/.18).astype(int); key={}; [key.setdefault(tuple(x),[]).append(j) for j,x in enumerate(g)]; seen=set()
        for k in key:
            if k in seen: continue
            st_=[k]; seen.add(k); grp=[]
            while st_:
                a=st_.pop(); grp+=key[a]
                for dx in(-1,0,1):
                    for dz in(-1,0,1):
                        b=(a[0]+dx,a[1]+dz)
                        if b in key and b not in seen: seen.add(b); st_.append(b)
            if len(grp)>=4: out.append(hull(s[grp]))
    return np.concatenate(out) if out else np.zeros((0,3,3))
def write_glb(fn,parts,src,buf):   # parts: [(Knotenname, Verschiebung, [(Quellprimitiv, Dreiecksnummern)])]
    g=GLTF2(); g.scenes=[Scene(nodes=[])]; g.scene=0; g.materials=[Material(name=m.name) for m in src.materials]; blob=bytearray()
    prims=[(nd,p) for nd in src.nodes if nd.mesh is not None for p in src.meshes[nd.mesh].primitives]
    def view(b,target):
        while len(blob)%4: blob.append(0)
        g.bufferViews.append(BufferView(buffer=0,byteOffset=len(blob),byteLength=len(b),target=target)); blob.extend(b); return len(g.bufferViews)-1
    def raw(i):
        a=src.accessors[i]; v=src.bufferViews[a.bufferView]; n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a.type]; t=np.dtype(CT[a.componentType]); o=(v.byteOffset or 0)+(a.byteOffset or 0); s=v.byteStride or t.itemsize*n; b=np.frombuffer(buf,np.uint8,count=s*(a.count-1)+t.itemsize*n,offset=o); b=np.r_[b,np.zeros(s-t.itemsize*n,np.uint8)].reshape(a.count,s); return a,b
    cache={}
    for name,off,pr in parts:
        P_=[]
        for pi,tr in pr:
            nd,p=prims[pi]
            if pi not in cache: cache[pi]=({k:raw(i) for k,i in p.attributes.__dict__.items() if isinstance(i,int)},raw(p.indices)[1].copy().view(CT[src.accessors[p.indices].componentType]).reshape(-1,3).astype(np.int64))
            at,ix=cache[pi]; ix=ix[tr]; u,inv=np.unique(ix.ravel(),return_inverse=True); A=Attributes()
            for k,(a,b) in at.items():
                b=b[u]
                if k=='POSITION': q=(b.copy().view('<f4').reshape(-1,3)-np.array(off,'f4')).astype('<f4'); b=q.view(np.uint8).reshape(len(u),-1); mn,mx=q.min(0).tolist(),q.max(0).tolist()
                s=b.shape[1]; vi=view(b.tobytes(),34962); isz=np.dtype(CT[a.componentType]).itemsize*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a.type]
                if s%4==0 and s!=isz: g.bufferViews[vi].byteStride=s
                g.accessors.append(Accessor(bufferView=vi,componentType=a.componentType,normalized=a.normalized,count=len(u),type=a.type,**(dict(min=mn,max=mx) if k=='POSITION' else {}))); setattr(A,k,len(g.accessors)-1)
            t='<u2' if len(u)<65535 else '<u4'; vi=view(inv.astype(t).tobytes(),34963); g.accessors.append(Accessor(bufferView=vi,componentType=5123 if t=='<u2' else 5125,count=len(inv),type='SCALAR')); P_.append(Primitive(attributes=A,indices=len(g.accessors)-1,material=p.material))
        if not P_: continue
        g.meshes.append(Mesh(name=name,primitives=P_)); g.nodes.append(Node(name=name,mesh=len(g.meshes)-1,translation=[float(x) for x in off])); g.scenes[0].nodes.append(len(g.nodes)-1)
    g.buffers=[Buffer(byteLength=len(blob))]; g.set_binary_blob(bytes(blob)); g.save_binary(fn)
def run(l):
    global D; import geo,shutil
    # immer von den ungeänderten Exporten ausgehen
    s=OUT[l]+'props.glb'; tgt=geo.D+P[l]; shutil.copy(s,tgt+'props.glb'); I=audit(l,items(l)); C,su,nm,d=solid(l); cm=RI(trimesh.Trimesh(C.reshape(-1,3),np.arange(len(C)*3).reshape(-1,3),process=False)); up=np.cross(C[:,1]-C[:,0],C[:,2]-C[:,0]); up=up[:,1]/np.maximum(np.linalg.norm(up,axis=1),1e-9)>.55
    kick=[];ex=collections.defaultdict(list); st=collections.Counter(); keep=set()
    for i,it in enumerate(I):
        if not len(it['tri']) or it['typ'] in SKIP: continue
        lo,hi=it['blo'],it['bhi']; c=(lo+hi)/2; ho=[]
        for q in([c[0],lo[1]+.3,c[2]],[lo[0],lo[1]+.3,lo[2]],[hi[0],lo[1]+.3,hi[2]]):
            loc,_,ti=cm.intersects_location([q],[[0,-1,0]],multiple_hits=True); ho+=[lo[1]-p[1] for p,k in zip(loc,ti) if up[k]]
        h=min(ho) if ho else 0
        if h>2.4: st['zu hoch']+=1; continue
        ov=[j for j in I if j is not it and len(j['tri']) and (j['blo'][[0,2]]<hi[[0,2]]-.05).all() and (j['bhi'][[0,2]]>lo[[0,2]]+.05).all() and j['blo'][1]>hi[1]-.12 and j['blo'][1]<hi[1]+.15]
        sz=hi-lo
        if it['typ'] in KICK and not ov and sz.max()<(1.15 if it['typ']!='stuhl' else 1.7) and h<1.3 and it['cov']<.9: kick.append(it); st['umstoßbar']+=1; continue
        if it['cov']>=.9: st['schon fest']+=1; continue
        q=sample(it['tri']); f='wood' if it['typ'] in WOOD else 'metal'
        if it['typ'] in PLANT: t=cyl([it['p'][0],lo[1],it['p'][2]],.26,min(.8,sz[1]*.6))
        elif it['typ'].startswith('barrel') or it['typ'] in('wein','fass','propan'): t=hull(q)
        else: t=slabs(q)
        ex[f].append(t); st['fest']+=1
    # Bauteile
    r=bau.teile(l); cc=r['c'][r['own']]; tot=np.bincount(cc); fr=np.bincount(cc[r['bad']&(r['rd']>.15)],minlength=len(tot)); ntri=0
    Tb=np.bincount(r['own'],weights=(r['di']>.09)&(r['rd']>.15)&(r['h']<2.3)&(r['h']>.03),minlength=len(r['tri']))/np.bincount(r['own'],minlength=len(r['tri']))
    lampen=np.array([m.startswith(('birne','neon','schirm','glas')) for m in r['mat']])
    for i in np.nonzero(fr>=4)[0]:
        m=r['c']==i; q=r['tri'][m].reshape(-1,3); s_=np.ptp(q,axis=0)
        if s_[[0,2]].min()>70: 
            if l in('park','flug') and r['mat'][m][0] in('rot','gelb') or r['mat'][m][0]=='schiene': continue
        if fr[i]/tot[i]<.02 and fr[i]<25: continue
        t=r['tri'][m&(Tb>.45)&~lampen]
        if len(t): ex['metal' if r['mat'][m][0] in('steel','stahl','rust','girder','rot','gelb','weissm','kran') else 'concrete'].append(t); ntri+=len(t); st['Bauteile']+=1
    # Netze trennen
    src=GLTF2().load(s); buf=src.binary_blob(); names=[nd.name or src.meshes[nd.mesh].name for nd in src.nodes if nd.mesh is not None for p in src.meshes[nd.mesh].primitives]; cnt=[src.accessors[p.indices].count//3 for nd in src.nodes if nd.mesh is not None for p in src.meshes[nd.mesh].primitives]; use=[np.ones(n,bool) for n in cnt]; parts=[];info=[]
    for n,it in enumerate(kick):
        g=collections.defaultdict(list); [g[a].append(b) for a,b in it['src']]
        for a,b in g.items(): use[a][b]=False
        lo,hi=it['blo'],it['bhi']; c=(lo+hi)/2; parts.append((f'k{n}',c,[(a,np.array(sorted(b))) for a,b in g.items()])); info.append([it['typ'],*np.round(c,3).tolist(),round(float(max(hi[0]-lo[0],hi[2]-lo[2])/2),3),round(float((hi-lo)[1]/2),3)])
    if parts: write_glb(tgt+'klein.glb',parts,src,buf)
    rest=[]; 
    for nm_ in dict.fromkeys(names): rest.append((nm_,[0,0,0],[(a,np.nonzero(use[a])[0]) for a in range(len(names)) if names[a]==nm_ and use[a].any()]))
    write_glb(tgt+'props.glb',rest,src,buf)
    A=[];cj={};o=0
    for k,v in ex.items(): t=np.concatenate(v); t=t[np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)>1e-5]; cj[k]=[o,len(t)]; o+=len(t); A.append(t)
    np.concatenate(A).astype('<f4').tofile(tgt+'extra.bin'); json.dump(dict(klein=info,extra=cj),open(tgt+'extra.json','w'),separators=(',',':'))
    pickle.dump(dict(ex={k:np.concatenate(v) for k,v in ex.items()},kick=info),open(f'/tmp/fix_{l}.pkl','wb')); print(l,dict(st),'Bauteil-Dreiecke',ntri,cj,'Klein',collections.Counter(q[0] for q in info),flush=True)
if __name__=='__main__':
    for l in sys.argv[1:] or P: run(l)
