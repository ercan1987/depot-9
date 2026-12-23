import numpy as np, math, json, sys, os
from geo import *
rng=np.random.default_rng(9)
L=Lvl(); K=X(L); X0,X1,Z=-32.,32.,19.
# ---- Ebenen: Keller, Halle, Galerie, Dachboden, Dach
CY,CC,GY,AY,RY=-8.0,-1.5,5.0,8.35,13.35
HRA=(-24.5,-10.,14.9,18.3); HPI=(1.5,6.5,-12.4,-9.2); HLI=(1.,5.,-18.9,-15.1); HYA=(38.5,52.5,-18.3,-15.3); HOLES=[HRA,HPI,HLI]
ry=lambda z:13-5*abs(z)/19
# ================= HALLE: Boden mit versenktem Becken
PX0,PX1,PZ,PD,PB=13.,25.,5.,1.0,2.6
FD=18
K.floor(-30.2,PX0,-13.5,Z,0,'floor',HOLES,dens=FD); K.floor(-30.2,-26,-Z,-13.5,0,'floor',dens=FD); K.floor(0,PX0,-Z,-13.5,0,'floor',HOLES,dens=FD)
K.floor(PX0,PX1,-Z,-PZ,0,'floor',dens=FD); K.floor(PX0,PX1,PZ,Z,0,'floor',dens=FD); K.floor(PX1,32.5,-Z,Z,0,'floor',dens=FD)
a,b,c,d=PX0+PB,PX1-PB,-PZ+PB,PZ-PB
L.flat(a,b,c,d,-PD,'concrete',dens=FD)
L.quad((PX0,0,PZ),(PX1,0,PZ),(b,-PD,d),(a,-PD,d),'concrete',dens=FD)
L.quad((PX1,0,-PZ),(PX0,0,-PZ),(a,-PD,c),(b,-PD,c),'concrete',dens=FD)
L.quad((PX0,0,-PZ),(PX0,0,PZ),(a,-PD,d),(a,-PD,c),'concrete',dens=FD)
L.quad((PX1,0,PZ),(PX1,0,-PZ),(b,-PD,c),(b,-PD,d),'concrete',dens=FD)
# ================= Wände
def strips(zw,inn):
    # Längswände mit Fenstern je 8-m-Feld; inn=+1: Innenseite zeigt nach +z
    o=zw-inn*.5
    def face(x0,x1,y0,y1,mat='brick',di=9,do=4):
        if inn>0: L.quad((x0,y0,zw),(x1,y0,zw),(x1,y1,zw),(x0,y1,zw),mat,dens=di); L.quad((x1,y0,o),(x0,y0,o),(x0,y1,o),(x1,y1,o),mat,dens=do)
        else: L.quad((x1,y0,zw),(x0,y0,zw),(x0,y1,zw),(x1,y1,zw),mat,dens=di); L.quad((x0,y0,o),(x1,y0,o),(x1,y1,o),(x0,y1,o),mat,dens=do)
    face(X0,X1,0,.9,'concwall'); face(X0,X1,.9,3.4); face(X0,X1,7.0,8.0)
    zz=sorted((zw,o))
    for i in range(8):
        x=X0+i*8; face(x,x+1.4,3.4,7); face(x+6.6,x+8,3.4,7)
        wx0,wx1=x+1.4,x+6.6
        L.quad((wx0,3.4,zz[1]),(wx1,3.4,zz[1]),(wx1,3.4,zz[0]),(wx0,3.4,zz[0]),'concwall',dens=8)
        L.quad((wx0,7,zz[0]),(wx1,7,zz[0]),(wx1,7,zz[1]),(wx0,7,zz[1]),'concwall',dens=5)
        L.quad((wx0,3.4,zz[1]),(wx0,3.4,zz[0]),(wx0,7,zz[0]),(wx0,7,zz[1]),'brick',dens=6)
        L.quad((wx1,3.4,zz[0]),(wx1,3.4,zz[1]),(wx1,7,zz[1]),(wx1,7,zz[0]),'brick',dens=6)
        m=(zw+o)/2
        for k in range(7):
            xx=wx0+k*(wx1-wx0)/6; w=.09 if k in(0,3,6) else .045; L.box(xx-w/2,xx+w/2,3.4,7,m-.04,m+.04,'girder',skip='tb',dens=4,solid=False)
        for k in range(6):
            yy=3.4+k*3.6/5; w=.09 if k in(0,3,5) else .045; L.box(wx0,wx1,yy-w/2,yy+w/2,m-.035,m+.035,'girder',skip='ew',dens=4,solid=False)
        # Pfeiler
        s=zw+inn*.0
    for i in range(9):
        x=X0+i*8; x=min(max(x,X0+.25),X1-.25)
        z0,z1=(zw,zw+.32) if inn>0 else (zw-.32,zw)
        L.box(x-.16,x+.16,0,8,z0,z1,'girder',skip='tb'+('n' if inn>0 else 's'),dens=8)
