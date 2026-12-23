# Palme und Farnbüschel als Bildkarten (gezeichnet)
src=open('/home/claude/park/pflanzen_p.py').read(); i=src.index("W,H=2048,1024"); exec(src[:i])
def wedel(d,x,y,a,L,dr,col,n=46,w0=.16):
    """gebogener Palmwedel mit Fiedern"""
    P=[]; q=a
    for i in range(n+1): P.append((x,y)); x+=math.cos(q)*L/n; y-=math.sin(q)*L/n; q-=dr/n*(1 if math.cos(a)>=0 else -1)
    for i in range(2,n):
        t=i/n; (x0,y0),(x1,y1)=P[i],P[i+1]; an=math.atan2(-(y1-y0),x1-x0); l=L*w0*2.0*math.sin(math.pi*min(1,t*.92+.08))**.7*r.uniform(.8,1.1)
        for g in(-1,1):
            b=an+g*(.95-.35*t)+r.normal(0,.06); ex,ey=x0+math.cos(b)*l,y0-math.sin(b)*l+l*.18; k=r.uniform(.7,1.15)*(.75 if g>0 else 1.); c=tuple(int(min(255,v*k)) for v in col); nx,ny=math.sin(b)*l*.055+1,math.cos(b)*l*.055+1; d.polygon([(x0-nx,y0-ny),(x0+nx,y0+ny),(ex,ey)],fill=c+(255,))
    d.line(P,fill=tuple(int(v*.8) for v in col)+(255,),width=7)
W,H=2048,2048; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); X=[W/2+60*math.sin(t*2.2) for t in np.linspace(0,1,60)]; Y=[H-t*H*.60 for t in np.linspace(0,1,60)]
back=[(a,L) for a,L in((2.9,780),(.25,780),(2.3,760),(.85,760),(1.6,640))]
for a,L in back: wedel(d,X[-1],Y[-1],a,L,1.5,(46,78,40))
for i in range(59): w=38-10*i/59; c=(112,92,66) if i%3 else (78,62,46); d.polygon([(X[i]-w,Y[i]),(X[i]+w,Y[i]),(X[i+1]+w-2,Y[i+1]),(X[i+1]-w+2,Y[i+1])],fill=c+(255,)); d.line((X[i]-w,Y[i],X[i]+w,Y[i]),fill=(60,48,36,255),width=4)
for a,L in((3.05,900),(.08,900),(2.65,900),(.5,900),(2.0,820),(1.1,820),(3.5,700),(-.35,700)): wedel(d,X[-1],Y[-1],a,L,1.55,(84,128,58))
fin(im,'palme',(1024,1024))
W,H=1536,1024; im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
for k in range(34): a=r.uniform(.25,2.9); wedel(d,W/2+r.normal(0,120),H-4,a,r.uniform(420,760)*(1-.25*abs(math.cos(a))),r.uniform(.9,1.5),[(66,110,50),(92,130,56),(50,92,58)][k%3],30,.12)
fin(im,'farn',(768,512))
