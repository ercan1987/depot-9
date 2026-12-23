# Reedereilogos, Schiffsname, Kaimarkierungen, Fenster und Graffiti des Hafens (alles eigene Entwürfe)
src=open('/home/claude/park/decals_p.py').read(); exec(src[:src.index("schild('s_park'")])
W=(238,236,226,255); K=(20,24,32,255); Y=(250,196,40,255); R=(200,34,26,255); BL=(24,84,150,255); T0=(0,0,0,0)
def neu(w,h,c=T0): im=Image.new('RGBA',(w,h),c); return im,ImageDraw.Draw(im)
def fit(s,fo,h,w):
    while f(fo,h).getlength(s)>w: h-=2
    return f(fo,h)
# --- Reedereien: Symbol + Name, 1008x240
def stern(d,x,y,r,c,n=5,q=.42): d.polygon([(x+r*(1 if j%2==0 else q)*math.sin(j*math.pi/n),y-r*(1 if j%2==0 else q)*math.cos(j*math.pi/n)) for j in range(2*n)],fill=c)
def s0(d,x,y,r): stern(d,x,y,r,W,4,.28); d.ellipse((x-r*.2,y-r*.2,x+r*.2,y+r*.2),fill=R)
def s1(d,x,y,r):
    d.ellipse((x-r*.6,y-r*.9,x+r*.6,y+r*.2),fill=W); [d.arc((x-r*.95+i*r*.38,y-r*.2,x-r*.45+i*r*.38,y+r*.95),0 if i%2 else 180,360 if not i%2 else 180,fill=W,width=int(r*.17)) for i in range(5)]; [d.ellipse((x+g*r*.24-r*.1,y-r*.4,x+g*r*.24+r*.1,y-r*.2),fill=K) for g in(-1,1)]
def s2(d,x,y,r): d.pieslice((x-r,y-r*.7,x+r*.7,y+r*.9),180,360,fill=W); d.polygon([(x+r*.45,y+r*.12),(x+r,y-r*.65),(x+r*1.05,y+r*.0)],fill=W); d.ellipse((x-r*.62,y-r*.25,x-r*.46,y-r*.09),fill=K); d.arc((x-r*.9,y-r*1.15,x-r*.1,y-r*.5),200,340,fill=W,width=int(r*.12))
def s3(d,x,y,r): d.arc((x-r,y-r*.4,x,y+r*.6),190,350,fill=W,width=int(r*.2)); d.arc((x,y-r*.4,x+r,y+r*.6),190,350,fill=W,width=int(r*.2))
def s4(d,x,y,r): d.regular_polygon((x,y,r),6,30,fill=Y); d.regular_polygon((x,y,r*.55),6,30,fill=K)
def s5(d,x,y,r): [d.polygon([(x-r,y-r*.8+i*r*.62),(x+r,y-r*1.05+i*r*.62),(x+r,y-r*.72+i*r*.62),(x-r,y-r*.47+i*r*.62)],fill=W) for i in range(3)]
def s6(d,x,y,r): d.ellipse((x-r,y-r,x+r,y+r),outline=W,width=int(r*.16)); d.line((x,y-r*.75,x,y+r*.6),fill=W,width=int(r*.16)); d.line((x-r*.35,y-r*.35,x+r*.35,y-r*.35),fill=W,width=int(r*.14)); d.arc((x-r*.6,y-r*.3,x+r*.6,y+r*.65),10,170,fill=W,width=int(r*.16))
def s7(d,x,y,r): d.rectangle((x-r*.8,y-r*.8,x+r*.8,y+r*.8),fill=W); d.rectangle((x-r*.42,y-r*.42,x+r*.42,y+r*.42),fill=R)
for i,(n,s,fo) in enumerate((('NORDWIND',s0,A),('HANSA KRAKE',s1,A),('BLAUWAL',s2,A),('MÖWE LOGISTIK',s3,B),('PIPLINE',s4,A),('SANDBANK & SÖHNE',s5,B),('KLABAUTER CARGO',s6,A),('KISTENWERK',s7,A))):
    im,d=neu(1008,240); s(d,130,122,96); d.text((258,126),n,font=fit(n,fo,150,730),fill=W,anchor='lm'); d.text((262,222),'KWU %d%03d %d · MAX 30480 KG'%(i+2,137*i%999,i),font=f(B,19),fill=W,anchor='ls'); out(f'logo{i}',im,30+i,.45)
