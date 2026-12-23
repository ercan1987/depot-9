# Nachthimmel mit eigener Großstadt-Silhouette: Mond bei u=.6, Höhe 43 Grad
import numpy as np, cv2, math
W,H=4096,2048; r=np.random.default_rng(12); y=(np.arange(H)+.5)/H; el=(.5-y)*180; u=(np.arange(W)+.5)/W
def noise(w,h,ox,oy,oc,seed):
    q=np.random.default_rng(seed); a=np.zeros((h,w),np.float32)
    for o in range(oc): gx,gy=ox*2**o,oy*2**o; g=q.random((gy+3,gx)).astype('f'); g=np.concatenate([g[:,-2:],g,g[:,:2]],1); b=cv2.resize(g,(int(w*(gx+4)/gx),int(h*(gy+3)/gy)),interpolation=cv2.INTER_CUBIC); x0=int(2*w/gx); a+=b[:h,x0:x0+w]/1.8**o
    return (a-a.min())/(a.max()-a.min())
e=np.clip(el,0,90)[:,None]; g=np.exp(-e/9.); g2=np.exp(-e/28.)
S=np.array([.010,.014,.040])+g2[...,None]*np.array([.050,.030,.085])+g[...,None]*np.array([.30,.10,.17])          # Dunst der Stadt: violett bis rosa
S=np.repeat(S,W,1) if S.shape[1]==1 else S; S=S.astype('f'); az=noise(W,H,5,2,3,3); S*=(.75+.5*az)[...,None]
# Sterne, Wolken, Mond
st=np.zeros((H,W),np.float32); n=5200; sy=(np.arccos(r.uniform(0,1,n))/math.pi*H).astype(int); sx=r.integers(0,W,n); st[sy,sx]=r.exponential(.45,n); st=cv2.GaussianBlur(st,(0,0),.8)*3.2; vis=1-np.exp(-e/14.); S+=(st*vis)[...,None]*np.array([.85,.92,1.1])*.5
mu,me=.6,43.; dx=(u[None,:]-mu)*360*np.cos(np.radians(el))[:,None]; dy=(el-me)[:,None]; d=np.sqrt(dx*dx+dy*dy); disc=1/(1+np.exp((d-1.6)*9)); kr=noise(W,H,90,45,4,8); moon=disc*(1.15-.55*np.clip((kr-.45)*3,0,1)); halo=np.exp(-d/4.)*.16+np.exp(-d/16.)*.055
cl=noise(W,H,7,9,6,21); cl=np.clip((cl-.50)/.24,0,1)*np.exp(-((el[:,None]-24)/22)**2); lit=(.05+halo*2.2+.16*g); S=S*(1-.75*cl[...,None])+cl[...,None]*lit[...,None]*np.array([.70,.66,.95]); S+=halo[...,None]*np.array([.75,.85,1.1])*(1-.4*cl[...,None]); S=S*(1-disc[...,None])+moon[...,None]*np.array([5.5,5.6,5.2])
# Boden: dunkle Stadt mit Lichtpunkten
lo=el<0; G=np.zeros((H,W,3),np.float32); fe=np.clip(-el,0,90)[:,None]; G[:]=(np.array([.10,.045,.07])*np.exp(-fe/5.)[...,None]+np.array([.012,.012,.02])); p=np.zeros((H,W),np.float32)
cols=np.array([(1,.62,.25),(1,.85,.62),(.75,.9,1),(1,.35,.5),(.35,.8,1)])
for _ in range(6000):
    d_=r.exponential(5.)+.4; yy=int((.5+d_/180)*H)
    if yy<H-2: x=r.integers(0,W); G[yy,x]+=cols[r.choice(5,p=[.5,.2,.18,.07,.05])]*r.uniform(.4,1.6)
