import sys; sys.path[:0]=['/home/claude/kinder/audio']
from spiel import *
import scipy.signal as _S
from spiel import _env
def rhodes(m,d,v=1.):
    n=int((d+.35)*SR); t,e=_env(n,d,.003,.25); f=440*2**((m-69)/12); y=np.sin(2*np.pi*f*t+1.6*np.exp(-t*5)*np.sin(2*np.pi*f*t))*np.exp(-t*1.3)+.25*np.sin(2*np.pi*f*14*t)*np.exp(-t*30); return e*v*.17*y*(1+.18*np.sin(2*np.pi*4.6*t))
def akk(f_): return lambda ms,d,v=1.: sum(f_(m,d,v) for m in ms)
def tromp(m,d,v=1.):   # gestopfte Trompete
    n=int((d+.07)*SR); t,e=_env(n,d,.028,.06); f=440*2**((m-69)/12)*(1-.03*np.exp(-t*30))*(1+.006*np.sin(2*np.pi*5.4*t)*np.minimum(t/.25,1)); p=np.cumsum(f)/SR; y=sum(np.sin(2*np.pi*p*k)*a for k,a in((1,.6),(2,.8),(3,.75),(4,.5),(5,.4),(6,.25),(7,.18),(8,.1))); return e*v*.075*np.tanh(1.4*y)
def blech(m,d,v=1.): return tromp(m,d,v)*.8+tromp(m-12,d,v)*.7+tromp(m-5,d,v)*.3   # Bläsersatz
def sax(m,d,v=1.):
    n=int((d+.08)*SR); t,e=_env(n,d,.03,.07); f=440*2**((m-69)/12)*(1-.05*np.exp(-t*18))*(1+.007*np.sin(2*np.pi*5.*t)*np.minimum(t/.3,1)); p=np.cumsum(f)/SR; y=sum(np.sin(2*np.pi*p*k+k*.4)*a for k,a in((1,.8),(2,.5),(3,.6),(4,.25),(5,.3),(6,.12),(7,.15),(9,.06))); y=y+bp(np.random.default_rng(int(m)).normal(0,.25,n),900,4000); return e*v*.085*np.tanh(1.2*y)
def knistern(L,seed=1): r=np.random.default_rng(seed); n=int(L*SR); y=np.zeros(n); k=r.integers(0,n-60,int(L*14)); y[k]=r.uniform(-1,1,len(k)); return _S.sosfilt(_S.butter(2,[900,7000],"band",fs=SR,output="sos"),y)*1.1+r.normal(0,.004,n)
