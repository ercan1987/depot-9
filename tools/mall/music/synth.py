import sys; sys.path[:0]=['/home/claude/work/music','/home/claude/park/audio']
from organ import *
import functools
@functools.lru_cache(None)
def tab(k,kind):
    f=440*2**((k-69)/12); H=max(1,min(256,int(13000/f))); n=np.arange(1,H+1); a={'saw':1/n,'sq':np.where(n%2,1/n,0),'pu':np.sin(np.pi*n*.22)/n*1.6,'tri':np.where(n%2,(-1.)**((n-1)//2)/n**2,0)}[kind]*np.exp(-(n/H)**2*1.2); ph=np.arange(4097)/4096*2*np.pi; return (a[:,None]*np.sin(n[:,None]*ph)).sum(0)
def osc(m,d,kind='saw',ct=0,vib=0,ph=None):
    n=int(d*SR); t=np.arange(n)/SR; f=440*2**((m-69+ct/100)/12)*(1+vib*np.sin(2*np.pi*5.4*t)*np.clip((t-.15)/.25,0,1)); p=(np.cumsum(f)/SR+(rng.random() if ph is None else ph))%1; return np.interp(p*4096,np.arange(4097),tab(int(round(m)),kind))
def adsr(n,a=.004,de=.12,su=.7,r=.05,hold=None):
    t=np.arange(n)/SR; L=n/SR-r; e=np.minimum(t/a,1)*(su+(1-su)*np.exp(-np.maximum(t-a,0)/de)); return e*np.clip((L+r-t)/r,0,1)**1.5
def filt(x,env,lo,hi):   # Filterfahrt: Überblendung fester Tiefpässe
    fs=np.geomspace(lo,hi,4); Y=[lp(x,f,2) for f in fs]; q=np.clip(env,0,1)*3; y=0
    for i in range(4): y=y+Y[i]*np.clip(1-np.abs(q-i),0,1)
    return y
def bassy(m,d,v=1,bright=1.):   # rollender Synthbass
    n=int(d*SR); x=osc(m,d,'saw',-5)+osc(m,d,'saw',6)+osc(m,d,'sq')*.5+osc(m-12 if m>40 else m,d,'tri')*.9; t=np.arange(n)/SR; return filt(x,np.exp(-t/.10)*bright,180,2600)*adsr(n,.003,.15,.65,.03)*v*.4
def pad(ms,d,v=1,hi=2600):
    n=int((d+.6)*SR); L=np.zeros((n,2))
    for m in ms:
        for c,(ct,pn) in enumerate(((-11,.2),(-4,.7),(5,.35),(12,.85))): x=osc(m,d+.6,'saw',ct); L+=x[:,None]*np.array([1-pn,pn])
    e=adsr(n,.18,.4,.85,.6); return lp(L,hi,2)*e[:,None]*v*.13
def lead(m,d,v=1,kind='saw',vib=.006):
    n=int((d+.08)*SR); x=osc(m,d+.08,kind,-8,vib)+osc(m,d+.08,kind,8,vib)+osc(m+12,d+.08,'sq',3,vib)*.22; t=np.arange(n)/SR; return filt(x,.55+.45*np.exp(-t/.16),900,7500)*adsr(n,.008,.2,.75,.08)*v*.4
def pluck(m,d,v=1,kind='pu'):
    n=int((d+.1)*SR); x=osc(m,d+.1,kind)+osc(m,d+.1,'saw',9)*.5; t=np.arange(n)/SR; return filt(x,np.exp(-t/.07),500,7000)*np.exp(-t/.16)*np.clip((n/SR-t)/.04,0,1)*v*.5
def bell(m,d,v=1): n=int(d*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12); return np.sin(2*np.pi*f*t+2.2*np.exp(-t*5)*np.sin(2*np.pi*f*3.5*t))*np.exp(-t*3.2/d)*v*.35
def kick8(v=1): t=np.arange(int(.32*SR))/SR; return np.sin(2*np.pi*(46*t+34*(1-np.exp(-t*34))/34*3.2))*np.exp(-t*9)*v
def clap(v=1):
    t=np.arange(int(.28*SR))/SR; e=sum(np.where(t>q,np.exp(-(t-q)*230),0) for q in(0,.011,.022))*.6+np.where(t>.03,np.exp(-(t-.03)*17),0); return S.sosfilt(sos(2,[800,5200],'band'),rng.normal(0,1,len(t)))*e*v*.6
def etom(m,v=1): t=np.arange(int(.42*SR))/SR; f=440*2**((m-69)/12); return (np.sin(2*np.pi*(f*t+f*.9*(1-np.exp(-t*22))/22))*np.exp(-t*7)+hp(rng.normal(0,1,len(t)),900)*np.exp(-t*40)*.25)*v
def gate(x,d=.24,sz=1.4):   # Gated Reverb: dicke 80er-Snare
    h=ir(sz,6500,.006,8); h=h[:int(d*SR)]*np.linspace(1,.55,int(d*SR))[:,None]; w=np.stack([S.fftconvolve(x,h[:,i])[:len(x)] for i in(0,1)],1); return w
def delay(x,t,fb=.38,n=5,mix=.3):
    if x.ndim==1: x=np.stack([x,x],1)
    y=x.copy(); k=int(t*SR)
    for i in range(1,n+1): y[i*k:]+=lp(x[:len(x)-i*k],5200/(1+.25*i),1)[:, ::(-1 if i%2 else 1)]*mix*fb**(i-1)*np.array([1.25,.75])
    return y
def duckr(s,steps,depth=.55,rel=.16):
    g=np.ones(s.n); 
    for t0 in steps: i=int(t0*SR); L=int(rel*SR); m=min(L,s.n-i); g[i:i+m]=np.minimum(g[i:i+m],1-depth*(1-np.arange(m)/L)**1.5)
    return g[:,None]
nz_=lambda x:x/(np.abs(x).max()+1e-9)
