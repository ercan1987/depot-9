import sys; from blick import *
for l in sys.argv[1:] or P:
    T,M=lade(l); ray=RI(trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False)); c=np.loadtxt(f'/tmp/blick_{l}.txt',delimiter=','); c=c[c[:,16]!=6]; o=c[:,:3]; tot=np.zeros(len(c))
    for h in(.35,.8,1.25): t=c[:,13:16]+[0,h,0]; d=t-o; L=np.linalg.norm(d,axis=1); loc,ri,ti=ray.intersects_location(o,d/L[:,None],multiple_hits=False); x=np.full(len(c),1e9); x[ri]=np.linalg.norm(loc-o[ri],axis=1); tot+=x<L-.25
    b=tot>=3; import collections; print(l,f'Skater ganz verdeckt {b.mean():.2%}',[c[i,13:16].round(1).tolist() for i in np.nonzero(b)[0][::max(1,b.sum()//6)]][:7])
