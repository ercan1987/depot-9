# Sichtsperren für die Kamera: große sichtbare Flächen ohne Kollision (Markisen, Schilder, Planen), beidseitig
import sys,json; from geo import *; import bau
from fix import P as _P
def run(l):
    r=bau.teile(l); ex=json.load(open(D+P[l]+'extra.json')); E=np.fromfile(D+P[l]+'extra.bin','<f4').reshape(-1,3,3); own=r['own']; n=len(r['tri']); cnt=np.maximum(np.bincount(own,minlength=n),1); from scipy.spatial import cKDTree
    f=np.random.default_rng(3); ar=np.linalg.norm(np.cross(E[:,1]-E[:,0],E[:,2]-E[:,0]),axis=1); k=f.choice(len(E),900000,p=ar/ar.sum()); w=f.dirichlet([1,1,1],len(k)); T=cKDTree((E[k]*w[...,None]).sum(1)); di=np.minimum(r['di'],T.query(r['Q'],workers=2)[0]); frei=np.bincount(own,weights=(di>.12),minlength=n)/cnt; out=[]
    N=np.cross(r['tri'][:,1]-r['tri'][:,0],r['tri'][:,2]-r['tri'][:,0]); g=r['c']; flae=np.bincount(g,weights=r['ar']*(frei>.5)); lo=np.full((g.max()+1,3),1e9); hi=-lo
    for a in range(3): np.minimum.at(lo,g,r['tri'][:,a]); np.maximum.at(hi,g,r['tri'][:,a])
    s=np.sort(hi-lo,axis=1); gross=(flae>.7)&(s[:,1]>.55)&(s[:,2]>.8); riesig=(s[:,1]>50); bahn=np.isin(r['mat'],['rot','gelb'] if l in('park','flug') else ['schiene'])&riesig[g]; m=(frei>.5)&gross[g]&~bahn&~np.char.startswith(r['mat'].astype(str),'birne')&~np.char.startswith(r['mat'].astype(str),'glas'); t=r['tri'][m]; t=np.concatenate([t,t[:,::-1]]); t.astype('<f4').tofile(D+P[l]+'sicht.bin'); ex['sicht']=dict(concrete=[0,len(t)]); json.dump(ex,open(D+P[l]+'extra.json','w'),separators=(',',':'))
    import collections; print(l,len(t)//2,collections.Counter(r['mat'][m]).most_common(8),flush=True)
if __name__=='__main__':
    for l in sys.argv[1:] or P: run(l)
