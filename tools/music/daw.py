# Kleine Musikwerkstatt: echte CC0-Samples (Gitarre/Bass/Schlagzeug: Karoryfer Lecolds) + eigener Verstärker, Mischung, Master
import numpy as np, scipy.signal as S, subprocess, glob, os, functools
SR=44100; P='/home/claude/dl/smp/'; N=dict(c=0,db=1,d=2,eb=3,e=4,f=5,gb=6,g=7,ab=8,a=9,bb=10,b=11)
rng=np.random.default_rng(11)
@functools.lru_cache(None)
def rd(f,ch=1):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,np.float32); return x if ch==1 else x.reshape(-1,ch)
sos=lambda *a,**k:S.butter(*a,output='sos',fs=SR,**k)
def hp(x,f,o=2): return S.sosfilt(sos(o,f,'high'),x,axis=0)
def lp(x,f,o=2): return S.sosfilt(sos(o,f,'low'),x,axis=0)
def peak(x,f,g,q=1.):
    A=10**(g/40); w=2*np.pi*f/SR; al=np.sin(w)/(2*q); b=np.array([1+al*A,-2*np.cos(w),1-al*A]); a=np.array([1+al/A,-2*np.cos(w),1-al/A]); return S.lfilter(b/a[0],a/a[0],x,axis=0)
def shelf(x,f,g,high=True):
    A=10**(g/40); w=2*np.pi*f/SR; c=np.cos(w); al=np.sin(w)/2*np.sqrt(2); s=1 if high else -1
    b=np.array([A*((A+1)+s*(A-1)*c+2*np.sqrt(A)*al),-2*s*A*((A-1)+s*(A+1)*c),A*((A+1)+s*(A-1)*c-2*np.sqrt(A)*al)]); a=np.array([(A+1)-s*(A-1)*c+2*np.sqrt(A)*al,2*s*((A-1)-s*(A+1)*c),(A+1)-s*(A-1)*c-2*np.sqrt(A)*al]); return S.lfilter(b/a[0],a/a[0],x,axis=0)
def env(x,a=.004,r=.09):   # Hüllkurve
    y=np.abs(x) if x.ndim==1 else np.abs(x).max(1); k=max(1,int(SR*.0015)); m=S.lfilter(np.ones(k)/k,1,y); e=np.maximum(m,1e-7); d=np.exp(-1/(r*SR)); 
    # schneller Anstieg, langsamer Abfall (blockweise)
    B=32; n=len(e)//B+1; q=np.maximum.reduceat(np.pad(e,(0,n*B-len(e))),np.arange(0,n*B,B)); o=np.empty(n); s=0; dB=d**B
    for i in range(n): s=max(q[i],s*dB); o[i]=s
    return np.interp(np.arange(len(e)),np.arange(n)*B,o)
def comp(x,th=-18,ra=4,mk=0,r=.12):
    e=20*np.log10(env(x,r=r)); g=-np.maximum(e-th,0)*(1-1/ra); g=lp(g,40,1); g=10**((g+mk)/20); return x*(g if x.ndim==1 else g[:,None])
def limit(x,c=.89,look=.004):
    y=np.abs(x).max(1); k=int(look*SR); m=S.lfilter(np.ones(1),1,y); from numpy.lib.stride_tricks import sliding_window_view as W
    n=len(y); p=np.pad(y,(0,2*k)); b=np.maximum.reduceat(p,np.arange(0,len(p),k)); mx=np.maximum(np.maximum(b[:-2],b[1:-1]),b[2:]); g=np.minimum(1,c/np.maximum(mx,1e-6)); 
    for i in range(1,len(g)): g[i]=min(g[i],g[i-1]+.012)
    G=np.interp(np.arange(n)+k,np.arange(len(g))*k+k,g); G=np.minimum(G,np.interp(np.arange(n),np.arange(len(g))*k+k,g)); return np.clip(x*G[:,None],-c,c)
def ir(d=.5,bright=5000,pre=.008,seed=1):
    r=np.random.default_rng(seed); t=np.arange(int(d*SR*1.6))/SR; h=r.normal(0,1,(len(t),2))*np.exp(-t*6.9/d)[:,None]; h=hp(lp(h,bright),180); h[:int(pre*SR)]=0; return h/np.sqrt((h**2).sum(0))
