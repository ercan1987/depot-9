# ================= Achterbahn „Donnerpfeil“
SX,SYT=52.,1.6
A_=[(SX,SYT,22),(SX,SYT,15),(SX,SYT,8),(SX,SYT,3),(SX,2.4,-1.),(SX,6.2,-6.2),(SX,13.4,-15.4),(SX,20.6,-24.6),(SX-.1,24.3,-30.2),(50.6,25.5,-35),(46.6,25.6,-38.8),(41,25.1,-40.2),(35.6,21.6,-40.4),(30,14,-40.3),(24.5,7.0,-40),(18.5,3.7,-39.5),(12,3.3,-39)]
R_=6.6; th=np.linspace(0,2*math.pi,29); LP=[(5.5-R_*.94*math.sin(a)*(1-.10*math.cos(a))-1.0*a/(2*math.pi),3.3+R_*(1-math.cos(a)),-38.6+4.0*(a/(2*math.pi))) for a in th]
B_=[(-3,3.3,-34.5),(-10,4.6,-34.5),(-17,8.8,-34.7),(-23.5,11.0,-34.9),(-30,9.6,-35.3),(-38,5.2,-35.6),(-45.5,3.6,-33.6),(-50.6,3.7,-28.2),(-52,4.6,-21.5),(-50.4,5.7,-15.4),(-46.6,6.0,-10.8),(-44.6,5.7,-6.2),(-44.5,5.2,3),(-44.5,5.4,12),(-44.5,6.9,20)]
hx=[(-50.5+6*math.cos(a),7.7-4.1*(a/(2*math.pi)),26.5+6*math.sin(a)) for a in np.linspace(0,2*math.pi,17)]
C_=[(-43.6,3.4,32.6),(-39,3.5,37.6),(-31,4.9,39.8),(-21,8.4,39.4),(-10.5,10.4,38.),(0,10.7,37.4),(10,9.8,37.9),(20,6.4,39.4),(29,3.9,40.4),(38,3.6,40),(45.4,3.3,37.4),(50,2.7,33),(51.7,2.0,28.4),(SX,SYT,25)]
DS=.5; TC=crv(A_+LP+B_+hx+C_,DS,True,1.0); TT_=tang(TC,True); NT=len(TC); DST=np.linalg.norm(np.diff(np.concatenate([TC,TC[:1]]),axis=0),axis=1); TL=DST.sum(); DSr=TL/NT
kap=(np.roll(TT_,-1,0)-np.roll(TT_,1,0))/(2*DSr); kap=gsm(kap,3,True); ytop=TC[:,1].max(); v2=np.maximum(2*9.81*(ytop-TC[:,1])*.86+16,16)
nl=lambda q:int(np.argmin(np.linalg.norm(TC-np.array(q),axis=1)))
i_l0,i_l1=nl(LP[0]),nl(LP[-1]); inl=np.zeros(NT); inl[i_l0:i_l1+1]=1
kh=kap.copy(); kh[:,1]=0; kv=np.where(inl[:,None]>0,kap,kh*.75); a_=np.array([0,9.81,0])+kv*v2[:,None]; TU_=nrm(a_-(a_*TT_).sum(1)[:,None]*TT_); TU_=nrm(gsm(TU_,5,True)); TU_=nrm(TU_-(TU_*TT_).sum(1)[:,None]*TT_); TR_=np.cross(TT_,TU_)
print('Achterbahn %.0f m, Punkte %d, Höhe %.1f, min Hoch.y %.2f, Looping %d-%d'%(TL,NT,ytop,TU_[:,1].min(),i_l0,i_l1))
Zn('Bahn')
rohr(TC,TT_,TU_,.055,(-.55,0),'rot',6,closed=True); rohr(TC,TT_,TU_,.055,(.55,0),'rot',6,closed=True); rohr(TC,TT_,TU_,.15,(0,-.42),'rot',7,closed=True,dens=5)
for i in range(0,NT,3):   # Schwellen
    c,u,r=TC[i],TU_[i],TR_[i]
    for s in(-1,1): L.beam(c+r*s*.55-u*.03,c-u*.40+r*s*.05,.05,.07,'rot',up=TT_[i],solid=False,dens=3)
