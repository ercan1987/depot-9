import sys; sys.path.insert(0,'/home/claude/studio/audio')
from film import *
# „Pulverschnee“ – sonniger Pistenpunk mit Glockenspiel, D-Dur, 176 BPM
s=Song(176,72); q=s.bar/16; g=rr_(s,q); D_,A_,Bm,G_,Em,Fm=(38,(66,69,74)),(45,(64,69,73)),(47,(66,71,74)),(43,(62,67,71)),(40,(64,67,71)),(42,(66,69,73))
V=[D_,D_,Bm,Bm,G_,G_,A_,A_]; C=[D_,A_,Bm,G_,D_,A_,G_,A_]; B=[Bm,G_,D_,A_,Bm,G_,Em,A_]
PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; HT={'k':'x.........x.....','s':'........x.......','r':'x...x...x...x...'}; F1={'s':'x.x.x.xxx.xxxxxx','k':'x...x...x...x...'}
bas=lambda b,r,v=1.:[s.bs(s.t(b,i*2),(r-12 if r>=42 else r)+(12 if i==7 else 7 if i==5 else 0),q*1.85,v,rr=b+i) for i in range(8)]
gl=lambda m,d,v=1.:bell(m,max(d,.5)*2.2,v)
M=[[(0,69,4),(4,74,4),(8,78,6),(14,76,2)],[(0,76,4),(4,74,4),(8,69,8)],[(0,71,4),(4,74,4),(8,78,6),(14,81,2)],[(0,78,12)],[(0,79,4),(4,78,4),(8,74,6),(14,71,2)],[(0,74,4),(4,71,4),(8,67,8)],[(0,73,4),(4,76,4),(8,81,6),(14,79,2)],[(0,76,14)]]
T=[[(0,81,6),(6,78,2),(8,86,8)],[(0,85,6),(6,83,2),(8,81,8)],[(0,83,6),(6,81,2),(8,78,8)],[(0,79,4),(4,81,4),(8,83,8)],[(0,81,6),(6,78,2),(8,86,8)],[(0,88,6),(6,86,2),(8,85,8)],[(0,83,4),(4,86,4),(8,91,8)],[(0,90,4),(4,88,4),(8,85,8)]]
SC=lambda b,L,v=1.:lm(s,b,L,gl,'gls',q,v,12)
for b in range(8): c=C[b%8]; SC(b,M[b],.9); b>=2 and g(b,c[0],'x...............' if b<4 else 'x.......x.......' if b<6 else 'o.o.o.o.o.o.o.o.',16,.8); beat(s,b,{'r':'x...x...x...x...'} if b<4 else HT if b<7 else F1,.6+.05*b)
def vers(b0,n,mel):
    for i in range(n): b=b0+i; c=V[i%8]; g(b,c[0],'o.o.o.o.o.o.x.x.'); bas(b,c[0]); beat(s,b,F1 if i%8==7 else PU); mel(b,M[i%8]); i%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.x.x.x.x.x.x.x.' if i%2 else 'x.....x.x.x.x.x.'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.); lm(s,b,T[i%8],lead,'ld2',q,.7,-5 if i%8 in(1,5,7) else -4 if i%8 in(3,) else -3); SC(b,T[i%8],.5); i%2==0 and hit(s,s.t(b),'c',1.); i%4==0 and s.add('chor',s.t(b),chor([c[1][0]-12,c[1][2]-12],s.bar*.9,.9))
vers(8,16,lambda b,L:lm(s,b,L,pfiff if b<16 else lead,'pf' if b<16 else 'ld',q,.8))
cho(24,16)
for b in range(40,48): c=B[b%8]; g(b,c[0],'x...............',16,.8); s.add('chor',s.t(b),chor([m-12 for m in c[1]],s.bar*.95,.8)); SC(b,[(k*2,c[1][(0,1,2,1,2,1,0,2)[k]]+(12 if k in(4,7) else 0),2) for k in range(8)],.8); beat(s,b,HT if b<47 else F1,.85); bas(b,c[0],.6) if b>=44 else None
for b in range(48,56): c=B[b%8]; g(b,c[0],'x.xxx.xxx.xxx.xx'); bas(b,c[0]); beat(s,b,F1 if b==55 else PC); lm(s,b,M[b%8],lead,'ld',q,1.,12); b%2==0 and hit(s,s.t(b),'c',1.)
cho(56,16)
h=ir(1.6,7000,.016,4); d=drums(s,.55); b=bass(s,2.6); G=guitars(s,'gl','gr',26,.36); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.95+G+delay(rev(w(nn('ld',250),.012)*.25,h,.22),q*3,.28,3,.2)+rev(w(nn('ld2',250),.019)*.14,h,.22)+rev(w(nn('pf'),.017)*.22,h,.4)+rev(w(nn('gls',500),.013)*.17,h,.4)+rev(w(nn('chor',150),.02)*.13,h,.35),'ski_1.ogg',72*s.bar)
