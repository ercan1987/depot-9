import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
F='/home/claude/work/fonts/'
def make(S,O):
    s=cv2.imread(S+'clothes/male_casualsuit06/male_casualsuit06_diffuse.png')[:,:,:3].astype(np.float32)/255
    r=cv2.imread(S+'clothes/male_casualsuit04/male_casualsuit04_diffuse.png')[:,:,:3].astype(np.float32)/255
    n=cv2.imread(S+'clothes/male_casualsuit06/male_casualsuit06_normal.png')
    ao=cv2.imread(S+'clothes/male_casualsuit06/male_casualsuit06_ao.png',0).astype(np.float32)/255
    H=s.shape[0]; ao=cv2.resize(ao,(H,H))[...,None]
    # Shirt: obere 40 % der Karte. Aufdrucke des Originals entfernen, eigener Druck
    cut=int(H*.415)
    rng=np.random.default_rng(3)
    nz=cv2.GaussianBlur(rng.normal(0,1,(H,H)).astype(np.float32),(0,0),1.2); nz=cv2.blur(nz,(9,1)); nz=nz/nz.std()
    gray=s[:cut].mean(2,keepdims=True); gray=cv2.medianBlur((gray*255).astype(np.uint8),31).astype(np.float32)[...,None]/255
    shirt=np.array([.052,.047,.045],np.float32)*(gray/.95)*(1+.18*nz[:cut,:,None])
    pr=Image.new('L',(H,cut),0); d=ImageDraw.Draw(pr)
    f=lambda z:ImageFont.truetype(F+'Anton.ttf',z)
    def pr_text(cx,cy,t,z): 
        b=d.textbbox((0,0),t,font=f(z)); d.text((cx-(b[0]+b[2])/2,cy-(b[1]+b[3])/2),t,font=f(z),fill=255)
    bx=int(H*.545); fx=int(H*.185)
    for (cx,cy,z) in ((bx,int(H*.19),150),(fx,int(H*.19),150)):
        pr_text(cx,cy,'DEPOT',z); 
        for k in range(5): d.rectangle([cx-170+k*3,cy+88+k*13,cx+170-k*40,cy+94+k*13],fill=255)
        # Rad-Zeichen
        R=62; y=cy-150; d.ellipse([cx-R,y-R,cx+R,y+R],outline=255,width=17); d.ellipse([cx-15,y-15,cx+15,y+15],fill=255)
        for a in range(6):
            import math; q=a*math.pi/3; d.line([cx+15*math.cos(q),y+15*math.sin(q),cx+R*math.cos(q),y+R*math.sin(q)],fill=255,width=9)
    p=np.array(pr).astype(np.float32)[...,None]/255*(np.clip(.93+.10*nz[:cut,:,None],0,1))
    shirt=shirt*(1-p)+np.array([.62,.78,.86],np.float32)*p
    out=s.copy(); out[:cut]=shirt
    j=r[cut:]*np.array([.62,.56,.52],np.float32); m=j.mean(2,keepdims=True); out[cut:]=m+(j-m)*.75
    out=out*(.35+.65*ao)
    cv2.imwrite(O+'suit.png',cv2.resize((np.clip(out,0,1)*255).astype(np.uint8),(1024,1024),interpolation=cv2.INTER_AREA))
    cv2.imwrite(O+'suitn.png',cv2.resize(n,(1024,1024),interpolation=cv2.INTER_AREA))
    # Schuhe: Markenzeichen entfernen, eigene Farben
    b=cv2.imread(S+'clothes/shoes06/shoes06_diffuse.png')[:,:,:3]; m=np.zeros(b.shape[:2],np.uint8)
    cv2.ellipse(m,(495,830),(62,30),0,0,360,255,-1); cv2.rectangle(m,(465,395),(580,480),255,-1); cv2.rectangle(m,(490,540),(560,650),255,-1)
    b=cv2.inpaint(b,m,9,cv2.INPAINT_TELEA).astype(np.float32)/255
    hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV); g=b.max(2,keepdims=True); blue=((hsv[...,0]>95)&(hsv[...,0]<130)&(hsv[...,1]>.45)).astype(np.float32); blue=cv2.GaussianBlur(blue,(0,0),1.5)[...,None]
    dark=g*np.array([.36,.38,.42],np.float32); gg=b.mean(2,keepdims=True)*np.array([.9,.97,1.0],np.float32)
    cv2.imwrite(O+'shoe.png',cv2.resize((np.clip(dark*blue+gg*(1-blue),0,1)*255).astype(np.uint8),(512,512),interpolation=cv2.INTER_AREA))
    k=cv2.imread(S+'skins/young_caucasian_male2/young_lightskinned_male_diffuse2.png')[:,:,:3]
    cv2.imwrite(O+'skin.png',cv2.resize(k,(1024,1024),interpolation=cv2.INTER_AREA))
    # Strickmuster
    N=256; y,x=np.mgrid[0:N,0:N].astype(np.float32); rib=np.abs(np.sin(x/N*np.pi*8)); st=np.sin(y/N*np.pi*32+np.where(np.sin(x/N*np.pi*16)>0,1,-1)*x/N*np.pi*16)
    h=(rib*.75+.25*(st*.5+.5)).astype(np.float32); gx=cv2.Sobel(np.tile(h,(3,3)),cv2.CV_32F,1,0)[N:2*N,N:2*N]; gy=cv2.Sobel(np.tile(h,(3,3)),cv2.CV_32F,0,1)[N:2*N,N:2*N]
    nn=np.stack([np.ones_like(h),gy*1.2,-gx*1.2],2); nn/=np.linalg.norm(nn,axis=2,keepdims=True); cv2.imwrite(O+'knitn.png',((nn*.5+.5)*255).astype(np.uint8))
    kc=np.array([.10,.24,.72],np.float32)*(.45+.6*h[...,None]); cv2.imwrite(O+'knit.png',(np.clip(kc,0,1)*255).astype(np.uint8))
    return dict(suit=O+'suit.png',suitn=O+'suitn.png',shoe=O+'shoe.png',skin=O+'skin.png',knit=O+'knit.png',knitn=O+'knitn.png')
