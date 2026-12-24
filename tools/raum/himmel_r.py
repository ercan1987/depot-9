# Weltall-Panorama: Sterne, Milchstraße, farbiger Nebel, große Erde mit Wolken, Lufthülle und Stadtlichtern, Mond. Sonne bei u=.5
import cv2,numpy as np
H,W=2048,4096
vec=lambda a,e:np.array([np.cos(np.radians(e))*np.cos(np.radians(a)),np.sin(np.radians(e)),np.cos(np.radians(e))*np.sin(np.radians(a))]); SUN=vec(0,33.)
G=[np.random.default_rng(s).random((64,64,64)).astype('f') for s in(1,2,3)]
import ctypes,os
os.path.exists('/tmp/fb.so') or os.system('gcc -O3 -march=native -ffast-math -shared -fPIC fb.c -o /tmp/fb.so -lm')
C_=ctypes.CDLL('/tmp/fb.so')
def fb(P,o,k=0):
    P=np.ascontiguousarray(P,'f'); r=np.empty(P.shape[:-1],'f'); C_.fb(P.ctypes.data_as(ctypes.c_void_p),r.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(r.size),o,G[k].ctypes.data_as(ctypes.c_void_p)); return r
ss=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
MN=vec(63.,52.)
r=np.random.default_rng(7); S=np.zeros((H,W,3),'f'); n=5200; v=r.normal(size=(n,3)); v/=np.linalg.norm(v,axis=1)[:,None]; m=10**(-r.random(n)*2.0)*2.2; dicht=np.exp(-((v@MN)/.25)**2)
for i in range(n):
    if r.random()>.45+.55*dicht[i]: continue
    y=int((90-np.degrees(np.arcsin(v[i,1])))/180*H)%H; x=int((np.arctan2(v[i,2],v[i,0])/(2*np.pi)+.5)*W)%W; c=np.array([[1,.95,.9],[1,.78,.55],[.68,.82,1],[1,1,1]][r.integers(0,4)]); S[y,x]+=c*m[i]*2.4
    if m[i]>1.0: cv2.circle(S,(x,y),1,(c*m[i]*1.2).tolist(),-1,cv2.LINE_AA)
