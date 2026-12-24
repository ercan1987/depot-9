# Berg „Frostnase“: Höhenfeld im 1-m-Raster, Pistenmaske, Verläufe von Bob, Lift, Eistunnel und Lawine
import numpy as np, math, cv2
from scipy.interpolate import PchipInterpolator, RegularGridInterpolator
from scipy.ndimage import gaussian_filter, gaussian_filter1d
X0,X1,Z0,Z1=-70.,70.,-158.,64.; xs=np.arange(X0,X1+.5); zs=np.arange(Z0,Z1+.5); GX,GZ=np.meshgrid(xs,zs,indexing='ij')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def rausch(sd,s): r=np.random.default_rng(sd).normal(size=(len(xs)+60,len(zs)+60)); a=gaussian_filter(r,s)[30:-30,30:-30]; return a/a.std()
Bc=PchipInterpolator([-158,-140,-134,-126,-118,-112,-104,-96,-90,-85,-64,-60,-50,-34,-14,-4,4,10,64],[53.5,53.5,51.2,45.0,39.4,37.2,34.4,29.4,26.0,24.0,24.0,23.4,19.6,12.8,5.2,1.9,.35,0,0])
Bw=PchipInterpolator([-158,-142,-136,-128,-122,-110,-90,-70,-50,-30,-10,2,10,64],[53.5,53.5,50.,44.,40.6,33.4,25.4,18.6,12.4,6.6,2.0,.3,0,0])
bc=gaussian_filter1d(Bc(zs),1.6,mode='nearest'); bw=gaussian_filter1d(Bw(zs),1.6,mode='nearest'); bc[zs>=9]=0; bw[zs>=9]=0
WL=2.2*np.interp(GZ,zs,gaussian_filter1d(np.random.default_rng(3).normal(size=len(zs)),7)/.19*.5); kw=ss(-26.,-34.,GX+.6*WL*ss(-30.,-34.,GX)); H=bc[None]*(1-kw)+bw[None]*kw
hang=ss(4,-6,GZ)*(1-ss(-60,-64,GZ)*ss(-88,-84,GZ)*(1-kw))*ss(-140,-134,GZ)
H+=hang*(.34*rausch(4,7)+.16*rausch(5,3.5))
# Waldrinne im Westen
xg=-49+4.6*np.sin(GZ/12.5); wg=ss(-66,-56,GZ)*ss(4,-6,GZ); d=(GX-xg); H+=wg*(-2.5*np.exp(-(d/5.2)**2)+1.0*np.exp(-((np.abs(d)-9.5)/3.)**2))
# Wellenbahn im Funpark
w=ss(-60,-57,GZ)*ss(-41,-44,GZ)*ss(-25,-23,GX)*ss(-11,-13,GX); H+=w*.55*(1-np.cos((GZ+58)/5.2*2*np.pi))
# Talflanken
FN=rausch(11,6); fl=np.clip((np.abs(GX)-59.5+1.9*FN)/12,0,1); H+=fl**1.7*(13+3*rausch(7,6))*(1+.5*ss(20,-60,GZ))
# Superpipe: Damm mit ebener Krone
PX,PW,PR,PH=44.,3.,5.,5.4; PZ0,PZ1=-46.,-2.; f1=float(np.interp(PZ1,zs,bc)); PS=(16.4-f1)/(PZ1-PZ0); pf=lambda z:f1+(PZ1-np.asarray(z,float))*PS   # Sohle
kr=pf(np.clip(GZ,PZ0,PZ1))+PH; kr=np.where(GZ<PZ0,np.minimum(kr+(PZ0-GZ)*.06,24.),kr); wp=(1-ss(11.2,19.5,np.abs(GX-PX)))*ss(-66,-58,GZ)*np.where(GZ>PZ1,0,1.); H=H*(1-wp)+kr*wp
_u=np.abs(GX-PX); _pr=f1+np.where(_u<PW,0,PR-np.sqrt(np.clip(PR**2-np.clip(_u-PW,0,PR)**2,0,None))); H=np.where((GZ==PZ1)&(_u<PW+PR),_pr,H)
# Gipfelfels mit Glocke, Gletscherspalten
r=np.hypot((GX-6)/1.15,GZ+149.); H+=7.4*np.clip(1-r/7.2,0,1)**1.15+.5*np.clip(1-r/8,0,1)*rausch(9,1.5)
for x0,x1,z,b in((-3,14,-108.,1.5),(34,52,-114.,1.6)): H-=1.7*ss(x0-1,x0+2,GX)*ss(x1+1,x1-2,GX)*np.exp(-((GZ-z-.8*np.sin(GX/3))/b)**4)
# ---- Bahnverläufe
def lauf(P,ds=1.): # weiche Kurve durch Stützpunkte
    P=np.array(P,float); s=np.concatenate([[0],np.cumsum(np.sqrt(np.linalg.norm(np.diff(P,axis=0),axis=1)))]); f=PchipInterpolator(s,P); q=f(np.linspace(0,s[-1],4000)); l=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]); return np.stack([np.interp(np.arange(0,l[-1],ds),l,q[:,k]) for k in range(q.shape[1])],1)
