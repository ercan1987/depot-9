from synth import *
# „Wagen 13“ – Elektro-Funk mit Breakbeat, e-Moll, 112 BPM
s=Song(112,56); q=s.bar/16; kt=[]
Em,G_,A_,C_,D_,B7=((40,(67,71,74,78)),(43,(67,71,74,78)),(45,(64,69,73,79)),(48,(64,67,71,74)),(50,(66,69,72,76)),(47,(66,69,71,75)))
RF=[(0,40,2.6),(3,52,.8),(4,50,.8),(6,40,1.6),(8,43,1.6),(10,45,1.),(11,46,.8),(12,47,1.6),(14,50,1.4)]; RF2=[(0,40,2.6),(3,52,.8),(4,50,.8),(6,40,1.6),(8,38,1.6),(10,40,1.),(11,50,.8),(12,52,1.6),(14,47,1.4)]
def riff(b,tr=0,v=1.,syn=True):
    for i,m,l in(RF if b%2==0 else RF2): s.bs(s.t(b,i),m+tr-(12 if m+tr>=52 else 0),l*q*.9,v,rr=b+i); syn and s.add('syb',s.t(b,i),bassy(m+tr,l*q*.85,.8,1.2))
def cho_(b,c,pat,v=.8):
    for i,p in enumerate(pat):
        if p!='.': [s.gt(k,s.t(b,i)+dd,[m+(12 if m<64 else 0) for m in c[1][1:]],q*(.8 if p=='x' else .35),v*(1 if p=='x' else .5),rr=b+i,strum=.003) for k,dd in(('sl',0),('sr',.005))]
def dru(b,k,sn,h,v=1.):
    for i,p in enumerate(k):
        if p=='x': hit(s,s.t(b,i),'k',.9); s.add('k8',s.t(b,i),kick8(.9)); kt.append(s.t(b,i))
    beat(s,b,{'s':sn,'h':h},v,sw=.10); [s.add('clp',s.t(b,i),clap()) for i,p in enumerate(sn) if p=='x']
K=['x.x....x..x.....','x..x...x..x...x.']; SN='....x..-.-..x..-'; HH='x-o-x-o-x-o-x-x-'; FIL='....x..ox.oxx.xx'
def st(b,c,at,v=1.): [s.add('br',s.t(b,i),sum(lead(m+12 if m<70 else m,l*q,.55,'saw',.0) for m in c[1]),v) for i,l in at]
def pd(b,c,v=1.): s.add('pad',s.t(b),pad(c[1],s.bar*.98,v,1900),1.,True)
L1=[[(0,76,1.5),(2,79,1.5),(4,81,1),(5,82,1),(6,83,3),(11,81,1),(12,79,1.5),(14,76,2)],[(2,74,1.5),(4,76,3),(8,79,1.5),(10,78,1),(11,76,1),(12,74,3)],[(0,76,1.5),(2,79,1.5),(4,81,1),(5,82,1),(6,83,3),(11,86,1),(12,88,4)],[(0,86,1.5),(2,83,1.5),(4,81,1.5),(6,79,2),(8,81,1),(9,79,1),(10,76,6)]]
def ld(b,L,v=1.,k='sq'): [s.add('ld',s.t(b,i),lead(m,l*q*.92,v,k,.01)) for i,m,l in L]
for b in range(4): riff(b); b>=2 and dru(b,K[b%2],SN if b==2 else FIL,HH)
def verse(b0,n,lead_=False):
    for i in range(n): b=b0+i; riff(b); dru(b,K[i%2],FIL if i%8==7 else SN,HH); cho_(b,Em,'..x..x-...x..-x.'); lead_ and ld(b,L1[i%4]); i%8==0 and hit(s,s.t(b),'c',.8); i%4==3 and st(b,D_,((12,1),(14,1.5)),.8)
CC=[C_,D_,Em,G_,C_,D_,A_,B7]
def chor(b0,n):
    for i in range(n):
        b=b0+i; c=CC[i%8]; r=c[0]; pd(b,c); m=r if r<45 else r-12
        for j,t_,l in((0,0,2.5),(3,12,.8),(4,0,1.5),(6,7,1.5),(8,0,2.5),(11,12,.8),(12,10,1.5),(14,12,1.4)): s.bs(s.t(b,j),m+t_,l*q*.9,1.,rr=b+j); s.add('syb',s.t(b,j),bassy(m+t_,l*q*.85,.8))
        dru(b,'x.....x.x.x.....',FIL if i==n-1 else '....x.......x..o','x.x.x.x.x.x.x.x.'); st(b,c,((0,2.5),(3,1),(6,3)) if i%2==0 else ((0,2.5),(3,1),(10,1),(12,3)),1.)
        for k,det in(('gl',-4),('gr',5)): s.gt(k,s.t(b),[r+(12 if r<40 else 0),r+7+(12 if r<40 else 0)],s.bar*.95,.85,rr=b,det=det)
        i%4==0 and hit(s,s.t(b),'c',1.)
verse(4,8); verse(12,8,True); chor(20,8)
for b in range(28,36):   # Zwischenteil: nur Schlagzeug, Bass, Glocken
    riff(b,0,.9,b>=32); dru(b,K[b%2],SN if b<35 else FIL,'x...x...x...x...',.9); [s.add('bl',s.t(b,i),bell(m,.8,.8)) for i,m in(((0,88),(3,86),(6,83),(10,79)) if b%2==0 else ((0,81),(3,83),(6,86),(10,88)))]; b>=32 and pd(b,Em if b%4<2 else A_,.9)
verse(36,4,True); verse(40,4,True); chor(44,12)
d=drums(s,.30)*.95; bb=bass(s,2.6); g=guitars(s,'gl','gr',18,.22); du=duckr(s,kt,.35); w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1); st2=lambda x:np.stack([x,x],1)
sk=np.stack([nz_(cleanamp(s.tr['sl'])),nz_(cleanamp(s.tr['sr']))],1)*.20
m=d+st2(nz_(s.tr['k8']))*.34+w(nz_(s.tr['clp']),.006)*.14+gate(nz_(s.tr['clp']),.16)*.28+bb*.72+st2(hp(nz_(s.tr['syb']),120))*.20+g*du+sk+nz_(hp(s.tr['pad'],220))*.13*du+rev(w(nz_(hp(s.tr['br'],250)),.008)*.20,ir(.8,6000,.015,4),.2)+rev(delay(nz_(hp(s.tr['ld'],300))*.20,q*3,.3,3,.22),ir(.9,6000,.02,4),.14)+rev(nz_(s.tr['bl'])*.12,ir(1.8,7000,.02,5),.4)
master(m,'mall_3.ogg',56*s.bar)
