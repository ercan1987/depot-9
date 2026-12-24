# Fluglinie „Luftikus“, Wegweiser, Plakate, Pistenmarkierungen, Fenster und Graffiti des Flughafens (alles eigene Entwürfe)
src=open('/home/claude/park/decals_p.py').read(); exec(src[:src.index("schild('s_park'")])
W=(240,238,228,255); K=(18,22,30,255); Y=(250,200,30,255); R=(206,36,24,255); BL=(16,62,108,255); T0=(0,0,0,0); GR=(60,190,120,255)
def neu(w,h,c=T0): im=Image.new('RGBA',(w,h),c); return im,ImageDraw.Draw(im)
def fit(s,fo,h,w):
    while f(fo,h).getlength(s)>w: h-=2
    return f(fo,h)
def pf(d,x,y,r,a,c,w=None):   # Pfeil, a in Grad
    w=w or int(r*.3); a=math.radians(a); u=(math.cos(a),-math.sin(a)); v=(-u[1],u[0]); d.line((x-u[0]*r,y-u[1]*r,x+u[0]*r*.8,y+u[1]*r*.8),fill=c,width=w)
    d.polygon([(x+u[0]*r,y+u[1]*r),(x+u[0]*r*.15+v[0]*r*.7,y+u[1]*r*.15+v[1]*r*.7),(x+u[0]*r*.15-v[0]*r*.7,y+u[1]*r*.15-v[1]*r*.7)],fill=c)
def gans(d,x,y,s,c1=W,c2=Y,br=True):
    """Wappentier: Gans mit Fliegerbrille, Schal und ausgebreiteten Schwingen"""
    P=lambda q:[(x+a*s,y+b*s) for a,b in q]
    d.polygon(P([(-.95,-.42),(-.55,-.30),(-.18,-.02),(.10,.10),(-.05,.34),(-.42,.24),(-.62,.10),(-.72,.02),(-.78,-.12),(-.88,-.22)]),fill=c1); d.ellipse((x-.52*s,y-.06*s,x+.30*s,y+.42*s),fill=c1); d.polygon(P([(-.45,.18),(-.86,.30),(-.60,.38),(-.30,.38)]),fill=c1)
    d.line(P([(.12,.14),(.34,-.08),(.46,-.30)]),fill=c1,width=int(.20*s),joint='curve'); d.ellipse((x+.32*s,y-.54*s,x+.68*s,y-.20*s),fill=c1); d.polygon(P([(.64,-.44),(.98,-.33),(.64,-.26)]),fill=c2)
    if br: d.line(P([(.33,-.42),(.68,-.42)]),fill=K,width=int(.06*s)); d.ellipse((x+.46*s,y-.51*s,x+.66*s,y-.31*s),fill=K); d.ellipse((x+.50*s,y-.47*s,x+.62*s,y-.35*s),fill=(130,210,240,255)); d.polygon(P([(.16,.02),(.40,.0),(.42,.10),(.18,.14)]),fill=R); d.polygon(P([(.20,.06),(-.12,-.20),(-.16,-.06),(.14,.14)]),fill=R)
# --- Flugzeug
im,d=neu(1008,300); txt(d,(504,150),'LUFTIKUS',fit('LUFTIKUS',A,280,980),BL); out('luftikus',im,11,.18)
im,d=neu(1024,130); txt(d,(512,66),"KÄPT'N BODENNEBEL",fit("KÄPT'N BODENNEBEL",A,110,1000),R); out('jumboname',im,12,.15)
im,d=neu(768,768); gans(d,360,420,340); out('gans',im,13,.12)
im,d=neu(1024,128); [(d.rounded_rectangle((22+i*126,20,22+i*126+74,108),30,fill=(120,124,126,255)),d.rounded_rectangle((29+i*126,27,29+i*126+60,101),24,fill=(20,30,42,255)),d.polygon([(36+i*126,92),(60+i*126,34),(76+i*126,34),(52+i*126,96)],fill=(70,96,116,255))) for i in range(8)]; im.save('decal/fenster_a.png')
im,d=neu(1024,128); [(d.rounded_rectangle((22+i*126,16,22+i*126+74,112),30,fill=(150,142,126,255)),d.rounded_rectangle((29+i*126,24,29+i*126+60,104),24,fill=(255,206,140,255)),d.rectangle((29+i*126,24+(i*37%50),29+i*126+60,24),fill=(196,186,168,255)) if False else None) for i in range(8)]; im.save('decal/fenster_i.png')
im,d=neu(1024,256); [d.polygon([(20+i*250,220),(40+i*250,40),(232+i*250,40),(250+i*250,220)],fill=(18,28,40,255)) for i in range(4)]; [d.polygon([(60+i*250,200),(120+i*250,56),(160+i*250,56),(110+i*250,200)],fill=(74,104,126,255)) for i in range(4)]; im.save('decal/cockpit.png')
im,d=neu(256,512); d.rounded_rectangle((10,10,245,501),46,outline=(110,114,118,255),width=9); d.rounded_rectangle((88,96,168,206),36,fill=(20,30,42,255)); d.rectangle((60,300,130,322),fill=R); im.save('decal/tuer.png')
# --- Schilder
def wegw(n,s,ar=None,bg=Y,fg=K,w=1024,h=150,seed=20):
    im,d=neu(w,h,bg); x=30
    if ar is not None: d.rounded_rectangle((18,16,h-2,h-16),14,fill=fg); pf(d,18+(h-20)/2,h/2,h*.30,ar,bg); x=h+24
    d.text((x,h/2+2),s,font=fit(s,A,int(h*.72),w-x-30),fill=fg,anchor='lm'); out(n,im,seed,.05)
