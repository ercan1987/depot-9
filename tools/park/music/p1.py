from organ import *
# „Rummelplatz“ – Ska-Punk mit Kirmesorgel, a-Moll, 172 BPM
s=Song(172,64); st16=s.bar/16
V=[(45,'m'),(43,'M'),(41,'M'),(40,'7')]; C=[(41,'M'),(43,'M'),(45,'m'),(45,'m'),(41,'M'),(43,'M'),(48,'M'),(40,'7')]; B=[(50,'m'),(45,'m'),(40,'7'),(45,'m')]
Q=dict(m=[0,3,7],M=[0,4,7],**{'7':[0,4,10]})
def tri(r,q,lo=60): return sorted(((r+i-lo)%12)+lo for i in Q[q])
SKA={'k':'x...x...x...x...','x':'....x.......x...','h':'..x...x...x...xo'}; SKB={'k':'x.....x.x.....x.','s':'....x.......x..-','h':'..x...x...x...x.'}; PK={'k':'x.....x.x.x.....','s':'....x.......x...','O':'x.x.x.x.x.x.x.x.'}; F1={'k':'x.......x.......','s':'....x.xxoxxxxxxx'}; F2={'k':'x...x.......x...','s':'x.xx....x.......','t':'....xxx.........','T':'........xxxxxx..'}
def walk(b,r,q,nr):
    n=[r,r+Q[q][1],r+Q[q][2],nr+(1 if nr<=r else -1)]
    for i,m in enumerate(n):
        m=m-12 if m-12>=28 else m; s.bs(s.t(b,i*4),m,s.b*.9,1. if i==0 else .85,rr=i+b); 
        if i==1: s.bs(s.t(b,i*4+2),m,s.b*.4,.6,rr=i)
def skank(b,r,q,v=.8):
    for i in(2,6,10,14):
        for k,d in(('sl',0),('sr',.004)): s.gt(k,s.t(b,i)+d,tri(r,q,64),.085,v,rr=b+i,strum=.003)
        for m in tri(r,q,57): s.add('orgs',s.t(b,i),org(m,.075,'p'),.35)
def power(b,r):
    for k,det in(('gl',-4),('gr',5)):
        for i in range(8): s.gt(k,s.t(b,i*2),[r,r+7,r+12],s.b*.5,1. if i%2==0 else .8,rr=b+i,det=det)
    for i in range(8): m=r-12 if r-12>=28 else r; s.bs(s.t(b,i*2),m,s.b*.48,1. if i%2==0 else .82,rr=i)
def mel(b,ln,kinds='p',v=.8,oc=0):
    for i,m,l in ln:
        for k in kinds: s.add('mel',s.t(b,i),org(m+oc,l*st16*.92,k),v if k!='f' else v*.6)
H1=[[(0,69,2),(2,72,2),(4,76,4),(8,74,2),(10,72,2),(12,71,4)],[(0,71,2),(2,74,2),(4,79,4),(8,77,2),(10,76,2),(12,74,4)],[(0,72,2),(2,76,2),(4,81,4),(8,79,2),(10,77,2),(12,76,4)],[(0,76,2),(2,75,1),(3,76,1),(4,80,4),(8,83,2),(10,80,2),(12,76,4)]]
H2=[[(0,81,3),(3,79,3),(6,77,2),(8,76,4),(12,72,4)],[(0,79,3),(3,77,3),(6,76,2),(8,74,4),(12,71,4)],[(0,76,6),(6,77,2),(8,76,4),(12,72,4)],[(0,69,8),(8,72,4),(12,76,4)],[(0,81,3),(3,79,3),(6,77,2),(8,81,4),(12,84,4)],[(0,83,3),(3,81,3),(6,79,2),(8,83,4),(12,86,4)],[(0,88,6),(6,86,2),(8,84,4),(12,79,4)],[(0,80,4),(4,83,4),(8,88,8)]]
def ver(b0,n,m=None,dp=SKA):
    for i in range(n):
        r,q=V[i%4]; nr=V[(i+1)%4][0]; walk(b0+i,r,q,nr); skank(b0+i,r,q); beat(s,b0+i,F1 if i==n-1 else (F2 if i%8==7 else dp),.95); m and mel(b0+i,m[i%4],'pf'); i%8==0 and hit(s,s.t(b0+i),'c',.8)
def cho(b0,n):
    for i in range(n): r,q=C[i%8]; power(b0+i,r if r<48 else r-12+12); beat(s,b0+i,F1 if i==n-1 else (F2 if i%8==7 else PK)); mel(b0+i,H2[i%8],'pr',.7); mel(b0+i,H2[i%8],'f',.4,12); i%4==0 and hit(s,s.t(b0+i),'c',1.)
for i in range(4): mel(i,H1[i],'pf',.9); [s.add('orgs',s.t(i,k),org(m,.10,'f'),.6) for k in(4,12) for m in tri(*V[i],57)]; s.add('orgs',s.t(i,0),org(V[i][0],.2,'r'),.6); s.add('orgs',s.t(i,8),org(V[i][0]+7,.2,'r'),.6); i==3 and beat(s,i,F1)
ver(4,8,H1); ver(12,8,None,SKB); cho(20,16)
for i in range(8):   # Zwischenteil: Orgel allein mit Halbtaktschlagzeug
    r,q=B[i%4]; b=36+i; beat(s,b,{'k':'x.........x.....','s':'........x.......','r':'x...x...x...x...'} if i<7 else F2); s.bs(s.t(b),r-12 if r-12>=28 else r,s.bar*.9,1.)
    for k,det in(('gl',-4),('gr',5)): s.gt(k,s.t(b),[r,r+7,r+12],s.bar*.97,.9,rr=i,det=det)
    for k in range(8): t3=tri(r,q,69); mel(b,[(k*2,(t3+[t3[0]+12])[[0,1,2,3,2,1,2,1][k]],2)],'pf',.75)
ver(44,8,H1,SKB); cho(52,12)
d=drums(s,.45); b=bass(s,2.6); g=guitars(s,'gl','gr',26,.36); sk=np.stack([nm(cleanamp(s.tr['sl'])),nm(cleanamp(s.tr['sr']))],1)*.20; h=ir(.8,5000,.02,4); og=rev(nm(hp(s.tr['orgs'],200))*.13,h,.2); ml=rev(nm(hp(s.tr['mel'],220))*.25,h,.22); W_=.003; ml=np.stack([ml[:,0],np.roll(ml[:,1],int(.011*SR))],1)
master(d+b*.95+g+sk+og+ml,'park_1.ogg',64*s.bar)