strips(-Z,1); strips(Z,-1)
def gable(xw,inn,gate):
    o=xw-inn*.5
    def face(z0,z1,y0,f,mat='brick'):
        zs=np.linspace(z0,z1,3)
        P=np.array([[(xw,y0,z),(xw,f(z),z)] for z in (zs[::-1] if inn>0 else zs)]); L.patch(P,mat,dens=9)
        zo=[z*19.5/19 if abs(z)>18.9 else z for z in zs]; P=np.array([[(o,y0,z),(o,f(z),z)] for z in (zo if inn>0 else zo[::-1])]); L.patch(P,mat,dens=5)
    c=lambda v:(lambda z:v)
    for s in((-Z,-4),(4,Z)): face(s[0],s[1],0,c(.9),'concwall'); face(s[0],s[1],.9,ry)
    if gate: face(-4,4,4.5,c(6))
    else: face(-4,4,0,c(6))
    tp=11.2 if gate else 10.
    face(-4,0,tp,ry); face(0,4,tp,ry)
    xx=sorted((xw,o)); m=(xw+o)/2
    ops=[(6,tp)]+([(0,4.5)] if gate else [])
    for y0,y1 in ops:
        if y0>0: L.quad((xx[0],y0,-4),(xx[0],y0,4),(xx[1],y0,4),(xx[1],y0,-4),'concwall',dens=8)
        L.quad((xx[0],y1,-4),(xx[1],y1,-4),(xx[1],y1,4),(xx[0],y1,4),'concwall',dens=6)
        L.quad((xx[0],y0,-4),(xx[1],y0,-4),(xx[1],y1,-4),(xx[0],y1,-4),'brick',dens=7)
        L.quad((xx[1],y0,4),(xx[0],y0,4),(xx[0],y1,4),(xx[1],y1,4),'brick',dens=7)
    for k in range(9):
        zz=-4+k; w=.1 if k%2==0 else .05; L.box(m-.04,m+.04,6,(AY-.1 if gate and -3.2<zz<.8 else tp),zz-w/2,zz+w/2,'girder',skip='tb',dens=4,solid=False)
    for k in range(6 if not gate else 7):
        yy=6+k*(.8 if not gate else (tp-6)/6)
        for zc0,zc1 in(((-4,4),) if not gate or yy<AY-.05 or yy>tp-.1 else ((-4,-3.),(1.,4))): L.box(m-.035,m+.035,yy-.03,yy+.03,zc0,zc1,'girder',skip='ns',dens=4,solid=False)
    if gate:
        for s in(-1,1): L.box(xw-.12,xw+.0,0,4.6,s*4-.16,s*4+.16,'girder',skip='b',dens=8)
        L.box(xw-.35,xw,4.5,5.1,-4.2,4.2,'steel',dens=8)
gable(X0,1,False); gable(X1,-1,True)
# ================= Dach
for s in(-1,1):
    for z0,z1 in((0,4.2),(10.5,19.8)):
        for hx0,hx1,hz0,hz1 in holes(X0-.6,X1+.6,z0,z1,[(HLI[0],HLI[1],-HLI[3],-HLI[2])] if s<0 else []):
            nx=max(1,math.ceil((hx1-hx0)/16.))
            for k in range(nx):
                x0,x1=hx0+(hx1-hx0)*k/nx,hx0+(hx1-hx0)*(k+1)/nx; p=[(x0,ry(hz0),s*hz0),(x1,ry(hz0),s*hz0),(x1,ry(hz1),s*hz1),(x0,ry(hz1),s*hz1)]
                L.grp=0; K.q(*p,(0,-1,0),'planks',dens=5,uvrot=True); L.grp=1; K.q(*[(a,b+.16,c) for a,b,c in p],(0,1,0),'roof',dens=9); L.grp=0
    # Oberlichtband
    for i in range(65):
        x=X0+i; w=.12 if i%8==0 else .05
        za=8.4 if s>0 and i in(47,48) else 4.2; L.beam((x,ry(za)+.05,s*za),(x,ry(10.5)+.05,s*10.5),w,.09,'girder',dens=3,solid=False)
    for z in(4.2,6.3,8.4,10.5):
        for xa,xb in(((X0,14.),(17.,X1)) if s>0 and z==6.3 else ((X0,X1),)): L.beam((xa,ry(z),s*z),(xb,ry(z),s*z),.1,.16,'girder',dens=3,solid=False)
    for i in range(64):
        for k in range(3):
            if rng.random()<.13:
                if s>0 and 13<X0+i<18 and k<2: continue
                z0,z1=4.2+k*2.1,6.3+k*2.1; x0=X0+i; p=[(x0,ry(z0)+.12,s*z0),(x0+1,ry(z0)+.12,s*z0),(x0+1,ry(z1)+.12,s*z1),(x0,ry(z1)+.12,s*z1)]
                if s<0: p=[p[1],p[0],p[3],p[2]]
                L.quad(*p,'roof',dens=4,solid=False); L.quad(*[(a,b+.03,c) for a,b,c in(p[1],p[0],p[3],p[2])],'roof',dens=3,solid=False)
                for e in range(4):
                    u,v=p[e],p[(e+1)%4]; mm=[(u[0]+v[0])/2-(x0+.5),0,(u[2]+v[2])/2-s*(z0+z1)/2]; K.q(u,v,(v[0],v[1]+.03,v[2]),(u[0],u[1]+.03,u[2]),mm,'roof',dens=2,solid=False)
for s in(-1,1):
    for hx0,hx1,hz0,hz1 in holes(X0-.6,X1+.6,4.2,10.5,[(14.,17.,4.2,8.4)] if s>0 else []):
        p=[(hx0,ry(hz0)+.16,s*hz0),(hx1,ry(hz0)+.16,s*hz0),(hx1,ry(hz1)+.16,s*hz1),(hx0,ry(hz1)+.16,s*hz1)]
        K.q(*p,(0,1,0),'glass',vis=False,light=False,surf='glass'); K.q(*[(a,b-.1,c) for a,b,c in p],(0,-1,0),'glass',vis=False,light=False,surf='glass')
for x in(X0-.62,X1+.62):
    for s in(-1,1): L.beam((x,ry(19.8)+.06,s*19.8),(x,ry(0)+.06,0),.06,.34,'planks',dens=4,solid=False,caps=True)