ST=cv2.GaussianBlur(S,(0,0),.75)*2.2+cv2.GaussianBlur(S,(0,0),3.)*1.2; del S
def streifen(y0,y1):
    el=np.radians(90-(np.arange(y0,y1)+.5)/H*180)[:,None]*np.ones((1,W)); az=(((np.arange(W)+.5)/W-.5)[None]*2*np.pi)*np.ones((y1-y0,1)); D=np.stack([np.cos(el)*np.cos(az),np.sin(el),np.cos(el)*np.sin(az)],2).astype('f')
    a=np.ones((y1-y0,W,3),'f')*np.array([.0035,.0045,.0085],'f')
    # Milchstraße und Nebel
    MN=vec(63.,52.); b=np.abs(D@MN).astype('f'); warp=fb(D*3.+5,4); q=fb(D*6.+9,6,1); band=np.exp(-((D@MN+(warp-.5)*.30)/.20)**2); staub=ss(fb(D*9+3,5,2),.50,.66)*np.exp(-((D@MN+(warp-.5)*.2)/.07)**2)
    a+=(band*(.25+1.2*q**2)*(1-.85*staub))[...,None]*np.array([.060,.055,.075],'f')
    n1=ss(fb(D*2.2+21,5,1),.50,.76)*ss(fb(D*5.+2,5),.35,.7); n2=ss(fb(D*2.0+43,5,2),.50,.78)*ss(fb(D*5.5+12,5,1),.35,.7); a+=n1[...,None]*np.array([.115,.036,.018],'f')*1.1+n2[...,None]*np.array([.010,.070,.085],'f')*1.1
    a=a+ST[y0:y1]
    # Mond
    MO=vec(-150.,34.); ca=D@MO; R=np.radians(3.1); mk=ca>np.cos(R)
    def kugel(C,ang):   # Schnitt mit Einheitskugel, deren Rand unter dem Winkel ang erscheint
        d=1/np.sin(ang); b_=D@C*d; disc=b_*b_-(d*d-1); hit=(disc>0)&(b_>0); t=b_-np.sqrt(np.maximum(disc,0)); N_=D*t[...,None]-C*d; rho=np.sqrt(np.maximum(d*d-b_*b_,0)); return hit,N_,rho,b_
    hit,N_,rho,_=kugel(MO,R); l=np.clip(N_@SUN,0,1); t=fb(N_*4+3,5); kr=fb(N_*14,3,1); a=np.where(hit[...,None],(.55+.7*t-.35*ss(fb(N_*2+8,4,2),.5,.6)+.3*(kr-.5))[...,None]*np.array([.62,.60,.57])*(l**.8)[...,None]*.9+.004,a)
    # Erde
    EA=np.radians(50.); ED=vec(118.,-19.); hit,N_,rho,bb=kugel(ED,EA); l=N_@SUN; P=N_*2.1+11; land=fb(P+.35*fb(P*2,3,1)[...,None],7); L_=ss(land,.515,.535); trock=fb(P*1.7+4,5,2); lat=np.abs(N_@vec(20,68)); wald=np.array([.040,.082,.030]); wueste=np.array([.36,.25,.13]); eis=np.array([.80,.85,.90])
    c=wald*(1-ss(trock,.45,.58))[...,None]+wueste*ss(trock,.45,.58)[...,None]; c=c*(.65+.7*fb(P*9,4))[...,None]; meer=np.array([.008,.040,.105])*(1+.9*ss(land,.46,.515))[...,None]+np.array([.0,.03,.03])*ss(land,.49,.515)[...,None]; o=meer*(1-L_)[...,None]+c*L_[...,None]; e=ss(lat+.10*(trock-.5),.80,.86); o=o*(1-e)[...,None]+eis*e[...,None]
    w=N_*2.6+31; w=w+1.0*(fb(w*1.1,4,1)[...,None]-.5)*np.array([1.,.4,1.]); wo=fb(w*np.array([1.,1.7,1.]),8); wo=ss(wo,.485,.67)*(.55+.6*fb(w*5,5,2)); wo=np.clip(wo*1.15,0,1); schatten=1-.35*np.clip(fb(w*np.array([1.,1.7,1.])+.03,5)-.5,0,1)*4*0
    tag=ss(l,-.10,.22); licht=np.clip(l,0,1)[...,None]*np.array([1.,.96,.90])*1.55; dm=np.array([1.,.55,.30])*(ss(l,-.12,.06)*(1-ss(l,.06,.30)))[...,None]*.35
    half=N_*0+SUN-D; half/=np.linalg.norm(half,axis=2,keepdims=True); glanz=np.clip((N_*half).sum(2),0,1)**90*(1-L_)*(1-wo)*tag
    E=o*licht+glanz[...,None]*np.array([1.,.86,.62])*.8; E=E*(1-wo)[...,None]+wo[...,None]*(np.array([.86,.88,.92])*licht*.72+dm*.6)
    st=ss(fb(P*26,3,1),.60,.72)*ss(land,.52,.56)*ss(fb(P*3,3,2),.48,.6)*(1-ss(l,-.16,-.02))*(1-wo*.8); E+=st[...,None]*np.array([1.,.62,.25])*.55
    mu=np.clip(-(N_*D).sum(2),0,1); duns=(1-mu)**3.2; E=E*(1-.72*duns*1.)[...,None]+(duns*(.04+ss(l,-.22,.35)))[...,None]*np.array([.20,.46,1.05])*.95
    rand=np.clip((rho-1)/.040,0,None); lr=(D*bb[...,None]-ED/np.sin(EA))@SUN; hal=np.exp(-rand*3.4)*(rho>=1)*(bb>0)*(.03+ss(lr,-.25,.4)); hz=np.where(hit[...,None],E,a*(1-.6*np.exp(-rand*3.)*(rho>=1)*(bb>0))[...,None]+hal[...,None]*np.array([.16,.44,1.10])*1.1); a=hz.astype('f')
    # Sonne
    cs=np.clip(D@SUN,0,1); k=np.degrees(np.arccos(cs)); a+=(np.exp(-(k/1.1)**2)*6+np.exp(-k/3.2)*.75+np.exp(-k/14.)*.10)[...,None]*np.array([1.,.93,.80])*(~hit)[...,None]
    
    return a.astype('f')
a=np.concatenate([streifen(y,y+128) for y in range(0,H,128)])
np.save('lvl/himmel.npy',cv2.resize(a,(1024,512),interpolation=cv2.INTER_AREA)); g=1.15; a=np.clip(a*g,0,None); a=np.where(a>.6,.6+.4*(1-np.exp(-(a-.6)/.4)),a); a=np.where(a<.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055); d=np.random.default_rng(1).random(a.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(a*255+d,0,255).astype(np.uint8)[...,::-1],[1,95]); cv2.imwrite('s2.jpg',cv2.resize(cv2.imread('out/sky.jpg'),(1600,800),interpolation=cv2.INTER_AREA)); print(np.load('lvl/himmel.npy').mean((0,1)))
