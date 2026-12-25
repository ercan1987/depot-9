from burg import *
# „Gruftrutscher“ – schleppender Grufthop: tiefer Bass, Chor, Spieluhr, c-Moll, 94 BPM
s=Song(94,48); q=s.bar/16; g=rr_(s,q); Cm,Ab,Fm,G7,Es,Bb,Dd=(36,(60,63,67)),(44,(60,63,68)),(41,(60,65,68)),(43,(59,62,65)),(39,(58,63,67)),(46,(58,62,65)),(38,(60,65,68))
V=[Cm,Cm,Ab,G7,Cm,Fm,Dd,G7]; C=[Cm,Bb,Ab,G7,Fm,Cm,Ab,G7]
HH={'k':'x..x......x..x..','s':'....x.......x...','h':'x.xxx.xxx.xxxxxx'}; H2={'k':'x..x..x...x.....','s':'....x..x....x...','h':'x.x.x.x.x.x.x.x.','O':'..............x.'}; PC={'k':'x..x..x.x.x..x..','s':'....x.......x..x','O':'x...x...x...x...'}; F1={'s':'....x..xx.xxxxxx','k':'x...x...x...x...'}
M=[[(0,84,2),(2,87,2),(4,86,2),(6,84,2),(8,79,6)],[(0,84,2),(2,87,2),(4,91,4),(8,90,8)],[(0,92,2),(2,91,2),(4,87,2),(6,84,2),(8,80,6)],[(0,83,4),(4,86,4),(8,79,8)],[(0,84,2),(2,87,2),(4,86,2),(6,84,2),(8,79,6)],[(0,89,4),(4,87,2),(6,86,2),(8,84,8)],[(0,86,2),(2,89,2),(4,92,4),(8,89,8)],[(0,91,4),(4,89,4),(8,83,8)]]
T=[[(0,72,6),(6,75,2),(8,79,8)],[(0,77,6),(6,74,2),(8,70,8)],[(0,75,6),(6,72,2),(8,68,8)],[(0,71,8),(8,74,8)],[(0,80,6),(6,77,2),(8,72,8)],[(0,79,12),(12,75,4)],[(0,75,4),(4,77,4),(8,80,8)],[(0,79,8),(8,83,8)]]
def rs(b,r,p=((0,3),(3,3),(6,2),(10,3),(13,3))): [s.add('rs',s.t(b,i),reese(r if r<42 else r-12,l*q*.95,1.)) for i,l in p]; s.bs(s.t(b),r if r<42 else r-12,q*5,1.,rr=b)
sp=lambda b,v=1.:lm(s,b,M[b%8],lambda m,l,v:bell(m-12,max(l,.7),v),'sp',q,v)
for b in range(4): sp(b); s.add('gk',s.t(b),glocke(36,4.5,.9)) if b%2==0 else None; b==3 and beat(s,b,F1,.7)
for b in range(4,20): c=V[(b-4)%8]; rs(b,c[0]); beat(s,b,F1 if b in(11,19) else HH); (b-4)%8<8 and b<12 and sp(b-4,.7); s.add('chor',s.t(b),chor([c[1][0]-12,c[1][1]-12,c[1][2]-12],s.bar*.96,.9)); b>=12 and lm(s,b,T[(b-4)%8],lambda m,l,v:orgel(m,l,v),'or',q,.9); (b-4)%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x..x..x.x.x..x..'); rs(b,c[0]); beat(s,b,F1 if i==n-1 else PC); s.add('or',s.t(b),orgel([c[1][0]-12,*c[1]],s.bar*.95,1.)); lm(s,b,T[i%8],lead,'ld',q,1.,12); lm(s,b,T[i%8],lambda m,l,v:chor([m-12,m],l,v),'chor',q,.8); i%2==0 and hit(s,s.t(b),'c',1.)
cho(20,8)
for b in range(28,36): c=V[(b-28)%8]; sp(b-28,.9); rs(b,c[0],((0,5),(7,2),(10,5))); beat(s,b,F1 if b==35 else H2,.9); s.add('th',s.t(b),theremin([[(0,79,8),(8,80,8)],[(0,84,12),(12,83,4)],[(0,80,8),(8,75,8)],[(0,74,8),(8,71,8)]][b%4],q,.9))
cho(36,8)
for b in range(44,47): sp(b-44); b==44 and (s.add('gk',s.t(b),glocke(36,5.,1.)),hit(s,s.t(b),'c',.8),s.add('chor',s.t(b),chor([48,55,60],s.bar*2,.9)))
h=ir(3.,4600,.035,4); d=drums(s,.62); b=bass(s,2.6); G=guitars(s,'gl','gr',26,.30); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d*1.05+b*.6+w(N('rs'),.0)*.34+G+delay(rev(w(N('sp',300),.013)*.24,h,.5),q*3,.38,4,.3)+rev(w(N('chor',110),.021)*.22,h,.45)+rev(w(N('or',160),.016)*.19,h,.4)+delay(rev(w(N('ld',220),.014)*.19,h,.3),q*3,.3,3,.2)+rev(w(N('th'),.018)*.15,h,.5)+rev(w(N('gk'),.02)*.18,h,.5),'schloss_2.ogg',47*s.bar)
