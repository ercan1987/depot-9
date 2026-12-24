import sys; sys.path.insert(0,'/home/claude/studio/audio')
from film import *
from synth import *
# „Lawinchen“ – Big Beat mit Funkgitarre und Bläsern, die Lawine rollt an, g-Moll, 132 BPM
s=Song(132,60); q=s.bar/16; g=rr_(s,q); Gm,Eb,Bb,F_,Cm,D7=(43,(62,67,70)),(39,(63,67,70)),(46,(62,65,70)),(41,(60,65,69)),(36,(63,67,72)),(38,(62,66,72)); V=[Gm,Gm,Gm,F_,Gm,Gm,Eb,D7]; C=[Gm,Eb,Bb,F_,Gm,Eb,Cm,D7]; kt=[]
BB={'k':'x..x..x...x..x..','s':'....x..o.o..x...','h':'x.x.x.x.x.x.x.x.','O':'..x...x...x...x.'}; B2={'k':'x.x...x.x.x...x.','s':'....x..o....x.oo','h':'xxxxxxxxxxxxxxxx'}; FI={'k':'x..x..x..x..x...','s':'x..x..x.x.x.xxxx'}
WK=[[(0,43,2),(3,43,1),(4,46,2),(6,43,1),(7,48,2),(10,49,1),(11,48,1),(12,46,2),(14,41,2)],[(0,43,2),(3,43,1),(4,46,2),(6,43,1),(7,53,2),(10,50,2),(12,48,1),(13,46,1),(14,41,2)]]
def ac(b,c,v=1.,br=1.):
    o=c[0]-43
    for i,m,l in WK[b%2]: s.add('sb',s.t(b,i),bassy(m+o-(12 if m+o>=48 else 0),l*q*.9,v,br))
wah=lambda b,c,v=1.:[s.add('wah',s.t(b,i),nylon(m,q*.9,v*a)) for i,a in((2,.8),(3,.5),(5,1.),(8,.6),(10,.9),(11,.6),(13,1.)) for m in c[1]]
SP=[[(0,79,2),(3,79,1),(4,82,2),(7,86,5)],[(0,84,2),(2,82,2),(4,79,8)],[(0,79,2),(3,79,1),(4,82,2),(7,89,5)],[(0,86,2),(2,84,2),(4,81,8)],[(0,79,2),(3,79,1),(4,82,2),(7,86,5)],[(0,91,3),(3,89,3),(6,86,8)],[(0,87,3),(3,86,3),(6,82,4),(12,79,4)],[(0,78,4),(4,81,4),(8,84,8)]]
ST=[[(0,2),(3,3)],[(8,1),(10,1),(12,3)]]
sta=lambda b,c,v=1.:[s.add('br',s.t(b,i),blech(m+o,l*q*.9,v*.6)) for i,l in ST[b%2] for m,o in zip(c[1],(12,12,0))]
def dru(b,p,v=1.): beat(s,b,p,v); [kt.append(s.t(b,i)) for i,c in enumerate(p.get('k','')) if c=='x']
rum=lambda b,v:s.add('rum',s.t(b),lp(np.random.default_rng(b).normal(0,1,int(s.bar*SR)),140,2)*v)
for b in range(8): c=V[b]; ac(b,c,.9,.25+.10*b); rum(b,.2+.1*b); b>=2 and wah(b,c,.7); b>=4 and dru(b,BB if b<7 else FI,.7+.05*b); b%4==0 and s.add('bel',s.t(b),bell(67,2.4,.8))
for b in range(8,24): c=V[b%8]; ac(b,c,1.,.9); wah(b,c); dru(b,FI if b in(15,23) else BB); b>=16 and lm(s,b,SP[b%8],blech,'br',q,1.,-12); b<16 and sta(b,c,.8); b%8==0 and hit(s,s.t(b),'c',.9)
def cho(b0,n):
    for i in range(n): b=b0+i; c=C[i%8]; dru(b,FI if i%8==7 else B2); ac(b,c,1.,1.6); g(b,c[0],'x..x..x...x..xxx'); lm(s,b,SP[i%8],blech,'br',q,1.); lm(s,b,SP[i%8],lead,'ld',q,.6); i%2==0 and hit(s,s.t(b),'c',1.); i%4==0 and s.add('chor',s.t(b),chor([c[1][0]-12,c[1][1]-12],q*5,1.))
cho(24,8)
for b in range(32,40):   # Aufbau: das Grollen kommt näher
    c=V[b%8]; k=(b-32)/7; rum(b,.4+.9*k); ac(b,c,.7,.3+1.3*k); s.add('pd',s.t(b),pad(c[1],s.bar,.8,500+400*(b-32)),1.,True); dru(b,{'k':'x...............','r':'x...x...x...x...'} if b<36 else {'k':'x...x...x...x...','s':'x...x...x...x...'} if b<38 else {'k':'x.x.x.x.x.x.x.x.','s':'x.x.x.x.xxxxxxxx'},.7+.04*(b-32)); lm(s,b,SP[b%8],pfiff,'pf',q,.9,-0)
cho(40,8)
for b in range(48,52): c=V[b%8]; ac(b,c,1.,1.); wah(b,c); dru(b,BB if b<51 else FI); sta(b,c)
cho(52,8)
h=ir(1.5,6500,.016,4); K=duckr(s,kt,.4,.13); z=s.tr; N=lambda k,p=0:nz_(hp(z[k],p)) if p else nz_(z[k]); d=drums(s,.5); G=guitars(s,'gl','gr',30,.30)
master(d*1.1+np.tanh(w(N('sb'),0.)*2.)*.36*K+G+rev(w(N('wah',220),.008)*.19,h,.14)+rev(w(N('br',150),.012)*.24,h,.24)+delay(rev(w(N('ld',250),.014)*.12,h,.2),q*3,.3,3,.2)+w(N('rum'),.02)*.20+z['pd']/np.abs(z['pd']).max()*.15*K+rev(w(N('pf'),.017)*.18,h,.45)+rev(w(N('chor',140),.02)*.14,h,.3)+rev(w(N('bel'))*.09,h,.5),'ski_3.ogg',60*s.bar)
