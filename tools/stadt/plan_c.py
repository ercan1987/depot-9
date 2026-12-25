# Stadtplan New Fork City: Straßen, Blöcke, Viertel, Grundstücke
import numpy as np,math,json,shapely,shapely.geometry as sg; from shapely import affinity; from shapely.ops import unary_union
rnd=np.random.default_rng(1977)
# Insel zwischen x -452..452, z -322..322; Avenues Nord-Süd, Streets Ost-West
AV=[-420.,-300.,-180.,-60.,60.,180.,300.,420.]; ST=[-300.,-240.,-180.,-120.,-60.,0.,60.,120.,180.,240.,300.]; AB,SB=16.,10.; GA,GS=5.,4.   # Fahrbahnbreiten, Gehwege
B=lambda x0,z0,x1,z1:sg.box(min(x0,x1),min(z0,z1),max(x0,x1),max(z0,z1))
INSEL=sg.box(-452,-322,452,322).buffer(-14).buffer(14,quad_segs=5)
AVN=['Uferallee West','Backsteinallee','Parkallee West','Mittelallee','Parkallee Ost','Leuchtallee','Werftallee','Uferallee Ost']
BRW=sg.LineString([(60,-60),(300,240)]); BB=14.   # Breitweg, schräg vom Park zur Werftallee
PARK=sg.box(-172,-235,52,-65)
def strassen():
    g=[]
    for x in AV: g.append(B(x-AB/2,-308,x+AB/2,308))
    for z in ST: g.append(B(-428,z-SB/2,428,z+SB/2))
    a=unary_union(g).difference(PARK.buffer(1.)); return a.union(BRW.buffer(BB/2,cap_style='flat'))
STR=strassen(); BL=[]
def viertel(x,z):
    if z>180 and -300<x<300 and x>-180: return 'banken'
    if x>300: return 'hafen'
    if x<-180 and z>-60: return 'backstein'
    if x>60 and z<-60: return 'nord'
    if x<-180: return 'west'
    if abs(x-180)<125 and 40<z<=180: return 'leucht'
    return 'markt'
frei=INSEL.difference(STR); 
for q in getattr(frei,'geoms',[frei]):
    r=q.buffer(-2.6).buffer(2.6,quad_segs=4)
    for p in getattr(r,'geoms',[r]):
        if p.area<60: continue
        c=p.representative_point(); BL.append(dict(gw=p,x=c.x,z=c.y,v='park' if p.contains(sg.Point(-60,-150)) else ('ufer' if not sg.box(-428,-308,428,308).buffer(.5).contains(p) else viertel(p.centroid.x,p.centroid.y))))
# Sonderblöcke: Spielorte statt Häuser, nach Mittelpunkt des Blocks
SON={(-240,150):'schulhof',(0,30):'marktplatz',(120,150):None,(240,-90):'museum',(360,90):'skatepark',(360,-30):'lagerhof',(0,210):'bankplatz',(240,270):'baustelle',(-360,210):'kirchplatz',(120,-270):'garten'}
for b in BL: b['s']=next((n for (x,z),n in SON.items() if n and b['gw'].contains(sg.Point(x,z)) and b['v'] not in('park','ufer')),None)
STIL=dict(backstein=dict(h=(4,6),br=(8,13),f=['f_ziegel1','f_ziegel2','f_ziegel3','f_putz','f_brown'],lad=.35,lt=.75),west=dict(h=(5,9),br=(12,20),f=['f_ziegel2','f_kalk','f_ziegel4','f_brown'],lad=.4,lt=.4),nord=dict(h=(8,16),br=(16,26),f=['f_kalk','f_deko','f_ziegel4','f_beton','g_hell'],lad=.35,lt=.1),markt=dict(h=(4,8),br=(9,16),f=['f_ziegel1','f_ziegel3','f_putz','f_ziegel4','f_lager'],lad=.95,lt=.5),leucht=dict(h=(9,20),br=(18,30),f=['g_blau','f_deko','g_hell','f_beton','g_gruen','f_kalk'],lad=1.,lt=0.),banken=dict(h=(18,48),br=(26,42),f=['g_blau','g_gruen','g_bronze','f_deko','g_hell','f_kalk'],lad=.25,lt=0.),hafen=dict(h=(2,4),br=(22,38),f=['f_lager','f_blech','f_ziegel4'],lad=.05,lt=.6))
def lose(b):   # Block in Grundstücke teilen: zwei Reihen, dazwischen Hinterhof
    st=STIL.get(b['v']); 
    if st is None or b['s']: return []
    g=b['gw'].buffer(-GS-.2,join_style='mitre'); 
    if g.is_empty: return []
    o=[]
    for q in getattr(g,'geoms',[g]):
        if q.area<70: continue
        R=np.array(q.minimum_rotated_rectangle.exterior.coords)[:4]; e=[R[1]-R[0],R[2]-R[1]]; L=[np.linalg.norm(k) for k in e]; k=0 if L[0]>=L[1] else 1; u=e[k]/L[k]; v=e[1-k]/L[1-k]; o0=R[0]; ll,dd=L[k],L[1-k]
        if k==1: o0=R[1]; v=-v
        rh=[(0,dd)] if dd<27 else [(0,dd*.42),(dd*.58,dd)]
        if b['v'] in('banken','leucht') and dd>=27: rh=[(0,dd*.47),(dd*.53,dd)]
        for r0,r1 in rh:
            a=0.
            while a<ll-4:
                w=rnd.uniform(*st['br']); w=ll-a if ll-a-w<st['br'][0]*.8 else w; p=sg.Polygon([o0+u*a+v*r0,o0+u*(a+w)+v*r0,o0+u*(a+w)+v*r1,o0+u*a+v*r1]).intersection(q); a+=w
                if b['v']=='backstein' and rnd.random()<.12: a+=3.2   # Durchgang in den Hof
                for m in getattr(p,'geoms',[p]):
                    if m.geom_type=='Polygon' and m.area>45: o.append(dict(p=m.simplify(.05),st=st,v=b['v']))
    return o
HAUS=[]; [HAUS.extend(lose(b)) for b in BL]
if __name__=='__main__':
    import cv2; im=np.full((1408,2048,3),(150,110,60),np.uint8); T=lambda g:np.int32([[(x+512)*2,(z+352)*2] for x,z in np.array(g.exterior.coords)])
    cv2.fillPoly(im,[T(INSEL)],(60,60,60)); F=dict(park=(60,140,60),ufer=(130,150,160),banken=(200,120,80),hafen=(90,120,160),backstein=(80,90,190),nord=(180,180,120),west=(120,120,200),leucht=(200,80,200),markt=(80,170,200))
    for b in BL: cv2.fillPoly(im,[T(b['gw'])],tuple(int(c*.6) for c in F[b['v']]))
    for h in HAUS: cv2.fillPoly(im,[T(h['p'])],F[h['v']]); cv2.polylines(im,[T(h['p'])],True,(20,20,20),1)
    for b in BL:
        if b['s']: cv2.putText(im,b['s'],(int((b['x']+512)*2)-60,int((b['z']+352)*2)),0,.8,(255,255,255),2)
    cv2.imwrite('/tmp/plan.png',im); print(len(BL),len(HAUS))
