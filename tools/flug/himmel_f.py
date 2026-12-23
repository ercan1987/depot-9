# Himmel: Abendwolken aus dem HDRI, darunter Hügel, Windräder und Lichter der Stadt
import cv2,numpy as np
a=np.maximum(cv2.imread('/home/claude/dl/hdri/kloppenheim_06_puresky/kloppenheim_06_puresky_2k.hdr',-1),0); a=np.minimum(a,60.); a=np.maximum(cv2.resize(a,(4096,2048),interpolation=cv2.INTER_CUBIC),0); H,W=2048,4096
y=np.arange(H); el=90-(y+.5)/H*180; r=np.random.default_rng(6); hz=cv2.GaussianBlur(np.tile(a[H//2-40:H//2-14].mean(0)[None],(3,3,1)).astype('f'),(0,0),90)[1,W:2*W]
def nz(o0,oc,s):
    g=np.random.default_rng(s); x=np.arange(W)/W; v=np.zeros(W)
    for o in range(oc): k=o0*2**o; p=g.random(k); v+=np.interp(x*k%k,np.arange(k+1),np.append(p,p[0]))/1.8**o
    return (v-v.min())/(v.max()-v.min())
def lage(h,col,mix):
    m=np.clip((h[None,:]-el[:,None])/.09,0,1)*(el[:,None]>-.3); m=(m*mix)[...,None]; return a*(1-m)+col[None]*m
a=lage(.7+2.0*nz(7,6,2),hz*[1.0,.90,.80],.55); a=lage(.5+1.1*nz(17,7,7),hz*[.86,.72,.60],.70)
h=np.zeros(W)
for i in range(150):
    c=int(r.integers(0,W)); w=int(r.integers(4,20)); t=r.uniform(.3,.8); h[c:c+w]=np.maximum(h[c:c+w],t)
a=lage(h,hz*[.72,.58,.47],.75); a=lage(.28+.35*nz(140,4,9),hz*[.40,.40,.30],.80)
A=a.astype('f').copy()
for i in range(16):   # Windräder
    c=int(r.integers(0,W)); k=r.uniform(.7,1.3); y0=int((90-0)/180*H); hh=int(34*k); q=(hz[c]*[.95,.88,.80]*(1.12)).tolist(); cv2.line(A,(c,y0),(c,y0-hh),q,1,cv2.LINE_AA); t=r.uniform(0,2)
    for b in range(3): cv2.line(A,(c,y0-hh),(int(c+hh*.55*np.cos(t+b*2.094)),int(y0-hh+hh*.55*np.sin(t+b*2.094))),q,1,cv2.LINE_AA)
a=A; gr=el<-.05; t=np.clip(-el/10,0,1)[:,None,None]; S=hz[None]*[.46,.47,.36]*(1-t)+np.array([.035,.085,.075])*t; a=np.where(gr[:,None,None],S,a)
g=.62; a=np.clip(a*g,0,None); a=np.where(a>.7,.7+.3*(1-np.exp(-(a-.7)/.3)),a); a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055); d=np.random.default_rng(1).random(a.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(a*255+d,0,255).astype(np.uint8),[1,94]); cv2.imwrite('s.jpg',cv2.resize(cv2.imread('out/sky.jpg')[500:1200],(2048,350)))
