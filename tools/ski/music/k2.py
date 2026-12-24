import sys; sys.path.insert(0,'/home/claude/studio/audio')
from film import *
from synth import *
# „Nordlicht“ – flüssiger Drum'n'Bass unter dem Polarhimmel, e-Moll, 172 BPM
s=Song(172,72); q=s.bar/16; Em,C_,G_,D_,Am,Bm=(40,(64,67,71,78)),(36,(64,67,71,74)),(43,(62,67,71,74)),(38,(62,66,69,76)),(45,(64,69,72,76)),(47,(62,66,71,74)); V=[Em,Em,C_,C_,G_,G_,D_,D_]; C=[C_,G_,D_,Em,C_,G_,Am,Bm]; kt=[]
BR={'k':'x.........x.....','s':'....x..o.o..x..o','h':'x.x.x.x.x.x.x.x.'}; B2={'k':'x..x......x.....','s':'....x..o.o..x.o.','h':'x.x.x.x.x.x.xxx.'}; FI={'k':'x..x..x...x.x...','s':'....x.xx.xx.xxxx','h':'x.x.x.x.x.x.x.x.'}
def dru(b,p=None,v=1.): p=p or (BR if b%2==0 else B2); beat(s,b,p,v); [kt.append(s.t(b,i)) for i,c in enumerate(p['k']) if c=='x']
arp=lambda b,c,o=12,v=.8:[s.add('arp',s.t(b,i),pluck(c[1][p]+o,q*1.7,v*(1 if i%3==0 else .65))) for i,p in enumerate((0,2,3,1,2,3,0,2,3,1,2,3,0,3,2,1))]
re_=lambda b,c,v=1.:[s.add('re',s.t(b,i),reese((c[0]-12 if c[0]>=42 else c[0])+o,l*q*.95,v)) for i,l,o in ((0,6,0),(6,3,12),(10,6,0))]
M=[[(0,83,8),(8,86,4),(12,88,4)],[(0,90,12),(12,88,4)],[(0,91,8),(8,88,4),(12,86,4)],[(0,83,14)],[(0,86,8),(8,83,4),(12,79,4)],[(0,81,12),(12,83,4)],[(0,81,8),(8,78,4),(12,74,4)],[(0,78,14)]]
T=[[(0,88,6),(6,91,6),(12,95,4)],[(0,93,10),(12,91,4)],[(0,90,6),(6,86,6),(12,81,4)],[(0,83,14)],[(0,88,6),(6,91,6),(12,98,4)],[(0,95,10),(12,91,4)],[(0,93,6),(6,91,6),(12,88,4)],[(0,90,6),(6,87,10)]]
ld=lambda b,L,v=1.,o=0:[s.add('ld',s.t(b,i),lead(m+o,l*q*.96,v,'saw')) for i,m,l in L]
pa=lambda b,c,v,f:s.add('pd',s.t(b),pad(c[1][:3],s.bar,v,f),1.,True)
for b in range(12): c=V[b%8]; pa(b,c,1.,600+180*b); s.add('bel',s.t(b),bell(c[1][2]+12,2.6,.8)); lm(s,b,M[b%8],floete,'fl',q,1.,-12); b>=4 and arp(b,c,12,.3+.05*b); b>=8 and beat(s,b,{'h':'x.x.x.x.x.x.x.x.','s':'................' if b<11 else 'x...x...x.x.xxxx'},.7)
for b in range(12,28): c=V[(b-12)%8]; dru(b,FI if b in(19,27) else None); re_(b,c); pa(b,c,.7,1900); arp(b,c,12 if b<20 else 0,.6); b>=20 and lm(s,b,M[(b-12)%8],floete,'fl',q,1.); (b-12)%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; dru(b,FI if i%8==7 else None); re_(b,c,1.1); pa(b,c,1.,3400); arp(b,c,12,.5); ld(b,T[i%8],1.,-12); lm(s,b,T[i%8],floete,'fl',q,.7,-12); i%4==0 and hit(s,s.t(b),'c',1.); i%2==0 and s.add('chor',s.t(b),chor([c[1][0]-12,c[1][2]-12],s.bar*1.8,.8))
cho(28,16)
for b in range(44,52): c=V[b-44]; pa(b,c,1.1,700+200*(b-44)); s.add('bel',s.t(b),bell(c[1][3]+12,2.8,1.)); s.add('nyl',s.t(b),nylon(c[1][0]-12,s.bar,.9)); [s.add('nyl',s.t(b,i),nylon(m,q*5,.8)) for i,m in((3,c[1][1]),(6,c[1][2]),(10,c[1][3]),(12,c[1][1]))]; lm(s,b,M[b-44],pfiff,'pf',q,1.,-12); b>=48 and beat(s,b,{'k':'x...............','r':'x...x...x...x...'} if b<51 else FI,.7)
for b in range(52,56): c=V[(b-52)*2]; dru(b); re_(b,c); arp(b,c,12,.7); pa(b,c,.9,2600); b==52 and hit(s,s.t(b),'c',1.)
cho(56,16)
h=ir(3.,7500,.02,5); K=duckr(s,kt,.45,.14); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k]); d=drums(s,.5)
master(d*1.05+np.tanh(w(N('re'),0.)*1.7)*.40*K+delay(rev(w(N('arp',300),.012)*.15,h,.3),q*3,.42,5,.36)*K+z['pd']/np.abs(z['pd']).max()*.26*K+delay(rev(w(N('ld',240),.013)*.20,h,.3),q*6,.35,4,.28)+rev(w(N('fl'),.016)*.17,h,.5)+rev(w(N('pf'),.017)*.18,h,.5)+rev(w(N('bel'))*.11,h,.55)+rev(w(N('nyl',100),.01)*.26,h,.35)+rev(w(N('chor',140),.02)*.13,h,.45),'ski_2.ogg',72*s.bar)
