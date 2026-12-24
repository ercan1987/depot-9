# Himmel zur blauen Stunde: Violett oben, Rosa und Orange am Horizont, von unten beleuchtete Wolken, erste Sterne. Sonne bei u=.5
import cv2,numpy as np
H,W=2048,4096; el=np.radians(90-(np.arange(H)+.5)/H*180)[:,None]; az=((np.arange(W)+.5)/W-.5)[None]*2*np.pi; SE=np.radians(19.)
def fbm(X,Y,oc,s):
    r=np.random.default_rng(s); o=np.zeros(X.shape,'f'); t=0
    for i in range(oc): n=256; g=r.random((n,n)).astype('f'); g=np.pad(g,((0,1),(0,1)),'wrap'); u=((X*2**i)%n).astype('f'); v=((Y*2**i)%n).astype('f'); o+=cv2.remap(g,u,v,cv2.INTER_LINEAR)/1.9**i; t+=1/1.9**i
    return o/t
dy=np.sin(el); ch=np.cos(el); cs=dy*np.sin(SE)+ch*np.cos(SE)*np.cos(az); e=np.clip(np.degrees(el),0,90)
def lin(h): return np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4)])
st=[(0,'ffb27a','c98aa8'),(4,'ff9d78','b97fb0'),(12,'f08a90','8f72b4'),(26,'b277b2','6463ad'),(48,'6a62ac','44509a'),(90,'39478c','303d80')]
near=np.stack([np.interp(e,[s[0] for s in st],[lin(s[1])[k] for s in st]) for k in range(3)],2); fern=np.stack([np.interp(e,[s[0] for s in st],[lin(s[2])[k] for s in st]) for k in range(3)],2)
m=np.clip(.5+.5*np.cos(az),0,1)**1.3; a=near*m[...,None]+fern*(1-m[...,None]); a=a+np.array([1.,.55,.28])*(np.clip(cs,0,1)**60*.55+np.clip(cs,0,1)**500*2.0)[...,None]
k=1/(np.maximum(dy,.0)+.11); X=ch*np.sin(az)*k; Z=ch*np.cos(az)*k; X,Z=np.broadcast_to(X,(H,W)),np.broadcast_to(Z,(H,W))
q=fbm(X*2.6+40+1.2*fbm(X*1.3,Z*1.3,4,3),Z*6.0+40,7,1); p=fbm(X*1.1+9,Z*1.4+9,5,2); d=np.clip((q*.6+p*.4-.50)/.16,0,1); d=d*d*(3-2*d)*np.clip(el/.03,0,1)*np.clip(1.25-e/70,0,1)
rim=np.clip((q-cv2.GaussianBlur(q,(0,0),16))*5+.5,0,1); lit=near*np.array([1.35,1.05,.95])*(.62+.62*rim[...,None]); dark=fern*np.array([.80,.74,.86]); wc=lit*(.25+.75*m[...,None])+dark*(1-(.25+.75*m[...,None])); a=a*(1-.78*d[...,None])+wc*.78*d[...,None]
r=np.random.default_rng(7); s=np.zeros((H,W),'f')
for i in range(700):
    v=r.uniform(.06,.62); y=int(np.arccos(1-v)/np.pi*H*.98); s[min(y,H-1),r.integers(0,W)]=r.uniform(.3,1.6)
s=cv2.GaussianBlur(s,(0,0),.9)*5; a=a+(s*np.clip((e-30)/25,0,1)*(1-d))[...,None]*np.array([.9,.95,1.])*.5
def nz(o0,oc,s):
    g=np.random.default_rng(s); x=np.arange(W)/W; v=np.zeros(W)
    for o in range(oc): K=o0*2**o; P=g.random(K); v+=np.interp(x*K%K,np.arange(K+1),np.append(P,P[0]))/1.8**o
    return (v-v.min())/(v.max()-v.min())
hz=a[H//2-30:H//2-6].mean(0); hz=np.stack([cv2.GaussianBlur(np.tile(hz[:,k],3)[None].astype('f'),(0,0),80)[0,W:2*W] for k in range(3)],1); E=np.degrees(el)
def lage(h,col,mix):
    global a
    M=np.clip((h[None]-E)/.09,0,1)*(E>-.3)*mix; a=a*(1-M[...,None])+col[None]*M[...,None]
lage(1.6+4.6*nz(6,6,2)**1.4,hz*[.62,.52,.72],.72); lage(.9+2.6*nz(13,7,7)**1.2,hz*[.36,.30,.46],.82)
sk=np.zeros(W)
for i in range(260): c=int(r.integers(0,W)); w=int(r.integers(5,26)); sk[c:c+w]=np.maximum(sk[c:c+w],r.uniform(.5,2.2)*(1 if r.random()<.85 else 1.7))
lage(sk,hz*[.17,.14,.24],.95); li=(r.random((H,W))<.05)&(E<sk[None]-.12)&(E>.05); a[li]=np.array([1.3,.85,.45])
gr=E<-.05; t=np.clip(-E/10,0,1)[...,None]; S=hz[None]*[.20,.16,.22]*(1-t)+np.array([.030,.026,.040])*t; a=np.where(np.broadcast_to(gr,(H,W))[...,None],np.broadcast_to(S,(H,W,3)),a)
np.save('lvl/himmel.npy',cv2.resize(a.astype('f'),(1024,512),interpolation=cv2.INTER_AREA)); g=.95; a=np.clip(a*g,0,None); a=np.where(a>.7,.7+.3*(1-np.exp(-(a-.7)/.3)),a); a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055); d=np.random.default_rng(1).random(a.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(a*255+d,0,255).astype(np.uint8)[...,::-1],[1,94]); cv2.imwrite('s2.jpg',cv2.resize(cv2.imread('out/sky.jpg')[300:1150],(1800,374)))
print('mittlere Helligkeit',np.load('lvl/himmel.npy')[:256].mean((0,1)))
