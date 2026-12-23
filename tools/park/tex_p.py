# Eigene Kirmes-Texturen: blätternder Lack, Markisenstoff, Fiberglas
import numpy as np, cv2, os
T='/home/claude/dl/tex/'; N=1024; rng=np.random.default_rng(11)
def noise(o0,oc,seed,n=N):
    r=np.random.default_rng(seed); a=np.zeros((n,n))
    for o in range(oc):
        k=o0*2**o
        if k>n: break
        g=r.random((k,k)); g=np.pad(g,4,'wrap'); u=cv2.resize(g,(int(n*(k+8)/k),)*2,interpolation=cv2.INTER_CUBIC); m=int(round(4*n/k)); a+=u[m:m+n,m:m+n]/1.8**o
    return (a-a.min())/(a.max()-a.min())
def ss(x,a,b): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def save(n,c,h,r,nst=3.):
    d=f'{T}{n}/1k'; os.makedirs(d,exist_ok=True); cv2.imwrite(f'{d}/{n}_diff_1k.jpg',(np.clip(c,0,1)*255).astype(np.uint8)[...,::-1],[1,94])
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*nst; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*nst; v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite(f'{d}/{n}_nor_gl_1k.jpg',((v*.5+.5)*255).astype(np.uint8)[...,::-1],[1,94]); cv2.imwrite(f'{d}/{n}_rough_1k.jpg',(np.clip(r,0,1)*255).astype(np.uint8),[1,92])
rust=lambda s:np.array([.30,.15,.075])*(0.55+.9*noise(16,5,s)[...,None])+np.array([.10,.03,0])*noise(6,4,s+1)[...,None]
def lack(n,col,seed,amt=.5,base=None):
    a=noise(5,7,seed); b=noise(40,4,seed+2); m=a*.62+b*.38; k=ss(m,.60-.05*amt,.635-.05*amt)          # Abplatzungen
    edge=ss(m,.52-.05*amt,.61-.05*amt)*(1-k); run=cv2.blur(k.astype('f'),(3,161),borderType=cv2.BORDER_REPLICATE)
    c=(np.asarray(col) if base is None else base)*(0.86+.24*noise(3,5,seed+3)[...,None]); c=c*(1-.35*edge[...,None])+.10*edge[...,None]*np.array([.6,.4,.3]); c=c*(1-.45*np.clip(run*1.7,0,1)[...,None])+np.array([.24,.11,.05])*.45*np.clip(run*1.7,0,1)[...,None]
    c=c*(1-k[...,None])+rust(seed+5)*k[...,None]; g=noise(8,6,seed+9)[...,None]; c*=.84+.22*g
    save(n,c,(1-k)*.05+.03*b,.34+.5*k+.18*g[...,0],18)
lack('px_rot',(.66,.055,.045),1); lack('px_tuerkis',(.055,.42,.42),21,-.7); lack('px_gelb',(.86,.52,.06),41,-.4); lack('px_creme',(.80,.72,.56),61,-.9); lack('px_blau',(.05,.16,.46),81,-.3); lack('px_lila',(.20,.07,.30),101)
def streifen(n,c1,c2,k,seed):
    x=np.arange(N)/N*k; s=(x%1); m=np.minimum(ss(s,.49,.505),1-ss(s,.985,1.0)); m=np.tile(m,(N,1))[...,None]; w=noise(4,6,seed)[...,None]; b=np.array(c1)*(1-m)+np.array(c2)*m
    weave=(np.sin(np.arange(N)*np.pi/2)[:,None]*np.sin(np.arange(N)*np.pi/2)[None,:]); c=b*(.72+.36*w); st=ss(noise(6,6,seed+4),.62,.8)[...,None]; c=c*(1-.4*st)+np.array([.22,.19,.13])*.4*st; save(n,c,.05*w[...,0]+.004*weave,.85+0*w[...,0],10)
streifen('px_markise',(.62,.05,.045),(.84,.79,.66),4,7); streifen('px_markise2',(.05,.36,.40),(.84,.79,.66),4,17); streifen('px_markise3',(.84,.46,.05),(.84,.79,.66),4,27)
# Rutsche: ausgeblichenes Fiberglas mit Kalkläufern
def glas(n,col,seed):
    a=noise(3,6,seed)[...,None]; l=cv2.blur(noise(64,3,seed+1).astype('f'),(1,201))[...,None]; l=(l-l.min())/(l.max()-l.min()); c=np.array(col)*(.8+.3*a); s=ss(l,.55,.9)*.5; c=c*(1-s)+np.array([.72,.72,.66])*s; d=ss(noise(9,7,seed+3),.63,.80)[...,None]; c=c*(1-.55*d)+np.array([.12,.13,.07])*.55*d; seam=(np.abs(((np.arange(N)/N*2)%1)-.5)<.004)[:,None,None]; c=np.where(seam,c*.35,c); save(n,c,.02*a[...,0]-.02*seam[...,0],.30+.45*d[...,0]+.2*s[...,0],12)
glas('px_rutsche',(.09,.34,.62),31); glas('px_rutsche2',(.80,.20,.07),51)
S=[cv2.resize(cv2.imread(f'{T}{n}/1k/{n}_diff_1k.jpg'),(256,256)) for n in('px_rot','px_tuerkis','px_gelb','px_creme','px_blau','px_lila','px_markise','px_markise2','px_rutsche','px_rutsche2')]; cv2.imwrite('s.jpg',np.vstack([np.hstack(S[:5]),np.hstack(S[5:])]))