G=cv2.GaussianBlur(G,(0,0),.9)*1.0+cv2.GaussianBlur(G,(0,0),5)*.8; S=np.where(lo[:,None,None],G,S)
# Häuser: drei Staffeln, doppelt so fein gezeichnet
SS=2; B0,B1=int(H*(.5-22/180)),int(H*(.5+3/180)); bh=(B1-B0)*SS; bw=W*SS; hor=(H//2-B0)*SS; dpx=H/180*SS; im=np.zeros((bh,bw,3),np.float32); al=np.zeros((bh,bw),np.float32)
def haus(x,w,h,base,win,kind,seed,layer):
    q=np.random.default_rng(seed); top=int(hor-h); x=int(x); w=int(w); xs=np.arange(x,x+w)%bw; shade=np.linspace(1.15,.7,w)[None,:,None]; yy=np.arange(top,bh); im[np.ix_(yy,xs)]=np.array(base)*shade; al[np.ix_(yy,xs)]=1
    cw,ch=win; m=cw; pal=cols[[0,1,2]]; f=q.uniform(.12,.55); warm=pal[q.integers(3)]
    for j in range(top+ch,hor+ch*3,ch*2):
        band=q.random()<.07
        for i in range(x+m,x+w-m,cw*2):
            if q.random()<(f if not band else .95): k=q.uniform(.25,1.)*(1.4 if band else 1.); c=(warm*.7+pal[q.integers(3)]*.3)*k*[.35,.6,1.][layer]; im[j:j+ch,(np.arange(i,i+cw))%bw]=c
    if kind==1: im[max(0,top-int(6*dpx/6)):top,(x+w//2)%bw]=.03; al[max(0,top-int(6*dpx/6)):top,(x+w//2)%bw]=1; yy=max(0,top-int(6*dpx/6)); im[yy:yy+3,(np.arange(x+w//2-1,x+w//2+2))%bw]=(2.4,.15,.1); al[yy:yy+3,(np.arange(x+w//2-1,x+w//2+2))%bw]=1
    if kind==2:   # Leuchtkante oben
        c=[(2.,.25,.9),(.2,1.5,2.),(2.,1.2,.3)][q.integers(3)]; im[top:top+3,xs]=c
    if kind==3: # Spitze
        for k in range(int(w*.5)): t=top-k; xa=x+int(k*.95); xb=x+w-int(k*.95); 
        for k in range(int(w*.5)):
            if top-k>0 and w-2*k>0: z=np.arange(x+k,x+w-k)%bw; im[top-k,z]=np.array(base)*.9; al[top-k,z]=1
sd=0
for layer,(n,hm,base,win) in enumerate(((190,(2.2,7.5),(.030,.022,.046),(2,2)),(120,(2.,10.5),(.018,.014,.030),(3,3)),(70,(1.2,7.),(.009,.008,.017),(5,4)))):
    for i in range(n):
        sd+=1; x=r.uniform(0,bw); clus=.45+.75*max(0,math.cos((x/bw-.42)*2*math.pi*2))**2; h=(hm[0]+(hm[1]-hm[0])*r.random()**2.2*clus*1.7)*dpx; haus(x,r.uniform(14,46)*(1+layer*.7),h,base,win,r.choice([0,0,0,1,2,3]) if h>5*dpx else 0,sd,layer)
im=cv2.resize(im,(W,B1-B0),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(W,B1-B0),interpolation=cv2.INTER_AREA)[...,None]; gl=cv2.GaussianBlur(im,(0,0),7)*.7+cv2.GaussianBlur(im,(0,0),26)*.5
band=S[B0:B1]; fade=np.clip((B1-np.arange(B0,B1))/18.,0,1)[:,None,None]; al=al*fade; hz=np.exp(-np.clip(el[B0:B1],0,90)/3.2)[:,None,None]*np.array([.075,.03,.05]); S[B0:B1]=band*(1-al)+(im+hz)*al+gl*fade
S=np.clip(S,0,40).astype(np.float32); cv2.imwrite('lvl/nacht.hdr',S[...,::-1])
gain=2.0; g=np.clip(S/gain,0,1); g=np.where(g<.0031308,g*12.92,1.055*g**(1/2.4)-.055); d=np.random.default_rng(1).random(g.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(g*255+d+.5,0,255).astype(np.uint8)[...,::-1],[1,93])
a=S.copy(); l=a.max(2,keepdims=True); a=np.where(l>.9,a*.9/np.maximum(l,1e-6),a); m=(d_:=None); print('mittel oben',a[:H//2].mean((0,1))); a=cv2.resize(a.astype('f'),(1024,512),interpolation=cv2.INTER_AREA); cv2.imwrite('lvl/sky_nosun.hdr',a[...,::-1])
v=np.clip((S*2.2)/(1+S*2.2)*1.1,0,1)**(1/2.2); cv2.imwrite('/tmp/g.jpg',np.vstack([cv2.resize((v*255).astype(np.uint8)[...,::-1],(1600,800),interpolation=cv2.INTER_AREA),(v[H//2-260:H//2+60,300:1900]*255).astype(np.uint8)[...,::-1]]))