# Binder
for i in range(1,8):
    x=X0+i*8; g=dict(dens=5,solid=False); r=lambda z:ry(z)-.22
    L.beam((x,8,-Z),(x,8,Z),.22,.24,'girder',**g)
    for s in(-1,1):
        L.beam((x,r(19),s*19),(x,r(0),0),.2,.22,'girder',**g); zs=[6.35,10.6,14.8,19] if s<0 else [1.7,6.2,10.5,14.8,19]
        for k in range(len(zs)-1):
            L.beam((x,8,s*zs[k]),(x,r(zs[k]),s*zs[k]),.12,.12,'girder',**g)
            if k<len(zs)-2: L.beam((x,8,s*zs[k]),(x,r(zs[k+1]),s*zs[k+1]),.1,.1,'girder',**g)
    L.beam((x,11.25,-6.4),(x,11.25,6.4),.12,.16,'girder',**g)
for z in(-14.25,14.25):
    for xa,xb in(((X0,-21.6),(-18.4,18.4),(21.6,X1)) if z<0 else ((X0,X1),)): L.beam((xa,8.18,z),(xb,8.18,z),.14,.14,'girder',dens=3,solid=False)
# ================= Roll-in (Start) und Quarterpipes West
n=22; t=np.linspace(0,1,n); yy=3*(1-(t*t*(3-2*t))); xx=-28+7.5*t
P=np.array([[(x,y,6),(x,y,-6)] for x,y in zip(xx,yy)]); L.patch(P,'plywood',dens=16,uvrot=True)
L.flat(-32,-28,-6,6,3,'planks',dens=12)
for s in(-1,1):
    Q=np.array([[(x,0,s*6),(x,y,s*6)] for x,y in zip(xx,yy)]); L.patch(Q if s>0 else Q[::-1],'planks',dens=8)
for s in(-1,1):
    p=[(-32,0,s*6),(-28,0,s*6),(-28,3,s*6),(-32,3,s*6)]; L.quad(*(p if s>0 else [p[1],p[0],p[3],p[2]]),'planks',dens=8)
L.rail('Startrampe',[(-28,3.03,-6),(-28,3.03,6)],'wood',out=[-1,0])
K.floor(-32.,-30.2,-Z,-13.4,0,'floor',dens=FD); L.quarter((-27.5,0,-13.4),(-27.5,0,-6),(-1,0,0),2.7,3.0,1.8,'concrete',sides=(True,True),name='Quarter West',dmat='concrete')
L.quarter((-27.5,0,6),(-27.5,0,Z),(-1,0,0),2.7,3.0,1.8,'concrete',sides=(True,False),name='Quarter West',dmat='concrete')
# Quarterpipes Ost, dazwischen das Tor
L.quarter((27.5,0,-13.4),(27.5,0,-5),(1,0,0),2.7,3.0,1.8,'concrete',sides=(True,True),name='Quarter Ost',dmat='concrete')
L.quarter((27.5,0,5),(27.5,0,Z),(1,0,0),2.7,3.0,1.8,'concrete',sides=(True,False),name='Quarter Ost',dmat='concrete')
# ================= Funbox
fx,fz,tx,tz,h=8.6,4.6,4.,2.,1.25
L.flat(-tx,tx,-tz,tz,h,'concrete',dens=20)
L.quad((-fx,0,fz),(fx,0,fz),(tx,h,tz),(-tx,h,tz),'concrete',dens=18)
L.quad((fx,0,-fz),(-fx,0,-fz),(-tx,h,-tz),(tx,h,-tz),'concrete',dens=18)
L.quad((-fx,0,-fz),(-fx,0,fz),(-tx,h,tz),(-tx,h,-tz),'concrete',dens=18)
L.quad((fx,0,fz),(fx,0,-fz),(tx,h,-tz),(tx,h,tz),'concrete',dens=18)
def ledge(x0,x1,z0,z1,y0,y1,name,mat='concwall',ax='x',dens=16):
    L.box(x0,x1,y0,y1,z0,z1,mat,skip='b',dens=dens)
    e=.022
    if ax=='x':
        for z,s in((z0,-1),(z1,1)):
            L.beam((x0,y1,z),(x1,y1,z),.05,.05,'steel',solid=False,dens=8,caps=True); L.rail(name,[(x0,y1+e,z),(x1,y1+e,z)],'ledge',group=name)
    else:
        for x in(x0,x1):
            L.beam((x,y1,z0),(x,y1,z1),.05,.05,'steel',solid=False,dens=8,caps=True); L.rail(name,[(x,y1+e,z0),(x,y1+e,z1)],'ledge',group=name)
ledge(-tx,tx,-1.7,-1.1,h,h+.45,'Funbox-Ledge')
def handrail(pts,name,posts,r=.028,mat='steel'):
    L.tube(pts,r,mat,seg=10,dens=14)
    for p,y0 in posts: L.tube([(p[0],y0,p[2]),(p[0],p[1],p[2])],.02,mat,seg=8,dens=10)
    L.rail(name,[(p[0],p[1]+r,p[2]) for p in pts],'metal')
handrail([(-3.2,h+.55,1.1),(3.9,h+.55,1.1),(9.2,.5,1.1)],'Kinkrail',[((-3,h+.55,1.1),h),((.4,h+.55,1.1),h),((3.8,h+.55,1.1),h),((9.0,.55,1.1),0),((6.4,1.2,1.1),.5)])
# ================= Laderampe Nord
PH=1.15; pz=-13.5
L.flat(-22,-2.6,-Z,pz,PH,'concrete',dens=16)
L.quad((-22,0,pz),(-3.4,0,pz),(-3.4,PH,pz),(-22,PH,pz),'concwall',dens=14)
L.beam((-22,PH,pz),(-2.6,PH,pz),.07,.07,'steel',solid=False,dens=10,caps=True); L.rail('Laderampe',[(-22,PH+.03,pz),(-2.6,PH+.03,pz)],'ledge')
L.quad((-26,0,pz),(-22,PH,pz),(-22,PH,-Z),(-26,0,-Z),'concrete',dens=16)
L.patch(np.array([[(-26,0,pz),(-26,0.001,pz)],[(-22,0,pz),(-22,PH,pz)]]),'concwall',dens=12)
S=6; sx=np.linspace(-2.6,0,S+1)
for i in range(S):
    y=PH*(S-1-i)/S; y1=PH*(S-i)/S; x=sx[i]
    L.quad((x,y,pz-.45),(x,y,-Z),(x,y1,-Z),(x,y1,pz-.45),'concwall',dens=14,solid=False)
    if y>0: L.flat(x,sx[i+1],-Z,pz-.45,y,'concrete',dens=16,solid=False)
    L.beam((x+.02,y1,pz-.45),(x+.02,y1,-Z),.04,.03,'steel',solid=False,dens=6)