wegw('w_gates','GATES  A 1 – A 6',45,seed=21); wegw('w_koffer','GEPÄCKAUSGABE',270,seed=22); wegw('w_dach','AUSSICHTSDACH',45,seed=23); wegw('w_feld','VORFELD · ZUTRITT NUR ROLLEND',0,seed=24); wegw('w_sicher','SICHERHEIT · BRETT AUFS BAND',0,seed=25); wegw('w_keller','GEPÄCKKELLER',270,seed=26)
for i in range(5): im,d=neu(512,150,(12,20,34,255)); d.text((24,78),'CHECK-IN',font=f(A,70),fill=W,anchor='lm'); d.text((490,78),str(i+1),font=f(A,120),fill=Y,anchor='rm'); out(f'check{i+1}',im,30+i,.03)
im,d=neu(1024,110,(12,20,34,255)); s='DUTY FREI   ·   STEUERN MUSST DU SELBST'; txt(d,(512,56),s,fit(s,A,80,980),(255,120,180,255)); out('dutyfree',im,36,.04)
im,d=neu(1024,150); s='BODENNEBEL  INTERNATIONAL'; txt(d,(512,76),s,fit(s,A,140,1010),W); out('flughafen',im,37,.12)
im,d=neu(1024,130); s='HANGAR 5  ·  LUFTIKUS TECHNIK'; txt(d,(512,66),s,fit(s,A,112,1000),W); out('hangar5',im,38,.2)
for i in range(1,4): im,d=neu(256,256,Y); txt(d,(128,132),f'A{i}',f(A,190),K); out(f'gate{i}',im,40+i,.05)
def plakat(n,t1,t2,c1,c2,seed,art):
    im,d=neu(640,900,c1); d.rectangle((0,560,640,900),fill=c2)
    if art==0: d.ellipse((380,90,560,270),fill=(255,220,120,255)); [d.polygon([(60+i*60,560),(130+i*60,360-i%3*50),(210+i*60,560)],fill=(40+i*8,110+i*6,120,255)) for i in range(7)]; d.rectangle((90,470,360,640),fill=(200,196,184,255)); [d.line((90+j*30,470,90+j*30,640),fill=(90,90,96,255),width=6) for j in range(10)]; d.ellipse((170,380,250,470),fill=(236,120,60,255))
    if art==1: gans(d,300,330,300)
    if art==2: [d.ellipse((80+i*46,240+(i*97)%200,190+i*46,330+(i*97)%200),fill=(240,240,244,255)) for i in range(10)]; d.rounded_rectangle((230,330,420,520),20,fill=(120,60,30,255)); d.arc((280,280,370,380),180,360,fill=(120,60,30,255),width=16)
    y=600
    for s,h,c in((t1,120,W),(t2,56,Y)): txt(d,(320,y+h/2),s,fit(s,A,h,590),c); y+=h+40
    d.rectangle((6,6,633,893),outline=W,width=10); out(n,im,seed,.06)
