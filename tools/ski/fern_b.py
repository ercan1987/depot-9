# Alpenkulisse: Hänge setzen am Geländerand nahtlos an, dahinter Tal, Grate und ferne Gipfel; Licht steckt in den Eckpunktfarben
import numpy as np, struct, json
from gelaende import *
def fb(x,z,o,sd,ridge=False):
    r=np.random.default_rng(sd); t=0; a=1.; s=0
    for i in range(o):
        g=r.random((64,64)); u=(x*2**i)%64; v=(z*2**i)%64; i0=np.floor(u).astype(int)%64; j0=np.floor(v).astype(int)%64; fu=u-np.floor(u); fv=v-np.floor(v); fu=fu*fu*(3-2*fu); fv=fv*fv*(3-2*fv); n=(g[i0,j0]*(1-fu)+g[(i0+1)%64,j0]*fu)*(1-fv)+(g[i0,(j0+1)%64]*(1-fu)+g[(i0+1)%64,(j0+1)%64]*fu)*fv; n=1-np.abs(2*n-1) if ridge else n; t=t+n*a; s+=a; a*=.5
    return t/s
I_=RegularGridInterpolator((xs,zs),H,bounds_error=False,fill_value=None)
CX,CZ=0.,-47.
def M(x,z,step=8.):   # großräumiges Relief, Feinheit passend zum Raster
    O=lambda b:max(1,min(6,int(np.log2(b/(1.6*step)))))
    ax=np.abs(x+18*np.sin(z/170.)); tal=ss(60,420,ax); n=fb(x/210+9,z/210+3,O(210),5,True); m=fb(x/520+5,z/520+7,4,6); sued=ss(40,260,z); nord=ss(-150,-420,z); y=-6-.05*np.maximum(z,0)+tal*(60+190*m)+(tal*.75+.06)*150*n**1.4
    y=y*(1-nord)+nord*(-30+250*n**1.3*(.5+m)); q=np.hypot(x,z+47); return y+ss(500,1400,q)*(80+240*fb(x/600+1,z/600+2,O(600),9,True)**1.6)*(1-.65*sued*(1-tal))
# Umlauf am Rand
P=[(x,Z0) for x in np.arange(X0,X1,2)]+[(X1,z) for z in np.arange(Z0,Z1,2)]+[(x,Z1) for x in np.arange(X1,X0,-2)]+[(X0,z) for z in np.arange(Z1,Z0,-2)]; P=np.array(P+P[:1],float)
from scipy.spatial import Delaunay
d=P[:-1]-[CX,CZ]; d_=d/np.linalg.norm(d,axis=1)[:,None]; hb=I_(P[:-1]); Q=[];HB=[];OO=[];ST=[]; o=0.; k=0; nr=len(d_)
offs=[0.]
while offs[-1]<1550: offs.append(offs[-1]+max(2.6,.095*offs[-1]))
for o in offs:
    st=max(2.,.095*o); n=nr if o==0 else max(60,int(round((500+6.283*o)/st))); t=(np.arange(n)+(.5 if k%2 and o else 0))*nr/n; i0=np.floor(t).astype(int)%nr; i1=(i0+1)%nr; f=(t-np.floor(t))[:,None]; p=(P[i0]*(1-f)+P[i1]*f); dd=d_[i0]*(1-f)+d_[i1]*f; dd/=np.linalg.norm(dd,axis=1)[:,None]; q=p+dd*o; Q.append(q); HB.append(hb[i0]*(1-f[:,0])+hb[i1]*f[:,0]); OO.append(np.full(n,o)); ST.append(np.full(n,max(st,2.6))); SE_=ss(50,68,np.abs(p[:,0]))*ss(66,40,p[:,1]); HB[-1]=np.column_stack([HB[-1],SE_]); k+=1
