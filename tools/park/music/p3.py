from organ import *
# „Donnerpfeil“ – schwerer 12/8-Zirkusrock, d-Moll, 132 BPM (punktiert)
s=Song(132,56); st=s.bar/12; T=lambda b,i:s.t(b,i,12)
def bt(b,p,v=1.): 
    for k,q in p.items():
        for i,c in enumerate(q):
            if c!='.': hit(s,T(b,i),k,{'x':1.,'o':.62,'-':.35}[c]*v)
SH={'k':'x..x..x..x..'[:0]+'x....xx.....','s':'...x.....x.o','O':'x..x..x..x..'}; SR_={'k':'x.xx....xx..','s':'...x.....x..','r':'x.xx.xx.xx.x'}; HF={'k':'x.......x...','s':'......x.....','z':'x..x..x..x..'}; F1={'k':'x.....x.....','s':'x.xx.xxxxxxx'}; F2={'k':'x..x..x..x..','s':'xxx.........','t':'...xxx......','T':'......xxxxxx'}
def riff(b,ns,v=1.,pm=True):
    for i,m,l,p in ns:
        for k,det in(('gl',-4),('gr',5)): s.gt(k,T(b,i),[m,m+7] if p else [m,m+7,m+12],l*st*.96,v,pm=bool(p),rr=b+i+(k=='gr'),det=det)
        mm=m-12 if m-12>=28 else m; s.bs(T(b,i),mm,l*st*.92,1. if i%3==0 else .85,rr=i)
R1=[[(0,50-12+0,2,0),(2,38,1,1),(3,41,2,0),(5,38,1,1),(6,43,2,0),(8,38,1,1),(9,44,2,0),(11,43,1,0)],[(0,38,2,0),(2,38,1,1),(3,41,2,0),(5,38,1,1),(6,45,3,0),(9,44,1,0),(10,43,1,0),(11,41,1,0)]]
for q in R1: q[0]=(0,38,2,0)
WZ=[[(0,74,2),(2,77,1),(3,81,2),(5,77,1),(6,74,2),(8,77,1),(9,81,3)],[(0,73,2),(2,76,1),(3,82,2),(5,81,1),(6,79,2),(8,76,1),(9,73,3)],[(0,74,2),(2,77,1),(3,86,2),(5,84,1),(6,82,2),(8,81,1),(9,79,3)],[(0,81,2),(2,80,1),(3,81,2),(5,82,1),(6,81,2),(8,79,1),(9,76,2),(11,73,1)]]
WC=[(38,(62,65,69)),(45,(61,64,67)),(43,(62,67,70)),(45,(61,64,69))]
def om(b,ln,k='p',v=.8,oc=0): [s.add('mel',T(b,i),org(m+oc,l*st*.9,q),v) for i,m,l in ln for q in k]
def um(b,i4,v=.8):   # Umtata der Orgel
    r,c=WC[i4%4]; [s.add('orgs',T(b,k),org(r+(7 if k==6 and 0 else 0),st*1.4,'r'),v*.8) for k in(0,6)]; [s.add('orgs',T(b,k),org(m,st*.8,'f'),v) for k in(2,3,5,8,9,11) if k%3!=1 for m in c]
CP=[38,46,41,48]; CM=[[(0,81,3),(3,82,2),(5,81,1),(6,77,6)],[(0,82,3),(3,81,2),(5,79,1),(6,77,3),(9,74,3)],[(0,77,3),(3,79,2),(5,81,1),(6,84,6)],[(0,84,3),(3,82,2),(5,81,1),(6,79,3),(9,76,3)]]
def chor(b0,n):
    for i in range(n):
        r=CP[i%4]; b=b0+i; riff(b,[(0,r,3,0),(3,r,2,0),(5,r,1,0),(6,r,3,0),(9,r,2,0),(11,r,1,0)]); bt(b,F1 if i==n-1 else (F2 if i%4==3 else SH)); om(b,CM[i%4],'pr',.65); om(b,CM[i%4],'f',.4,12); i%4==0 and hit(s,s.t(b),'c',1.)
        for k,m,l in CM[i%4]: s.gt('ld',T(b,k),[m-12],l*st*.97,.9,rr=k,strum=0)
for i in range(4): um(i,i); om(i,WZ[i],'pf',.9); i==3 and bt(i,F2)
for i in range(8): riff(4+i,R1[i%2]); bt(4+i,F1 if i==7 else SR_); i%4==0 and hit(s,s.t(4+i),'c',1.); i>=4 and om(4+i,WZ[i%4],'p',.55)
chor(12,8)
for i in range(8): riff(20+i,R1[i%2]); bt(20+i,F2 if i==7 else SR_); om(20+i,WZ[i%4],'pr',.5)
chor(28,8)
for i in range(8):   # Schwerer Teil: halbes Tempo, darüber irrer Walzer
    b=36+i; r=[38,37,36,45][i%4]; riff(b,[(0,r,5,0),(6,r,2,0),(8,r,1,1),(9,r,1,1),(10,r+1,1,0),(11,r,1,0)]); bt(b,F1 if i==7 else HF); i>=4 and om(b,[(k,m,l) for k,m,l in WZ[i%4]],'f',.8,12); i>=4 and um(b,i,.5)
for i in range(4): um(44+i,i); om(44+i,WZ[i],'pf',.9); bt(44+i,{'k':'x..x..x..x..'} if i<3 else F1)
chor(48,8)
h=ir(.9,5000,.02,4); l=nm(amp(s.tr['ld']/np.abs(s.tr['ld']).max(),15,3))*.22; l=rev(l,h,.25); g=guitars(s,'gl','gr',34,.42); ml=rev(nm(hp(s.tr['mel'],220))*.23,h,.22); og=rev(nm(hp(s.tr['orgs'],60))*.16,h,.18)
master(drums(s,.6)+bass(s,3.2)+g+l+ml+og,'park_3.ogg',56*s.bar)
