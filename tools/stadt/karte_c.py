# Übersichtskarte fürs Handy und die Minikarte: 2 Bildpunkte je Meter
import cv2,numpy as np; from plan_c import *
exec(open('loch_c.py').read()); exec(open('ubahn_c.py').read().split('def ubahn_netz')[0]); from haus_c import HOCH
S=2; W,H=1100*S,800*S; T=lambda g:np.int32([[(x+550)*S*16,(z+400)*S*16] for x,z in np.array(g.exterior.coords)]); im=np.full((H,W,3),(92,62,38),np.uint8); F=lambda g,c:[cv2.fillPoly(im,[T(q)],c,cv2.LINE_AA,4) for q in getattr(g,'geoms',[g]) if q.geom_type=='Polygon' and not q.is_empty]
F(INSEL.buffer(3),(60,42,28)); F(INSEL,(72,70,68)); C=dict(park=(74,120,72),ufer=(112,118,120),banken=(128,112,98),hafen=(112,118,128),backstein=(92,100,132),nord=(118,124,120),west=(108,108,128),leucht=(128,98,130),markt=(98,120,128))
for b in BL: F(b['gw'],tuple(int(c*.82) for c in C[b['v']]))
for h in HAUS: q=h['p']; F(affinity.translate(q,1,1.2),(45,42,42)); F(q,tuple(int(min(255,c*(1.02+.004*h['h']))) for c in C[h['v']]))
TE=affinity.scale(sg.Point(-112,-178).buffer(1,quad_segs=10),34,19).union(affinity.scale(sg.Point(-86,-188).buffer(1,quad_segs=8),20,13)); F(TE,(120,86,52)); F(sg.box(451,20,500,36),(90,120,150)); F(sg.box(451,-60,474,-54),(90,120,150)); F(sg.box(440,203,560,217),(90,88,86)); [F(beckf(k),(90,90,96)) for k in BECK]; F(sg.Point(438,-206).buffer(8),(150,150,150))
o=np.array([0,0]); L=[]
for i in range(len(UPT)): a=UPT[i]; b=UPT[(i+1)%len(UPT)]; f=lambda p:(int((p[0]+550)*S),int((p[1]+400)*S)); cv2.line(im,f(a),f(b),(70,190,120),3,cv2.LINE_AA)
from PIL import Image; Image.fromarray(im[...,::-1]).resize((W//2,H//2),Image.LANCZOS).save('/home/claude/depot-9/assets/stadt/karte.webp',quality=88); print(im.shape)
