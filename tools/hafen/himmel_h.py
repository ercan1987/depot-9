# Himmel: Wolken aus dem HDRI, darunter ferne Küste mit Industriesilhouette und Meer
import cv2,numpy as np
a=np.maximum(cv2.imread('/home/claude/dl/hdri/kloofendal_48d_partly_cloudy_puresky/kloofendal_48d_partly_cloudy_puresky_2k.hdr',-1),0); H,W=a.shape[:2]; a=cv2.resize(a,(4096,2048),interpolation=cv2.INTER_CUBIC); H,W=2048,4096; a=np.maximum(a,0)
y=np.arange(H); el=90-(y+.5)/H*180; hz=a[H//2-26:H//2-10].mean((0,1)); r=np.random.default_rng(4)
def nz(o0,oc,s):
    g=np.random.default_rng(s); x=np.arange(W)/W; v=np.zeros(W)
    for o in range(oc): k=o0*2**o; p=g.random(k); v+=np.interp(x*k%k,np.arange(k+1),np.append(p,p[0]))/1.8**o
    return (v-v.min())/(v.max()-v.min())
def lage(hoehe,col,mix):
    m=np.clip((hoehe[None,:]-el[:,None])/.09,0,1)*(el[:,None]>-.3); m=(m*mix)[...,None]; return a*(1-m)+np.array(col)*m
x=np.arange(W)/W; land=np.clip(np.sin(x*2*np.pi*1+2.3)*.5+.55+.3*(nz(5,3,1)-.5),0,1)
a=lage(land*(1.0+1.7*nz(9,6,2)),hz*np.array([1.02,.95,.88]),.42); a=lage(land*(.5+.9*nz(23,6,7))*.9,hz*np.array([.86,.80,.70]),.62)
h=np.zeros(W)
for i in range(190):   # Silos, Schornsteine, Kräne
    c=int(r.integers(0,W)); 
    if land[c]<.5: continue
    k=r.random(); w=int(r.integers(5,26)) if k<.7 else 2; t=r.uniform(.35,.95) if k<.7 else r.uniform(1.,2.1); h[c:c+w]=np.maximum(h[c:c+w],t)
    if k>.93: h[c:c+22]=np.maximum(h[c:c+22],t*.86)
a=lage(h,hz*np.array([.74,.68,.58]),.72); sea=el<-.05; t=np.clip(-el/14,0,1)[:,None,None]; S=hz*np.array([.86,.80,.70])*(1-t)+np.array([.18,.14,.08])*t; a=np.where(sea[:,None,None],S,a)
a=np.clip(a*.645,0,1); a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055); d=np.random.default_rng(1).random(a.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(a*255+d,0,255).astype(np.uint8),[1,94])
