from synth import *
# „Neonregen“ – Synthwave-Rock, f-Moll, 122 BPM
s=Song(122,64); q=s.bar/16; Fm,Db,Ab,Eb,Bbm,C=((41,(65,68,72)),(37,(65,68,73)),(44,(63,68,72)),(39,(63,67,70)),(46,(65,70,73)),(36,(64,67,72)))
V=[Fm,Fm,Db,Eb]; H=[Db,Eb,Fm,Ab,Db,Eb,Fm,C]; B=[Bbm,Db,Fm,C]; kt=[]
def ba(b,c,br=1.,pat='xxxxxxxxxxxxxxxx'):
    r=c[0]
    for i,p in enumerate(pat):
        if p!='.': m=r+(12 if i%4==2 else 0); s.add('syb',s.t(b,i),bassy(m,q*.92,1. if i%4==0 else .8,br))
def dru(b,k,sn,h='x.x.x.x.x.x.x.x.',v=1.):
    for i,p in enumerate(k):
        if p=='x': s.add('k8',s.t(b,i),kick8()); hit(s,s.t(b,i),'k',.85); kt.append(s.t(b,i))
    beat(s,b,{'s':sn,'h':h},v)
    for i,p in enumerate(sn):
        if p in'xo': s.add('clp',s.t(b,i),clap(1. if p=='x' else .5))
def arp(b,c,o=0,v=.8,pt=(0,1,2,3,2,1,2,3,0,1,2,3,2,3,1,2)):
    n=list(c[1])+[c[1][0]+12]
    for i,p in enumerate(pt): s.add('arp',s.t(b,i),pluck(n[p]+o,q*.9,v*(1 if i%4==0 else .72)))
def pw(b,r,v=1.):
    for k,det in(('gl',-4),('gr',5)): s.gt(k,s.t(b),[r,r+7,r+12],s.bar*.96,v,rr=b,det=det)
def pwc(b,r):
    for k,det in(('gl',-4),('gr',5)):
        for i in(0,3,6,8,11,14): s.gt(k,s.t(b,i),[r,r+7,r+12],q*(2.6 if i not in(14,) else 1.8),1. if i in(0,8) else .85,rr=b+i,det=det)
M=[[(0,77,3),(3,80,3),(6,84,4),(10,82,2),(12,80,4)],[(0,79,3),(3,82,3),(6,87,4),(10,84,2),(12,82,4)],[(0,80,6),(6,79,2),(8,77,4),(12,72,4)],[(0,75,6),(6,77,2),(8,80,8)],[(0,77,3),(3,80,3),(6,84,4),(10,85,2),(12,84,4)],[(0,82,3),(3,84,3),(6,87,6),(12,89,4)],[(0,84,10),(10,82,2),(12,80,4)],[(0,79,8),(8,76,4),(12,79,4)]]
M2=[[(0,72,2),(4,72,1),(6,75,2),(10,72,4)],[(2,72,2),(6,70,2),(8,68,6)],[(0,73,2),(4,73,1),(6,77,2),(10,73,4)],[(2,75,2),(6,74,1),(8,70,3),(12,67,3)]]
def mel(b,L,o=0,v=1.,k='saw'): [s.add('ld',s.t(b,i),lead(m+o,l*q*.95,v,k)) for i,m,l in L]
def pads(b,c,v=1.): s.add('pad',s.t(b),pad(c[1],s.bar*.98,v),1.,True)
A1,A2='x.......x.x.....','....x.......x...'; K2='x.....x...x.....'; FIL='....x...x.x.xxxx'
for b in range(4): arp(b,V[b%4],0,.9); pads(b,V[b%4],.8); (b>=2) and ba(b,V[b%4],.35); b==3 and [s.add('tm',s.t(b,8+i),etom(57-i*2,.9)) for i in range(0,8,2)]
for b in range(4,20):
    c=V[b%4]; ba(b,c); dru(b,A1,FIL if b in(11,19) else A2); arp(b,c,0,.6 if b<12 else .75); pads(b,c,.6); b>=12 and mel(b,M2[b%4],0,.8,'pu'); b%8==4 and hit(s,s.t(b),'c',.8)
for b in range(20,36):
    c=H[(b-20)%8]; ba(b,c); dru(b,'x...x...x...x...' if b<28 else K2+'',FIL if b in(27,35) else A2); pw(b,c[0]+(12 if c[0]<40 else 0),.9) if b<28 else pwc(b,c[0]+(12 if c[0]<40 else 0)); mel(b,M[(b-20)%8]); pads(b,c,.8); b%4==0 and hit(s,s.t(b),'c',1.)
for b in range(36,44):
    c=B[(b-36)%4]; pads(b,c,1.1); arp(b,c,12,.7,(0,2,1,3,0,2,1,3,0,2,1,3,0,2,1,3)); ba(b,c,.5,'x.....x...x.....'); b>=40 and dru(b,'x.........x.....','........x.......' if b<43 else FIL,'x...x...x...x...',.9); [s.add('tm',s.t(b,i),etom(m,.8)) for i,m in((10,52),(12,50),(14,45))] if b%2 else None
    [s.add('bl',s.t(b,i*4),bell(c[1][i%3]+24,.9,.7)) for i in range(4)]
for b in range(44,48): c=V[b%4]; ba(b,c); dru(b,A1,FIL if b==47 else A2); arp(b,c); pads(b,c,.6); mel(b,M2[b%4],0,.8,'pu')
for b in range(48,64):
    c=H[(b-48)%8]; ba(b,c); dru(b,'x...x...x...x...',FIL if b in(55,63) else A2); pwc(b,c[0]+(12 if c[0]<40 else 0)); mel(b,M[(b-48)%8]); b>=56 and mel(b,M[(b-48)%8],-12,.5); pads(b,c,.8); arp(b,c,12,.45); b%4==0 and hit(s,s.t(b),'c',1.)
d=drums(s,.35)*.8; g=guitars(s,'gl','gr',22,.30); du=duckr(s,kt); st2=lambda x:np.stack([x,x],1); w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1)
m=d+st2(nz_(s.tr['k8']))*.42+w(nz_(s.tr['clp']),.007)*.16+gate(nz_(s.tr['clp']))*.55+g*du+st2(np.tanh(hp(nz_(s.tr['syb']),36)*1.6))*.36*du+delay(w(nz_(hp(s.tr['arp'],250)),.013)*.15,q*3)*du+nz_(hp(s.tr['pad'],180))*.17*du+rev(delay(nz_(hp(s.tr['ld'],220))*.23,q*3,.35,4,.25),ir(1.3,6000,.02,4),.16)+rev(nz_(s.tr['bl'])*.10,ir(2.,7000,.02,5),.4)+rev(nz_(s.tr['tm'])*.26,ir(.9,5000,.01,6),.35)
master(m,'mall_1.ogg',64*s.bar)
