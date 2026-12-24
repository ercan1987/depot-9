import sys; import numpy as np; from blick import pruef
l=sys.argv[1]; r=pruef(l); w=sys.argv[2]; n=int(sys.argv[3]); Q=r[w]; o=np.argsort(-Q); pick=[]; 
for i in o:
    if all(np.linalg.norm(r['c'][i,:3]-r['c'][j,:3])>9 for j in pick): pick.append(i)
    if len(pick)==n: break
print('IDX',*pick)