q=np.concatenate(Q); HB=np.concatenate(HB); o=np.concatenate(OO); ST=np.concatenate(ST); y=np.zeros(len(q))
for s_ in np.unique(ST): m=ST==s_; y[m]=M(q[m,0],q[m,1],float(s_))
w=ss(4,120,o); rim=ss(0,40,o)*(1-ss(80,220,o)); y=HB[:,0]*(1-w)+y*w+rim*HB[:,1]*(20+14*fb(q[:,0]/40+3,q[:,1]/40+8,3,11))+(o>2)*(fb(q[:,0]/16+3,q[:,1]/16+1,3,12)-.5)*5*(1-w)+(o>20)*(fb(q[:,0]/50+1,q[:,1]/50+6,3,14)-.5)*np.minimum(o*.12,16)
V=np.column_stack([q[:,0],y,q[:,1]]); T=Delaunay(q).simplices; ce=q[T].mean(1); in_=(ce[:,0]>X0+.05)&(ce[:,0]<X1-.05)&(ce[:,1]>Z0+.05)&(ce[:,1]<Z1-.05); T=T[~in_]; n_=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); fl=n_[:,1]<0; T[fl]=T[fl][:,[0,2,1]]; n_[fl]*=-1; N=np.zeros_like(V); [np.add.at(N,T[:,i],n_) for i in range(3)]; N/=np.linalg.norm(N,axis=1,keepdims=True)
SD=np.array([-.62,.55,.56]); SD/=np.linalg.norm(SD); nl=np.clip(N@SD,0,1); x,y,z=V[...,0],V[...,1],V[...,2]; r1=fb(x/30+1,z/30+4,4,21); stl=1-N[...,1]
fels=np.clip(ss(.30,.46,stl+.22*(r1-.5)),0,1); wald=ss(150,70,y+90*(r1-.5))*ss(.62,.4,stl)*ss(.40,.58,fb(x/75+4,z/75+1,4,22)+.25*(r1-.5))
c=np.array([.80,.86,.95])*(1-fels[...,None])+np.array([.25,.265,.30])*(.8+.5*r1[...,None])*fels[...,None]; c=c*(1-wald[...,None])+np.array([.17,.23,.29])*wald[...,None]; amb=np.array([.21,.31,.50])*(.55+.45*N[...,1:2]); rad=c*(amb+np.array([.62,.74,1.0])*nl[...,None]*.62)
F=T[:,[0,2,1]].ravel()
p=V.reshape(-1,3).astype('<f4'); col=np.sqrt(np.clip(rad.reshape(-1,3),0,1)); f=np.array(F,'<u4')
np.savez('out/fern.npz',p=p,c=col.astype('<f4'),n=N.reshape(-1,3).astype('<f4'),f=f); 
with open('out/fern.bin','wb') as h: h.write(np.array([len(p),len(f)],'<i4').tobytes()+p.tobytes()+N.reshape(-1,3).astype('<f4').tobytes()+col.astype('<f4').tobytes()+f.astype('<i4').tobytes())
# Fernwald: Bäume auf den nahen Hängen außerhalb des Geländes
g=np.random.default_rng(8); B=[]
from scipy.interpolate import LinearNDInterpolator
near=V[o<190]; li=LinearNDInterpolator(near[:,[0,2]],near[:,1])
for _ in range(9000):
    a=g.uniform(0,2*np.pi); q=g.uniform(0,1)**.7*150; e=np.array([np.cos(a)*(70+q),np.sin(a)*(111+q)-47]); 
    if abs(e[0])<71.5 and -159.5<e[1]<65.5: continue
    if e[1]<-150 or g.random()<ss(-60,-150,e[1]) : continue
    y=float(np.ravel(li(e[0],e[1]))[0]); 
    if not np.isfinite(y): continue
    if fb(np.array(e[0]/40+2),np.array(e[1]/40+5),3,31)>.40: B.append([round(float(e[0]),1),round(y-.4,1),round(float(e[1]),1),round(float(g.uniform(7,14)),1)])
json.dump(B[:1500],open('out/fernbaum.json','w')); print('Fern',len(p),'Punkte',len(f)//3,'Dreiecke, Bäume',len(B),'Höhe',V[...,1].max(),V[...,1].min())
