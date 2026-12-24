import sys; sys.path[:0]=['/home/claude/raum/audio']
from welt import *
def orgel(ms,d,v=1.):   # Pfeifenorgel: Prinzipal, Oktave, Quinte, leise Zungen
    ms=ms if isinstance(ms,(list,tuple)) else [ms]; n=int((d+.25)*SR); t=np.arange(n)/SR; y=np.zeros(n)
    for m in ms:
        f=440*2**((m-69)/12)
        for k,a in((1,.55),(2,.42),(3,.24),(4,.26),(6,.10),(8,.12),(.5,.22)):
            if f*k<9000: y+=np.sin(2*np.pi*f*k*t+k+.0012*f*np.sin(2*np.pi*5.4*t))*a
    ch=S.sosfilt(MB,np.random.default_rng(int(ms[0])).normal(0,1,n))*np.exp(-t*60)*.25 if 'MB' in globals() else 0; return (y+ch)*np.minimum(t/.018,1)*np.clip((n/SR-t)/.22,0,1)*v*.16/len(ms)**.45
def cemb(m,d,v=1.):   # Cembalo
    n=int((max(d,.5)+.3)*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12); y=sum(np.sin(2*np.pi*f*k*(1+.0002*k*k)*t)*np.exp(-t*(2.2+.55*k))*(1/k**.55) for k in range(1,14) if f*k<11000); return y*np.minimum(t/.0015,1)*np.clip((d+.12-t)/.10,0,1)*v*.12
def glocke(m,d=4.,v=1.): n=int(d*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12); return sum(np.sin(2*np.pi*f*k*t+i)*np.exp(-t*q)*a for i,(k,a,q) in enumerate(((.5,.6,.5),(1,.8,.8),(1.19,.5,1.1),(1.5,.35,1.4),(2,.45,1.8),(2.66,.25,2.6),(3.98,.18,4.))))*np.minimum(t/.002,1)*v*.28