L.quad((-2.6,PH,pz-.45),(0,0,pz-.45),(0,0,-Z),(-2.6,PH,-Z),'concrete',vis=False,light=False,surf='stairs')
# Hubba (schräge Ledge) am Treppenrand
hy=.42
q=lambda x:PH*(0-x)/2.6 if x>-2.6 else PH
for z0,z1 in((pz-.45,pz),):
    pr=[(-3.4,PH+hy),(-2.6,PH+hy),(0,hy),(.5,hy)]
    P=np.array([[(x,y,z1),(x,y,z0)] for x,y in pr]); L.patch(P,'concwall',dens=16)
    P=np.array([[(x,0,z1),(x,y,z1)] for x,y in pr]); L.patch(P,'concwall',dens=14)
    P=np.array([[(x,0,z0),(x,y,z0)] for x,y in pr])[::-1]; L.patch(P,'concwall',dens=12)
    L.quad((.5,0,z1),(.5,0,z0),(.5,hy,z0),(.5,hy,z1),'concwall',dens=14); L.quad((-3.4,PH,z0),(-3.4,PH,z1),(-3.4,PH+hy,z1),(-3.4,PH+hy,z0),'concwall',dens=14)
    for z in(z0,z1):
        for a_,b_ in zip(pr[:-1],pr[1:]): L.beam((a_[0],a_[1],z),(b_[0],b_[1],z),.05,.05,'steel',solid=False,dens=10)
        L.rail('Hubba',[(x,y+.025,z) for x,y in pr],'ledge',group='Hubba')
handrail([(-3.5,PH+.75,-16.3),(-2.7,PH+.75,-16.3),(.1,.72,-16.3),(.9,.72,-16.3)],'Treppengeländer',[((-3.3,PH+.75,-16.3),PH),((-1.3,1.3,-16.3),.55),((.7,.72,-16.3),0)])
# Dampfleitung an der Nordwand
L.tube([(-21,2.35,-18.55),(-1,2.35,-18.55)],.11,'rust',seg=14,dens=9); L.rail('Dampfleitung',[(-21,2.46,-18.55),(-1,2.46,-18.55)],'metal')
L.tube([(-21,2.35,-18.55),(-21,7.6,-18.55)],.11,'rust',seg=12,dens=6); L.tube([(-1,2.35,-18.55),(-1,7.6,-18.55)],.11,'rust',seg=12,dens=6)
for x in range(-20,-1,3): L.box(x-.04,x+.04,2.18,2.28,-19,-18.42,'steel',dens=6,solid=False)
for z,y in((-18.7,7.6),(-18.4,7.25)): L.tube([(X0,y,z),(X1,y,z)],.09,'rust' if z<-18.5 else 'steel',seg=10,dens=4)
# ================= Gleis + Flachwagen
def track(x0,x1,zc,y=0.0):
    for s in(-1,1): L.box(x0,x1,y,y+.012,zc+s*.7175-.035,zc+s*.7175+.035,'steel',skip='b',dens=5,solid=False)
track(6.2,27.5,-15.6)
def wheels(x,zc,r=.42):
    for s in(-1,1):
        z=zc+s*.72; an=np.linspace(0,2*np.pi,25)
        P=np.array([[(x+r*math.cos(a),r+r*math.sin(a),z+s*.07),(x+r*math.cos(a),r+r*math.sin(a),z-s*.07)] for a in(an if s<0 else an[::-1])]); L.patch(P,'steel',dens=8,solid=False)
        for k in(-1,1):
            P=np.array([[(x,r,z+k*s*.07),(x+r*math.cos(a),r+r*math.sin(a),z+k*s*.07)] for a in(an if k*s<0 else an[::-1])]); L.patch(P,'rust',dens=12,solid=False)
    L.tube([(x,r,zc-.72),(x,r,zc+.72)],.07,'steel',dens=5)
def frame(x0,x1,zc,w,y):
    L.box(x0,x1,y-.32,y-.06,zc-w/2+.12,zc-w/2+.2,'wagon',dens=10,solid=False); L.box(x0,x1,y-.32,y-.06,zc+w/2-.2,zc+w/2-.12,'wagon',dens=10,solid=False)
    for x in(x0,x1): L.box(x-.06,x+.06,y-.36,y-.04,zc-w/2+.1,zc+w/2-.1,'wagon',dens=10,solid=False)
    for x in(x0-.05,x1+.05):
        for s in(-1,1): 
            k=-1 if x<x0 else 1; L.tube([(x,y-.2,zc+s*.85),(x+k*.35,y-.2,zc+s*.85)],.07,'steel',dens=8); L.tube([(x+k*.33,y-.2,zc+s*.85),(x+k*.4,y-.2,zc+s*.85)],.19,'steel',seg=14,dens=8)
