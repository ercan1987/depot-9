# Level-Geometrie ohne Kollision: zusammenhängende Teile, die im Weg stehen
import sys; from geo import *; from ghost import comps,RI; from scipy.spatial import cKDTree; import collections
def raildist(q,rails):
    d=np.full(len(q),99.); h=np.zeros(len(q))
    for r in rails:
        p=np.array(r['pts'],float); n=len(p) if r['closed'] else len(p)-1
        lo,hi=p.min(0)-1,p.max(0)+1; m=((q>lo-[0,1.5,0])&(q<hi)).all(1)
        if not m.any(): continue
        w=q[m]; dd=np.full(len(w),99.); hh=np.zeros(len(w))
        for i in range(n):
            a,b=p[i],p[(i+1)%len(p)]; ab=(b-a)[[0,2]]; t=np.clip(((w[:,[0,2]]-a[[0,2]])@ab)/max(ab@ab,1e-9),0,1); c=a+(b-a)*t[:,None]; e=np.hypot(w[:,0]-c[:,0],w[:,2]-c[:,2]); y=c[:,1]-w[:,1]; ok=(y>-.12)&(y<1.75); e=np.where(ok,e,99.); k=e<dd; dd=np.where(k,e,dd); hh=np.where(k,y,hh)
        o=np.nonzero(m)[0]; k=dd<d[o]; d[o[k]]=dd[k]; h[o[k]]=hh[k]
    return d
def teile(l,floorband=(.12,1.7)):
    C,s,nm,d=solid(l); F=np.arange(len(C)*3).reshape(-1,3); cm=trimesh.Trimesh(C.reshape(-1,3),F,process=False); ray=RI(cm); up=cm.face_normals[:,1]>.55
    pts=[]; A=cm.area_faces; rng=np.random.default_rng(1); N=2500000 if l!='ski' else 11000000; f=rng.choice(len(C),N,p=A/A.sum()); w=rng.dirichlet([1,1,1],N); T=cKDTree((C[f]*w[...,None]).sum(1))
    Vv=[];Tt=[];Mm=[];o=0
    for n,m,v,t in glb({'halle':'/home/claude/work','park':'/home/claude/park','mall':'/home/claude/mall','hafen':'/home/claude/hafen','flug':'/home/claude/flug','studio':'/home/claude/studio','ski':'/home/claude/ski','raum':'/home/claude/raum','schloss':'/home/claude/schloss','kinder':'/home/claude/kinder'}[l]+'/out/level.glb'):
        if m.startswith(('decal','karte','gelaende')): continue
        Vv.append(v);Tt.append(t+o);Mm+=[m.split('.')[0]]*len(t);o+=len(v)
    v=np.concatenate(Vv);t=np.concatenate(Tt);Mm=np.array(Mm); u,inv=np.unique(np.round(v,2),axis=0,return_inverse=True); c=comps(u,inv.reshape(-1)[t]); tri=v[t]; ar=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)/2
    k=np.clip((ar*14).astype(int),3,3000); own=np.repeat(np.arange(len(tri)),k); w=rng.dirichlet([1,1,1],len(own)); Q=(tri[own]*w[...,None]).sum(1); di=T.query(Q,workers=2)[0]
    loc,ri,ti=ray.intersects_location(Q+[0,.01,0],np.tile([0.,-1,0],(len(Q),1)),multiple_hits=False); h=np.full(len(Q),99.); g=up[ti]; h[ri[g]]=(Q[ri]-loc)[g][:,1]
    rd=raildist(Q,d['rails']); bad=(di>.10)&(h>floorband[0])&(h<floorband[1])
    return dict(tri=tri,ar=ar,mat=Mm,c=c,own=own,Q=Q,di=di,h=h,rd=rd,bad=bad,d=d)
if __name__=='__main__':
    for l in sys.argv[1:] or P:
        r=teile(l); cc=r['c'][r['own']]; b=r['bad']; free=b&(r['rd']>.15); ids,n=np.unique(cc[free],return_counts=True); tot=np.bincount(cc); print('=====',l,'Teile im Weg ohne Kollision:',len(ids)); G=collections.defaultdict(list)
        for i,k in zip(ids,n):
            if k<4: continue
            q=r['tri'][r['c']==i].reshape(-1,3); lo,hi=q.min(0),q.max(0); m=collections.Counter(r['mat'][r['c']==i]).most_common(1)[0][0]; G[(m,)].append((k,np.round(hi-lo,2).tolist(),np.round((lo+hi)/2,1).tolist(),round(k/tot[i],2)))
        for m,v in sorted(G.items(),key=lambda x:-sum(q[0] for q in x[1])): v.sort(key=lambda q:-q[0]); print(m[0],len(v),*[str(q) for q in v[:5]],sep='  ')
