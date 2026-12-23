from synth import *
# „Ladenschluss“ – Skatepunk mit Achtziger-Synths, D-Dur, 188 BPM
s=Song(188,80); q=s.bar/16; D_,A_,Bm,G_,Em,Fs=((50,(66,69,74)),(45,(64,69,73)),(47,(66,71,74)),(43,(67,71,74)),(40,(64,67,71)),(42,(66,70,73)))
V=[D_,A_,Bm,G_]; C=[G_,A_,D_,Bm,G_,A_,D_,D_]; P=[Em,G_,A_,Fs]
def gtr(b,r,pat,pm=False,v=1.):
    for k,det in(('gl',-5),('gr',5)):
        for i,c in enumerate(pat):
            if c!='.': L=next((j for j in range(i+1,17) if j==16 or pat[j]!='.'),16)-i; s.gt(k,s.t(b,i),[r,r+7,r+12] if c!='o' else [r,r+7],L*q*.95,v if c=='x' else .75,pm=(c=='o'),rr=b+i,det=det)
def bas(b,r,v=1.): m=r-12 if r>=45 else r; [s.bs(s.t(b,i*2),m,q*1.9,v if i%2==0 else .82*v,rr=b+i) for i in range(8)]
SK={'k':'x.....x...x.....','s':'....x.......x...','h':'x.x.x.x.x.x.x.x.'}; PU={'k':'x...x.x.x...x.x.','s':'..x...x...x...x.','h':'x.x.x.x.x.x.x.x.'}; RI=dict(PU); RI.pop('h'); RI['O']='x...x...x...x...'; HF={'k':'x.......x.x.....','s':'........x.......','r':'x...x...x...x...'}; F1={'k':'x.......x.......','s':'x.x.xxx.xxxxxxxx'}; F2={'k':'x...x...x...x...','s':'x.oox.oox.oo....','t':'............xx..','T':'..............xx'}
def ld(b,L,v=1.,o=0,k='saw'): [s.add('ld',s.t(b,i),lead(m+o,l*q*.94,v,k,.008)) for i,m,l in L]
R=[[(0,74,2),(2,78,2),(4,81,4),(8,78,2),(10,76,2),(12,74,4)],[(0,73,2),(2,76,2),(4,81,4),(8,76,2),(10,73,2),(12,69,4)],[(0,74,2),(2,78,2),(4,83,4),(8,81,2),(10,78,2),(12,74,4)],[(0,79,4),(4,78,4),(8,76,4),(12,74,4)]]
T=[[(0,83,6),(6,81,2),(8,79,4),(12,78,4)],[(0,81,6),(6,79,2),(8,76,4),(12,73,4)],[(0,78,8),(8,81,8)],[(0,83,6),(6,81,2),(8,78,8)],[(0,83,6),(6,86,2),(8,83,4),(12,79,4)],[(0,81,6),(6,83,2),(8,85,4),(12,81,4)],[(0,86,12),(12,85,2),(14,83,2)],[(0,81,8),(8,78,4),(12,74,4)]]
def arp(b,c,v=.7): n=list(c[1])+[c[1][0]+12]; [s.add('arp',s.t(b,i*2),pluck(n[(0,1,2,3,2,3,1,2)[i]]+12,q*1.8,v)) for i in range(8)]
for b in range(4): ld(b,R[b],.9,0,'pu'); arp(b,V[b],.6); b==3 and beat(s,b,F1)
for b in range(4,12): c=V[b%4]; gtr(b,c[0],'x.xx.xx.x.xx.xx.'); bas(b,c[0]); beat(s,b,F2 if b==11 else SK); ld(b,R[b%4],.8,0,'pu'); b%4==0 and hit(s,s.t(b),'c',1.)
for b in range(12,28): c=V[b%4]; gtr(b,c[0],'x.o.o.o.o.o.o.o.' if b<20 else 'x.o.x.o.x.o.x.x.'); bas(b,c[0]); beat(s,b,(F1 if b==27 else F2) if b in(19,27) else (SK if b<20 else PU)); arp(b,c,.6 if b<20 else .8); b%8==4 and hit(s,s.t(b),'c',.8)
def cho(b0,n,hi=False):
    for i in range(n): b=b0+i; c=C[i%8]; gtr(b,c[0],'x.......x.....x.' if i%2==0 else 'x.....x...x.x.x.'); bas(b,c[0]); beat(s,b,F1 if i==n-1 else (F2 if i%8==7 else RI)); ld(b,T[i%8]); hi and ld(b,T[i%8],.45,-12); s.add('pad',s.t(b),pad(c[1],s.bar*.97,1.),1.,True); i%2==0 and hit(s,s.t(b),'c',1.)
cho(28,16)
for b in range(44,52): c=P[(b-44)%4] if b<48 else V[b%4]; s.add('pad',s.t(b),pad(c[1],s.bar,1.2),1.,True); arp(b,c,.9); s.bs(s.t(b),c[0]-12 if c[0]>=45 else c[0],s.bar*.95,1.); beat(s,b,HF if b<51 else F1); [s.add('bl',s.t(b,i*8),bell(c[1][(i+b)%3]+12,1.,.8)) for i in(0,1)]
for b in range(52,60): c=V[b%4]; gtr(b,c[0],'x.xx.xx.x.xx.xx.'); bas(b,c[0]); beat(s,b,F2 if b==59 else PU); ld(b,R[b%4],.85,0,'pu'); b%4==0 and hit(s,s.t(b),'c',1.)
cho(60,20,True)
d=drums(s,.45); b=bass(s,3.); g=guitars(s,'gl','gr',28,.42); w=lambda x,t=.011:np.stack([x,np.roll(x,int(t*SR))],1)
m=d+b*.95+g+delay(w(nz_(hp(s.tr['arp'],350)))*.12,q*3,.3,4)+nz_(hp(s.tr['pad'],250))*.12+rev(nz_(hp(s.tr['ld'],300))*.23,ir(.9,6000,.02,4),.18)+rev(nz_(s.tr['bl'])*.10,ir(1.6,7000,.02,5),.4)
master(m,'mall_2.ogg',80*s.bar)
