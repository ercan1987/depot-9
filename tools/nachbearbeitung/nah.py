import sys; from geo import *; import pickle
l,x,y,z,r=sys.argv[1],*map(float,sys.argv[2:6]); d=json.load(open(D+P[l]+'level.json')); c=np.array([x,y,z])
for q in d['rails']:
    p=np.array(q['pts'],float); 
    for i in range(len(p)-1+q['closed']):
        a,b=p[i],p[(i+1)%len(p)]; t=np.clip(((c-a)@(b-a))/max((b-a)@(b-a),1e-9),0,1); e=a+(b-a)*t
        if np.hypot(*(e-c)[[0,2]])<r and -1<e[1]-y<3: print('Rail',q['name'],q['kind'],'lip' if q['lip'] else '',a.round(2).tolist(),b.round(2).tolist()); break
I=pickle.load(open(f'/tmp/dinge_{l}.pkl','rb'))
for i in I:
    if np.hypot(*(i['p']-c)[[0,2]])<r+1 and abs(i['p'][1]-y)<3: print('Ding',i['typ'],i['p'].round(2).tolist(),(i['bhi']-i['blo']).round(2).tolist())
