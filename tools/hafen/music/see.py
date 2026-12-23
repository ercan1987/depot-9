import sys; sys.path[:0]=['/home/claude/mall/audio']
from synth import *
def akk(m,d,v=1.,ct=11):   # Schifferklavier: drei Zungen mit Schwebung
    n=int((d+.05)*SR); t=np.arange(n)/SR; x=osc(m,d+.05,'pu',-ct)+osc(m,d+.05,'pu',ct)+.55*osc(m+12,d+.05,'saw',2)+.4*osc(m-12,d+.05,'sq',-3); x=lp(hp(x,180),5200,2); return x*np.minimum(t/.018,1)*np.clip((n/SR-t)/.05,0,1)*(.9+.1*np.sin(2*np.pi*6.1*t))*v*.3
def fid(m,d,v=1.):   # Geige
    n=int((d+.04)*SR); t=np.arange(n)/SR; x=osc(m,d+.04,'saw',0,.007)+.35*osc(m,d+.04,'saw',7,.006); x=peak(peak(lp(hp(x,260),7000,2),1100,4,1.2),2800,5,1.3); return x*np.minimum(t/.028,1)*np.clip((n/SR-t)/.04,0,1)*(1+.25*np.exp(-t/.05))*v*.32
def chor(ms,d,v=1.):   # Männerchor „ho!“
    n=int((d+.12)*SR); t=np.arange(n)/SR; r=np.random.default_rng(int(sum(ms))); x=0
    for m in ms:
        for _ in range(4): x=x+osc(m,d+.12,'saw',r.uniform(-16,16),.004)
    y=sum(S.sosfilt(sos(2,[f*.86,f*1.16],'band'),x)*g for f,g in((430,1.),(820,.75),(2450,.22),(3100,.12))); return y*np.minimum(t/.035,1)*np.clip((n/SR-t)/.11,0,1)*v*.42
def rr_(s,q):   # Powerchord-Gitarren nach Raster
    def g(b,r,pat,div=16,v=1.,ks=('gl','gr')):
        N_=len(pat)
        for k,det in zip(ks,(-5,5)):
            for i,c in enumerate(pat):
                if c!='.': L=next((j for j in range(i+1,N_+1) if j==N_ or pat[j]!='.'),N_)-i; s.gt(k,s.t(b,i,N_),[r,r+7,r+12],L*s.bar/N_*.95,(v if c=='x' else .75*v),pm=(c=='o'),rr=b+i,det=det)
    return g
