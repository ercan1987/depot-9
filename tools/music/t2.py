from daw import *
# „Grubenlampe“ – Ska-Punk, a-Moll/C-Dur, 158 BPM
s=Song(158,60); A,C,D,E,F,G=45,48,50,40,41,43
TR={A:[57,60,64],C:[55,60,64],D:[57,62,65],E:[56,59,64],F:[57,60,65],G:[55,59,62]}; p5=lambda r:[r,r+7,r+12]
org=s.bus('org')
def organ(t,notes,d,v):
    n=int(d*SR); tt=np.arange(n)/SR; x=sum(sum(a*np.sin(2*np.pi*440*2**((m+12-69)/12)*h*tt+h) for h,a in((.5,.6),(1,1),(2,.7),(3,.35),(4,.25))) for m in notes); e=np.minimum(tt/.004,1)*np.minimum((d-tt)/.012,1); s.add('org',t,x*e*(1+.10*np.sin(2*np.pi*6.4*tt)),v)
def ska(bar,r,rr):
    for i in range(4): 
        for k,det in(('cl',0),('cr',3)): s.gt(k,s.t(bar,i*4+2),[m+12 for m in TR[r]],.085 if i%4!=3 else .11,.95 if i%2 else .85,rr=rr+i+(k=='cr'),det=det,strum=.005)
        organ(s.t(bar,i*4+2),TR[r],.09,.5); organ(s.t(bar,i*4+3),TR[r],.06,.25)
WALK={A:[0,3,7,10],C:[0,4,7,9],D:[0,3,7,5],E:[0,4,7,8],F:[0,4,7,9],G:[0,4,7,5]}
def walk(bar,r,rr):
    for i,x in enumerate(WALK[r]): m=(r-12 if r-12>=28 else r)+x; s.bs(s.t(bar,i*4),m,s.b*.82,1. if i%2==0 else .88,rr=rr+i); 
    s.bs(s.t(bar,14),(r-12 if r-12>=28 else r)+WALK[r][2],s.b*.4,.7,rr=rr)
def heavy(bar,r,rr,r2=None):
    for k,det in(('gl',-3),('gr',4)):
        for i in range(8): q=r2 if r2 and i>=4 else r; s.gt(k,s.t(bar,i*2),p5(q),s.b*.52,1. if i%2==0 else .8,rr=rr+i+(k=='gr')*2,det=det)
    for i in range(8): q=r2 if r2 and i>=4 else r; s.bs(s.t(bar,i*2),q-12 if q-12>=28 else q,s.b*.48,1. if i%2==0 else .82,rr=i)
def horn(t,m,d,v=1.):   # Bläser: gestimmte Sägezähne mit Ansatz und Filterhüllkurve
    n=int(d*SR); tt=np.arange(n)/SR; x=0
    for det in(-7,-2,4,9): f=440*2**((m-69+det/100-.35*np.exp(-tt/.018))/12)*(1+.004*np.sin(2*np.pi*5.4*tt)*np.clip((tt-.16)*6,0,1)); x=x+S.sawtooth(2*np.pi*np.cumsum(f)/SR+det)
    a=lp(x,900); b=lp(x,3600); w=np.clip(tt/.03,0,1)*np.exp(-tt*1.3); e=np.minimum(tt/.012,1)*np.minimum((d-tt)/.03,1); s.add('horn',t,(a*(1-w)+b*w)*e,v)
def riff(bar,L):
    for st,m,ln in L:
        for off in(0,-5 if m%12 in(4,9,11) else -4): horn(s.t(bar,st),m+off,ln*s.bar/16*.92,.9 if off==0 else .6)
SKA={'k':'x...x...x...x...','x':'....x.......x...','h':'x.x-x.x-x.x-x.x-'}; SKB={'k':'x...x...x...x...','s':'....x.......x...','o':'..x...x...x...x.'}
PK={'k':'x.....x.x.x.....','s':'....x.......x...','O':'x.x.x.x.x.x.x.x.'}; FL={'k':'x...x...x...x...','s':'x.x.xxxxx.x.xxxx'}; FL2={'k':'x.......x.x.....','s':'....x.x.....xxxx','t':'........xx......'}
H1=[[(0,69,3),(4,72,2),(6,74,4),(12,72,3)],[(0,67,3),(4,69,2),(6,67,4),(12,64,3)],[(0,69,3),(4,72,2),(6,74,4),(12,76,3)],[(0,79,2),(2,76,2),(4,74,3),(8,72,3),(12,71,3)]]
verse=[A,G,F,G]; chorus=[(F,None),(C,None),(G,None),(A,G)]
for i in range(4): ska(i,verse[i],i); beat(s,i,SKA if i<3 else FL2); riff(i,H1[i]); walk(i,verse[i],i)
def V(b,n,pat,h):
    for i in range(n):
        r=verse[i%4]; ska(b+i,r,i); walk(b+i,r,i); beat(s,b+i,FL2 if i%8==7 else pat)
        if i%8==0: hit(s,s.t(b+i),'z',.8)
        if h and i%8>=4: riff(b+i,H1[i%4])
def Ch(b,n):
    for i in range(n):
        r,r2=chorus[i%4]; heavy(b+i,r,i,r2); beat(s,b+i,FL if i%8==7 else PK)
        if i%4==0: hit(s,s.t(b+i),'c',1.)
        riff(b+i,[[(0,72,4),(4,74,4),(8,76,6)],[(0,79,6),(6,76,4),(12,74,3)],[(0,74,4),(4,71,4),(8,74,6)],[(0,76,4),(4,72,4),(8,74,3),(12,71,3)]][i%4])
V(4,16,SKA,False); Ch(20,8); V(28,8,SKB,True); Ch(36,8)
for i in range(8):   # Dub-Zwischenspiel
    r=[A,A,D,D,A,A,F,G][i]; walk(44+i,r,i); beat(s,44+i,{'k':'........x.......','x':'........x.......','h':'x.xxx.xxx.xxx.x-'} if i<7 else FL); 
    if i%2==0: organ(s.t(44+i,2),TR[r],.5,.6); s.gt('dub',s.t(44+i,6),[m+12 for m in TR[r]],.12,1.,rr=i)
Ch(52,8)
d=drums(s,.42); g=guitars(s,'gl','gr',26,.38); b=bass(s,2.); nm=lambda x:x/np.percentile(np.abs(x[np.abs(x)>1e-4]),99.7)
c=np.stack([nm(cleanamp(s.tr['cl'])),nm(cleanamp(s.tr['cr']))],1)*.26; c=rev(c,ir(.5,5000,.01,7),.12); o=rev(nm(lp(s.tr['org'],3800))*.10,ir(.8,4000,.02,8),.2); h=nm(peak(s.tr['horn'],1400,4,.8)); h=rev(comp(h,-16,3,2)*.24,ir(.9,5200,.02,9),.22)
db=nm(cleanamp(s.tr['dub']))*.22; dl=np.zeros((s.n,2)); 
for q in range(1,6): k=int(q*s.b*.75*SR); dl[k:,q%2]+=lp(db,4200/q**.6)[:-k]*.62**q
master(d+g+b*1.1+c+o+h+np.stack([db,db],1)*.7+rev(dl,ir(1.2,3500,.02,4),.25),'/home/claude/work/music/m2.ogg',60*s.bar)
