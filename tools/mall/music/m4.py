from synth import *
# „Glasdach“ – weiter Halbtakt-Beat mit schwerem Refrain, h-Moll, 140 BPM (Halbzeit)
s=Song(140,64); q=s.bar/16; kt=[]
Bm,G_,D_,A_,Em,Fs=((35,(66,71,74)),(43,(67,71,74)),(38,(66,69,74)),(45,(64,69,73)),(40,(64,67,71)),(42,(66,70,73)))
V=[Bm,G_,D_,A_]; H=[G_,A_,Bm,D_,G_,A_,Bm,Fs]
def dru(b,k,sn,h,v=1.):
    for i,p in enumerate(k):
        if p=='x': hit(s,s.t(b,i),'k',.9); s.add('k8',s.t(b,i),kick8()); kt.append(s.t(b,i))
    beat(s,b,{'s':sn,'h':h},v); [s.add('clp',s.t(b,i),clap()) for i,p in enumerate(sn) if p=='x']
def pd(b,c,v=1.,hi=2200): s.add('pad',s.t(b),pad([c[1][0]-12]+list(c[1]),s.bar*.98,v,hi),1.,True)
def sub(b,c,pat=((0,6),(7,3),(10,5))): [s.add('syb',s.t(b,i),bassy(c[0]+(0 if c[0]<40 else 0),l*q*.95,1.,.45)) for i,l in pat]
def arp(b,c,o=12,v=.7,pt=(0,2,1,3,2,1,3,2)): n=list(c[1])+[c[1][0]+12]; [s.add('arp',s.t(b,i*2),pluck(n[p]+o,q*1.9,v)) for i,p in enumerate(pt)]
def ld(b,L,v=1.,o=0,k='saw'): [s.add('ld',s.t(b,i),lead(m+o,l*q*.96,v,k,.008)) for i,m,l in L]
def pw(b,r,pat): [s.gt(k,s.t(b,i),[r,r+7,r+12],l*q*.96,1.,pm=pm,rr=b+i,det=det) for k,det in(('gl',-5),('gr',5)) for i,l,pm in pat]
N=[[(0,78,6),(6,76,2),(8,74,8)],[(0,74,6),(6,73,2),(8,71,8)],[(0,69,6),(6,71,2),(8,74,4),(12,76,4)],[(0,73,8),(8,69,8)]]
M=[[(0,83,8),(8,81,4),(12,79,4)],[(0,81,8),(8,85,4),(12,81,4)],[(0,86,10),(10,85,2),(12,83,4)],[(0,81,12),(12,78,4)],[(0,83,8),(8,86,4),(12,83,4)],[(0,85,8),(8,88,4),(12,85,4)],[(0,90,10),(10,88,2),(12,86,4)],[(0,85,8),(8,82,8)]]
K=['x.........x.....','x..x......x...x.']; SN='........x.......'; HH='x.o.x.o.x.o.x.oo'; FL='........x.x.xxxx'
for b in range(4): arp(b,V[b],12,.9); pd(b,V[b],.9,1500); [s.add('bl',s.t(b,i),bell(V[b][1][j]+12,1.4,.9)) for j,i in((0,0),(2,6))]
for b in range(4,20): c=V[b%4]; pd(b,c,.7); sub(b,c); dru(b,K[b%2],FL if b in(11,19) else SN,HH); arp(b,c,12,.6); b>=12 and ld(b,N[b%4],.8,0,'pu'); b%8==4 and hit(s,s.t(b),'z',.7)
def chor(b0,n,full):
    for i in range(n):
        b=b0+i; c=H[i%8]; r=c[0] if c[0]>=38 else c[0]+12; pd(b,c,.9,3200); sub(b,c,((0,16),)); pw(b,r,((0,6,False),(6,2,True),(8,5,False),(13,1,True),(14,2,False)) if i%2==0 else ((0,6,False),(6,2,True),(8,4,False),(12,4,False))); s.bs(s.t(b),r-12 if r>=45 else r,s.bar*.95,1.)
        dru(b,'x.....x...x.....' if i%2==0 else 'x..x..x.....x.x.',FL if i==n-1 else SN,'x...x...x...x...'); ld(b,M[i%8]); full and (ld(b,M[i%8],.45,-12),arp(b,c,12,.6)); i%2==0 and hit(s,s.t(b),'c',1.)
chor(20,16,False)
for b in range(36,44): c=(Em,Bm,G_,Fs)[b%4]; pd(b,c,1.1,1300+200*(b-36)); arp(b,c,24 if b%2 else 12,.8); [s.add('tm',s.t(b,i),etom(m,.9)) for i,m in((0,45),(6,45),(8,50),(11,47),(14,43))]; b>=40 and dru(b,'x.......x.......' if b<43 else 'x...x...x.x.x.x.','................' if b<43 else FL,'x...x...x...x...')
for b in range(44,48): c=V[b%4]; pd(b,c,.8); sub(b,c); dru(b,K[b%2],FL if b==47 else SN,HH); arp(b,c); ld(b,N[b%4],.9,0,'pu')
chor(48,16,True)
d=drums(s,.55)*.95; g=guitars(s,'gl','gr',26,.36); bb=bass(s,3.); du=duckr(s,kt,.45,.22); w=lambda x,t=.012:np.stack([x,np.roll(x,int(t*SR))],1); st2=lambda x:np.stack([x,x],1)
m=d+st2(nz_(s.tr['k8']))*.40+gate(nz_(s.tr['clp']),.30)*.62+g+bb*.55+st2(np.tanh(nz_(s.tr['syb'])*1.5))*.36*du+nz_(hp(s.tr['pad'],150))*.20*du+delay(w(nz_(hp(s.tr['arp'],300)))*.15,q*6,.42,5)*du+rev(delay(nz_(hp(s.tr['ld'],250))*.22,q*4,.32,4,.24),ir(1.8,5500,.03,4),.22)+rev(nz_(s.tr['bl'])*.13,ir(2.4,7000,.02,5),.5)+rev(nz_(s.tr['tm'])*.3,ir(1.2,5000,.01,6),.4)
master(m,'mall_4.ogg',64*s.bar)
