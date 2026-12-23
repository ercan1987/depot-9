# Grasbüschel und Efeu als Bildkarten (gezeichnet)
from PIL import Image,ImageDraw; import numpy as np, cv2, math
r=np.random.default_rng(3)
def fin(im,n,sz):
    a=np.asarray(im.resize(sz,Image.LANCZOS)).astype('f').copy(); al=a[...,3]/255; acc=a[...,:3]*(al>.3)[...,None]; w=(al>.3).astype('f')
    for k in(3,7,15,31,63,127): b=cv2.blur(acc,(k,k)); q=cv2.blur(w,(k,k)); f=(w<.01)&(q>.0005); acc[f]=(b/np.maximum(q,1e-5)[...,None])[f]; w[f]=1
    a[...,:3]=acc.clip(0,255); cv2.imwrite(f'cards/{n}.png',a.astype(np.uint8)[...,[2,1,0,3]])
W,H=2048,1024; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
for k in range(620):
    x=r.normal(W/2,W*.20); L=r.uniform(.35,.98)*H*math.exp(-((x-W/2)/(W*.33))**2); b=r.normal(0,.32)+(x-W/2)/W*.9; w=r.uniform(7,15); t=np.linspace(0,1,9); X=x+b*L*t**1.7; Y=H-L*t*(1-.12*abs(b)*t); v=r.uniform(.55,1.15); g=np.array([[118,122,48],[92,108,40],[168,146,70],[140,128,58]][r.integers(4)])*v
    for i in range(8): c=tuple(int(q) for q in (g*(.45+.75*t[i])).clip(0,255)); wa,wb=w*(1-t[i]),w*(1-t[i+1]); d.polygon([(X[i]-wa/2,Y[i]),(X[i]+wa/2,Y[i]),(X[i+1]+wb/2,Y[i+1]),(X[i+1]-wb/2,Y[i+1])],fill=c+(255,))
fin(im,'gras1',(512,256))
W,H=1536,1536; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
def blatt(x,y,s,a,c):
    p=[(0,-1),(.35,-.55),(.95,-.45),(.6,.05),(.7,.6),(.2,.45),(0,.7),(-.2,.45),(-.7,.6),(-.6,.05),(-.95,-.45),(-.35,-.55)]; q=[(x+s*(u*math.cos(a)-v*math.sin(a)),y+s*(u*math.sin(a)+v*math.cos(a))) for u,v in p]; d.polygon(q,fill=c+(255,)); d.line([q[0],q[6]],fill=tuple(int(k*1.35) for k in c)+(255,),width=2)
for lay in range(2):
    for s in range(34):
        x=r.uniform(40,W-40); L=H*r.uniform(.25,.97)*(1-.45*abs(math.sin(x*.004+1))); y=0; px=x
        while y<L:
            y+=r.uniform(16,30); x+=r.normal(0,9); 
            for _ in range(2): v=r.uniform(.5,1.1)*(.7 if lay==0 else 1.05); c=[(58,82,34),(76,96,38),(120,84,36),(96,104,44)][r.choice(4,p=[.45,.35,.08,.12])]; blatt(x+r.normal(0,30),y+r.normal(0,12),r.uniform(17,34),r.normal(math.pi,.7),tuple(int(q*v) for q in c))
fin(im,'efeu',(512,512))
for n in('baum2','baum3','baum1'):
    a=cv2.imread(f'cards/{n}.png',-1).astype('f'); a[...,:3]=np.clip(255*(a[...,:3]/255)**.72*1.12,0,255); cv2.imwrite(f'cards/{n}.png',a.astype(np.uint8))
S=[]
for n in('baum1','baum2','baum3','gras1','efeu','busch1'): s=cv2.resize(cv2.imread(f'cards/{n}.png',-1),(300,300)); S.append((s[...,:3]*(s[...,3:]/255.)+np.array([170,150,130])*(1-s[...,3:]/255.)).astype(np.uint8))
cv2.imwrite('s.jpg',np.hstack(S))
