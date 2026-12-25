import numpy as np,ctypes,math,cv2,json,time
L=ctypes.CDLL('./licht.so'); F=np.ctypeslib.ndpointer('f4',flags='C'); L.schatten.argtypes=[F,ctypes.c_int,ctypes.c_int]+[ctypes.c_float]*4+[F]; L.himmel.argtypes=[F,ctypes.c_int,ctypes.c_int,ctypes.c_int,F,ctypes.c_int,ctypes.c_float,F]
H=np.load('out/hoehe.npy').astype('f4').copy(); h,w=H.shape; RES=.5; t0=time.time(); hm=float(H.max())
NS=16; STD=[6.4+i*(19.6-6.4)/(NS-1) for i in range(NS)]
def sonne(st): a=(st-6)/14*math.pi; d=np.array([math.cos(a),math.sin(a)*.86,.16+.50*math.sin(a)]); return d/np.linalg.norm(d)
Z=[]
for i,st in enumerate(STD):
    d=sonne(st); q=math.hypot(d[0],d[2]); S=np.empty_like(H); L.schatten(H,w,h,d[0]/q,d[2]/q,max(d[1],.03)/q*RES,hm,S); Z.append(np.sqrt(np.clip(S/200.,0,1))*255+.5)
Z=np.array(Z).astype(np.uint8)
for i in range(NS): cv2.imwrite(f'out/schatten_{i:02d}.png',Z[i])
Y=np.array([1.5,9.,24.,60.],'f4'); O=np.empty((h//4,w//4,4),'f4'); L.himmel(H,w,h,4,Y,4,RES,O); cv2.imwrite('out/himmel.png',(np.clip(O,0,1)[...,[2,1,0,3]]*255+.5).astype(np.uint8)); np.save('out/himmel.npy',O.astype('f4'))
print('Licht %.0fs'%(time.time()-t0),'Sicht unten',O[...,0].mean())
json.dump(dict(std=STD,sonne=[sonne(s).round(4).tolist() for s in STD]),open('out/sonne.json','w'))
