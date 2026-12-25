import re,sys,os,math,json,collections,pickle; from geo import *; from ghost import comps,RI
W={'halle':'work','park':'park','mall':'mall','hafen':'hafen','flug':'flug','studio':'studio','ski':'ski','raum':'raum','schloss':'schloss','kinder':'kinder'}
def rot(a,ax): return trimesh.transformations.rotation_matrix(a,ax)
def place(l):
    if l=='halle':
        p='halle_place.json'
        if not os.path.exists(p):
            os.system("cd /home/claude/work && python3 -c \"import re,json,math,numpy as np; s=open('scene.py').read(); i=s.index('LAMPS=['); j=s.index('def lamps('); k=s.index('def placement():'); e=s.index('YXW=32.62'); exec(s[i:j]); exec(s[k:e]); YXW=32.62; json.dump([(n,list(map(float,q)),list(map(float,r)),float(s_),sub) for n,q,r,s_,sub in placement()],open('/home/claude/fix/halle_place.json','w'))\"")
        return json.load(open(p))
    return [(q[0],[q[1],q[2],q[3]],[math.radians(q[6]),math.radians(q[4]),math.radians(q[7])],q[5],None) for q in json.load(open(f'/home/claude/{W[l]}/lvl/deko.json'))['props']]
def bases(l):
    B={}
    for s in open(f'/home/claude/{W[l]}/lvl/bake.log'):
        m=re.match(r'Requisite (\S+) (\S*) ?Tris \d+ min \[(.*?)\] max \[(.*?)\]',s)
        if m: a=[float(x) for x in m[3].split(',')]; b=[float(x) for x in m[4].split(',')]; B[(m[1],m[2])]=(np.array([a[0],a[2],-b[1]]),np.array([b[0],b[2],-a[1]]))
    return B
def items(l):
    B=bases(l); I=[]
    for n,p,r,s,sub in place(l):
        M=trimesh.transformations.translation_matrix(p)@rot(r[1],[0,1,0])@rot(r[0],[1,0,0])@rot(r[2],[0,0,1])@np.diag([s,s,s,1]); b=B.get((n,sub or ''))
        if b is None: print('kein Maß',n,sub); continue
        I.append(dict(typ=n,p=np.array(p),M=M,Mi=np.linalg.inv(M),lo=b[0],hi=b[1],vol=np.prod(b[1]-b[0]+.02)*s**3,tri=[],src=[],s=s))
    rest=0
    for gi,(n,m,v,t) in enumerate(glb(D+P[l]+'props.glb')):
        if n.startswith('Baum'): continue
        u,inv=np.unique(np.round(v,3),axis=0,return_inverse=True); c=comps(u,inv.reshape(-1)[t]); o=np.argsort(c,kind='stable'); st=np.unique(c[o],return_index=True)[1]
        for idx in np.split(o,st[1:]):
            tr=v[t[idx]]; q=tr.reshape(-1,3); qh=np.c_[q,np.ones(len(q))]; best=None
            for it in I:
                if abs(q[0]-it['p']).max()>9: continue
                w=(qh@it['Mi'].T)[:,:3]; e=max((it['lo']-w).max(),(w-it['hi']).max())
                if e<.05/it['s'] and (best is None or it['vol']<best['vol']): best=it
            if best is None: rest+=1; continue
            best['tri'].append(tr); best['src']+= [(gi,int(k)) for k in idx]
    for it in I: it['tri']=np.concatenate(it['tri']) if it['tri'] else np.zeros((0,3,3))
    if rest: print(l,'nicht zugeordnet',rest)
    return I
def audit(l,I=None):
    C,s,nm,d=solid(l); g=nm.index('glass') if 'glass' in nm else -1; cm=trimesh.Trimesh(C.reshape(-1,3),np.arange(len(C)*3).reshape(-1,3),process=False); ray=RI(cm); up=cm.face_normals[:,1]>.55
    for it in I:
        if not len(it['tri']): it['cov']=-1; continue
        q=it['tri'].reshape(-1,3); lo,hi=q.min(0),q.max(0); it['blo'],it['bhi']=lo,hi; ctr=(lo+hi)/2; rm=RI(trimesh.Trimesh(q,np.arange(len(q)).reshape(-1,3),process=False)); O=[];Di=[]
        # Boden unter dem Ding
        loc,ri,ti=ray.intersects_location([[ctr[0],hi[1]+.02,ctr[2]]],[[0,-1,0]],multiple_hits=True); fl=[p[1] for p,k in zip(loc,ti) if up[k] and p[1]<lo[1]+.12]; it['fl']=max(fl) if fl else -99
        R=np.hypot(*(hi-lo)[[0,2]])/2+1.2
        for h in np.linspace(lo[1]+.06,min(hi[1]-.03,max(it['fl'],lo[1]-3)+1.7),7):
            for a in np.linspace(0,2*np.pi,16,endpoint=False): v=np.array([math.cos(a),0,math.sin(a)]); O.append([ctr[0],h,ctr[2]]-v*R); Di.append(v)
        O=np.array(O);Di=np.array(Di); 
        def first(r): 
            l_,ri,_=r.intersects_location(O,Di,multiple_hits=False); x=np.full(len(O),99.); x[ri]=((l_-O[ri])*Di[ri]).sum(1); return x
        a,b=first(rm),first(ray); m=a<98; it['cov']=float(((b<a+.12)&m).sum()/max(m.sum(),1)); it['n']=int(m.sum()); it['h']=lo[1]-it['fl']
    return I
if __name__=='__main__':
    for l in sys.argv[1:] or P:
        I=audit(l,items(l)); pickle.dump(I,open(f'/tmp/dinge_{l}.pkl','wb')); print('=====',l,len(I)); T=collections.defaultdict(list); [T[i['typ']].append(i) for i in I]
        for k,v in T.items(): print(f"{k:9s} {len(v):3d}  ohne Kollision (<70%): {sum(0<=i['cov']<.7 for i in v):3d}  unzugeordnet {sum(i['cov']<0 for i in v)}  Größe {np.round((v[0].get('bhi',np.zeros(3))-v[0].get('blo',np.zeros(3))),2).tolist()}  Beispiel", [(i['p'].round(1).tolist(),round(i['cov'],2),round(i['h'],2)) for i in v if 0<=i['cov']<.7][:3])
