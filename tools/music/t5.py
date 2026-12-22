from daw import *
# „Kellerwelle“ – Surf-Punk, e-Moll, 172 BPM
s=Song(172,64); E,G,A,B,C,D=40,43,45,47,48,50
MI={E:[52,55,59,64],G:[55,59,62,67],A:[57,60,64,69],B:[54,59,63,66],C:[55,60,64,67],D:[57,62,66,69]}; p5=lambda r:[r,r+7,r+12]
def tw(b,L,g=1.):   # Tremolo-Picking mit Federhall
    for st,m,ln in L:
        n=max(1,int(ln)); 
        for i in range(n): s.gt('ld',s.t(b,st+i),[m],s.bar/16*1.15,(1. if i%2==0 else .8)*g,rr=i+st)
def rh(b,r,rr):
    for i in(2,3,6,10,11,14): 
        for k in('cl','cr'): s.gt(k,s.t(b,i),MI[r],.11,.85,rr=rr+i+(k=='cr'),strum=.006)
def bl(b,r,rr):
    m=r-12 if r-12>=28 else r
    for i,x in enumerate((0,0,7,0,12,0,7,5)): s.bs(s.t(b,i*2),m+x,s.b*.46,1. if i%2==0 else .8,rr=rr+i)
def hv(b,r,rr):
    for k,det in(('gl',-3),('gr',4)):
        for i in range(8): s.gt(k,s.t(b,i*2),p5(r),s.b*.52,1. if i%2==0 else .82,rr=rr+i+(k=='gr'),det=det)
SU={'k':'x.....x.x.......','s':'....x.x.....x...','r':'x.x.x.x.x.x.x.x.'}; TM={'k':'x...x...x...x...','T':'x.xxx.x.x.xxx.x.','t':'..........x...x.','s':'....x.......x...'}; PK={'k':'x.....x.x.x.....','s':'....x.......x...','O':'x.x.x.x.x.x.x.x.'}; FL={'s':'x.xxx.xxx.xxxxxx','k':'x...x...x...x...'}
TH=[[(0,64,4),(4,67,2),(6,66,2),(8,64,4),(12,59,4)],[(0,60,4),(4,64,2),(6,62,2),(8,60,4),(12,59,4)],[(0,57,4),(4,60,2),(6,59,2),(8,57,4),(12,55,4)],[(0,59,4),(4,63,4),(8,66,4),(12,71,4)]]
TB=[[(0,76,8),(8,74,4),(12,72,4)],[(0,74,8),(8,71,8)],[(0,72,8),(8,71,4),(12,69,4)],[(0,71,6),(6,75,4),(10,78,6)]]
pa=[E,C,A,B]; pb=[A,G,C,B]
for i in range(4): beat(s,i,TM if i<3 else FL); bl(i,E,i); tw(i,[(0,40+12*(i%2),16)] if i<3 else [(0,64,4),(4,63,4),(8,62,4),(12,59,4)],.8)
def sec(b,n,pr,th,pat,h):
    for i in range(n):
        r=pr[i%4]; bl(b+i,r,i); (hv if h else rh)(b+i,r,i); tw(b+i,th[i%4]); beat(s,b+i,FL if i%8==7 else pat)
        if i%8==0: hit(s,s.t(b+i),'c',.95)
sec(4,16,pa,TH,SU,False); sec(20,8,pb,TB,TM,False); sec(28,8,pa,TH,PK,True)
for i in range(8): bl(36+i,E if i<4 else A,i); beat(s,36+i,TM if i<7 else FL); s.gt('gl',s.t(36+i),p5(E if i%4<2 else C),s.bar*.9,.8,rr=i); s.gt('gr',s.t(36+i),p5(E if i%4<2 else C),s.bar*.9,.8,rr=i+2,det=4); tw(36+i,[(0,[76,75,74,73,72,71,70,71][i],16)])
sec(44,8,pb,TB,PK,True); sec(52,12,pa,TH,PK,True)
nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7); d=drums(s,.5); b=bass(s,1.8); g=guitars(s,'gl','gr',24,.34); c=np.stack([nm(cleanamp(s.tr['cl'])),nm(cleanamp(s.tr['cr']))],1)*.22
# Federhall: mehrere gestaffelte, gefilterte Echos + Tremolo
t=np.arange(s.n)/SR; x=nm(crunch(s.tr['ld'],4)); x=x*(1+.18*np.sin(2*np.pi*s.b**-1*2*t)); sp=np.zeros((int(1.9*SR),2)); r=np.random.default_rng(5)
for q in range(70): k=int((.028+.037*q+r.random()*.012)*SR); 
for q in range(48):
    k=int((.026*(q+1)+r.random()*.006)*SR); L=700; ch=S.chirp(np.arange(L)/SR,4200,L/SR,350)*np.hanning(L)*.86**q*(1 if q%2 else -1); 
    if k+L<len(sp): sp[k:k+L,q%2]+=ch; sp[k:k+L,1-q%2]+=ch*.5
sp/=np.sqrt((sp**2).sum(0)); l=rev(x*.32,sp,.42); l=l+rev(x*.32,ir(1.0,4500,.02,3),.12)*.2
master(d+b*1.05+g+c+l,'/home/claude/work/music/m5.ogg',64*s.bar)
