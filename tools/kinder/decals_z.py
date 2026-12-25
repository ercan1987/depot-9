# Straßenteppich, Buchstabenklötze, Tastatur, Bildschirm, Poster, Zettel und die Wachsmalwelt (alles eigene Entwürfe)
import numpy as np,math,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.makedirs('decal',exist_ok=True); FO='/home/claude/depot-9/assets/fonts/'; fnt=lambda n,s:ImageFont.truetype(FO+n+'.ttf',s); sv=lambda im,n:im.save(f'decal/{n}.png')
R=np.random.default_rng(77)
# --- Straße (Länge = Bildhöhe), bündig wiederholbar
S=512; I=Image.new('RGBA',(S,S),(92,94,100,255)); d=ImageDraw.Draw(I)
n=np.random.default_rng(1).normal(0,7,(S,S)); a=np.asarray(I).astype(int); a[...,:3]=np.clip(a[...,:3]+n[...,None],0,255); I=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(I)
for x in(14,S-26): d.rectangle([x,0,x+12,S],fill=(236,232,214,255))
d.rectangle([S/2-8,S*.12,S/2+8,S*.62],fill=(250,206,52,255)); sv(I,'strasse')
Z=I.copy(); d=ImageDraw.Draw(Z); d.rectangle([S/2-8,0,S/2+8,S],fill=(92,94,100,255)); [d.rectangle([44+i*74,S*.22,44+i*74+42,S*.78],fill=(240,238,226,255)) for i in range(6)]; sv(Z,'zebra')
Z=I.copy(); d=ImageDraw.Draw(Z); q=(S-52)/10; [d.rectangle([26+i*q,S*.36+j*q,26+(i+1)*q,S*.36+(j+1)*q],fill=(240,238,226,255) if (i+j)%2 else (24,24,28,255)) for i in range(10) for j in range(3)]; d.text((S/2,S*.80),'START',font=fnt('Anton',110),fill=(250,206,52,255),anchor='mm'); sv(Z,'start')
for k,c,b in(('A',(196,30,26),(246,232,196)),('B',(22,82,176),(246,232,196)),('C',(28,128,52),(246,232,196))):
    I=Image.new('RGBA',(384,384),(*b,255)); d=ImageDraw.Draw(I); d.rounded_rectangle([14,14,370,370],30,outline=(*c,255),width=18); d.text((192,200),k,font=fnt('Anton',290),fill=(*c,255),anchor='mm'); sv(I,'abc_'+k.lower())
# --- Tastatur
W,H=1024,512; I=Image.new('RGBA',(H,W),(20,20,24,255)); d=ImageDraw.Draw(I); rows=['1234567890-=','QWERTZUIOPÜ+','ASDFGHJKLÖÄ#','<YXCVBNM,.-^']; f=fnt('BarlowB',38); k=W/12.6; t=Image.new('RGBA',(W,H),(20,20,24,255)); d=ImageDraw.Draw(t)
for j,r in enumerate(rows):
    for i,c in enumerate(r): x=14+i*k+j*10; y=16+j*98; d.rounded_rectangle([x,y,x+k-10,y+86],12,fill=(62,64,72,255) if c not in 'WASD' else (214,120,20,255)); d.text((x+(k-10)/2,y+42),c,font=f,fill=(238,238,232,255),anchor='mm')
