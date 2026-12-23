from see import *
# „Leinen los“ – Dub-Rock, g-Moll, 96 BPM: Orgel auf der Zwei-und, schwerer Bass, im Refrain Wände aus Gitarren
s=Song(96,44); q=s.bar/16; g=rr_(s,q); Gm,Eb,Bb,F_,Cm,D_=((43,(62,67,70)),(39,(63,67,70)),(46,(62,65,70)),(41,(60,65,69)),(48,(63,67,72)),(38,(62,66,69)))
BL={0:[(0,0,3),(3,0,2),(6,7,2),(8,10,3),(12,7,2),(14,5,2)],1:[(2,0,2),(5,0,2),(8,7,3),(11,5,1),(12,3,2),(14,0,2)]}
bas=lambda b,r,v=1.:[s.bs(s.t(b,i),(r-12 if r>=41 else r)+o,l*q*.95,v,rr=b+i) for i,o,l in BL[b%2]]
sk=lambda b,c,v=1.:[s.add('org',s.t(b,i),org(m,q*1.1,'p',v*.5)) for i in(4,6,12,14) for m in c[1]]
RD={'k':'........x.......','x':'........x.......','h':'x.o.x.o.x.o.x.oo'}; R2={'k':'x.......x.......','x':'....x.......x...','h':'x.oox.oox.oox.oo','t':'..............x.'}; HR={'k':'x..x..x...x.....','s':'....x.......x...','O':'x...x...x...x...'}; HV={'k':'x.x...x.x.x.....','s':'....x.......x..x','r':'x...x...x...x...'}; FI={'s':'x.oox.oxx.xxxxxx','k':'x...x...x...x...'}
V=[Gm,Gm,Eb,F_]; C=[Gm,Bb,Eb,F_]
ML=[[(0,74,3),(3,70,1),(4,67,4),(10,70,2),(12,72,4)],[(0,70,6),(8,67,2),(10,65,2),(12,67,4)],[(0,75,3),(3,74,1),(4,70,4),(10,67,2),(12,70,4)],[(0,72,6),(8,69,2),(10,70,2),(12,72,4)]]
T=[[(0,79,6),(6,77,2),(8,74,8)],[(0,77,6),(6,74,2),(8,70,8)],[(0,75,4),(4,77,4),(8,79,8)],[(0,77,8),(8,81,8)]]
def ml(b,L,f,k,v=1.,o=0): [s.add(k,s.t(b,i),f(m+o,l*q*.95,v)) for i,m,l in L]
for b in range(4): bas(b,V[b][0]); beat(s,b,RD if b<3 else {**RD,'s':'............xxxx'}); b>=2 and sk(b,V[b])
for b in range(4,12): c=V[b%4]; bas(b,c[0]); beat(s,b,R2 if b<11 else FI); sk(b,c); ml(b,ML[b%4],akk,'mel',1.); b==4 and hit(s,s.t(b),'c',.8)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%4]; g(b,c[0],'x.x.x...x.x.xxxx' if i%4==3 else 'x.....x.x.....x.'); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=41 else c[0],q*1.9,1.,rr=b+k) for k in range(8)]; beat(s,b,FI if i%8==7 else HR); s.add('chor',s.t(b),chor([c[0]+12,c[1][0],c[1][2]],s.bar*.9,.6)); ml(b,T[i%4],lambda m,l,v:chor([m-12,m],l,v),'chor',.9); ml(b,T[i%4],akk,'mel',.9); hit(s,s.t(b),'c',1.) if i%2==0 else None
cho(12,8)
for b in range(20,28): c=V[b%4]; bas(b,c[0]); beat(s,b,R2 if b<27 else FI); sk(b,c); ml(b,ML[b%4],fid if b<24 else akk,'mel',1.,0); b>=24 and ml(b,ML[b%4],fid,'mel',.6,12)
for b in range(28,32): c=[Cm,Gm,Cm,D_][b-28]; bas(b,c[0]); beat(s,b,HV if b<31 else FI); g(b,c[0],'x...............'); s.add('chor',s.t(b),chor([c[0]+12 if c[0]<46 else c[0],c[1][1]],s.bar*.95,.9))
cho(32,12)
w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1); d=drums(s,.6); b=bass(s,2.2); G=guitars(s,'gl','gr',30,.40); h=ir(1.3,5000,.02,4)
master(d+b*1.1+G+delay(w(nz_(hp(s.tr['org'],250)))*.17,q*3,.42,5,.45)+delay(rev(w(nz_(hp(s.tr['mel'],220)),.016)*.22,h,.2),q*3,.35,4,.3)+rev(w(nz_(hp(s.tr['chor'],150)),.021)*.26,h,.3),'hafen_4.ogg',44*s.bar)
