import sys; sys.path[:0]=['/home/claude/hafen/audio','/home/claude/mall/audio','/home/claude/work/music']
from see import *
def blech(m,d,v=1.,fall=False):   # Bläser: zwei Trompeten, Posaune
    n=int((d+.05)*SR); t=np.arange(n)/SR; x=osc(m,d+.05,'saw',-6,.004)+osc(m,d+.05,'saw',7,.005)+.6*osc(m-12,d+.05,'pu',2,.003); e=np.minimum(t/.022,1)*np.clip((n/SR-t)/.045,0,1)*(.78+.32*np.exp(-t/.09)); y=filt(x,.35+.65*np.exp(-t/.13),700,5200); y=peak(peak(y,1150,5,1.),2500,3,1.2); return y*e*v*.34
def floete(m,d,v=1.):
    n=int((d+.06)*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12)*(1+.006*np.sin(2*np.pi*5.2*t)*np.clip((t-.12)/.2,0,1)); p=2*np.pi*np.cumsum(f)/SR; x=np.sin(p)+.28*np.sin(2*p)+.08*np.sin(3*p)+S.sosfilt(sos(2,[900,5000],'band'),rng.normal(0,1,n))*.10; return x*np.minimum(t/.04,1)*np.clip((n/SR-t)/.05,0,1)*v*.33
def nylon(m,d,v=1.):   # gezupfte Gitarre, sauber
    x=note(GN,m,d,0,0); t=np.arange(len(x))/SR; return lp(hp(x,120),3800,2)*np.exp(-t*2.2)*v
def reese(m,d,v=1.):
    n=int(d*SR); t=np.arange(n)/SR; x=osc(m,d,'saw',-22)+osc(m,d,'saw',19)+osc(m-12,d,'saw',4)*.7; y=filt(x,.5+.5*np.sin(2*np.pi*t*2.9),260,2400); return np.tanh(y*1.4)*np.minimum(t/.006,1)*np.clip((d-t)/.03,0,1)*v*.34
def sub(m,d,v=1.): n=int(d*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*440*2**((m-69)/12)*t)*np.minimum(t/.008,1)*np.clip((d-t)/.04,0,1)*v*.5
w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1)
def lm(s,b,L,f,k,q,v=1.,o=0): [s.add(k,s.t(b,i),f(m+o,l*q*.94,v)) for i,m,l in L]
def pfiff(m,d,v=1.):   # Pfeifen über der Prärie
    n=int((d+.10)*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12)*(1+.011*np.sin(2*np.pi*5.6*t)*np.clip((t-.10)/.2,0,1)-.035*np.exp(-t/.03)); p=2*np.pi*np.cumsum(f)/SR; x=np.sin(p)+.05*np.sin(2*p)+S.sosfilt(sos(2,[1200,4000],'band'),rng.normal(0,1,n))*.05; return x*np.minimum(t/.05,1)*np.clip((n/SR-t)/.09,0,1)*v*.34
def twang(m,d,v=1.,trem=6.5):   # Baritongitarre mit Hall und Tremolo
    x=note(GN,m,d,0,0); t=np.arange(len(x))/SR; y=peak(hp(np.tanh(x*2.2),90),2300,6,1.1); return lp(y,5200,2)*np.exp(-t*1.2)*(1-.42*(.5+.5*np.sin(2*np.pi*trem*t)))*v
def theremin(L,q,v=1.):   # gleitender Ton über mehrere Noten [(schritt,ton,länge)]
    n=int(16*q*SR); t=np.arange(n)/SR; m=np.interp(t,[a*q+k*l*q for a,_,l in L for k in(0.,.75)],[p for _,p,_ in L for k in(0,1)]); f=440*2**((m-69)/12)*(1+.013*np.sin(2*np.pi*6.1*t)); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.32*np.sin(2*p)+.12*np.sin(3*p))*np.minimum(t/.06,1)*np.minimum((n/SR-t)/.08,1)*v*.3