plakat('plakat1','BALKONIEN','JETZT NONSTOP – OHNE ABFLUG',(240,150,90,255),(30,70,110,255),51,0); plakat('plakat2','FLIEG MIT!','ODER ROLL HALT',(50,130,190,255),(20,40,80,255),52,1); plakat('plakat3','KOFFER WEG?','GUTE REISE, KOFFER',(110,160,200,255),(150,40,40,255),53,2)
# --- Boden
for n in('09','27'): im,d=neu(768,512); txt(d,(384,262),n,f(A,520),W); out('p'+n,im,60+int(n)%7,.55)
im,d=neu(1024,512); [d.rectangle((16+i*128,0,16+i*128+72,512),fill=W) for i in range(8)]; out('schwelle',im,65,.6)
im,d=neu(1024,64); d.rectangle((0,8,640,56),fill=W); out('mitte',im,66,.55)
im,d=neu(1024,64); d.rectangle((0,18,1024,46),fill=Y); out('taxi',im,67,.45)
im,d=neu(256,1024); [d.rectangle((0,i*128,256,i*128+64),fill=W) for i in range(8)]; out('zebra_b',im,68,.55) if False else None
im,d=neu(512,512); txt(d,(256,262),'A 4',f(A,330),Y); d.ellipse((10,10,501,501),outline=Y,width=20); out('stand',im,69,.55)
im,d=neu(1024,1024); d.ellipse((12,12,1011,1011),fill=(26,92,62,255)); d.ellipse((12,12,1011,1011),outline=W,width=34); d.ellipse((150,150,873,873),outline=Y,width=18); txt(d,(512,524),'H',f(A,640),W); out('landeplatz',im,70,.35)
im,d=neu(256,512); d.polygon([(128,10),(246,190),(170,190),(170,500),(86,500),(86,190),(10,190)],fill=Y); out('pfeil',im,72,.55)
im,d=neu(1024,300); txt(d,(512,150),'STRAHL!',f(A,260),R); out('strahl',im,73,.55)
im,d=neu(1024,340); txt(d,(512,110),'NUR FÜR KOFFER',fit('NUR FÜR KOFFER',A,190,980),R); txt(d,(512,268),'UND SKATEBOARDS',fit('UND SKATEBOARDS',A,120,960),R); out('verbot',im,77,.35)
im,d=neu(1024,420); 
for i in range(0,1024+420,26): d.line((i,0,i-420,420),fill=(150,154,158,255),width=3); d.line((i-420,0,i,420),fill=(150,154,158,255),width=3)
for i in range(4): d.rectangle((i*256,0,i*256+12,420),fill=(120,124,128,255))
d.rectangle((0,0,1024,10),fill=(130,134,138,255)); im.save('decal/zaun.png')
im=Image.new('RGBA',(1024,420),(246,240,222,255)); d=ImageDraw.Draw(im); d.rectangle((0,0,1023,419),outline=(196,34,28,255),width=26); txt(d,(512,150),'STILLGELEGT',fit('STILLGELEGT',A,200,940),(196,34,28,255)); txt(d,(512,310),'NUR DIE PISTE LÄUFT NOCH',fit('NUR DIE PISTE LÄUFT NOCH',A,110,900),(40,44,52,255)); im.save('decal/still.png')
def graf(n,s,c1,c2,seed,w=1024,h=440):
    im,d=neu(w,h); fo=fit(s,M,300,w-110); txt(d,(w/2+14,h/2+18),s,fo,(10,10,16,235),26,(10,10,16,235)); txt(d,(w/2,h/2),s,fo,c1,16,W); g=np.asarray(im).astype(float).copy(); m=(np.abs(g[...,:3]-np.array(c1[:3])).sum(2)<60)&(g[...,3]>200); y=np.linspace(0,1,h)[:,None,None]; g[...,:3]=np.where(m[...,None],np.array(c1[:3])*(1-y)+np.array(c2[:3])*y,g[...,:3]); out(n,Image.fromarray(g.astype(np.uint8)),seed,.3)
graf('g1','JETLAG',(255,120,60,255),(200,20,90,255),81); graf('g2','TURBULENZ',(60,220,240,255),(40,60,200,255),82); graf('g3','DURCHSTARTEN',(140,240,90,255),(10,130,120,255),83); graf('g4','HANDGEPÄCK',(255,214,60,255),(240,80,40,255),84)
import glob; S=[]
for p in sorted(glob.glob('decal/*.png')): a=cv2.imread(p,-1); k=min(220/a.shape[1],150/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); b=np.full((156,226,3),110,np.uint8); m=a[...,3:]/255.; b[:a.shape[0],:a.shape[1]]=(b[:a.shape[0],:a.shape[1]]*(1-m)+a[...,:3]*m).astype(np.uint8); S.append(b)
S+=[S[0]*0]*((-len(S))%8); cv2.imwrite('s.jpg',np.vstack([np.hstack(S[i:i+8]) for i in range(0,len(S),8)]))
