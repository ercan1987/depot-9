import sys; sys.path[:0]=['/home/claude/studio/audio']
from film import *
def arp(m,d,v=1.,br=1.):   # perlender Sequenzerton
    n=int((d+.05)*SR); t=np.arange(n)/SR; x=osc(m,d+.05,'saw',-7)+osc(m,d+.05,'saw',8)+.5*osc(m+12,d+.05,'pu',1); y=filt(x,.20+.8*np.exp(-t/.07),500,5600*br); return y*np.minimum(t/.003,1)*np.exp(-t*4.2)*np.clip((n/SR-t)/.03,0,1)*v*.34
def lead(m,d,v=1.):   # singender Synthesizer
    n=int((d+.08)*SR); t=np.arange(n)/SR; x=osc(m,d+.08,'saw',-9,.005)+osc(m,d+.08,'saw',9,.006)+.7*osc(m-12,d+.08,'pu',3,.003); y=filt(x,.55+.45*np.exp(-t/.2),900,6400); return y*np.minimum(t/.012,1)*np.clip((n/SR-t)/.07,0,1)*v*.27
def flae(ms,d,v=1.):   # breite Fläche
    n=int((d+.4)*SR); t=np.arange(n)/SR; y=sum(osc(m,d+.4,'saw',c) for m in ms for c in(-11,10)); y=filt(y,.34+.10*np.sin(2*np.pi*t*.31),300,3000); return y*np.minimum(t/.35,1)*np.clip((n/SR-t)/.4,0,1)*v*.10
def bup(m,d=.09,v=1.): t=np.arange(int((d+.02)*SR))/SR; f=440*2**((m-69)/12); return np.sin(2*np.pi*f*t)*np.minimum(t/.003,1)*np.clip((d+.02-t)/.02,0,1)*v*.4
def kchain(s,b,q,L=(0,4,8,12)): return [s.t(b,i) for i in L]
