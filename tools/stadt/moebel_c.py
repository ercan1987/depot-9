# Möbel, Bäume und Laternen an den Straßen verteilen; Lampenlicht-Karte
import cv2; MOE={}; q_=np.random.default_rng(303); LAMP=[]; FEST=[]   # FEST: Hindernisse [x,z,Radius,Höhe]
KOL=dict(Laterne=(.16,6.),Hydrant=(.20,.75),Muell=(.30,.94),Briefkasten=(.30,1.25),Zeitung=(.24,1.05),Parkuhr=(.10,1.3),Ampel=(.17,5.),Poller=(.12,.9),Baum_0=(.18,4.),Baum_1=(.18,4.),Baum_2=(.18,4.))
def setz(t,x,z,yaw=0.,y=None,sc=1.,hue=None):
    if y is None and UFREI.contains(sg.Point(x,z)): return
    y=GY if y is None else y; MOE.setdefault(t,[]).append([x,y,z,yaw,sc,q_.random() if hue is None else hue])
    if t in KOL: rr,hh=KOL[t]; a=np.linspace(0,math.tau,7)[:-1]; M.prisma([(x+rr*math.cos(k),z+rr*math.sin(k)) for k in a],y,y+hh*sc,'schwarz',skip='b',solid='metal' if t[:4]!='Baum' else 'wood',vis=False)
    if t=='Laterne': LAMP.append((x-math.sin(yaw)*1.55,z-math.cos(yaw)*1.55,(1.,.70,.40),1.,8.))
    if t=='Bank':
        c,s=math.cos(yaw),math.sin(yaw); R=lambda a,b:(x+a*c+b*s,z-a*s+b*c); M.prisma([R(-1,-.25),R(1,-.25),R(1,.25),R(-1,.25)],y,y+.46,'holz',solid='wood',vis=False); M.prisma([R(-1,.27),R(1,.27),R(1,.35),R(-1,.35)],y+.46,y+.98,'holz',solid='wood',vis=False); M.rail('Parkbank',[(R(-1,-.22)[0],y+.48,R(-1,-.22)[1]),(R(1,-.22)[0],y+.48,R(1,-.22)[1])],'wood')
gyaw=lambda n:math.atan2(-n[0],-n[1])
def strassenrand():
    for b in BL:
        if b['v'] in('park',): continue
        g=b['gw']; Q=ecken(g) if b['v']!='ufer' else np.array(sg.Polygon(g.interiors[0]).exterior.coords)[:-1]; k=0
        for a,c in zip(Q,np.r_[Q[1:],Q[:1]]):
            L=np.linalg.norm(c-a)
            if L<16: continue
            u=(c-a)/L; n=aussen(a,c,g); ins=-n*.95; s=8.; k+=1
            while s<L-7.5:
                p=a+u*s+ins; i=int(round(s/6.)); yaw=gyaw(n)
                if b['v']=='ufer':
                    if i%5==0: setz('Laterne',*p,yaw)
                    elif i%5 in(2,3): setz('Baum_%d'%q_.integers(3),*p,q_.uniform(0,6),sc=q_.uniform(.85,1.2))
                else:
                    if i%4==0: setz('Laterne',*p,yaw)
                    elif i%2==1 and b['v']!='hafen' and q_.random()<.72: setz('Baum_%d'%q_.integers(3),*p,q_.uniform(0,6),sc=q_.uniform(.75,1.1)); M.poly(affinity.rotate(sg.box(p[0]-.7,p[1]-.7,p[0]+.7,p[1]+.7),0),GY+.012,'erde',2.,solid=None)
                    else:
                        t=q_.choice(['Hydrant','Muell','Briefkasten','Zeitung','Parkuhr','Parkuhr','Muell','-','-','-']); t!='-' and setz(t,*p,yaw+(math.pi if t in('Briefkasten','Zeitung') else 0))
                        if q_.random()<.10: d=n*-2.6; setz('Bank',*(p+d*.0+n*-.6),yaw+math.pi)
                s+=6.
    for x,z in kreuz:
        for sx,sz,yaw in((1,1,math.pi/2),(-1,-1,-math.pi/2)):
            p=(x+sx*(AB/2+.8),z+sz*(SB/2+.8))
            if any(b['gw'].contains(sg.Point(*p)) for b in BL if abs(b['x']-p[0])<70 or b['v']=='ufer') and not BRWB.contains(sg.Point(*p)): setz('Ampel',*p,yaw)
strassenrand()
for x,z,nx,nz,l in LADEN:
    c=[(1.,.85,.62),(1.,.55,.35),(.55,.8,1.),(1.,.35,.6),(.5,1.,.7)][q_.choice(5,p=[.55,.15,.12,.10,.08])] if 60<x<300 and 0<z<190 else (1.,.80,.55); LAMP.append((x+nx*1.2,z+nz*1.2,c,.42 if not(60<x<300 and 40<z<190) else .8,4.5))
def lampenkarte():
    h,w=704,1024; A=np.zeros((h,w,3),'f4'); G={}
    for x,z,c,i,rad_ in LAMP: G.setdefault(rad_,[]).append((x,z,c,i))
    for R_,L in G.items():
        B_=np.zeros((h,w,3),'f4')
        for x,z,c,i in L:
            u,v=x+512-.5,z+352-.5; iu,iv=int(u),int(v); fu,fv=u-iu,v-iv
            for a in(0,1):
                for b in(0,1): 0<=iv+b<h and 0<=iu+a<w and B_.__setitem__((iv+b,iu+a),B_[iv+b,iu+a]+np.array(c)*i*(fu if a else 1-fu)*(fv if b else 1-fv))
        for sg_,wt in((R_*.28,.9),(R_*.62,1.6),(R_*1.3,1.5)): A+=cv2.GaussianBlur(B_,(0,0),sg_)*wt*sg_*sg_*.55
    A*=2.0; print('Lampen',len(LAMP),'max',A.max(),'Median',np.median(A)); cv2.imwrite('out/lampen.png',(np.sqrt(np.clip(A/5.,0,1))*255+.5).astype(np.uint8)[...,::-1])
