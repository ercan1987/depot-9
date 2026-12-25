# Ausgabe: Netz je Kachel, Kollision, Höhenkarte, Himmelssicht, Lampenlicht
import cv2,subprocess,os
teile={}; tot=0
for (art,k),(p,n,u,c) in sorted(M.V.items()): teile[f'{art}_{k:04d}']=(np.concatenate(p),np.concatenate(n),np.concatenate(u),np.concatenate(c))
tot=glb('out/stadt.glb',teile); sol={}; o=0; A=[]
for s,L in M.K.items(): t=np.concatenate(L); sol[s]=[o,len(t)]; o+=len(t); A.append(t)
np.concatenate(A)[:,[0,2,1]].astype('<f4').tofile('out/collision.bin')   # Umlaufsinn schon wie von der Engine erwartet
H=np.zeros((int((Z1-Z0)/RES),int((X1-X0)/RES)),'f4'); 
for g,h in sorted(HOCH,key=lambda q:q[1]): cv2.fillPoly(H,[np.int32([[round((x-X0)/RES*256),round((z-Z0)/RES*256)] for x,z in np.array(g.exterior.coords)])],float(h),shift=8)
np.save('out/hoehe.npy',H); J=dict(rails=M.R,collision=sol,leiter=LEITER,dach=DACH,laeden=LADEN,gitter=GITTER,wasser=WASSER,orte=ORTE); o_=0; idx={}; Z_=[]
for t,L in MOE.items(): idx[t]=[o_,len(L)]; o_+=len(L); Z_+=L
np.array(Z_,'<f4').tofile('out/moebel.bin'); J['moebel']=idx; json.dump(J,open('out/roh.json','w')); print('Dreiecke',tot,'Kacheln',len(teile),'Kollision',o,'Schienen',len(M.R),'Leitern',len(LEITER),'glb %.1f MB'%(os.path.getsize('out/stadt.glb')/1e6),'%.0fs'%(time.time()-t0))
