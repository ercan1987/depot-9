# Tannenzweige als Mantelstreifen (waagrecht kachelbar), Rinde
from PIL import Image,ImageDraw,ImageFilter; import numpy as np, cv2, math
r=np.random.default_rng(5); W,H=2048,1024; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
def line(p,q,c,w):
    for ox in(-W,0,W): d.line((p[0]+ox,p[1],q[0]+ox,q[1]),fill=c,width=w)
def zweig(x,y,a,l,w,tief=0):
    n=max(6,int(l/9)); px,py=x,y
    for i in range(n):
        t=i/n; a+=r.normal(0,.03); nx,ny=px+math.sin(a)*l/n,py+math.cos(a)*l/n; line((px,py),(nx,ny),(52,38,28,255),max(2,int(w*(1-t)*5)))
        for s in(-1,1):
            for _ in range(3 if tief else 2):
                nl=r.uniform(16,30)*(1-.35*t); na=a+s*r.uniform(.5,1.0); v=r.uniform(.6,1.25); c=(int(24*v),int(52*v),int(38*v),255); line((nx,ny),(nx+math.sin(na)*nl,ny+math.cos(na)*nl),c,4)
        if not tief and i>1 and r.random()<.9: s=1 if i%2 else -1; zweig(nx,ny,a+s*r.uniform(.55,.95),l*r.uniform(.22,.40)*(1.15-t*.6),w*.6,1)
        px,py=nx,ny
for lay in range(2):
    for i in range(15): x=(i+.5*lay+r.uniform(-.2,.2))*W/15; zweig(x,-20,r.normal(0,.07),H*r.uniform(.78,.97)*(1. if lay else .85),1.6)
a=np.asarray(im).astype('f').copy(); al=a[...,3]/255
# dichter Kern oben, Schnee in Polstern auf den Zweigen
g=cv2.GaussianBlur(r.random((H,W)).astype('f'),(0,0),16); g=(g-g.mean())/g.std(); g2=cv2.GaussianBlur(r.random((H,W)).astype('f'),(0,0),6); g2=(g2-g2.mean())/g2.std(); v=np.linspace(0,1,H)[:,None]; dn=cv2.GaussianBlur(al,(0,0),9); gs=cv2.GaussianBlur(cv2.resize(r.random((H//2,W)).astype('f'),(W,H)),(0,0),11,sigmaY=26); gs=(gs-gs.mean())/gs.std(); sn=np.clip((.62*gs+.34*g2+.02-.5*(v<.10)+.25*np.clip((v-.75)*4,0,1))/.22,0,1)*np.clip((dn-.30)/.2,0,1); core=np.clip((.20-v)/.1,0,1); al=np.maximum(np.maximum(al,core),(sn>.35)*1.); u=np.linspace(0,1,W,endpoint=False)[None,:]; wob=.10*np.sin(v*7+u*2*np.pi*3)+.05*np.sin(u*2*np.pi*22+v*19); ph=np.abs(((u*11+wob)%1)-.5); al=al*(ph<(.52-.34*np.clip((v-.34-.10*np.sin(u*2*np.pi*4))/.66,0,1)**1.1)); base=np.where((a[...,3:]>0),a[...,:3],np.array([20,40,32])); sh=np.clip(.80+.22*(cv2.GaussianBlur(sn,(0,0),5)-.5)-.35*(np.roll(sn,-9,0)-sn),.55,1.08); snow=np.array([222,232,245])*sh[...,None]; c=base*(1-sn[...,None])+snow*sn[...,None]
o=np.dstack([c.clip(0,255),al*255]).astype('f'); o=cv2.resize(o,(1024,512),interpolation=cv2.INTER_AREA); acc=o[...,:3]*(o[...,3:]>100); w=(o[...,3]>100).astype('f')
for k in(3,7,15,31): b=cv2.blur(acc,(k,k)); q=cv2.blur(w,(k,k)); f=(w<.01)&(q>.001); acc[f]=(b/np.maximum(q,1e-4)[...,None])[f]; w[f]=1
o[...,:3]=acc; cv2.imwrite('cards/tanne.png',o.astype(np.uint8)[...,[2,1,0,3]]); m=o[...,3:]/255; cv2.imwrite('s.jpg',(o[...,[2,1,0]]*m+np.array([140,110,80])*(1-m)).astype(np.uint8))
b=cv2.imread('/home/claude/dl/tex/pine_bark/1k/pine_bark_diff_1k.jpg'); b=cv2.resize(b,(256,256)); cv2.imwrite('cards/rinde.png',np.dstack([b,np.full((256,256),255,np.uint8)]))