def rev(x,h,mix):
    if x.ndim==1: x=np.stack([x,x],1)
    w=np.stack([S.fftconvolve(x[:,i],h[:,i])[:len(x)] for i in(0,1)],1); return x+w*mix
CAB=S.firwin2(1023,[0,60,95,160,400,800,1500,2500,3400,4600,5600,7500,10000,SR/2],[0,.15,1.0,1.15,.72,.80,1.05,1.75,1.9,1.25,.45,.07,.012,0],fs=SR)
def amp(x,gain=30,tone=0,level=1.):
    """High-Gain-Verstärker mit zwei Stufen und Boxensimulation"""
    x=hp(x,110,2); x=peak(x,750,5,.7); u=S.resample_poly(x,4,1); u=np.tanh(gain*u+.12)-np.tanh(.12); b=S.butter(1,[70/(2*SR),7000/(2*SR)],'band',output='sos'); u=S.sosfilt(b,u); u=np.tanh(2.6*u); y=S.resample_poly(u,1,4)[:len(x)]
    y=S.fftconvolve(y,CAB)[:len(x)]; y=peak(y,tone and 1200 or 500,tone or -2,.8); return hp(y,85,2)*level
def crunch(x,gain=6): return amp(x,gain)
def cleanamp(x): x=hp(x,140); x=np.tanh(2.2*x)*.6; x=peak(peak(x,2600,5,.8),350,-3,1); return lp(x,6500,2)
def _bank(folder,filt):
    B={}
    for f in sorted(glob.glob(P+folder+'/*.wav')):
        n=os.path.basename(f).split('_'); 
        if filt(n): B.setdefault(N[n[0][:-1]]+12*(int(n[0][-1])+1),[]).append(f)
    return B
GN=_bank('guitar/notes',lambda n:n[1]=='f'); BN=_bank('bass/sustain',lambda n:True); BS=_bank('bass/staccato',lambda n:True); GM=sorted(glob.glob(P+'guitar/noises/muted*'))
def note(B,m,d,rr,det=0,off=0):
    k=min(B,key=lambda q:(abs(q-m)+(.4 if q>m else 0))); f=B[k][rr%len(B[k])]; x=rd(f); r=2**((m-k+det/100)/12); n=int((d+.06)*SR); idx=np.arange(n)*r+off; y=np.interp(idx,np.arange(len(x)),x,right=0.); e=np.ones(n); q=int(.05*SR); e[-q:]=np.linspace(1,0,q)**1.5; return y*e
class Song:
    def __init__(s,bpm,bars,tail=2.): s.b=60/bpm; s.bar=4*s.b; s.n=int((bars*s.bar+tail)*SR); s.bars=bars; s.tr={}
    def t(s,bar,step=0,div=16): return bar*s.bar+step*s.bar/div
    def bus(s,k,st=False):
        if k not in s.tr: s.tr[k]=np.zeros((s.n,2) if st else s.n)
        return s.tr[k]
    def add(s,k,t,x,g=1.,st=False):
        b=s.bus(k,st); i=max(0,int(t*SR)); m=min(len(x),s.n-i)
        if m>0: b[i:i+m]+=x[:m]*g
    # Gitarre: ganze Akkorde ins gleiche Signal (vor der Verzerrung)
    def gt(s,k,t,notes,d,v=1.,pm=False,rr=0,det=0,strum=.004):
        t=t+rng.normal(0,.0022)
        for i,m in enumerate(notes):
            x=note(GN,m,d if not pm else min(d,.26),rr+i,det+rng.normal(0,2))
            if pm: tt=np.arange(len(x))/SR; x=lp(x,1500,1)*np.exp(-tt/.055)*1.5
            s.add(k,t+i*strum*(1 if rr%2==0 else .7),x,v)
    def bs(s,t,m,d,v=1.,rr=0,st=True):
        x=note(BN,m+12,d,rr)   # Bass-Samples sind eine Oktave höher benannt
        if st: y=note(BS,m+12,min(d,.3),rr); x=x.copy(); x[:len(y)]+=y[:len(x)]*.5
        s.add('bass',t+rng.normal(0,.0015),x,v)
