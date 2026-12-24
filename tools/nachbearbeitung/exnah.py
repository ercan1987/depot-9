import sys; from geo import *
l,x,y,z,r=sys.argv[1],*map(float,sys.argv[2:6]); a=np.fromfile(D+P[l]+'extra.bin','f4').reshape(-1,3,3); ex=json.load(open(D+P[l]+'extra.json')); c=a.mean(1); m=(np.abs(a[:,:,0]-x).min(1)<r)&(np.abs(a[:,:,2]-z).min(1)<r)&(np.abs(a[:,:,1]-y).min(1)<3); 
for i in np.nonzero(m)[0][:12]: print(i,a[i].round(2).tolist())
print(m.sum(),'Klein',[q for q in ex['klein'] if np.hypot(q[1]-x,q[3]-z)<r+1])
