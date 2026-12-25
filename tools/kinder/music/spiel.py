import sys; sys.path[:0]=['/home/claude/raum/audio']
from welt import *
import scipy.signal as _S
def bp(x,a,b): return _S.sosfilt(_S.butter(2,[a,b],"band",fs=SR,output="sos"),x)
def _env(n,d,a=.002,r=.08): t=np.arange(n)/SR; return t,np.minimum(t/a,1)*np.clip((n/SR-t)/r,0,1)
def gspiel(m,d,v=1.):   # Glockenspiel
    n=int((max(d,.6)+.5)*SR); t,e=_env(n,d,.001,.1); f=440*2**((m-69)/12); return e*v*.15*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*q)*a for k,a,q in((1,1.,3.2),(2.76,.35,7.),(5.4,.18,14.),(8.9,.08,26.)) if f*k<15000)
def tklav(m,d,v=1.):    # Spielzeugklavier: Metallstäbe mit Hammerklopfen
    n=int((max(d,.4)+.35)*SR); t,e=_env(n,d,.001,.08); f=440*2**((m-69)/12); r=np.random.default_rng(int(m)); y=sum(np.sin(2*np.pi*f*k*t+k)*np.exp(-t*q)*a for k,a,q in((1,.9,4.5),(2.01,.3,7.),(3.02,.42,9.),(6.2,.2,18.)) if f*k<15000); return e*v*.17*(y+r.normal(0,1,n)*np.exp(-t*220)*.35)
def xylo(m,d,v=1.):
    n=int(.55*SR); t,e=_env(n,d,.001,.05); f=440*2**((m-69)/12); return e*v*.22*sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*q)*a for k,a,q in((1,1.,11.),(3.0,.35,22.),(6.1,.12,40.)) if f*k<15000)
def kazoo(m,d,v=1.):    # Kazoo: näselnde Zunge mit Brummen
    n=int((d+.06)*SR); t,e=_env(n,d,.025,.05); f=440*2**((m-69)/12)*(1-.05*np.exp(-t*22))*(1+.007*np.sin(2*np.pi*6.2*t)*np.minimum(t/.2,1)); p=np.cumsum(f)/SR; y=np.tanh(3*np.sin(2*np.pi*p))*.5+np.sin(2*np.pi*p*2)*.25+np.sign(np.sin(2*np.pi*p))*.25; y=bp(y,420,1500)*1.3+bp(y,2300,3600)*.9; return e*v*.17*y
def melod(m,d,v=1.):    # Melodica
    n=int((d+.08)*SR); t,e=_env(n,d,.03,.07); f=440*2**((m-69)/12); y=sum(np.sin(2*np.pi*f*k*t*(1+.0006*(k%3))+k+.05*np.sin(2*np.pi*5*t))*a for k,a in((1,.7),(2,.55),(3,.5),(4,.28),(5,.3),(6,.14),(7,.12)) if f*k<12000); return e*v*.085*y
def quietsch_i(m,d,v=1.):   # Quietschente als Instrument
    n=int(.2*SR); t,e=_env(n,d,.004,.04); f=440*2**((m-69)/12)*(1+.25*np.sin(np.pi*t/.2)); p=np.cumsum(f)/SR; return e*v*.2*(np.sin(2*np.pi*p)+.5*np.sin(4*np.pi*p)+.3*np.sin(6*np.pi*p))