fw=(10.6,23.6,-15.6,2.8,1.15)
L.box(fw[0],fw[1],1.05,1.15,fw[2]-1.4,fw[2]+1.4,'planks',dens=16,top='planks')
frame(*fw[:3],2.8,1.1)
for x in(11.8,13.3,20.9,22.4): wheels(x,fw[2])
L.box(fw[0],fw[1],0,1.05,fw[2]-1.3,fw[2]+1.3,'planks',skip='tb',vis=False,light=False,surf='metal')
for s in(-1,1): L.beam((fw[0],1.15,fw[2]+s*1.4),(fw[1],1.15,fw[2]+s*1.4),.06,.06,'steel',solid=False,dens=12,caps=True); L.rail('Flachwagen',[(fw[0],1.18,fw[2]+s*1.4),(fw[1],1.18,fw[2]+s*1.4)],'ledge')
def kicker(x0,x1,z0,z1,h,mat='plywood',side='planks',curve=.35,back=True,axis=1):
    n=12; t=np.linspace(0,1,n); y=h*(t*(1-curve)+curve*t*t); x=x0+(x1-x0)*t
    P=np.array([[(a,b,z1),(a,b,z0)] for a,b in zip(x,y)]); P=P if x1>x0 else P[::-1]; L.patch(P,mat,dens=18,uvrot=True)
    for s,z in((1,z1),(-1,z0)):
        Q=np.array([[(a,0,z),(a,b,z)] for a,b in zip(x,y)]); f=(x1>x0)==(s>0); L.patch(Q if f else Q[::-1],side,dens=10)
    if back:
        p=[(x1,0,z1),(x1,0,z0),(x1,h,z0),(x1,h,z1)]; p=p if x1>x0 else [p[1],p[0],p[3],p[2]]; L.quad(*p,side,dens=10)
    e=x0+(x1-x0)*.05; L.quad(*([(x0-.02,.006,z1),(e,.03+h*.03,z1),(e,.03+h*.03,z0),(x0-.02,.006,z0)] if x1>x0 else [(e,.03+h*.03,z1),(x0+.02,.006,z1),(x0+.02,.006,z0),(e,.03+h*.03,z0)]),'tread',dens=14,solid=False)
kicker(6.6,10.5,-16.9,-14.3,1.15,curve=.15)
# ================= Holz-Halfpipe Süd
hz0,hz1=10.,18.
L.flat(-3,3,hz0,hz1,.012,'plywood',dens=18)
for s in(-1,1):
    L.quarter((s*3,0,hz0),(s*3,0,hz1),(s,0,0),2.5,2.6,1.6,'plywood',name='Halfpipe',dmat='planks',side_mat='planks',back=True,dens=18)
    x=s*7.05
    for z in np.linspace(hz0+.1,hz1-.1,5): L.tube([(x,2.6,z),(x,3.65,z)],.022,'steel',dens=8)
    for y in(3.1,3.65): L.tube([(x,y,hz0+.1),(x,y,hz1-.1)],.022,'steel',dens=8)
# ================= Kranbahnen
def crane(x0,x1,y0,y1,z,name):
    a=np.array([x0,y0,z]);b=np.array([x1,y1,z])
    L.beam(a+[0,-.01,0],b+[0,-.01,0],.20,.022,'paint',solid=False,dens=14,caps=True); L.beam(a+[0,-.15,0],b+[0,-.15,0],.02,.27,'paint',solid=False,dens=12,caps=True); L.beam(a+[0,-.29,0],b+[0,-.29,0],.20,.022,'paint',solid=False,dens=10,caps=True)
    L.rail(name,[tuple(a+[0,.005,0]),tuple(b+[0,.005,0])],'metal')
    for x in range(-24,25,8):
        if x0+.4<x<x1-.4:
            y=y0+(y1-y0)*(x-x0)/(x1-x0)
            for s in(-1,1): L.tube([(x,y-.29,z+s*.13),(x,8,z+s*.13)],.016,'steel',seg=6,dens=6)
crane(-29.6,-6.2,3.55,3.1,13.4,'Kranbahn West'); crane(6.2,29.6,3.1,3.55,14.4,'Kranbahn Ost')
# ================= Street-Elemente in der Halle
ledge(-19,-12,7.2,8.0,0,.5,'Betonbank Süd'); ledge(-19,-12,-9.6,-8.8,0,.5,'Betonbank Nord')
handrail([(-4,.52,7.4),(4.2,.52,7.4)],'Flatbar',[((-3.7,.52,7.4),0),((.1,.52,7.4),0),((3.9,.52,7.4),0)])
handrail([(12.,.58,0),(26,.58,0)],'Beckenrail',[((12.2,.58,0),0),((19,.58,0),-PD),((25.8,.58,0),0)])
ledge(14,22,8.6,11.2,0,.32,'Manual Pad','plywood')
handrail([(12.5,.5,-8.6),(20.5,.5,-8.6)],'Flatbar Ost',[((12.8,.5,-8.6),0),((16.5,.5,-8.6),0),((20.2,.5,-8.6),0)])
# ================= HOF
YX0,YX1,YZ=32.5,72.,22.; YD=9
pcx,pcz,phx,phz,prc,pR,pDp=50.,-7.,9.,6.,3.9,2.4,2.7
hx0,hx1,hzz0,hzz1=39.,61.,-15.,1.
K.floor(YX0,hx0,-YZ,YZ,0,'asphalt',[HYA],dens=YD,split=30); L.flat(hx1,YX1,-YZ,YZ,0,'asphalt',dens=YD)
K.floor(hx0,hx1,-YZ,hzz0,0,'asphalt',[HYA],dens=YD,split=30); L.flat(hx0,hx1,hzz1,YZ,0,'asphalt',dens=YD)
def outline(off,cs=12,ss=6):
    # abgerundetes Rechteck gegen den Uhrzeigersinn (von oben gesehen, z nach unten) + Normalen nach innen
    ix,iz=phx-prc,phz-prc; r=prc-off; pts=[];out=[]
    crn=[(1,1,0),(-1,1,90),(-1,-1,180),(1,-1,270)]
    for i,(sx_,sz_,a0) in enumerate(crn):
        c=(pcx+sx_*ix,pcz+sz_*iz)
        for k in range(cs+1):
            a=math.radians(a0+90*k/cs); d=(math.cos(a),math.sin(a)); pts.append((c[0]+d[0]*r,c[1]+d[1]*r)); out.append(d)
        nx_=crn[(i+1)%4]; c2=(pcx+nx_[0]*ix,pcz+nx_[1]*iz)
        for k in range(1,ss): pts.append((c[0]+(c2[0]-c[0])*k/ss+d[0]*r,c[1]+(c2[1]-c[1])*k/ss+d[1]*r)); out.append(d)
    pts.append(pts[0]); out.append(out[0]); return np.array(pts),np.array(out)