im,d=neu(1024,280); txt(d,(512,140),'MEGA',f(A,250),Y,8,R); out('mega',im,51,.35)
im,d=neu(1024,210); txt(d,(512,108),'HOFFNUNG III',fit('HOFFNUNG III',A,190,990),W); out('name',im,52,.35)
im,d=neu(1024,244); txt(d,(512,80),'HOFFNUNG III',fit('HOFFNUNG III',A,140,900),W); txt(d,(512,196),'KAP KLABAUTER',f(A,70),W); out('name_h',im,53,.3)
im,d=neu(1024,120); txt(d,(512,62),'SPEICHER 7',f(A,108),W); out('speicher7',im,54,.4)
im,d=neu(1024,82); txt(d,(512,42),'GRETA  ·  60 t  ·  KRANFÜHRER GESUCHT',fit('GRETA  ·  60 t  ·  KRANFÜHRER GESUCHT',A,70,1000),K); out('kran_name',im,55,.2)
for n,s,bg,fg,g in(('s_fisch','FISCH-FIETE',BL,W,61),('s_brot','BRÖTCHEN & BÜCKLING',(180,40,28,255),W,62),('s_tran','TRANTÜTE – SUPPEN',(238,176,40,255),K,63)): im,d=neu(1024,108,bg); d.rectangle((5,5,1018,102),outline=fg,width=5); txt(d,(512,55),s,fit(s,A,80,960),fg); out(n,im,g,.08)
# --- Fenster
im,d=neu(256,256); d.ellipse((6,6,249,249),fill=(150,120,60,255)); d.ellipse((30,30,225,225),fill=(16,26,36,255)); d.pieslice((40,40,215,215),200,290,fill=(70,100,120,255)); d.ellipse((58,58,215,215),fill=(18,30,42,255)); [d.ellipse((128+107*math.cos(a)-7,128+107*math.sin(a)-7,128+107*math.cos(a)+7,128+107*math.sin(a)+7),fill=(90,70,34,255)) for a in np.arange(8)*math.pi/4]; im.save('decal/bullauge.png')
im,d=neu(1024,212,(196,198,190,255)); [d.rounded_rectangle((14+i*168,16,14+i*168+152,196),14,fill=(22,40,54,255)) for i in range(6)]; [d.polygon([(30+i*168,190),(90+i*168,22),(124+i*168,22),(64+i*168,190)],fill=(64,96,116,255)) for i in range(6)]; im.save('decal/bruecke_f.png')
im,d=neu(256,360,(92,74,58,255)); [d.rectangle((14+i*78,14+j*84,14+i*78+70,14+j*84+76),fill=(26+rng.integers(0,30),40+rng.integers(0,30),50+rng.integers(0,34),255)) for i in range(3) for j in range(4)]; out('speicherfenster',im,64,.0)
# --- Boden
im,d=neu(1024,420); txt(d,(512,210),'DOCK 3',f(A,380),W); out('dock3',im,71,.75)
im,d=neu(256,512); d.polygon([(128,10),(246,190),(170,190),(170,500),(86,500),(86,190),(10,190)],fill=W); out('pfeil',im,72,.7)
im,d=neu(1024,300); txt(d,(512,150),'LANGSAM',f(A,270),Y); out('langsam',im,73,.75)
im,d=neu(512,512); d.ellipse((8,8,503,503),outline=Y,width=26); txt(d,(256,262),'H',f(A,360),Y); out('hub',im,74,.6)
im,d=neu(256,1024); [d.rectangle((0,i*128,256 if i%2==0 else 150,i*128+20),fill=W) for i in range(8)]; [d.text((170,i*128+26),str(16-i),font=f(A,76),fill=W) for i in range(0,8)]; out('pegel',im,75,.4)
im,d=neu(512,64); [d.rectangle((i*64,0,i*64+36,64),fill=Y) for i in range(8)]; out('strich',im,76,.7)
im,d=neu(1024,340); txt(d,(512,110),'KEIN ZUTRITT',f(A,190),R); txt(d,(512,268),'AUSSER MIT BRETT',f(A,120),R); out('verbot',im,77,.35)
# --- Graffiti
def graf(n,s,c1,c2,seed,w=1024,h=440):
    im,d=neu(w,h); fo=fit(s,M,300,w-110); txt(d,(w/2+14,h/2+18),s,fo,(10,10,16,235),26,(10,10,16,235)); txt(d,(w/2,h/2),s,fo,c1,16,W); g=np.asarray(im).astype(float).copy(); m=(np.abs(g[...,:3]-np.array(c1[:3])).sum(2)<60)&(g[...,3]>200); y=np.linspace(0,1,h)[:,None,None]; g[...,:3]=np.where(m[...,None],np.array(c1[:3])*(1-y)+np.array(c2[:3])*y,g[...,:3]); out(n,Image.fromarray(g.astype(np.uint8)),seed,.3)
