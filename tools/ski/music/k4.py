import sys; sys.path.insert(0,'/home/claude/studio/audio')
from film import *
# „Hüttengaudi“ – Polkapunk mit Schifferklavier, Geige und Blech, F-Dur → C-Dur, 156 BPM
s=Song(156,68); q=s.bar/16; g=rr_(s,q); F_,C7,Bb,Dm,Gm=(41,(65,69,72)),(36,(64,67,70)),(46,(65,70,74)),(38,(65,69,74)),(43,(67,70,74)); V=[F_,F_,C7,C7,C7,C7,F_,F_]; C=[Bb,F_,C7,F_,Bb,F_,C7,F_]; U=[Dm,Dm,Gm,Dm,Gm,Dm,C7,C7]
PO={'k':'x...x...x...x...','s':'..x...x...x...x.'}; PU={'k':'x.....x.x.....x.','s':'....x.......x...','O':'x...x...x...x...'}; DB={'k':'x.x.x.x.x.x.x.x.','s':'..x...x...x...x.','O':'x...x...x...x...'}; F1={'s':'x.xxx.xxx.xxxxxx','k':'x...x...x...x...'}
um=lambda b,c,v=1.:[s.bs(s.t(b,i),(c[0]-12 if c[0]>=42 else c[0])+(7 if i in(4,12) and c[0]<44 else -5 if i in(4,12) else 0),q*2.6,v,rr=b+i) for i in(0,4,8,12)]
ta=lambda b,c,v=1.:[s.add('akb',s.t(b,i),akk(m,q*1.3,v*.6)) for i in(2,6,10,14) for m in c[1]]
A=[[(0,72,2),(2,77,2),(4,81,2),(6,77,2),(8,84,4),(12,81,4)],[(0,82,2),(2,81,2),(4,79,2),(6,77,2),(8,81,6)],[(0,79,2),(2,82,2),(4,84,2),(6,82,2),(8,88,4),(12,84,4)],[(0,86,2),(2,84,2),(4,82,2),(6,79,2),(8,82,6)],[(0,72,2),(2,76,2),(4,79,2),(6,76,2),(8,82,4),(12,79,4)],[(0,84,2),(2,82,2),(4,79,2),(6,76,2),(8,72,6)],[(0,77,1),(1,79,1),(2,81,2),(4,84,2),(6,81,2),(8,86,2),(10,84,2),(12,81,4)],[(0,77,4),(4,72,4),(8,77,6)]]
R=[[(0,82,4),(4,86,4),(8,89,6),(14,86,2)],[(0,84,6),(6,81,2),(8,77,8)],[(0,79,4),(4,82,4),(8,88,6),(14,86,2)],[(0,84,12)],[(0,82,4),(4,86,4),(8,89,6),(14,91,2)],[(0,89,6),(6,86,2),(8,84,8)],[(0,82,2),(2,84,2),(4,82,2),(6,79,2),(8,76,4),(12,79,4)],[(0,77,12)]]
Z=[[(0,74,3),(3,77,1),(4,81,4),(8,86,4),(12,81,4)],[(0,82,2),(2,81,2),(4,77,4),(8,74,6)],[(0,79,3),(3,82,1),(4,86,4),(8,91,4),(12,86,4)],[(0,81,12)],[(0,82,3),(3,81,1),(4,79,4),(8,82,4),(12,86,4)],[(0,81,3),(3,79,1),(4,77,4),(8,81,6)],[(0,79,4),(4,82,4),(8,84,4),(12,88,4)],[(0,91,8),(8,88,6)]]
hey=lambda b,i=12:s.add('chor',s.t(b,i),chor([60,65,69],q*2.4,1.1))
for b in range(8): c=V[b]; lm(s,b,A[b],akk,'akk',q,1.); b>=2 and ta(b,c,.8); b>=4 and um(b,c,.9); b>=4 and beat(s,b,PO if b<7 else F1,.7); b in(3,7) and hey(b)
def stro(b0,n,ins,k,dr=PO,v=1.):
    for i in range(n): b=b0+i; c=V[i%8]; um(b,c); ta(b,c); g(b,c[0],'..o...o...o...o.'); beat(s,b,F1 if i==n-1 else dr); lm(s,b,A[i%8],ins,k,q,v); i%8 in(3,7) and hey(b); i%8==0 and hit(s,s.t(b),'c',.9)
def ref(b0,n,dr=PU):
    for i in range(n): b=b0+i; c=C[i%8]; [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,1.,rr=b+k) for k in range(8)]; g(b,c[0],'x.x.x.x.x.x.x.x.'); beat(s,b,F1 if i%8==7 else dr); lm(s,b,R[i%8],akk,'akk',q,1.); lm(s,b,R[i%8],blech,'br',q,.9,-12); lm(s,b,R[i%8],lambda m,l,v:chor([m-24,m-12],l,v),'chor',q,.75); i%2==0 and hit(s,s.t(b),'c',1.)
stro(8,8,akk,'akk'); stro(16,8,fid,'fid'); ref(24,16)
for b in range(40,48): c=U[b%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,1.,rr=b+k) for k in range(8)]; beat(s,b,DB if b<47 else F1); lm(s,b,Z[b%8],fid,'fid',q,1.); lm(s,b,Z[b%8],akk,'akk',q,.7,-12); b%4==0 and hit(s,s.t(b),'c',1.)
for b in range(48,52): c=V[b%8]; lm(s,b,A[b%8],akk,'akk',q,1.); beat(s,b,{'k':'x...x...x...x...'} if b<51 else F1,.9); hey(b)
ref(52,16,DB)
h=ir(1.1,6800,.013,4); d=drums(s,.45); b=bass(s,2.3); G=guitars(s,'gl','gr',26,.32); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*1.0+G+rev(w(N('akk',180),.010)*.27,h,.18)+rev(w(N('akb',180),.007)*.14,h,.14)+rev(w(N('fid',220),.013)*.25,h,.24)+rev(w(N('br',150),.012)*.17,h,.2)+rev(w(N('chor',140),.02)*.17,h,.28),'ski_4.ogg',68*s.bar)
