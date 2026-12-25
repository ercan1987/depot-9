# Spuknacht: riesiger Vollmond mit Hof (u=.5, 38 Grad hoch), violettblauer Himmel, grünlicher Dunst am Horizont, ziehende Wolkenfetzen
import cv2,numpy as np
H,W=2048,4096; el=np.radians(90-(np.arange(H)+.5)/H*180)[:,None]; az=((np.arange(W)+.5)/W-.5)[None]*2*np.pi; SE=np.radians(38.3)
def fbm(X,Y,oc,s):
    X,Y=np.broadcast_arrays(X,Y)
    r=np.random.default_rng(s); o=np.zeros(X.shape,'f'); t=0
    for i in range(oc): n=256; g=r.random((n,n)).astype('f'); g=np.pad(g,((0,1),(0,1)),'wrap'); u=((X*2**i)%n).astype('f'); v=((Y*2**i)%n).astype('f'); o+=cv2.remap(g,u,v,cv2.INTER_LINEAR)/1.9**i; t+=1/1.9**i
    return o/t
dy=np.sin(el); ch=np.cos(el); cs=dy*np.sin(SE)+ch*np.cos(SE)*np.cos(az); e=np.clip(np.degrees(el),0,90)
st=[(0,(.120,.200,.215)),(5,(.095,.150,.205)),(14,(.066,.090,.178)),(32,(.040,.046,.125)),(60,(.022,.026,.080)),(90,(.016,.018,.062))]
a=np.stack([np.interp(e,[s[0] for s in st],[s[1][k] for s in st]) for k in range(3)],2)*np.ones((1,W,1)); m=np.clip(cs,0,1); a+=np.array([.20,.22,.30])*(m**5*.42+m**40*.65+m**300*1.2)[...,None]
# dünne Wolkenschleier am Horizont
k=1/(np.maximum(dy,0)+.12); X=np.broadcast_to(ch*np.sin(az)*k,(H,W)); Z=np.broadcast_to(ch*np.cos(az)*k,(H,W)); q=fbm(X*1.7+30+fbm(X,Z,4,3),Z*4.2+30,6,1); d=np.clip((q-.50)/.16,0,1)*np.clip(el/.05,0,1)*np.clip(1.15-e/62,0,1); kan=np.clip(1-np.abs(q-.55)/.05,0,1); a=a*(1-.62*d[...,None])+np.array([.15,.17,.27])*(.30+1.5*m[...,None]**3)*d[...,None]*.6+np.array([.34,.36,.44])*(kan*np.clip(el/.05,0,1)*np.clip(1.15-e/62,0,1)*(m**6*.8+m**60*1.2))[...,None]*.8
# Milchstraße: Band schräg über den Norden
n=np.array([.55,.42,.72]); n/=np.linalg.norm(n); D=np.stack(np.broadcast_arrays(ch*np.sin(az),dy,ch*np.cos(az)),-1); b=np.abs(D@n); f=fbm(X*0+az*9+20,el*9+20,6,8); mw=np.exp(-(b/.13)**2)*(.35+.9*f)*(1-.75*np.clip((fbm(az*14+9,el*14+9,5,9)-.52)/.1,0,1)*np.exp(-(b/.05)**2))*np.clip((e-12)/25,0,1)*np.clip(1-m*1.2,0,1); a+=mw[...,None]*np.array([.040,.046,.066])
r=np.random.default_rng(7); s=np.zeros((H,W),'f'); cst=np.ones((H,W,3),'f')
for i in range(5200):
    v=r.uniform(.03,1); y=int(np.arccos(np.clip(1-v,-1,1))/np.pi*H*.985); x=int(r.integers(0,W))
    if y<H-1 and (r.random()<.55 or mw[min(y,H-1),x]>.35): s[y,x]=r.uniform(.12,1.)**3*2.4+.05
s=cv2.GaussianBlur(s,(0,0),.75)*4.6; a+=(s*np.clip((e-3)/14,0,1)*(1-.8*d))[...,None]*np.array([.92,.96,1.])*.62
# Mondscheibe mit Meeren
rad=np.arccos(np.clip(cs,-1,1)); R=np.radians(3.4); mm=np.clip((R-rad)/(R*.06),0,1); u=(az)*np.cos(SE)/R; v=(el-SE)/R; ma=fbm(u*1.6+50,v*1.6+50,5,12); disc=np.array([1.22,1.17,1.0])*(.42+.62*np.clip((ma-.36)/.26,0,1))[...,None]*(1-.22*np.clip(rad/R,0,1)**4)[...,None]; wk=.45*d*np.clip(1-kan,0,1); a=a*(1-mm[...,None])+disc*(1-wk[...,None])*mm[...,None]
g_=e*0+np.degrees(el)<-.05; hz=a[H//2-12]; t=np.clip(-np.degrees(el)/14,0,1)[...,None]; a=np.where(np.broadcast_to(np.degrees(el)<-.05,(H,W))[...,None],hz[None]*(1-t)*.9+np.array([.05,.075,.115])*t,a)
np.save('lvl/himmel.npy',cv2.resize(np.minimum(a,.9).astype('f'),(1024,512),interpolation=cv2.INTER_AREA)); c=np.where(a>.7,.7+.3*(1-np.exp(-(a-.7)/.3)),a); c=np.where(c<.0031308,c*12.92,1.055*np.maximum(c,1e-9)**(1/2.4)-.055); c=c*255+np.random.default_rng(1).random(c.shape)-.5; cv2.imwrite('out/sky.jpg',np.clip(c,0,255).astype(np.uint8)[...,::-1],[1,94]); cv2.imwrite('s2.jpg',cv2.resize(cv2.imread('out/sky.jpg')[200:1150],(1800,417))); print(np.load('lvl/himmel.npy')[:256].mean((0,1)))