D=P+'drums/Samples/'
@functools.lru_cache(None)
def dr(path,pat): return sorted(glob.glob(D+path+'/'+pat))
def hit(s,t,kind,v=1.):
    t=t+rng.normal(0,.0018); rr=int(rng.integers(0,4)); lay=lambda q,lo,hi:int(round(lo+(hi-lo)*q)); q=np.clip(v,0,1)
    def one(bus,path,name,vl,g,st=False):
        f=dr(path,f'{name}_vl{vl}_rr*'); 
        if f: s.add(bus,t,rd(f[rr%len(f)],2 if st else 1),g*v**.6,st)
    if kind=='k': vl=lay(q,8,14); one('kick','kick_24/kick/kick','k',vl,1.); one('oh','kick_24/kick/oh','k',vl,.5,True)
    elif kind in'sg': 
        n,p,hi=('sn_rims','rimshot',6) if v>.75 else('sn_center','center',10); vl=lay(q,2,hi) if v>.75 else lay(q*1.3,1,10); vl=min(vl,hi); one('snare',f'snare_14/{p}/top',n,vl,1.); one('snare',f'snare_14/{p}/btm',n,vl,.45); one('oh',f'snare_14/{p}/oh',n,vl,.8,True)
    elif kind=='x': one('snare','snare_14/sidestick/top','sn_ss',lay(q,2,4),1.4); one('oh','snare_14/sidestick/oh','sn_ss',lay(q,2,4),.7,True)
    elif kind in'hoO':
        n,p,mx=dict(h=('ht_cl','cl',6),o=('ht_ho','ho',4),O=('ht_open','open',6))[kind]; fs=dr(f'hihat_14/{p}/cl','*'); L=sorted({os.path.basename(f).rsplit('_rr',1)[0] for f in fs},key=lambda z:int(z.split('vl')[-1])); nm=L[min(len(L)-1,int(q*len(L)))]; f=dr(f'hihat_14/{p}/cl',nm+'_rr*'); s.add('hat',t,rd(f[rr%len(f)]),v**.7); f=dr(f'hihat_14/{p}/oh',nm+'_rr*'); s.add('oh',t,rd(f[rr%len(f)],2),.8*v**.7,True)
    else:
        p=dict(c='crash_17/cr',C='china_18/cn',z='crash_sizzle_17/cr',r='ride_22/rd',b='ride_22/bl',t='tom_14/center',T='tom_18/center')[kind]; fs=dr(p+'/cl','*'); L=sorted({os.path.basename(f).rsplit('_rr',1)[0] for f in fs},key=lambda z:int(z.split('vl')[-1])); nm=L[min(len(L)-1,int(q*len(L)))]; f=dr(p+'/cl',nm+'_rr*'); s.add('tom' if kind in'tT' else 'cym',t,rd(f[rr%len(f)]),v**.6); f=dr(p+'/oh',nm+'_rr*'); s.add('oh',t,rd(f[rr%len(f)],2),.9*v**.6,True)
def beat(s,bar,pat,v=1.,sw=0):
    """pat: dict Instrument -> 16er-Raster; Zahlen/Buchstaben: x laut, o leiser, . Pause"""
    for k,p in pat.items():
        n=len(p)
        for i,c in enumerate(p):
            if c!='.': hit(s,s.t(bar,i,n)+(sw*s.bar/16 if n==16 and i%2 else 0),k,{'x':1.,'o':.62,'-':.35}[c]*v*(1 if k in'ks' else rng.uniform(.88,1.)))