# Stützen
KEEP=[(18,42,-13,3),(-9,9,-1,17),(-7,7,22,44),(-20,20,33.4,40.2),(-18.5,-7,-10,-4),(41.6,45.8,7,27),(47,51.2,-1,30),(-41.2,-27.5,-8.5,14.5),(-43.5,-22.5,-31,-19),(23,42,26,31.5),(-39,-19,19,34)]
free=lambda x,z:not any(a<x<b and c<z<d for a,b,c,d in KEEP)
last=-99; SUPP=[]
for i in range(NT):
    if inl[i] and 4.6<TC[i][1]: continue
    if (i-last)*DSr<(8.5 if TC[i][1]<14 else 7) or TU_[i][1]<.55: continue
    c=TC[i]-TU_[i]*.45; x,z=c[0],c[2]
    if TC[i][1]<2.3: continue
    if not free(x,z):   # seitlich ausweichen
        ok=False
        for s in(1.4,-1.4,2.6,-2.6,4,-4):
            r=TR_[i]*[1,0,1]; r/=np.linalg.norm(r); q=c+r*s
            if free(q[0],q[2]) and abs(q[0])<BX-.6 and abs(q[2])<BZ-.6: ok=True; break
        if not ok: continue
        SUPP.append((q[0],q[2],c)); 
    else: SUPP.append((x,z,c))
    last=i
for x,z,c in SUPP:
    w=.15 if c[1]>9 else .11; top=np.array([x,c[1]-.0,z]) if (abs(x-c[0])+abs(z-c[2]))<.05 else np.array([x,c[1]-1.2,z])
    L.tube([(x,0,z),tuple(top)],w,'creme',seg=8,dens=4,solid=True)
    if top[1]<c[1]-.5: L.tube([tuple(top),tuple(c)],w*.8,'creme',seg=7,dens=4)
    if c[1]>9:
        d=TR_[int(np.argmin(np.linalg.norm(TC-c,axis=1)))]*[1,0,1]; d/=np.linalg.norm(d); k=min(4.2,c[1]*.24)
        for s in(-1,1):
            f=np.array([x,0,z])+d*s*k
            if free(f[0],f[2]) and abs(f[0])<BX-.4 and abs(f[2])<BZ-.4: L.tube([tuple(f),(x,c[1]*.80,z)],w*.8,'creme',seg=6,dens=3,solid=True)
    lathe((x,0,z),[(.36,0),(.30,.16),(0.01,.16)],'concrete',lambda p,x=x,z=z:(p[0]-x,.6,p[2]-z),seg=10,parts=1,dens=5,solid=False)
for s,i in((-1,i_l0+int(R_*1.35/DSr)),(1,i_l1-int(R_*1.35/DSr))):   # Looping-Böcke
    c=TC[i]; xx=c[0]+s*3.6; 
    for dz in(-1.6,1.6): L.tube([(xx+s*.8,0,c[2]+dz),tuple(c-TU_[i]*.5)],.14,'creme',seg=7,dens=4,solid=True)
i=(i_l0+i_l1)//2; c=TC[i]
for s in(-1,1): L.tube([(c[0]+s*1.2,0,c[2]+s*5.4),(c[0]+s*.2,c[1]+.6,c[2]+s*1.4),tuple(c-TU_[i]*.5)],.14,'creme',seg=7,dens=4)
L.rail('Achterbahn',[tuple(TC[k]+TU_[k]*.055) for k in range(0,NT,2)],'metal',closed=True)
L.rails[-1]['ups']=[[round(float(c),3) for c in TU_[k]] for k in range(0,NT,2)]