prof=[(0,0),(0,-(pDp-pR))]+[(pR*(1-math.cos(p)),-(pDp-pR)-pR*math.sin(p)) for p in np.linspace(0,math.pi/2,15)[1:]]
ols=[outline(o)[0] for o,_ in prof]; N=len(ols[0])
def seg(rows,mat,**k):
    P=np.array([[ (ols[j][i][0],prof[j][1],ols[j][i][1]) for j in rows] for i in range(N)])
    # in vier Umfangsabschnitte teilen (Atlasbreite)
    q=(N-1)//4
    for a in range(4):
        S_=P[a*q:(a+1)*q+1]; nn=np.cross(S_[1,0]-S_[0,0],S_[0,1]-S_[0,0]); m=S_[0,0]; inn=np.array([pcx-m[0],.2,pcz-m[2]])
        if nn@inn<0: S_=S_[::-1]
        L.patch(S_,mat,**k)
seg([0,1],'tiles',dens=16,surf='ramp_concrete'); seg(range(1,len(prof)),'pool',dens=14,surf='ramp_concrete')
fl=ols[-1]; P=np.array([[(pcx+max(-(phx-phz),min(phx-phz,p[0]-pcx)),-pDp,pcz),(p[0],-pDp,p[1])] for p in fl]); 
if np.cross(P[1,1]-P[0,1],P[0,1]-P[0,0])[1]<0: P=P[::-1]
L.patch(P,'pool',dens=10); L.p[-1]['uv']=np.stack([P[...,0]/3,P[...,2]/3],2)
# Beckenrand + Übergang zum Asphalt
o0=ols[0]; o1=outline(-.38)[0]
P=np.array([[(a[0],.0,a[1]),(b[0],.0,b[1])] for a,b in zip(o0,o1)]); P=P if np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]>0 else P[::-1]
for a in range(4): q=(N-1)//4; L.patch(P[a*q:(a+1)*q+1],'concwall',dens=14)
cs,ss=12,6; ring=[]
cor=[(hx1,hzz1),(hx0,hzz1),(hx0,hzz0),(hx1,hzz0)]
for i in range(4):
    c=cor[i]; A=o1[i*(cs+ss)]; B=o1[i*(cs+ss)+cs]
    pa=(c[0],A[1]) if i%2==0 else (A[0],c[1]); pb=(B[0],c[1]) if i%2==0 else (c[0],B[1])
    for k in range(cs+1):
        t_=k/cs; ring.append((pa[0]+(c[0]-pa[0])*t_*2,pa[1]+(c[1]-pa[1])*t_*2) if t_<=.5 else (c[0]+(pb[0]-c[0])*(t_*2-1),c[1]+(pb[1]-c[1])*(t_*2-1)))
    nx=o1[(i*(cs+ss)+cs):((i+1)*(cs+ss)+1)]
    for k in range(1,ss): p=nx[k]; ring.append((p[0],c[1]) if i%2==0 else (c[0],p[1]))
ring.append(ring[0]); P=np.array([[(a[0],0,a[1]),(b[0],0,b[1])] for a,b in zip(o1,ring)]); P=P if np.cross(P[1,0]-P[0,0],P[0,1]-P[0,0])[1]>0 else P[::-1]
for a in range(4):
    q=(N-1)//4; L.patch(P[a*q:(a+1)*q+1],'asphalt',dens=8); PP=L.p[-1]['P']; L.p[-1]['uv']=np.stack([PP[...,0]/5,PP[...,2]/5],2)
L.rail('Bowl',[(p[0],.03,p[1]) for p in o0[:-1]],'coping',lip=True,closed=True,out='pool')
# Mauern
def wall(ax,c,a0,a1,h,nrm,mat='brick',cap=True):
    th=.36
    for a,b in zip(np.linspace(a0,a1,3)[:-1],np.linspace(a0,a1,3)[1:]):
        if ax=='z':
            p=[(a,0,c),(b,0,c),(b,h,c),(a,h,c)]; p=p if nrm>0 else [p[1],p[0],p[3],p[2]]; L.quad(*p,mat,dens=7)
        else:
            p=[(c,0,b),(c,0,a),(c,h,a),(c,h,b)]; p=p if nrm>0 else [p[1],p[0],p[3],p[2]]; L.quad(*p,mat,dens=7)
    if ax=='z': L.box(a0,a1,h,h+.12,c-(.42 if nrm>0 else .06),c+(.06 if nrm>0 else .42),'concwall',dens=5)
    else: L.box(c-(.42 if nrm>0 else .06),c+(.06 if nrm>0 else .42),h,h+.12,a0,a1,'concwall',dens=5)