def drums(s,room=.5,punch=1.):
    n=s.n; z=lambda k:s.tr.get(k,np.zeros(n)); nm=lambda x:x/(np.abs(x).max()+1e-9)
    k=nm(z('kick')); k=peak(peak(peak(k,62,5,1.2),380,-6,1),4200,7,1); k=comp(k,-14,4,4); sn=nm(z('snare')); sn=peak(peak(peak(hp(sn,110),205,4,1.2),900,-3,1),5200,5,.8); sn=comp(sn,-16,3.5,5,.09)
    h=hp(nm(z('hat')),400)*.35; c=hp(nm(z('cym')),300)*.5; tm=nm(z('tom')) if 'tom' in s.tr else np.zeros(n); tm=peak(peak(tm,95,4,1),500,-5,1); tm=comp(tm,-14,4,3)
    oh=s.tr.get('oh',np.zeros((n,2))); oh=hp(oh/np.abs(oh).max(),140); oh=comp(oh,-22,3,5)
    m=np.stack([k*.95+sn*.85+tm*.8*.8+h*.55+c*.6,k*.95+sn*.85+tm*.8+h*.95+c*.6],1)+oh*.85
    rm=rev(np.stack([sn*.8+tm*.5+k*.15]*2,1),ir(.55,6500,.012,3),1.)-np.stack([sn*.8+tm*.5+k*.15]*2,1); m=m+rm*room*.55
    par=np.tanh(comp(m,-30,8,14,.06)*1.6)*.35; return (m+par*punch)*.62
def bass(s,drive=3.):
    x=s.tr['bass']; x=x/np.abs(x).max(); x=comp(hp(x,34),-20,5,7,.15); lo=lp(x,220,2); hi=hp(x,220,2); hi=np.tanh(hi*drive*2.2)*.42; hi=lp(peak(hi,900,3,.8),4200,2); y=lo*1.15+hi; return np.stack([y,y],1)*.5
def guitars(s,L,R,gain=28,level=.5,tone=0):
    a=s.tr[L];b=s.tr[R]; q=max(np.abs(a).max(),np.abs(b).max()); a=amp(a/q,gain,tone); b=amp(b/q,gain*.86,tone); g=np.stack([a,b],1); g=np.stack([g[:,0]+.12*g[:,1],g[:,1]+.12*g[:,0]],1); return g/np.percentile(np.abs(g),99.5)*level
def master(m,path,loop,lufs=-11.5):
    """Klangbalance, Buskompressor, Limiter; Schwanz an den Anfang falten = nahtlose Schleife"""
    n=int(loop*SR); y=m[:n].copy(); tl=m[n:n+int(1.9*SR)]; y[:len(tl)]+=tl
    y3=np.concatenate([y[-SR:],y,y[:SR]]); y3=hp(y3,32); y3=shelf(shelf(y3,95,1.5,False),6500,4.5); y3=peak(y3,320,-1.8,.8); y3=comp(y3,-14,2.,2,.2)
    mid=y3.mean(1,keepdims=True); sd=y3-mid; y3=mid+hp(sd,160)*1.15
    for _ in range(3):
        o=limit(np.tanh(y3*.9)/.9); L=loud(o); y3=y3*10**((lufs-L)/20)
    o=limit(np.tanh(y3*.9)/.9); o=o[SR:-SR]; import scipy.io.wavfile as W; W.write('/tmp/m.wav',SR,(o*32767).astype(np.int16)); subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/m.wav','-c:a','libvorbis','-q:a','4.5',path]); print(os.path.basename(path),'%.1fs'%(len(o)/SR),'LUFS %.1f'%loud(o),'Crest %.1f dB'%(20*np.log10(np.abs(o).max()/np.sqrt((o**2).mean()))),'%.0f kB'%(os.path.getsize(path)/1024),bands(o))
def loud(x):
    y=hp(x,38); y=shelf(y,1500,4); k=int(.4*SR); p=(y**2).sum(1); e=np.add.reduceat(p,np.arange(0,len(p)-k,k))/k; L=-.691+10*np.log10(np.maximum(e,1e-10)); g=L>-70; t=10*np.log10(np.mean(10**(L[g]/10)))-10; return 10*np.log10(np.mean(10**(L[L>t]/10)))
def bands(x):
    f,p=S.welch(x.mean(1),SR,nperseg=8192); B=((30,90),(90,250),(250,700),(700,2000),(2000,5000),(5000,12000)); return ' '.join('%d'%(10*np.log10(p[(f>=a)&(f<b)].sum()/p.sum())) for a,b in B)
