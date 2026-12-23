from luft import *
# „Turbulenzen“ – Drum and Bass mit Gitarrenwand, e-Moll, 174 BPM
s=Song(174,80); q=s.bar/16; g=rr_(s,q); E_,C_,D_,B_,G_,A_=((40,(64,67,71)),(36,(64,67,72)),(38,(66,69,74)),(35,(63,66,71)),(43,(62,67,71)),(45,(64,69,72)))
V=[E_,E_,C_,D_]; H=[E_,G_,D_,A_,E_,G_,C_,B_]; kt=[]
AM=[{'k':'x.x.......xx....','s':'....x..o.o..x..o','h':'x.x.x.x.x.x.x.x.'},{'k':'x.x.......x.....','s':'....x..o.o....x.','h':'x.x.x.x.x.x.x.x.'},{'k':'x.x.......xx....','s':'....x..o.o..x..o','r':'x.x.x.x.x.x.x.x.'},{'k':'..x.x.....x..x..','s':'x..o.o..x..o.oxx','O':'x.......x.......'}]
def dru(b,v=1.,fill=False):
    p=AM[b%4] if not fill else {'s':'x.xox.xox.xoxxxx','k':'x..x..x..x..x...'}; beat(s,b,p,v); [kt.append(s.t(b,i)) for i,c in enumerate(p['k']) if c=='x']
RP=[[(0,0,3),(3,0,2),(6,12,2),(8,0,4),(13,3,3)],[(0,0,6),(7,7,2),(10,5,3),(13,3,3)]]
def rs(b,c,v=1.): [s.add('ree',s.t(b,i),reese(c[0]+o,l*q*.95,v)) for i,o,l in RP[b%2]]; s.add('sub',s.t(b),sub(c[0]-(0 if c[0]<40 else 12),s.bar*.95,v))
ar=lambda b,c,v=.8,o=12:[s.add('arp',s.t(b,i),pluck((list(c[1])+[c[1][0]+12])[p]+o,q*.9,v*(1 if i%3==0 else .65))) for i,p in enumerate((0,2,1,3,2,1,0,2,3,1,2,0,3,2,1,2))]
T=[[(0,83,6),(6,79,4),(10,76,6)],[(0,79,4),(4,81,4),(8,83,8)],[(0,81,6),(6,78,4),(10,74,6)],[(0,76,4),(4,81,4),(8,84,8)],[(0,83,6),(6,88,4),(10,86,6)],[(0,83,8),(8,79,8)],[(0,79,4),(4,76,4),(8,72,8)],[(0,75,8),(8,78,8)]]
for b in range(8): c=V[b//2%4]; ar(b,c,.7+.03*b); s.add('pd',s.t(b),pad(c[1],s.bar,.9,900+220*b),1.,True) if b%1==0 else 0; b>=4 and beat(s,b,{'h':'x.x.x.x.x.x.x.x.','s':'................' if b<7 else 'x.x.x.xxxxxxxxxx'},.8)
for b in range(8,24): c=V[b//2%4]; dru(b,1.,b in(15,23)); rs(b,c); b>=16 and ar(b,c,.6); b%8==0 and hit(s,s.t(b),'c',1.); b>=16 and g(b,c[0],'x.......o.o.x...')
def cho(b0,n):
    for i in range(n): b=b0+i; c=H[i%8]; dru(b,1.,i==n-1); g(b,c[0],'x.xoo.x.oox.x.oo'); s.add('sub',s.t(b),sub(c[0]-(0 if c[0]<40 else 12),s.bar*.95)); [s.bs(s.t(b,k*2),c[0]-12 if c[0]>=42 else c[0],q*1.8,.9,rr=b+k) for k in range(8)]; lm(s,b,T[i%8],lead,'ld',q,1.); s.add('pd',s.t(b),pad(c[1],s.bar,.8,3000),1.,True); i%2==0 and hit(s,s.t(b),'c',1.)
cho(24,16)
HT={'k':'x.....x...x.....','s':'........x.......','C':'x...x...x...x...'}
for b in range(40,56):   # Halbtakt: schwerer Teil
    c=[E_,E_,G_,D_,E_,E_,C_,B_][(b-40)%8]; g(b,c[0],'x..x..xoooox..xo'); [s.bs(s.t(b,i),c[0]-12 if c[0]>=42 else c[0],q*l,1.,rr=b+i) for i,l in((0,3),(3,3),(6,4),(11,3),(14,2))]; beat(s,b,HT if b%8<7 else {'s':'x..x..x.x.xxxxxx','k':'x..x..x...x...x.','c':'x...............'}); b>=48 and lm(s,b,T[(b-48)%8],lead,'ld',q,.8,-12); b%4==0 and s.add('ree',s.t(b),reese(c[0],s.bar*.9,.7))
for b in range(56,64): c=V[b//2%4]; dru(b,.9,b==63); rs(b,c); ar(b,c,.7); lm(s,b,T[b%8],floete,'fl',q,.8)
cho(64,16)
D=duckr(s,kt,.5,.13); h=ir(1.4,6500,.02,4); d=drums(s,.45); b=bass(s,3.); G=guitars(s,'gl','gr',32,.38); m2=lambda k:s.tr[k]
master(d+b*.7+G+w(nz_(hp(m2('ree'),85)))*.25*D+np.stack([nz_(m2('sub'))]*2,1)*.13*D+delay(w(nz_(hp(m2('arp'),300)))*.15,q*3,.45,5,.4)+m2('pd')/np.abs(m2('pd')).max()*.16*D+delay(rev(w(nz_(hp(m2('ld'),250)),.014)*.22,h,.25),q*4,.3,3,.25)+rev(w(nz_(m2('fl')),.016)*.17,h,.4),'flug_2.ogg',80*s.bar)