wall('z',-YZ,YX0,YX1,3.4,1); wall('z',YZ,YX0,YX1,3.4,-1); wall('x',YX1,-YZ,YZ,3.4,-1); wall('x',YX0,-YZ,-19.5,3.4,1); wall('x',YX0,19.5,YZ,3.4,1)
L.quarter((67.9,0,-15),(67.9,0,6),(1,0,0),2.5,2.6,1.6,'concrete',name='Quarter Hof',dens=13)
def container(x0,x1,z0,z1,h,mat):
    L.box(x0,x1,.12,h,z0,z1,mat,dens=10,top=mat)
    for x in(x0,x1):
        for z in(z0,z1): L.box(x-.07,x+.07,0,h+.02,z-.07,z+.07,mat,dens=6,skip='b')
    for z in(z0,z1): L.beam((x0,h,z),(x1,h,z),.09,.09,'steel',dens=8,solid=False); L.beam((x0,.15,z),(x1,.15,z),.1,.14,mat,dens=5,solid=False)
    for x in(x0,x1): L.beam((x,h,z0),(x,h,z1),.09,.09,'steel',dens=8,solid=False)
container(43,55.2,8.4,10.84,2.6,'cont')
for z in(8.4,10.84): L.rail('Containerkante',[(43,2.66,z),(55.2,2.66,z)],'ledge')
kicker(36.2,42.2,8.45,10.8,1.75,curve=.6)
def boxcar(x0,x1,zc):
    w=2.7; y0,y1=1.05,2.95; frame(x0,x1,zc,w,1.05)
    L.box(x0,x1,.95,1.05,zc-w/2,zc+w/2,'planks',dens=6)
    for z,s in((zc-w/2,-1),(zc+w/2,1)):
        p=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; p=p if s>0 else [p[1],p[0],p[3],p[2]]; L.quad(*p,'planks',dens=9,uvrot=False)
        xm=(x0+x1)/2
        for x in np.linspace(x0,x1,7): L.box(x-.05,x+.05,y0,y1,z-.04,z+.04,'wagon',dens=5,skip='tb',solid=False)
        L.box(xm-1,xm+1,y0+.05,y1-.05,z+(-.1 if s<0 else .04),z+(-.04 if s<0 else .1),'wagon',dens=9,solid=False); L.beam((x0,y1,z),(x1,y1,z),.1,.12,'wagon',dens=6,solid=False)
    an=np.linspace(0,math.pi,11); 
    for x,s in((x0,-1),(x1,1)):
        Q=np.array([[(x,y0,zc+w/2*math.cos(a)),(x,y1+.42*math.sin(a),zc+w/2*math.cos(a))] for a in(an if s>0 else an[::-1])]); L.patch(Q,'planks',dens=8)
    P=np.array([[(x,y1+.44*math.sin(a),zc-(w/2+.07)*math.cos(a)) for a in an] for x in(x0-.12,x1+.12)]); 
    if np.cross(P[1,5]-P[0,5],P[0,6]-P[0,5])[1]<0: P=P[::-1]
    L.patch(P,'roof',dens=7); L.patch(P[::-1]-np.array([0,.03,0]),'planks',dens=4,solid=False); L.box(x0-.1,x1+.1,y1+.45,y1+.52,zc-.32,zc+.32,'planks',dens=9)
    L.rail('Güterwagen',[(x0-.1,y1+.54,zc),(x1+.1,y1+.54,zc)],'wood')
    L.box(x0,x1,0,1.0,zc-1.1,zc+1.1,'wagon',skip='tb',vis=False,light=False,surf='metal')
    for x in(x0+1.3,x0+2.8,x1-2.8,x1-1.3): wheels(x,zc)
