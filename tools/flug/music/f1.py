from luft import *
# „Reiseflughöhe“ – melodischer Punk mit Glockenspiel und Oktavgitarren, A-Dur, 194 BPM
s=Song(194,72); q=s.bar/16; g=rr_(s,q); A=(45,(64,69,73)); E_=(40,(64,68,71)); F=(42,(66,69,73)); D=(38,(66,69,74)); B_=(47,(66,71,74)); Cs=(37,(64,68,73))
V=[A,A,E_,E_,F,F,D,E_]; C=[D,E_,A,F,D,E_,F,E_]; P=[B_,Cs,D,E_]
okt=lambda b,L,v=1.:[s.gt(k,s.t(b,i),[m-12,m],l*q*.95,v,rr=b+i,det=d) for k,d in(('ll',-3),('lr',4)) for i,m,l in L]
M=[[(0,69,2),(2,73,2),(4,76,6),(12,73,4)],[(0,76,4),(4,78,2),(6,76,6),(12,73,4)],[(0,71,2),(2,76,2),(4,80,6),(12,76,4)],[(0,78,4),(4,76,4),(8,71,8)],[(0,69,2),(2,73,2),(4,78,6),(12,76,4)],[(0,73,4),(4,76,2),(6,73,6),(12,69,4)],[(0,74,4),(4,78,4),(8,81,6),(14,78,2)],[(0,80,6),(6,76,2),(8,71,8)]]
R=[[(0,81,6),(6,78,2),(8,74,8)],[(0,83,6),(6,80,2),(8,76,8)],[(0,85,4),(4,83,4),(8,81,8)],[(0,78,4),(4,81,8),(12,83,4)],[(0,85,6),(6,86,2),(8,85,4),(12,81,4)],[(0,83,6),(6,81,2),(8,80,8)],[(0,81,16)],[(0,80,4),(4,81,4),(8,83,8)]]
PU={'k':'x.....x.x.....x.','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; HT={'k':'x.......x.x.....','s':'........x.......','r':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}; TO={'k':'x...x...x...x...','T':'x.xxx.xxx.xxx.xx'}
bas=lambda b,r:[s.bs(s.t(b,i*2),r-12 if r>=42 else r,q*1.9,1. if i%2==0 else .85,rr=b+i) for i in range(8)]
gl=lambda b,c,v=.7:[s.add('bel',s.t(b,i*2),bell(m+24,.6,v)) for i,m in enumerate((c[1][0],c[1][1],c[1][2],c[1][1],c[1][2],c[1][0]+12,c[1][2],c[1][1]))]
for b in range(8): c=V[b]; gl(b,c,.9); g(b,c[0],'x...............' if b<4 else 'oxoooooooooooooo'); b>=4 and (bas(b,c[0]),beat(s,b,TO if b<7 else F1)); b==0 and hit(s,0,'c',.9)
for b in range(8,24): c=V[b%8]; g(b,c[0],'o.o.o.o.o.o.o.o.' if b<16 else 'x.x.x.x.x.x.x.x.'); bas(b,c[0]); beat(s,b,F1 if b==23 else PU); okt(b,M[b%8]); b>=16 and gl(b,c,.45); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.xxx.x.x.xxx.x.'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else PC); okt(b,R[i%8]); lm(s,b,R[i%8],lambda m,l,v:chor([m-12,m],l,v),'chor',q,.6); gl(b,c,.4); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,48): c=P[(b-40)//2]; g(b,c[0],'x...............'); s.bs(s.t(b),c[0]-12 if c[0]>=42 else c[0],s.bar*.95,1.,rr=b); beat(s,b,HT if b<46 else TO); gl(b,c,.8); lm(s,b,[(0,c[1][2]+12,8),(8,c[1][1]+12,8)],floete,'fl',q,.9)
for b in range(48,56): c=V[b%8]; g(b,c[0],'x.x.x.x.x.x.x.x.'); bas(b,c[0]); beat(s,b,F1 if b==55 else PU); okt(b,M[b%8]); lm(s,b,M[b%8],floete,'fl',q,.7,12); b%4==0 and hit(s,s.t(b),'c',1.)
cho(56,16)
d=drums(s,.5); b=bass(s,3.); G=guitars(s,'gl','gr',26,.36); L=guitars(s,'ll','lr',20,.30,3); h=ir(1.1,7000,.015,4)
master(d+b*.95+G+rev(L,h,.12)+rev(w(nz_(s.tr['bel']),.019)*.17,h,.3)+rev(w(nz_(hp(s.tr['chor'],150)),.021)*.20,h,.3)+rev(w(nz_(s.tr['fl']),.015)*.16,h,.3),'flug_1.ogg',72*s.bar)