hh_=lambda x,z:RegularGridInterpolator((xs,zs),H,bounds_error=False,fill_value=None)(np.stack([np.asarray(x,float),np.asarray(z,float)],-1))
# Bobbahn (x,z) im Berg: vom Gipfel an der Ostflanke hinunter
BOBK=[(30.,-155.),(44.,-154.6),(53.,-149.),(56.,-140.),(59.5,-131.),(58.,-122.),(50.,-114.5),(41.,-108.),(38.,-100.),(43.,-93.),(53.,-88.5),(60.,-81.),(61.5,-70.),(59.,-59.),(62.,-48.),(62.5,-36.),(60.,-25.),(62.,-13.),(63.,-3.)]
def glatt(P,s,ds=1.):
    C=lauf(P,ds); E=np.concatenate([2*C[0]-C[1:40][::-1],C,2*C[-1]-C[-40:-1][::-1]]); return np.stack([gaussian_filter1d(E[:,k],s) for k in range(2)],1)[39:-39]
bob2=glatt(BOBK,3.2); by=hh_(bob2[:,0],bob2[:,1]); s_=np.arange(len(bob2))
by=np.minimum.accumulate(gaussian_filter1d(by,5,mode='nearest')); by=gaussian_filter1d(np.maximum(by,np.linspace(53.2,9.6,len(by))-9),5,mode='nearest'); e=ss(len(by)-26,len(by)-4,s_); by=by*(1-e)+np.maximum(by,10.4-.0*s_)*e; BOBP=np.stack([bob2[:,0],by+.55,bob2[:,1]],1)   # Fahrlinie (Sohle der Rinne + .0)
D=np.full(H.shape,99.); Yb=np.zeros(H.shape)
for p in BOBP[::1]:
    i0,i1=max(0,int(p[0]-X0)-9),min(len(xs),int(p[0]-X0)+10); j0,j1=max(0,int(p[2]-Z0)-9),min(len(zs),int(p[2]-Z0)+10); q=np.hypot(GX[i0:i1,j0:j1]-p[0],GZ[i0:i1,j0:j1]-p[2]); m=q<D[i0:i1,j0:j1]; D[i0:i1,j0:j1][m]=q[m]; Yb[i0:i1,j0:j1][m]=p[1]
wb=1-ss(3.2,8.5,D); H=H*(1-wb)+(Yb-.65)*wb
RA=ss(9,2.5,D)
MASKB=D
# ---- Maske: R Piste (gewalzt), G Fels, B Eis (0..1), feiner als das Raster
gy,gz=np.gradient(H); st=np.hypot(gy,gz)
FELS=np.clip(ss(.95,1.35,st+.10*rausch(21,1.6))*ss(50,57,np.abs(GX))+ss(4.6,1.5,np.hypot((GX-6)/1.15,GZ+149.)),0,1)*(1-wp)*(1-.9*wb)*(1-ss(23,20,np.abs(GX-PX)+100*(GZ<-70)+100*(GZ>5)))
def pist(cx,b0,b1): return ss(b1,b0,np.abs(GX-cx))
PIS=np.maximum.reduce([ss(-27,-24,GX)*ss(27,24,GX)*ss(-139,-136,GZ)*ss(14,8,GZ),ss(12.5,10.5,np.abs(GX-PX))*ss(-66,-62,GZ)*ss(6,0,GZ),ss(4,2.6,np.abs(GX+46))*ss(-150,-146,GZ)*ss(-96,-100,GZ)])*ss(.9,.6,st)
EISM=np.clip(ss(-124,-118,GZ)*ss(-98,-104,GZ)*ss(-26,-20,GX)*ss(56,50,GX)*ss(.15,.8,rausch(31,2.4))*.9,0,1)
if __name__=='__main__':
    l=np.array([-.62,.55,.56]); l/=np.linalg.norm(l); n=np.stack([-gy,np.ones_like(gy),-gz],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); s=np.clip(n@l,0,1); im=(s[...,None]*np.array([255,240,220]))*(1-.0); im=im*(1-FELS[...,None])+im*np.array([.5,.5,.5])*FELS[...,None]; im=im*(1-.12*PIS[...,None]*np.array([1.,.3,0])); im=np.transpose(im,(1,0,2)).clip(0,255).astype(np.uint8); im=cv2.resize(im,None,fx=5,fy=5,interpolation=cv2.INTER_LINEAR)
    P=lambda x,z:(int((x-X0)*5+2),int((z-Z0)*5+2))
    for p,q in zip(BOBP[:-1],BOBP[1:]): cv2.line(im,P(p[0],p[2]),P(q[0],q[2]),(0,0,255),2)
    for y in range(0,60,4): cv2.drawContours(im,cv2.findContours(((cv2.resize(H.T.astype('f'),None,fx=5,fy=5))>y).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0],-1,(200,120,60),1)
    for z in range(-150,64,20): cv2.putText(im,str(z),(2,P(0,z)[1]),0,.5,(0,0,200),1)
    for x in range(-60,64,20): cv2.putText(im,str(x),(P(x,0)[0],14),0,.5,(0,0,200),1)
    cv2.imwrite('s.jpg',im); print(H.min(),H.max(),'Pipe-Gefälle',PS,'Bob',len(BOBP),'m',BOBP[0],BOBP[-1],'max Neigung Piste',st[(np.abs(GX)<24)].max())