graf('g1','AHOI',(40,220,230,255),(30,60,190,255),81); graf('g2','MÖWENPICK' if False else 'MÖWENGANG',(255,214,60,255),(240,80,40,255),82); graf('g3','TIEFGANG',(255,90,170,255),(120,40,190,255),83); graf('g4','LAND IN SICHT',(120,235,110,255),(20,130,110,255),84)
# Riesenkrake als Wandbild
im,d=neu(1024,1024); C=(226,74,58,255); D=(150,30,46,255)
for i in range(8):
    a=math.pi*(i+.5)/8; P=[(512+(90+t*430)*math.cos(a+.55*math.sin(t*5+i)*t),470+(60+t*470)*math.sin(a*.98+.05)*(1-.12*math.sin(t*6+i))) for t in np.linspace(0,1,40)]
    for t,(x,y) in enumerate(P): r=64*(1-t/44)+5; d.ellipse((x-r,y-r,x+r,y+r),fill=D)
    for t,(x,y) in enumerate(P): r=54*(1-t/44)+3; d.ellipse((x-r,y-r,x+r,y+r),fill=C)
    for t,(x,y) in enumerate(P[4::4]): r=15*(1-t/12)+3; d.ellipse((x-r,y-r+10,x+r,y+r+10),fill=(250,190,160,255))
d.ellipse((292,40,732,560),fill=D); d.ellipse((304,50,720,548),fill=C); d.chord((250,300,774,470),200,340,fill=C)
for g in(-1,1): x=512+g*96; d.ellipse((x-66,300,x+66,432),fill=W); d.ellipse((x-34+g*8,334,x+30+g*8,398),fill=K); d.ellipse((x-14+g*8,344,x+2+g*8,360),fill=W); d.line((x-70,290-g*26,x+70,290+g*26),fill=D,width=24)
d.polygon([(330,120),(690,120),(640,20),(512,-6),(384,20)],fill=(24,40,84,255)); d.rounded_rectangle((300,112,724,164),24,fill=W); s6(d,512,72,40); out('krake',im,85,.35)
import glob; S=[]
for p in sorted(glob.glob('decal/*.png')): a=cv2.imread(p,-1); k=min(220/a.shape[1],150/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.full((156,226,3),110,np.uint8); m=a[...,3:]/255.; b[:a.shape[0],:a.shape[1]]=(b[:a.shape[0],:a.shape[1]]*(1-m)+a[...,:3]*m).astype(np.uint8); S.append(b)
S+=[S[0]*0]*((-len(S))%8); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+8]) for i in range(0,len(S),8)]))
