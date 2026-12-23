import sys; sys.path.insert(0,'/home/claude/work/music'); from daw import *
_oc={}
def org(m,d,kind='p',v=1.):
    """Orgelpfeife: Anblasgeräusch, Obertöne, leichte Verstimmung. kind p=Prinzipal, f=Flöte, r=Zunge (schnarrend)"""
    key=(m,round(d,3),kind)
    if key not in _oc:
        n=int((d+.07)*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12)*2**((((m*37)%13)-6)/1200*1.2); vib=1+.0018*np.sin(2*np.pi*5.6*t+m); ph=2*np.pi*np.cumsum(f*vib)/SR; H=dict(p=[1,.62,.36,.24,.13,.09,.05,.03],f=[1,.12,.22,.03,.05],r=[.7,.75,.8,.62,.5,.42,.33,.27,.2,.16,.12,.09])[kind]
        x=sum(a*np.sin(ph*(k+1)+k*.7) for k,a in enumerate(H) if f*(k+1)<15000); at=.016 if kind!='f' else .028; e=np.minimum(t/at,1)*np.minimum((d+.07-t)/.06,1); r=np.random.default_rng(m); ch=S.sosfilt(sos(2,[max(200,f*1.5),min(9000,f*5+500)],'band'),r.normal(0,1,n))*np.exp(-t/.022)*.5; br=S.sosfilt(sos(2,[max(150,f*.8),min(12000,f*3+300)],'band'),r.normal(0,1,n))*.02; _oc[key]=((x/sum(H)*2.2+ch+br)*e)
    return _oc[key]*v
def glock(m,d=1.2):
    n=int(d*SR); t=np.arange(n)/SR; f=440*2**((m-69)/12); return np.sin(2*np.pi*f*t)*np.exp(-t*4)+.45*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16)
nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7)
