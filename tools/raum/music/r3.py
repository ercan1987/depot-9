from welt import *
# „Glibbertanz“ – schräger Surf-Boogie mit singender Säge, Orgelstichen und Handclaps, g-Moll, 152 BPM
s=Song(152,72); q=s.bar/16; g=rr_(s,q); Gm,Cm,D7,Eb,F_=(43,(58,62,67)),(36,(60,63,67)),(38,(60,62,66)),(39,(58,63,67)),(41,(57,60,65))
V=[Gm,Gm,Cm,Gm,Eb,Cm,D7,D7]; C=[Gm,F_,Eb,D7,Gm,F_,Eb,D7]
SU={'k':'x.....x.x.....x.','s':'....x..x....x...','h':'x.x.x.x.x.x.x.x.'}; TW={'k':'x...x...x...x...','s':'....x.......x.x.','T':'..............xx'}; PC={'k':'x.....x.x.x...x.','s':'....x.......x...','O':'x...x...x...x...'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
bo=lambda b,r,v=1.:[s.bs(s.t(b,i),(r-12 if r>=42 else r)+o,q*1.8,v,rr=b+i) for i,o in((0,0),(2,0),(4,3),(6,4),(8,7),(10,9),(12,7),(14,4))]
stich=lambda b,c,v=1.:[s.add('or',s.t(b,i),flae(tuple(m+12 for m in c[1]),q*1.2,v)) for i in(2,6,10,14)]
tw=lambda b,L,v=1.,o=0:[s.add('tw',s.t(b,i),twang(m+o,l*q*1.15,v,7.5)) for i,m,l in L]
RI=[[(0,55,2),(2,58,2),(4,62,3),(7,61,1),(8,62,4),(12,58,4)],[(0,55,2),(2,58,2),(4,62,3),(7,61,1),(8,67,8)],[(0,60,2),(2,63,2),(4,67,3),(7,66,1),(8,67,4),(12,63,4)],[(0,62,3),(3,58,3),(6,55,10)],[(0,63,3),(3,67,3),(6,70,4),(10,67,2),(12,63,4)],[(0,60,3),(3,63,3),(6,67,10)],[(0,62,2),(2,66,2),(4,69,4),(8,72,4),(12,69,4)],[(0,66,4),(4,69,4),(8,62,8)]]
M=[[(0,79,8),(8,82,8)],[(0,86,12),(12,84,4)],[(0,84,8),(8,79,8)],[(0,82,14)],[(0,87,8),(8,86,8)],[(0,84,8),(8,87,8)],[(0,86,8),(8,81,8)],[(0,78,14)]]
T=[[(0,79,4),(4,79,2),(6,82,2),(8,86,8)],[(0,84,4),(4,81,4),(8,77,8)],[(0,79,4),(4,82,4),(8,87,8)],[(0,86,6),(6,84,2),(8,81,8)],[(0,91,8),(8,86,8)],[(0,89,8),(8,84,8)],[(0,87,8),(8,82,8)],[(0,81,4),(4,84,4),(8,90,8)]]
for b in range(8): tw(b,RI[b]); stich(b,V[b],.6); b>=2 and beat(s,b,TW if b<7 else F1,.7); b>=4 and bo(b,V[b][0],.8)
for b in range(8,24): c=V[b%8]; tw(b,RI[b%8],.9); bo(b,c[0]); stich(b,c); beat(s,b,F1 if b in(15,23) else SU); b>=16 and s.add('th',s.t(b),theremin(M[b%8],q,1.)); b%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x..x..x.x..x..x.'); bo(b,c[0],1.1); stich(b,c,.8); beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.1); s.add('th',s.t(b),theremin(T[i%8],q,.6)); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
for b in range(40,48): c=V[b%8]; s.add('fl',s.t(b),flae((c[0]+12,*c[1]),s.bar,1.)); s.add('th',s.t(b),theremin(M[b%8],q,1.2)); [s.add('bu',s.t(b,i),bup(m,.08)) for i,m in((0,79),(3,82),(6,86),(8,79),(11,82),(14,87))]; b>=44 and beat(s,b,{'k':'x...x...x...x...','h':'..x...x...x...x.'} if b<47 else F1,.8)
for b in range(48,56): c=V[b%8]; g(b,c[0],'x..x..x.x..x..x.'); tw(b,RI[b%8],1.,12); bo(b,c[0]); beat(s,b,F1 if b==55 else SU); b%4==0 and hit(s,s.t(b),'c',1.)
cho(56,16)
h=ir(2.2,5200,.025,4); d=drums(s,.6); b=bass(s,2.6); G=guitars(s,'gl','gr',22,.28); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.9+G+delay(rev(w(nn('tw',80),.013)*.32,h,.34),q*3,.25,3,.18)+rev(w(nn('th',200),.016)*.22,h,.45)+rev(w(nn('or',250),.010)*.15,h,.25)+rev(w(nn('ld',150),.013)*.22,h,.3)+rev(w(nn('fl',160),.019)*.18,h,.45)+delay(rev(w(nn('bu',300),.012)*.10,h,.4),q*3,.35,4,.3),'raum_3.ogg',72*s.bar)
