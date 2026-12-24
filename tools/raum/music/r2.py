from welt import *
# „Kernsummen“ – schwerer Halbtakt mit brummendem Bass, Funkpiepsen und Chor, d-Moll, 92 BPM (Doppeltakt-Refrain)
s=Song(92,48); q=s.bar/16; g=rr_(s,q); Dm,Bb,Gm,A7,C_=(38,(57,62,65)),(34,(58,62,65)),(43,(58,62,67)),(33,(57,61,64)),(36,(55,60,64))
V=[Dm,Dm,Bb,A7,Dm,Dm,Gm,A7]; C=[Dm,Bb,C_,Gm,Dm,Bb,Gm,A7]
HT={'k':'x.....x...x.....','s':'........x.......','h':'x.xxx.x.x.xxx.xx'}; HB={'k':'x..x..x...x..x..','s':'........x......x','h':'x.xxxxx.x.xxxxxx','O':'....x.......x...'}; PC={'k':'x.x...x.x.x...x.','s':'....x.......x...','O':'x.x.x.x.x.x.x.x.'}; F1={'s':'x.x.xxx.xxxxxxxx','k':'x...x...x...x...'}
rs=lambda b,r,L,v=1.:[s.add('re',s.t(b,i),reese((r if r<40 else r-12)+o,l*q*.95,v)) for i,o,l in L]
R1=[(0,0,5),(6,0,1),(7,3,1),(8,0,4),(13,-2,1),(14,0,2)]; R2=[(0,0,3),(3,0,3),(6,5,2),(8,3,4),(12,0,2),(14,-2,2)]
bp_=lambda b,L,v=.8:[s.add('bu',s.t(b,i),bup(m,.10,v)) for i,m in L]
M=[[(0,69,8),(8,74,8)],[(0,77,12),(12,76,4)],[(0,74,8),(8,70,8)],[(0,73,14)],[(0,69,8),(8,77,8)],[(0,81,12),(12,79,4)],[(0,77,8),(8,74,8)],[(0,76,8),(8,73,8)]]
T=[[(0,86,6),(6,84,2),(8,81,8)],[(0,82,6),(6,81,2),(8,77,8)],[(0,79,6),(6,81,2),(8,84,8)],[(0,82,8),(8,79,8)],[(0,86,6),(6,89,2),(8,86,8)],[(0,82,6),(6,86,2),(8,82,8)],[(0,79,8),(8,82,8)],[(0,81,8),(8,85,8)]]
for b in range(6): s.add('fl',s.t(b),flae((Dm[0]+12,*V[b][1]),s.bar,1.)); bp_(b,[(0,86),(3,86),(10,89)] if b%2 else [(4,81),(6,86)]); b>=2 and rs(b,V[b][0],[(0,0,14)],.7); b>=4 and beat(s,b,{'k':'x.......x.......'},.8)
for b in range(6,22): c=V[(b-6)%8]; rs(b,c[0],R2 if b%2 else R1); s.add('sub',s.t(b),sub(c[0]-(0 if c[0]<36 else 0),s.bar*.95,.8)); beat(s,b,F1 if b in(13,21) else (HT if b<14 else HB)); s.add('fl',s.t(b),flae(c[1],s.bar,.8)); bp_(b,[(2,86),(5,86)] if b%4==1 else [(11,89),(13,86)] if b%4==3 else [],.6); b>=14 and lm(s,b,M[(b-6)%8],lambda m,l,v:chor([m-12,m],l,v),'chor',q,.9); (b-6)%8==0 and hit(s,s.t(b),'c',1.)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; g(b,c[0],'x.x.xxx.x.x.xxx.'); rs(b,c[0],R1,.8); [s.bs(s.t(b,k),c[0] if c[0]<42 else c[0]-12,q*1.7,1.,rr=b+k) for k in range(0,16,2)]; beat(s,b,F1 if i==n-1 else PC); lm(s,b,T[i%8],lead,'ld',q,1.1); i%2==0 and hit(s,s.t(b),'c',1.)
cho(22,8)
for b in range(30,36): c=V[(b-30)%8]; s.add('fl',s.t(b),flae((c[0]+12,*c[1]),s.bar,1.2)); L=M[(b-30)%8]; s.add('th',s.t(b),theremin(L,q,1.)); rs(b,c[0],[(0,0,14)],.6); beat(s,b,{'k':'x.....x.........','h':'....x.......x...'} if b<35 else F1,.7)
cho(36,12)
h=ir(2.8,4800,.03,4); d=drums(s,.7); b=bass(s,2.6); G=guitars(s,'gl','gr',28,.30); z=s.tr; nn=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k])
master(d+b*.7+G+w(nn('re',38),.006)*.34+w(nn('sub'),.0)*.22+rev(w(nn('fl',160),.019)*.20,h,.5)+delay(rev(w(nn('bu',400),.011)*.10,h,.5),q*3,.45,5,.4)+rev(w(nn('chor',120),.02)*.20,h,.45)+delay(rev(w(nn('ld',150),.013)*.26,h,.32),q*3,.25,3,.18)+rev(w(nn('th',200),.016)*.20,h,.5),'raum_2.ogg',48*s.bar)
