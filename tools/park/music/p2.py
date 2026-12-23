from organ import *
# „Zuckerschock“ – Surfpunk, e-Moll/phrygisch, 184 BPM, Tremologitarre
s=Song(184,72); st=s.bar/16
def tw(b,ln,v=.9,oc=0,k='ld'):   # Tremolo-Anschlag in 32teln
    for i,m,l in ln:
        n=int(l*2)
        for j in range(n): s.gt(k,s.t(b,i+j*.5),[m+oc],st*.62,v*(1. if j%2==0 else .72)*(1.1 if j==0 else 1),rr=j,strum=0)
def low(b,ln,v=1.):
    for i,m,l in ln: s.gt('tw',s.t(b,i),[m],l*st*.95,v,rr=b+i,strum=0)
SF={'k':'x.....x.x.x.....','s':'....x..x....x...','r':'x.x.x.x.x.x.x.x.'}; TT={'T':'x.xxx.xxx.xxx.xx','k':'x...x...x...x...','s':'....x.......x...'}; F1={'k':'x.......x.......','s':'x.xxx.xxxxxxxxxx'}; F2={'k':'x...x...x...x...','s':'xxxx............','t':'....xxxx........','T':'........xxxxxxxx'}
def cho(b,r,q,v=.8):
    t=[r+12,r+12+(3 if q=='m' else 4),r+19]
    for i in(2,3,6,10,11,14):
        for k,d in(('cl',0),('cr',.005)): s.gt(k,s.t(b,i)+d,[x+12 if x<55 else x for x in t],.08,v,rr=b+i,strum=.004)
def bl(b,r,o=(0,0,7,0,12,7,3,7)):
    for i,x in enumerate(o): m=r+x; m=m-12 if m-12>=28 else m; s.bs(s.t(b,i*2),m,s.b*.46,1. if i%2==0 else .8,rr=i+b)
R=[[(0,40,2),(2,40,1),(3,43,1),(4,45,2),(6,46,2),(8,47,3),(11,46,1),(12,45,2),(14,43,2)],[(0,40,2),(2,40,1),(3,43,1),(4,45,2),(6,43,2),(8,41,4),(12,40,4)]]
PA=[(40,'m'),(40,'m'),(45,'m'),(40,'m'),(48-12+5,'M'),(43,'M'),(47,'M'),(40,'m')]
A=[[(0,76,6),(6,77,2),(8,76,2),(10,74,2),(12,71,4)],[(0,71,4),(4,74,4),(8,76,8)],[(0,81,6),(6,79,2),(8,77,2),(10,76,2),(12,72,4)],[(0,76,4),(4,71,4),(8,67,8)],[(0,77,6),(6,76,2),(8,77,4),(12,81,4)],[(0,79,6),(6,77,2),(8,79,4),(12,83,4)],[(0,83,4),(4,84,2),(6,83,2),(8,81,2),(10,80,2),(12,77,2),(14,75,2)],[(0,76,16)]]
PB=[(48-3,'m'),(43,'M'),(41,'M'),(47,'M')]*2
Bm=[[(0,84,8),(8,81,4),(12,76,4)],[(0,83,8),(8,79,4),(12,74,4)],[(0,81,8),(8,77,4),(12,72,4)],[(0,78,4),(4,81,4),(8,83,4),(12,87,4)]]
for i in range(8): low(i,R[i%2]); (i>=2) and beat(s,i,(F1 if i==7 else TT),.9 if i<4 else 1); (i>=4) and bl(i,40,(0,0,3,5,7,6,5,3) if i%2==0 else (0,0,3,5,1,1,0,0))
def verse(b0,n,ln=A,pr=PA,dp=SF,oc=0,org_=False):
    for i in range(n):
        b=b0+i; r,q=pr[i%8]; bl(b,r,(0,0,7,0,12,7,3 if q=='m' else 4,7)); cho(b,r,q); tw(b,ln[i%len(ln)],.9,oc); beat(s,b,F2 if i==n-1 else (F1 if i%8==7 else dp)); i%8==0 and hit(s,s.t(b),'c',1.)
        if org_: [s.add('org',s.t(b,k*4),org(m,s.b*.9,'r'),.5) for k in range(4) for m in(r+12,r+(15 if q=='m' else 16),r+19)]
verse(8,16); verse(24,8,Bm,PB,{'k':'x...x...x...x...','s':'..x...x...x...x.','r':'x.x.x.x.x.x.x.x.'},0,True)
for i in range(8): b=32+i; low(b,R[i%2]); bl(b,40,(0,0,3,5,7,6,5,3) if i%2==0 else (0,0,3,5,1,1,0,0)); beat(s,b,F2 if i==7 else TT); [s.gt(k,s.t(b,j),[40,47,52],s.b*(1.9 if j==0 else 1.9),.9,rr=j,det=d) for k,d in(('gl',-4),('gr',5)) for j in(0,8)]
verse(40,8); 
for i in range(8):   # ruhiger: nur Toms, Orgel, einzelne Töne
    b=48+i; r,q=PB[i%8]; beat(s,b,{'T':'x...x.x...x.x...','k':'x.......x.......'} if i<7 else F1,.8); s.bs(s.t(b),r-12 if r-12>=28 else r,s.bar*.95,.9); [s.add('org',s.t(b),org(m,s.bar*.96,'f'),.8) for m in(r+12,r+(15 if q=='m' else 16),r+19)]; [s.gt('ld',s.t(b,i_),[m],l*st,.8,rr=i_,strum=0) for i_,m,l in Bm[i%4]]
verse(56,8,Bm,PB,{'k':'x...x...x...x...','s':'..x...x...x...x.','O':'x.x.x.x.x.x.x.x.'},0,True); verse(64,8)
spr=ir(1.9,4200,.028,9); tt=np.arange(s.n)/SR; trem=lambda x,f=7.6:x*(1+.35*np.sin(2*np.pi*f*tt))
ld=nm(cleanamp(s.tr['ld'])); ld=rev(ld*.30,spr,.42); lo=rev(nm(crunch(s.tr['tw'],3))*.30,spr,.30); c=np.stack([nm(cleanamp(s.tr['cl'])),nm(cleanamp(s.tr['cr']))],1)*.15; c=rev(c,spr,.15); g=guitars(s,'gl','gr',20,.22); o=rev(nm(trem(s.tr['org'],6.1))*.12,ir(.9,4500,.02,3),.2)
master(drums(s,.55)+bass(s,2.4)*.95+ld+lo+c+g+o,'park_2.ogg',72*s.bar)