boxcar(43.4,52.4,17.6); boxcar(53.6,62.6,17.6); track(YX0+1,YX1-1,17.6)
kicker(33.6,41.4,16.45,18.75,2.1,curve=.55)
for i in range(6): L.rail('Betonleitwand',[(42.02+i*1.56,.84,-19.2),(43.5+i*1.56,.84,-19.2)],'ledge',group='Betonleitwand') if False else None
L.rail('Betonleitwand',[(42.,.85,-19.2),(51.3,.85,-19.2)],'ledge')
L.box(42,51.3,0,.8,-19.42,-18.98,'concwall',vis=False,light=False,skip='b')
ledge(62.6,66.4,8.5,9.4,0,.48,'Hofbank')
exec(open('level_ext.py').read())
# ================= Decals (Farbe auf Boden/Wand)
def decal(name,a,b,c,d,dens=12): L.quad(a,b,c,d,'decal_'+name,uv=np.array([[(0,0),(0,1)],[(1,0),(1,1)]],float),solid=False,dens=dens)
def wd_n(name,x,y,w,h,z=-Z+.02): decal(name,(x,y,z),(x+w,y,z),(x+w,y+h,z),(x,y+h,z))
def wd_s(name,x,y,w,h,z=Z-.02): decal(name,(x+w,y,z),(x,y,z),(x,y+h,z),(x+w,y+h,z))
def wd_w(name,zc,y,w,h,x=X0+.02): decal(name,(x,y,zc+w/2),(x,y,zc-w/2),(x,y+h,zc-w/2),(x,y+h,zc+w/2))
def wd_e(name,zc,y,w,h,x=X1-.02): decal(name,(x,y,zc-w/2),(x,y,zc+w/2),(x,y+h,zc+w/2),(x,y+h,zc-w/2))
def fl(name,x0,x1,z0,z1,y=.004): decal(name,(x0,y,z1),(x1,y,z1),(x1,y,z0),(x0,y,z0),dens=18)
wd_w('depot',0,3.35,7.4,2.3); wd_n('graf1',4.4,1.0,5.2,2.2); wd_n('graf2',14,1.6,5.4,1.7); wd_s('graf3',10,.95,5.6,2.3); wd_s('graf4',-22,1.0,5.0,2.2)
wd_e('neun',-12,4.2,4.6,3.2); wd_e('graf2',12,4.0,5.6,1.8); fl('haz',12.35,12.95,-5,5); fl('haz',25.05,25.65,-5,5); fl('pfeil',-17.5,-12.5,-1.4,1.4); fl('oel',9.8,12.6,4,7); fl('oel',-24,-20.6,8,11.4); fl('oel',2,4.4,-9,-6.4); fl('zahl',26.2,30.8,-2.2,2.2)
decal('graf5',(46,.9,-YZ+.02),(54,.9,-YZ+.02),(54,3.1,-YZ+.02),(46,3.1,-YZ+.02),dens=8); decal('graf1',(YX1-.02,.8,16),(YX1-.02,.8,21),(YX1-.02,3.0,21),(YX1-.02,3.0,16),dens=8)
decal('graf4',(52,.35,10.86),(47,.35,10.86),(47,2.35,10.86),(52,2.35,10.86),dens=8) if False else decal('graf4',(47,.4,10.87),(52,.4,10.87),(52,2.4,10.87),(47,2.4,10.87),dens=8)
L.grp=1; exec(open('decal_ext.py').read()); L.grp=0
# ================= Spielobjekte
B=lambda *a:[list(a[:3]),list(a[3:])]
game=dict(start=dict(pos=[-30,3,0],dir=[1,0,0]),yard_start=dict(pos=[36,0,2],dir=[1,0,0]),
 letters=[['D',[-6.25,4.0,13.4]],['E',[-14,1.95,-13.5]],['P',[0,3.1,0]],['O',[29.6,5.6,-11]],['T',[50,2.0,-12.8]]],
 tape=[53,4.7,17.6],
 cash=[[-16,1.2,7.6],[-16,1.2,-9.2],[0,1.3,7.4],[17,1.4,-14.2],[21,1.4,-14.2],[-29.8,4.6,11],[-29.8,4.6,-12],[19,1.4,0],[-5.4,4.2,15.5],[5.4,4.2,12],[29.8,4.8,12],[-11,3.2,-18.4],[-1.3,1.9,-16.3],[18,3.9,14.6],[-18,3.9,13.4],[49,3.4,10.84],[41,1.6,-9.5],[59,1.8,-4.5],[67.6,4.2,-4],[46.5,1.5,-19.2],[64.5,1.2,8.9],[70.6,3.4,2]],
 crates=[[-19.6,1.15,-17.6],[-8.2,1.15,-14.6],[25.6,0,-17.2],[25.6,0,12.4],[-25.6,0,13.2]],
 gate=dict(x=32.25,z0=-4,z1=4,h=4.5),
 gaps=[dict(name='Torsprung',pts=1000,a=B(28,2,-14,32,9,-5),b=B(28,2,5,32,9,14),both=True),
  dict(name='Beckensprung',pts=500,a=B(9,-1.2,-6,16,3,6),b=B(22.4,-1.2,-6,29,4,6),both=True),
  dict(name='Über die Funbox',pts=400,a=B(-9,0,-5,-3.4,3,5),b=B(3.6,0,-5,10,3,5),both=True),
  dict(name='Treppensprung',pts=300,a=B(-8,1,-19,-2.2,3.5,-13),b=B(-.4,-.1,-19,7,.6,-13),both=False),
  dict(name='Rampe auf Wagen',pts=250,a=B(7,.2,-17.2,10.7,2,-14),b=B(12,1.05,-17.2,24,2,-14),both=False),
  dict(name='Kranbahn auf Deck',pts=750,a=B(-31,2.9,12.5,-6,5,14.3),b=B(-7.2,2.5,10,-4.6,4,18),both=False,rail=True),
  dict(name='Halfpipe-Ausstieg',pts=600,a=B(-7.2,.5,10,7.2,8,18),b=B(6,2.9,14,30,4.5,15.2),both=False,rail=True),
  dict(name='Containersprung',pts=600,a=B(38,.5,8,43,4,11.2),b=B(43,2.5,8,55.4,4,11.2),both=False),
  dict(name='Zugdach',pts=1000,a=B(37,.8,16,42.5,5,19),b=B(43,2.8,16,53,5,19),both=False),
  dict(name='Kupplungssprung',pts=800,a=B(49,2.8,16,52.8,6,19),b=B(53.2,2.8,16,58,6,19),both=False),
  dict(name='Bowl-Transfer',pts=900,a=B(40,-3,-14,47,2,0),b=B(53,-3,-14,60,2,0),both=True)])
exec(open('game_ext.py').read())
if __name__=='__main__':
    pack(L,2048,0); pack(L,2048,1)
    os.makedirs('lvl',exist_ok=True)
    # Für Blender + Godot: gemeinsames Rohformat
    np.savez_compressed('lvl/patches.npz',n=len(L.p),**{f'P{i}':p['P'] for i,p in enumerate(L.p)},**{f'u{i}':p['uv'] for i,p in enumerate(L.p)},**{f'l{i}':p.get('uv2',np.zeros(p['P'].shape[:2]+(2,))) for i,p in enumerate(L.p)})
    zone=lambda p:'k' if p['grp']==1 and p['P'][...,1].max()<1.0 and abs(p['P'][...,1].min()+.02)>.004 else 'a'
    json.dump([dict(mat=p['mat'],vis=bool(p['vis']),grp=p['grp'],zone=zone(p)) for p in L.p],open('lvl/patches.json','w'))
    by={}
    for s,T in L.col: by.setdefault(s,[]).append(T)
    cj={}
    with open('lvl/collision.bin','wb') as f:
        off=0
        for s,T in by.items(): T=np.concatenate(T).astype('<f4'); f.write(T.tobytes()); cj[s]=[off,len(T)]; off+=len(T)
    game['rails']=L.rails; game['collision']=cj; json.dump(game,open('lvl/level.json','w'),ensure_ascii=False)
    print('Patches',len(L.p),'Kollisionsdreiecke',off,'Rails',len(L.rails),'Sichtdreiecke',sum((p['P'].shape[0]-1)*(p['P'].shape[1]-1)*2 for p in L.p if p['vis']))
