# Flächen, die man von hinten sehen kann, bekommen eine Rückseite (gleiche Textur, gleiches Licht)
import sys,os,glob,pickle; from geo import *; from blick import *; from fix import OUT; from pygltflib import GLTF2
def gruppen(T,M):   # zusammenhängend, gleiches Material, gleiche Ebene
    N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N/=np.maximum(np.linalg.norm(N,axis=1),1e-9)[:,None]; d=(N*T[:,0]).sum(1); _,m=np.unique(M,return_inverse=True); key=np.c_[np.round(N*20),np.round(d*20),m]; return np.unique(key,axis=0,return_inverse=True)[1]
def seen(l,files):
    T,M=lade(l); tm=trimesh.Trimesh(T.reshape(-1,3),np.arange(len(T)*3).reshape(-1,3),process=False); N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); ray=RI(tm); cnt=np.zeros(len(T))
    for f in files:
        c=np.loadtxt(f,delimiter=','); 
        for a in range(0,len(c),1500):
            O,Dd,k=fan(c[a:a+1500],40,22); loc,ri,ti=ray.intersects_location(O,Dd,multiple_hits=False); b=(N[ti]*Dd[ri]).sum(1)>0; np.add.at(cnt,ti[b],1)
    return T,M,cnt