d.rounded_rectangle([W*.25,16+4*98,W*.72,16+4*98+76],12,fill=(62,64,72,255)); d.text((W*.485,16+4*98+38),'OLLIE',font=f,fill=(250,206,52,255),anchor='mm'); sv(t,'tasten')
# --- Bildschirm: pixeliges Skatespiel
px=Image.new('RGBA',(176,96),(70,150,210,255)); d=ImageDraw.Draw(px); [d.rectangle([x,96-h,x+w,96],fill=c) for x,w,h,c in((0,22,40,(50,70,110,255)),(24,16,56,(60,84,130,255)),(44,26,34,(50,70,110,255)),(74,14,62,(60,84,130,255)),(92,30,44,(50,70,110,255)),(126,18,58,(60,84,130,255)),(148,28,36,(50,70,110,255)))]; d.rectangle([0,78,176,96],fill=(120,120,126,255)); d.polygon([(100,78),(140,78),(140,58)],fill=(196,120,50,255)); d.ellipse([26,30,42,46],fill=(255,220,90,255))
d.rectangle([80,44,92,45],fill=(30,30,34,255)); d.rectangle([81,46,82,47],fill=(230,230,220,255)); d.rectangle([89,46,90,47],fill=(230,230,220,255)); d.rectangle([83,34,88,41],fill=(20,20,24,255)); d.rectangle([83,41,84,43],fill=(50,80,160,255)); d.rectangle([87,41,88,43],fill=(50,80,160,255)); d.rectangle([84,29,87,33],fill=(230,180,140,255)); d.rectangle([83,27,88,29],fill=(200,40,30,255)); I=px.resize((1056,576),Image.NEAREST); d=ImageDraw.Draw(I); d.text((40,26),'DEPOT 9',font=fnt('Anton',84),fill=(255,206,60,255)); d.text((1016,40),'99.990',font=fnt('Anton',56),fill=(255,255,255,255),anchor='ra'); d.text((528,520),'MAMA RUFT ZUM ESSEN  –  PAUSE?',font=fnt('BarlowB',46),fill=(255,255,255,255),anchor='mm'); sv(I,'schirm')
# --- Wachsmalzeichner
class Mal:
    def __init__(s,w,h,seed): s.w,s.h=w,h; s.a=np.zeros((h,w,4),np.float32); s.r=np.random.default_rng(seed); s.k=np.asarray(Image.fromarray((s.r.random((h//2,w//2))*255).astype(np.uint8)).resize((w,h),Image.BILINEAR),float)/255
    def _auf(s,m,c,st=1.):
        m=np.asarray(m,float)/255; m=np.clip(m*1.5-.75*(s.k>.62)*1.-.10,0,1)*st; c=np.array(c,float)/255; A=s.a; al=m+A[...,3]*(1-m); A[...,:3]=np.where(al[...,None]>0,(c*m[...,None]+A[...,:3]*(A[...,3]*(1-m))[...,None])/np.maximum(al,1e-4)[...,None],0); A[...,3]=al
    def strich(s,P,c,b=12,wackel=3):
        P=[(x+s.r.normal(0,wackel),y+s.r.normal(0,wackel)) for x,y in P]; m=Image.new('L',(s.w,s.h),0); d=ImageDraw.Draw(m); d.line(P,fill=255,width=b,joint='curve'); [d.ellipse([x-b/2,y-b/2,x+b/2,y+b/2],fill=255) for x,y in P]; s._auf(m.filter(ImageFilter.GaussianBlur(1)),c)
    def flaeche(s,P,c,w=.5,dicht=1.,b=11):
        """gekritzelte Füllung innerhalb eines Vielecks"""
        M=Image.new('L',(s.w,s.h),0); ImageDraw.Draw(M).polygon(P,fill=255); X=[p[0] for p in P];Y=[p[1] for p in P]; cx,cy=(min(X)+max(X))/2,(min(Y)+max(Y))/2; R_=math.hypot(max(X)-min(X),max(Y)-min(Y))/2+10; m=Image.new('L',(s.w,s.h),0); d=ImageDraw.Draw(m); t=-R_; L=[]; i=0
        while t<R_: e=R_*(1 if i%2 else -1); L.append((cx+e*math.cos(w)-t*math.sin(w)+s.r.normal(0,5),cy+e*math.sin(w)+t*math.cos(w)+s.r.normal(0,5))); t+=b*.78/dicht; i+=1
        d.line(L,fill=255,width=b,joint='curve'); q=np.minimum(np.asarray(m),np.asarray(M.filter(ImageFilter.MaxFilter(9)))); s._auf(Image.fromarray(q).filter(ImageFilter.GaussianBlur(1)),c,.95)
    def kreis(s,x,y,r,c,b=12,ry=None): s.strich([(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,2*math.pi+.25,26)],c,b,2.2)
    def scheibe(s,x,y,r,c,w=.5,ry=None): s.flaeche([(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,2*math.pi,24)],c,w)
    def fertig(s,n): a=s.a.copy(); sv(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8),'RGBA'),n)
SW=(38,34,40); RO=(214,44,36); GE=(250,186,30); GR=(46,140,56); BL=(44,96,204); BR=(124,76,36); HA=(246,196,160); LI=(130,60,170); OR=(240,120,24); WE=(250,250,246)
m=Mal(640,640,1); [m.strich([(320+x*170,320+y*170),(320+x*(262 if i%2 else 300),320+y*(262 if i%2 else 300))],GE if i%2 else OR,22) for i in range(16) for x,y in((math.cos(i*math.tau/16),math.sin(i*math.tau/16)),)]; m.scheibe(320,320,140,GE); m.kreis(320,320,146,OR,14); [m.scheibe(320+s*50,286,16,SW) for s in(-1,1)]; m.strich([(250,356),(284,396),(320,408),(356,396),(390,356)],SW,13); [m.scheibe(320+s*92,340,24,(244,130,110)) for s in(-1,1)]; m.fertig('m_sonne')
m=Mal(768,384,2); P=[(120,300),(60,240),(110,170),(200,170),(240,90),(360,70),(440,120),(540,100),(620,170),(700,200),(700,280),(620,310)]; m.flaeche(P,WE,.2,1.4,14); m.strich(P+[P[0]],(110,160,220),15,4); m.fertig('m_wolke')
m=Mal(1024,330,3); 
for x0,x1,h,c in((20,420,300,(120,110,150)),(300,720,240,(140,126,170)),(600,1010,290,(110,104,146))): m.flaeche([(x0,326),((x0+x1)/2,326-h),(x1,326)],c,.9,1.,13); m.strich([(x0,326),((x0+x1)/2,326-h),(x1,326)],SW,10); xm,yt=(x0+x1)/2,326-h; m.flaeche([(xm-46,yt+72),(xm,yt+4),(xm+46,yt+72),(xm+16,yt+54),(xm-12,yt+80)],WE,.3,1.6,12)
m.fertig('m_berge')
def figur(m,x,y,h,c,haar,name):   # Strichmännchen mit Pullover
    r=h*.17; m.flaeche([(x-h*.14,y-h*.62),(x+h*.14,y-h*.62),(x+h*.20,y-h*.24),(x-h*.20,y-h*.24)],c,.7,1.2); [m.strich([(x+s*h*.07,y-h*.24),(x+s*h*.10,y)],BL,13) for s in(-1,1)]; [m.strich([(x+s*h*.13,y-h*.57),(x+s*h*.30,y-h*.40)],c,12) for s in(-1,1)]; m.scheibe(x,y-h*.80,r,HA); m.kreis(x,y-h*.80,r,SW,7); [m.scheibe(x+s*r*.38,y-h*.83,6,SW) for s in(-1,1)]; m.strich([(x-r*.4,y-h*.74),(x,y-h*.71),(x+r*.4,y-h*.74)],RO,8)
    [m.strich([(x+r*math.cos(t)*.9,y-h*.80+r*math.sin(t)*.9),(x+r*math.cos(t)*1.25,y-h*.80+r*math.sin(t)*1.25)],haar,8) for t in np.linspace(math.pi*1.05,math.pi*1.95,11)]
    I=Image.fromarray((np.clip(m.a,0,1)*255).astype(np.uint8),'RGBA'); ImageDraw.Draw(I).text((x,y-h-34),name,font=fnt('BarlowB',40),fill=(*SW,255),anchor='mm'); m.a=np.asarray(I).astype(np.float32)/255
m=Mal(1024,512,4); figur(m,150,490,380,RO,BR,'PAPA'); figur(m,390,490,350,LI,GE,'MAMA'); figur(m,610,490,230,GR,OR,'ICH'); m.strich([(540,494),(680,494)],SW,12); [m.kreis(x,502,8,SW,6) for x in(560,660)]
m.scheibe(850,400,84,(150,120,90),.4,58); m.scheibe(940,330,46,(150,120,90)); [m.strich([(x,450),(x,494)],BR,14) for x in(800,840,880,910)]; m.strich([(770,390),(730,340)],BR,12); [m.flaeche([(918+s,300),(926+s,262),(944+s,296)],BR) for s in(0,30)]; [m.scheibe(930+s*22,326,5,SW) for s in(0,1)]; m.fertig('m_familie')
m=Mal(768,768,5); m.flaeche([(150,750),(150,360),(620,360),(620,750)],(246,206,120),.5,1.1,14); m.flaeche([(90,370),(385,90),(690,370)],RO,.9,1.2,15); m.strich([(150,750),(150,360),(620,360),(620,750),(150,750)],SW,13); m.strich([(90,370),(385,90),(690,370),(90,370)],SW,13); m.flaeche([(340,750),(340,540),(440,540),(440,750)],BR,1.5,1.3); m.strich([(340,750),(340,540),(440,540),(440,750)],SW,10); m.scheibe(422,650,8,GE)
for x,y in((200,440),(480,440)): m.flaeche([(x,y),(x+100,y),(x+100,y+90),(x,y+90)],(150,206,240),.4,1.2); m.strich([(x,y),(x+100,y),(x+100,y+90),(x,y+90),(x,y)],SW,10); m.strich([(x+50,y),(x+50,y+90)],SW,8); m.strich([(x,y+45),(x+100,y+45)],SW,8)
m.strich([(560,250),(560,130),(610,130),(610,296)],SW,12); [m.kreis(600+i*34,92-i*24,18+i*7,(120,120,130),9) for i in range(4)]; m.fertig('m_haus')
m=Mal(1024,660,6); P=[(150,430),(220,300),(380,260),(560,300),(700,260),(800,170),(900,160),(950,220),(900,270),(820,290),(760,400),(620,470),(420,480),(260,500)]; m.flaeche(P,GR,.6,1.3,15); m.strich(P+[P[0]],SW,12); [m.flaeche([(260+i*76,286-10*(i%2)),(300+i*76,216),(336+i*76,284)],OR,1.2,1.4) for i in range(5)]; m.strich([(150,430),(80,420),(40,360),(70,330)],GR,34); [m.flaeche([(x,470),(x+56,470),(x+50,600),(x+4,600)],GR,1.4,1.4) for x in(280,360,560,640)]; m.scheibe(880,200,15,WE); m.scheibe(884,202,8,SW); m.strich([(840,250),(900,256),(944,236)],SW,8)
for i,c in((0,GE),(1,OR),(2,RO)): m.strich([(950,226+i*12),(984,206+i*34),(1010,196+i*52)],c,17)
m.fertig('m_drache')
m=Mal(512,680,7); m.flaeche([(222,670),(230,380),(290,380),(298,670)],BR,1.4,1.4); [m.scheibe(x,y,r,GR,w) for x,y,r,w in((256,210,150,.4),(150,280,96,1.1),(364,280,96,2.),(256,320,110,.1))]; [m.scheibe(x,y,17,RO) for x,y in((180,190),(300,150),(340,260),(220,300),(130,290),(276,250))]; m.fertig('m_baum')
m=Mal(384,540,8); m.strich([(190,530),(196,400),(188,250)],GR,18); m.flaeche([(196,430),(290,370),(300,410),(220,460)],GR); [m.scheibe(190+86*math.cos(t),160+86*math.sin(t),50,LI if i%2 else (240,110,170),t) for i,t in enumerate(np.linspace(0,math.tau,8)[:-1])]; m.scheibe(190,160,46,GE); m.kreis(190,160,48,OR,9); m.fertig('m_blume')
# Zeichnungen an der Zimmerwand
m=Mal(640,860,9); m.a[...,:3]=np.array([.96,.95,.90]); m.a[...,3]=1; m.flaeche([(250,640),(250,300),(320,140),(390,300),(390,640)],(220,220,230),.6,1.3); m.strich([(250,640),(250,300),(320,140),(390,300),(390,640),(250,640)],SW,13); m.scheibe(320,340,40,(120,190,240)); m.kreis(320,340,42,SW,10); [m.flaeche([(250,520),(170,650),(250,640)] if s<0 else [(390,520),(470,650),(390,640)],RO) for s in(-1,1)]; [m.strich([(270+i*24,656),(262+i*30,760+30*(i%2))],[OR,GE,RO,GE,OR][i],20) for i in range(5)]; [m.scheibe(x,y,9,GE) for x,y in((90,120),(530,170),(140,380),(560,460),(80,560),(470,80))]; m.fertig('p_rakete')
m=Mal(860,640,10); m.a[...,:3]=np.array([.96,.95,.90]); m.a[...,3]=1; m.flaeche([(40,600),(40,470),(820,470),(820,600)],GR,.1); m.strich([(120,470),(150,560),(260,600),(600,600),(710,560),(740,470)],SW,14); figur(m,430,410,230,RO,BR,'PROFI'); m.strich([(340,418),(520,418)],SW,16); [m.kreis(x,432,10,SW,7) for x in(366,494)]; m.fertig('p_skater')
# Zettel und Schilder
def zettel(n,z1,z2,c=(255,236,120),w=640,h=360):
    I=Image.new('RGBA',(w,h),(*c,255)); d=ImageDraw.Draw(I); f=fnt('Anton',120)
    while d.textlength(z1,font=f)>w-60: f=fnt('Anton',f.size-4)
    d.text((w/2,h*.40),z1,font=f,fill=(30,28,34,255),anchor='mm'); g=fnt('BarlowB',50)
    while d.textlength(z2,font=g)>w-50: g=fnt('BarlowB',g.size-2)
    d.text((w/2,h*.78),z2,font=g,fill=(60,56,64,255),anchor='mm'); d.rectangle([0,0,w-1,14],fill=(0,0,0,22)); sv(I,n)
for n,a,b,c in(('z_auf','AUFRÄUMEN!','bis Sonntag. Diesmal wirklich. – Mama',(255,236,120)),('z_monster','MONSTERFREIE ZONE','unterm Bett: nur nach Anmeldung',(160,230,150)),('z_maus','MAUS & SOHN','Käse aller Art · bitte klopfen',(236,220,190)),('z_bahn','HAUPTBAHNHOF','Gleis 1 · fährt immer im Kreis',(120,200,240)),('z_murmel','MURMELBAHN','Einstieg oben · Ausstieg unten',(255,190,90)),('z_schrank','KLEIDERWALD','Achtung, freilaufende Socken',(230,170,220)),('z_haus','WOHNEN DE LUXE','3 Zimmer, keine Vorderwand',(255,210,200)),('z_flug','KUDDEL AIR','Abflug, wenn du drauf stehst',(170,215,250)),('z_katze','NICHT WECKEN','Katze im Dienst',(255,200,150)),('z_krakel','MEIN BILD','Vorsicht, frisch gemalt',(255,255,255)),('z_haus2','HAUSAUFGABEN','später',(255,236,120))): zettel(n,a,b,c)
print(len(os.listdir('decal')),'Schilder')
# Zeichnungen, durch die man fährt: Landschaft und Zimmer
m=Mal(780,750,21); m.a[...,:3]=np.array([.96,.95,.90]); m.a[...,3]=1; m.flaeche([(0,0),(780,0),(780,420),(0,420)],(120,190,240),.1,.8,13); m.flaeche([(0,470),(200,400),(430,470),(780,410),(780,750),(0,750)],GR,.4,1.2,15); m.scheibe(640,120,80,GE); [m.strich([(640+100*math.cos(t),120+100*math.sin(t)),(640+140*math.cos(t),120+140*math.sin(t))],OR,14) for t in np.linspace(0,math.tau,11)]; m.flaeche([(300,750),(360,470),(410,470),(520,750)],(250,206,80),1.4,1.2); [m.strich([(130+340*math.cos(t)+140,430-(250-i*26)*math.sin(t)) for t in np.linspace(.2,math.pi-.2,16)],c,22) for i,c in enumerate((RO,OR,GE,GR,BL))]; m.fertig('p_tor')
m=Mal(780,750,22); m.a[...,:3]=np.array([.96,.95,.90]); m.a[...,3]=1; m.flaeche([(0,0),(780,0),(780,470),(0,470)],(140,190,214),1.5,.9,14); m.flaeche([(0,470),(780,470),(780,750),(0,750)],BR,.05,1.1,15); m.flaeche([(290,90),(520,90),(520,280),(290,280)],WE,.4,1.4); m.strich([(290,90),(520,90),(520,280),(290,280),(290,90)],SW,14); m.strich([(405,90),(405,280)],SW,11); m.strich([(290,185),(520,185)],SW,11); m.flaeche([(40,400),(260,400),(260,560),(40,560)],RO,.6,1.2); m.strich([(40,340),(40,600)],SW,14); m.strich([(260,390),(260,600)],SW,14); m.flaeche([(560,360),(760,360),(760,390),(560,390)],OR); m.strich([(580,390),(580,600)],SW,13); m.strich([(740,390),(740,600)],SW,13); m.fertig('p_zimmer')
