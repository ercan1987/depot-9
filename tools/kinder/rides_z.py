# Ferngesteuertes Auto, Papierflieger, Eisenbahn, Mobile, Lineal-Katapult, Stuhl, Zinnsoldat, Roboter, Springteufel, Domino, Katze, Spieluhr und Fundstücke (z oben, +y = Fahrtrichtung)
import os
_q=open('/home/claude/studio/rides_s.py').read(); _z=_q.split('\n')
exec('\n'.join(l for l in _z[:12] if not l.startswith('Y=')).split('# --- Stuntauto')[0])
P_=dict(rot=(.72,.045,.035),blau=(.035,.17,.62),gelb=(.90,.58,.03),gruen=(.07,.46,.10),lila=(.34,.09,.52),tuerk=(.03,.50,.52),weiss=(.80,.79,.75),schwarz=(.035,.035,.045))
KR,KB,KG,KN_,KL,KT,KW,KS_=[T(n,P_[n],.25) for n in('rot','blau','gelb','gruen','lila','tuerk','weiss','schwarz')]; ST_,GO,WO,PA_,PP,LI_,KW2=[T(n,c) for n,c in(('stahl',(.5,.5,.5)),('gold',(.8,.55,.2)),('wolle',(.5,.29,.13)),('papier',(.86,.86,.82)),('pappe',(.46,.31,.17)),('lineal',(.8,.6,.3)),('klw',(.7,.6,.45)))]
aug_=mat('AugW',(.94,.93,.88),.25); pup=mat('Pupille',(.012,.012,.016),.2); fell=mat('Katzenfell',(.86,.42,.12),.9); fellh=mat('KatzenfellH',(.93,.80,.62),.9); felld=mat('KatzenfellD',(.50,.20,.05),.9); nase=mat('Nase',(.80,.32,.32),.5); gruenA=mat('KatzAuge',(.42,.80,.22),.2); schn=mat('Schnabel',(.96,.42,.03),.4); quie=mat('Quietsch',(.98,.80,.06),.3); goldg=mat('GoldGlanz',(1.,.74,.22),.2,.6); glm=mat('GlasMurmel',(.30,.70,.95),.05,.1); glw=mat('GlasWirbel',(1.,.40,.10),.2); haut2=mat('Holzhaut',(.86,.62,.42),.6)
rd=lambda P:[uvb(o) for o in P]
def tr(o,x,y,z): o.data.transform(Matrix.Translation((x,y,z))); return o
def rx90(o): return dreh(o,math.pi/2,'Y')
# --- RC-Buggy 2,1 x 3,6 m
def quer(y,z0,z1,w0,w1): return [(-w0,y,z0),(-w1,y,z1),(w1,y,z1),(w0,y,z0)]
S_=[(-1.7,.50,.86,.62,.55),(-1.2,.44,1.02,.74,.66),(-.5,.42,1.06,.80,.70),(.3,.42,1.0,.80,.70),(1.0,.44,.84,.72,.60),(1.7,.48,.66,.50,.40)]
o=surf([quer(*s) for s in S_],KR); P=[fix(o)]+[surf([[(-w0,y,z0),(w0,y,z0)],[(-w1,y,z1),(w1,y,z1)]],KR) for y,z0,z1,w0,w1 in(S_[0],S_[-1])]; P+=[two(q) for q in P[1:]]; o=surf([[(-.8,y,.43),(.8,y,.43)] for y in(-1.7,1.7)],KS_); P+=[o,two(o)]
P+=[platte([(-.9,1.0),(.55,1.0),(.10,1.55),(-.60,1.55)],-.5,.5,KS_)]; dreh(P[-1],math.pi/2,'Z'); P+=[box(.40,3.0,.02,(0,.0,1.075),KW,.0,1)] if False else [platte([(-.55,1.02),(.40,1.02),(.05,1.44),(-.45,1.44)],-.53,.53,aug_)]; dreh(P[-1],math.pi/2,'Z')
P+=[box(1.7,.50,.07,(0,-1.62,1.42),KG,.02,1)]+[rod((s*.5,-1.55,.85),(s*.5,-1.62,1.40),.05,KS_,8) for s in(-1,1)]+[rod((-1.0,y,.42),(1.0,y,.42),.06,ST_,8) for y in(-1.12,1.12)]+[rod((s*.45,y,.80),(s*.85,y,.42),.07,KG,8) for s in(-1,1) for y in(-1.12,1.12)]+[box(1.5,.22,.18,(0,1.82,.50),KS_,.05,2)]+[sph(.13,(s*.36,1.62,.68),lichtp,12,(1,.6,1)) for s in(-1,1)]
P+=[rod((.55,-1.0,1.0),(.62,-1.25,3.1),.018,ST_,6),sph(.07,(.62,-1.25,3.13),KR,10)]+[schrift('7',.62,.012,KW,(s*.775,-.1,.74),s*math.pi/2) for s in(-1,1)]; join(rd(P),'Buggy')
P=[rx90(laz([(.18,-.24),(.40,-.25),(.47,-.18),(.48,0),(.47,.18),(.40,.25),(.18,.24)],KS_,22)),rx90(cyl(.27,.50,(0,0,0),KG,'Z',14))]+[box(.10,.13,.13,(x,.475*math.cos(a),.475*math.sin(a)),KS_,.02,1,(a,0,0)) for k,a in enumerate(np.linspace(0,2*math.pi,15)[:-1]) for x in((-.13,.13)[k%2],)]; join(rd(P),'Buggyrad')
# --- Papierflieger 3 m lang aus Heftpapier
def blatt(L): a,b,c=L; o=surf([[a,b],[a,c]],PA_,False); return [o,two(o)]
P=[]; n_=(0,1.7,.10)
for s in(-1,1): P+=blatt(((0,1.7,.12),(s*.10,-1.5,.16),(s*1.45,-1.5,.36))); P+=blatt(((0,1.7,.12),(s*.10,-1.5,.16),(0,-1.5,-.42))); P+=blatt(((0,1.69,.125),(s*.12,.2,.175),(s*.72,.2,.30)))
P+=[rod((0,-1.5,-.41),(0,1.68,.10),.02,PA_,5)]; join(rd(P),'Papierflieger')
# --- Eisenbahn: Dampflok und zwei Wagen, Spur 1,44 m
def radz(x,y,r,m=KR): return [rx90(cyl(r,.14,(0,0,0),m,'Z',20)),rx90(cyl(r*1.12,.05,(0,0,0),ST_,'Z',20))]
def raeder(P,Ys,r):
    for y in Ys:
        for s in(-1,1):
            for o in radz(0,0,r): P.append(tr(o,s*.72,y,r))
        P.append(rod((-.75,y,r),(.75,y,r),.06,ST_,6))
P=[]; raeder(P,(-1.15,-.30,.55),.38); raeder(P,(1.45,),.27); P+=[box(1.42,3.7,.24,(0,.05,.72),KS_,.04,2),lay([(-.5,.01),(-.5,.62),(1.62,.62),(1.70,.52),(1.74,.01)],KN_,26,(0,0,1.42)),box(1.5,1.3,1.5,(0,-1.25,1.60),KR,.05,2),box(1.8,1.6,.12,(0,-1.25,2.42),KG,.05,2),box(1.2,.05,.62,(0,-.585,1.95),aug_,.01,1),laz([(.20,.0),(.22,.30),(.18,.34),(.18,.66),(.34,.92),(.36,1.0),(.20,1.0),(.16,.8)],KS_,22,c=(0,1.18,1.92)),laz([(.24,0),(.24,.18),(.10,.32),(.01,.36)],GO,20,c=(0,.35,2.0)),platte([(-.7,.30),(.7,.30),(.35,.74),(-.35,.74)],1.80,2.10,KR),sph(.20,(0,1.80,1.60),lichtp,14,(1,.5,1)),rod((0,1.6,2.05),(0,1.6,1.9),.05,GO,6)]
P+=[dreh(ringz(.63,.035,(0,0,0),GO,28,6),math.pi/2,'X') for _ in range(3)]; [tr(q,0,y,1.42) for q,y in zip(P[-3:],(-.35,.45,1.25))]; P+=[box(.06,1.8,.10,(s*.82,-.30,.38),ST_,.02,1) for s in(-1,1)]; join(rd(P),'Lok')
P=[]; raeder(P,(-.9,.9),.30); P+=[box(1.5,2.9,.22,(0,0,.66),KS_,.04,2),box(1.6,2.8,.12,(0,0,.84),KB,.03,2)]+[box(.10,2.8,.42,(s*.76,0,1.05),KB,.03,2) for s in(-1,1)]+[box(1.6,.10,.42,(0,s*1.36,1.05),KB,.03,2) for s in(-1,1)]+[rod((0,s*1.4,.62),(0,s*1.85,.62),.06,KS_,6) for s in(-1,1)]; join(rd(P),'Waggon_1')
P=[]; raeder(P,(-.9,.9),.30); P+=[box(1.5,2.9,.22,(0,0,.66),KS_,.04,2),box(1.6,2.8,.52,(0,0,1.02),KG,.04,2)]+[rod((0,s*1.4,.62),(0,s*1.85,.62),.06,KS_,6) for s in(-1,1)]; join(rd(P),'Waggon_2')
# --- Mobile: Ring mit Mond, Sternen und Wolken
def sternp(r,d,m,c): return platte([(r*(1 if i%2==0 else .45)*math.sin(math.radians(36*i)),r*(1 if i%2==0 else .45)*math.cos(math.radians(36*i))) for i in range(10)],-d,d,m,c)
P=[ringz(1.9,.13,(0,0,0),KW2,48,10),rod((-1.9,0,0),(1.9,0,0),.08,KW2,8),rod((0,-1.9,0),(0,1.9,0),.08,KW2,8),laz([(.01,-.2),(.26,-.12),(.30,0),(.18,.14),(.05,1.9)],KR,16)]+[rod((1.9*math.cos(a),1.9*math.sin(a),.05),(0,0,1.9),.02,ST_,5) for a in np.radians((0,90,180,270))]
for i,a in enumerate(np.radians(range(0,360,60))): x,y=1.9*math.cos(a),1.9*math.sin(a); l=.9+.45*(i%2); P.append(rod((x,y,0),(x,y,-l),.015,ST_,5)); P.append(sternp(.42,.06,(KG,KB,KR)[i//2],(x,y,-l-.35)) if i%2 else sph(.34,(x,y,-l-.3),(KT,KL,KN_)[i//2],14))
join(rd(P),'Mobile')
# --- Lineal-Katapult: Radiergummi als Lager, Lineal als Arm (Drehpunkt = Auflage)
P=[box(1.7,1.0,.62,(0,0,.31),KW,.10,3),box(1.72,.55,.64,(0,.26,.31),KB,.08,3)]; join(rd(P),'Radierer')
P=[box(.95,5.2,.09,(0,-.6,0),LI_,.02,1),box(.96,.10,.11,(0,-1.4,0),KR,.02,1)]; o=surf([[(.52*math.cos(a)*q,-2.55+.52*math.sin(a)*q,.05+h) for q,h in((0,.0),(.8,.02),(1.,.18))] for a in np.linspace(0,2*math.pi,22)],KR); P+=[o,two(o)]; join(rd(P),'Linealarm')
# --- Drehstuhl: Sitz 5,5 m, Lehne
P=[laz([(.01,-.45),(5.0,-.45),(5.45,-.30),(5.55,-.12),(5.40,.0),(.01,.0)],KL,48),laz([(.01,-1.2),(.9,-1.2),(1.0,-.45)],ST_,20)]; ruc=[[(x:=5.2*math.sin(a),-5.2*math.cos(a)*(1.0+.02*z),z) for z in np.linspace(3.0,11.,7)] for a in np.linspace(-.62,.62,13)]; o=surf(ruc,KL); P+=[o,surf([[(p[0]*1.1,p[1]*1.1,p[2]) for p in r] for r in ruc],KL)]; P[-2:]=[fix(q) if False else q for q in P[-2:]]; P+=[two(P[-1]),two(P[-2])]; P+=[rod((s*1.0,-4.6,-.35),(s*1.0,-5.5,4.2),.22,ST_,8) for s in(-1,1)]; join(rd(P),'Sitz')
# --- Zinnsoldat, Tschako getrennt
P=[box(.62,.52,.10,(0,0,.05),KN_,.03,2)]+[cyl(.105,.62,(s*.13,0,.41),KB,'Z',14) for s in(-1,1)]+[laz([(.22,.70),(.27,.80),(.24,1.02),(.29,1.30),(.20,1.42),(.10,1.46)],KR,20),sph(.165,(0,0,1.62),haut2,16),platte([(-.16,1.02),(.16,1.02),(.16,1.08),(-.16,1.08)],-.255,.255,KW)]+[rod((s*.28,0,1.32),(s*.34,.02,.92),.075,KR,10) for s in(-1,1)]+[sph(.07,(s*.34,.02,.86),haut2,10) for s in(-1,1)]+[sph(.02,(s*.06,.155,1.65),pup,8) for s in(-1,1)]+[sph(.02,(0,.24,1.0+.1*i),goldg,8) for i in range(4)]+[platte([(-.07,1.575),(.07,1.575),(.04,1.55),(-.04,1.55)],.145,.17,nase),rod((.36,.05,.4),(.36,.05,1.7),.022,KS_,6)]; join(rd(P),'Zinnsoldat')
P=[cyl(.165,.30,(0,0,.15),KS_,'Z',18),cyl(.19,.03,(0,0,.0),KS_,'Z',18),sph(.05,(0,.16,.18),goldg,10),laz([(.02,.30),(.05,.36),(.045,.50),(.01,.56)],KR,10)]; join(rd(P),'Tschako')
# --- Aufziehroboter
P=[box(.80,.60,.74,(0,0,.98),KT,.06,2),box(.56,.50,.44,(0,0,1.62),ST_,.05,2),box(.42,.04,.24,(0,.31,1.02),KS_,.01,1)]+[cyl(.11,.06,(s*.13,.26,1.68),lichtg,'Y',14) for s in(-1,1)]+[box(.30,.03,.05,(0,.255,1.50),KS_,.005,1),rod((0,0,1.84),(0,0,2.10),.022,ST_,6),sph(.07,(0,0,2.13),KR,10),rod((0,-.30,1.0),(0,-.56,1.0),.04,GO,8)]+[dreh(ringz(.11,.035,(0,0,0),GO,16,6),math.pi/2,'X') for _ in range(2)]; [tr(q,s*.12,-.60,1.0) for q,s in zip(P[-2:],(-1,1))]; P+=[sph(.05,(-.12+.12*i,.34,1.02),(KR,KG,KN_)[i],8) for i in range(3)]+[rod((s*.44,0,1.22),(s*.60,.10,.80),.08,ST_,8) for s in(-1,1)]+[box(.16,.20,.16,(s*.60,.12,.72),KR,.03,2) for s in(-1,1)]; join(rd(P),'Roboter')
P=[box(.24,.40,.16,(0,.05,.08),KR,.04,2),cyl(.09,.50,(0,0,.38),ST_,'Z',12)]; join(rd(P),'Robotbein')
# --- Springteufel: Kiste, Deckel, Feder mit Kopf
P=[box(2.4,2.4,.12,(0,0,.06),KG,.02,1)]+[box(2.4,.12,2.2,(0,s*1.14,1.1),KB if s<0 else KR,.03,1) for s in(-1,1)]+[box(.12,2.4,2.2,(s*1.14,0,1.1),KG,.03,1) for s in(-1,1)]+[sternp(.62,.05,KG,(0,1.21,1.1)),rod((1.2,0,1.1),(1.7,0,1.1),.06,ST_,8),rod((1.7,0,1.1),(1.7,0,1.6),.05,ST_,8),sph(.13,(1.7,0,1.66),KR,10)]; join(rd(P),'Teufelskiste')
P=[box(2.44,2.44,.12,(0,1.2,.06),KR,.03,2),sternp(.7,.06,KG,(0,0,0))]; dreh(P[1],math.pi/2,'X'); tr(P[1],0,1.2,.14); join(rd(P),'Kistendeckel')
A=np.linspace(0,2*math.pi*7,140); P=[]; pts=[(.55*math.cos(a),.55*math.sin(a),2.6*i/139) for i,a in enumerate(A)]; P+=[rod(pts[i],pts[i+1],.05,ST_,5) for i in range(0,139)]; P+=[laz([(.62,2.6),(.80,2.72),(.62,2.90)],KR,24),sph(.66,(0,0,3.42),haut2,22),sph(.15,(0,.66,3.42),rotl,12)]+[sph(.16,(s*.24,.54,3.60),aug_,12,(1,.6,1.2)) for s in(-1,1)]+[sph(.07,(s*.24,.64,3.60),pup,8) for s in(-1,1)]+[platte([(-.34,3.20),(-.20,3.08),(0,3.03),(.20,3.08),(.34,3.20),(.18,2.98),(0,2.92),(-.18,2.98)],.52,.62,rotl)]+[laz([(.60,3.70),(.42,4.1),(.01,4.75)],KL if s<0 else KG,16,f=lambda a,j,s=s:1. if (math.cos(a)*s)>-.05 else .02) for s in(-1,1)]+[sph(.14,(0,0,4.80),KR,10)]; join(rd(P),'Springteufel')
# --- Dominostein
P=[box(1.0,.26,2.0,(0,0,1.0),KS_,.05,2),box(.8,.28,.04,(0,0,1.0),KW,.0,1)]+[cyl(.085,.285,(x,0,z),KW,'Y',12) for x,z in((-.24,1.3),(.24,1.7),(0,1.5),(-.24,.7),(.24,.3))]; join(rd(P),'Domino')
# --- Katze, zusammengerollt: Körper, Kopf (Drehpunkt Hals), Schwanz; 5 m Halbmesser
def ellp(c,r,m,seg=26): return sph(1.,c,m,seg,r)
P=[ellp((0,0,1.25),(4.9,4.1,1.75),fell,36),ellp((-1.9,.4,1.5),(2.7,2.9,1.65),fell,28),ellp((2.8,-.9,1.1),(2.0,2.5,1.4),fell,24)]+[ellp((x,y,z),(.42,1.5,.16),felld,14) for x,y,z in((-1.6,.6,3.08),(-.5,.2,3.0),(.6,0.,2.92),(1.7,-.3,2.6))]+[ellp((3.5,1.7,.42),(.62,1.15,.42),fellh,14),ellp((2.4,2.3,.42),(.62,1.15,.42),fellh,14)]; join(P,'Katze')
P=[ellp((0,0,0),(1.55,1.40,1.30),fell,28),ellp((0,1.12,-.36),(.78,.52,.52),fellh,18),sph(.17,(0,1.62,-.20),nase,10,(1.2,.7,.8))]
for s in(-1,1): o=surf([[(s*.95+.62*math.cos(a)*q,-.05+.30*math.sin(a)*q,.95+1.35*(1-q)) for q in(1.,.5,.01)] for a in np.linspace(0,2*math.pi,15)],fell); P.append(fix(o)); P+=[platte([(s*.95-.32,1.06),(s*.95+.32,1.06),(s*.95,1.86)],.14,.26,nase)]+[rod((s*.35,1.45,-.40+.10*i),(s*1.75,1.35,-.55+.22*i),.016,aug_,4) for i in range(3)]+[ellp((s*.45,.2,1.12),(.12,.6,.14),felld,8)]
join(P,'Katzenkopf')
P=[ellp((s*.62,1.10,.20),(.34,.30,.36),gruenA,16) for s in(-1,1)]+[ellp((s*.62,1.36,.20),(.09,.08,.30),pup,10) for s in(-1,1)]; join(P,'Katzenaugen')
Z=[(0,0,0)]; P=[]; pts=[(4.2*math.cos(a)*k,3.6*math.sin(a)*k,.55+.1*math.sin(3*a)) for a,k in zip(np.linspace(-.5,1.9,18),np.linspace(1.05,1.22,18))]; rr=np.linspace(.62,.42,18); P=[fix(surf([[(p[0]+r*math.cos(b)*(p[0]/math.hypot(p[0],p[1])),p[1]+r*math.cos(b)*(p[1]/math.hypot(p[0],p[1])),p[2]+r*math.sin(b)) for b in np.linspace(0,2*math.pi,11)] for p,r in zip(pts,rr)],fell)),sph(.46,pts[-1],felld,12)]; join(P,'Katzenschwanz')
# --- Spieluhr: Dose und Tänzerin auf Rollen
P=[laz([(1.6,0),(1.6,1.0),(1.45,1.1),(.01,1.1)],KL,30),ringz(1.58,.06,(0,0,.95),GO,36,6),ringz(1.62,.06,(0,0,.06),GO,36,6),rod((1.5,0,.5),(2.0,0,.5),.05,GO,8),dreh(ringz(.18,.05,(0,0,0),GO,14,6),math.pi/2,'X')]; tr(P[-1],2.15,0,.5); join(rd(P),'Spieluhr')
P=[box(.30,1.0,.05,(0,0,.20),KG,.02,2)]+[rx90(cyl(.08,.34,(0,0,0),KS_,'Z',10)) for _ in range(2)]; tr(P[1],0,.32,.08); tr(P[2],0,-.32,.08); P+=[rod((0,.05,.22),(.03,.02,.95),.06,haut2,8),rod((.03,.02,.95),(.42,-.46,1.05),.055,haut2,8),laz([(.62,.96),(.40,1.10),(.12,1.16),(.14,1.45),(.06,1.54)],mat('Rosa',(.95,.45,.62),.6),20),sph(.13,(0,.0,1.68),haut2,14),sph(.09,(0,-.06,1.84),mat('Haarb',(.24,.11,.05),.7),10)]+[rod((s*.12,0,1.42),(s*.42,.05,1.92),.035,haut2,6) for s in(-1,1)]; join(rd(P),'Taenzerin')
# --- Fundstücke: Quietscheente, goldener Baustein, Murmel
P=[ellp((0,-.02,-.06),(.24,.30,.18),quie,18),sph(.155,(0,.16,.19),quie,16),ellp((0,.32,.17),(.09,.09,.035),schn,12),platte([(-.07,-.02),(.07,-.02),(.0,.16)],-.36,-.24,quie)]+[sph(.026,(s*.07,.285,.24),pup,8) for s in(-1,1)]+[ellp((s*.23,-.04,-.04),(.05,.18,.11),quie,10) for s in(-1,1)]; join(P,'Quietscheente')
P=[box(.62,.32,.24,(0,0,-.04),goldg,.015,2)]+[cyl(.062,.07,(x,y,.115),goldg,'Z',14) for x in(-.225,-.075,.075,.225) for y in(-.08,.08)]; join(P,'Goldbaustein')
P=[sph(.22,(0,0,0),glm,22)]+[surf([[((.03+.10*math.sin(math.pi*t))*math.cos(t*4+b)*q,(.03+.10*math.sin(math.pi*t))*math.sin(t*4+b)*q,-.17+.34*t) for q in(.3,1.9)] for t in np.linspace(0,1,14)],glw) for b in(0,2.1,4.2)]; P+=[two(q) for q in P[1:4]]; join(P,'Murmel')
# --- Buntstift-Tor, Reifen als Ring, Pfeil, Knopf, Mausefalle, Ventilator, Springkissen, Zug-Signal
P=[cyl(.13,2.1,(0,0,1.05),KG,'Z',6),laz([(.13,2.1),(.045,2.42)],KW2,6),laz([(.045,2.42),(.01,2.55)],KR,6),cyl(.14,.12,(0,0,.06),KR,'Z',12)]+[platte([(.1,1.75),(1.0,1.55),(.1,1.32)],-.02,.02,KR)]; join(rd(P),'Stiftfahne')
P=[]; q=ringz(3.4,.20,(0,0,0),KR,72,10); dreh(q,math.pi/2,'X'); P.append(q); q=ringz(3.17,.05,(0,0,0),lichtp,72,6); dreh(q,math.pi/2,'X'); P.append(q); P+=[sternp(.42,.09,KG,(3.4*math.cos(a),0,3.4*math.sin(a))) for a in np.radians(range(0,360,45))]; join(rd(P),'Ring')
P=[poly([(-.10,-.5),(.10,-.5),(.10,.05),(.26,.05),(0,.5),(-.26,.05),(-.10,.05)],.08,goldg)] if 'poly' in globals() else [box(.2,1.,.08,(0,0,0),goldg)]; join(P,'Pfeil')
P=[laz([(1.0,.0),(.98,.08),(.76,.12),(.72,.06)],KW,28),cyl(.72,.05,(0,0,.03),dunk,'Z',28)]; join(rd(P),'Taster'); P=[laz([(.66,.0),(.66,.14),(.58,.22),(.01,.24)],lichtp,28)]; join(P,'Tasterkappe')
P=[box(2.6,4.4,.22,(0,0,.11),KW2,.04,2),rod((-1.05,0,.34),(1.05,0,.34),.10,ST_,8)]+[rod((s*1.0,0,.34),(s*1.0,1.9,.34),.06,ST_,8) for s in(-1,1)]+[rod((-1.0,1.9,.34),(1.0,1.9,.34),.06,ST_,8),platte([(-.45,.2),(.45,.2),(.45,.62),(-.2,.62)],-1.5,-.8,KG)]+[dreh(ringz(.18,.05,(0,0,0),ST_,14,6),math.pi/2,'Y') for _ in range(4)]; [tr(q,x,0,.36) for q,x in zip(P[-4:],(-.8,-.55,.55,.8))]; join(rd(P),'Mausefalle')
P=[laz([(1.9,0),(1.9,.35),(1.7,.5),(.01,.5)],KT,30),ringz(1.75,.10,(0,0,1.0),KW,40,8),ringz(1.75,.05,(0,0,.55),KW,40,6),laz([(.01,.5),(.35,.5),(.35,.95),(.01,1.05)],KW,18)]+[rod((.35*math.cos(a),.35*math.sin(a),1.02),(1.75*math.cos(a),1.75*math.sin(a),1.02),.025,KW,5) for a in np.linspace(0,2*math.pi,25)[:-1]]+[rod((1.75*math.cos(a),1.75*math.sin(a),.3),(1.75*math.cos(a),1.75*math.sin(a),1.0),.05,KW,6) for a in np.linspace(0,2*math.pi,9)[:-1]]; join(rd(P),'Ventilator')
P=[platte([(.30,-.06),(1.55,-.20),(1.62,.12),(.30,.10)],-.03,.03,KR) for _ in range(3)]; [dreh(q,i*2*math.pi/3,'Z') for i,q in enumerate(P)]; P.append(laz([(.30,-.1),(.30,.1),(.01,.16)],KG,16)); join(rd(P),'Fluegelrad')
P=[laz([(.01,.0),(1.5,.0),(1.75,.25),(1.6,.52),(1.0,.66),(.01,.62)],KR,30),laz([(.01,.63),(.22,.70),(.01,.76)],KG,14)]; join(rd(P),'Springkissen')
it=open('/home/claude/work/items.py').read(); i0=it.index("font=bpy.data.fonts.load"); i1=it.index("# --- Geldb"); exec(it[i0:i1].replace("'DEPOT'","'TEDYBÄR'"))
src=open("/home/claude/park/rides_p.py").read(); b=src.index("# ---- Umgebungsverdeckung"); e=src.index("# Vorschau"); exec(src[b:e])
pos={'Buggy':(-6,0,0),'Papierflieger':(-2,0,1.4),'Lok':(2,0,0),'Waggon_1':(2,-4.2,0),'Mobile':(8,1,3.),'Radierer':(12,0,0),'Linealarm':(12,0,.7),'Zinnsoldat':(-5.,-6,0),'Tschako':(-5.,-6,1.74),'Roboter':(-3.4,-6,0),'Robotbein':(-3.6,-6,0),'Teufelskiste':(-1.,-5.4,0),'Springteufel':(-1.,-5.4,1.),'Domino':(1.4,-6.4,0),'Katze':(16,9,0),'Katzenkopf':(12.2,6.,2.),'Katzenaugen':(12.2,6.,2.),'Katzenschwanz':(16,9,0),'Spieluhr':(4.,-6,0),'Taenzerin':(4.,-6,1.1),'Quietscheente':(-4.4,-9.4,.7),'Goldbaustein':(-3.4,-9.4,.7),'Murmel':(-2.5,-9.4,.7),'Stiftfahne':(6.6,-6,0),'Ring':(-13,9,4.2),'Pfeil':(-1.4,-9.4,.8),'Mausefalle':(9.,-5,0),'Ventilator':(-10.4,-3,0),'Fluegelrad':(-10.4,-3,.8),'Springkissen':(-9,-7.4,0),'Taster':(-7.,-8,0),'Tasterkappe':(-7.,-8,.05),'Letter_Ä':(.2,-9.4,.8),'Letter_B':(1.2,-9.4,.8),'Sitz':(-2,16,2)}
rz={'Buggy':2.5,'Papierflieger':2.6,'Lok':2.5,'Waggon_1':2.5,'Zinnsoldat':3.0,'Tschako':3.0,'Roboter':2.8,'Teufelskiste':2.9,'Springteufel':2.9,'Domino':.4,'Katze':2.9,'Katzenkopf':2.9,'Katzenaugen':2.9,'Katzenschwanz':2.9,'Quietscheente':2.6,'Goldbaustein':.4,'Linealarm':2.,'Radierer':2.,'Taenzerin':2.6,'Mausefalle':2.4}
for o in out:
    if o.name in pos: o.location=pos[o.name]; o.rotation_euler=(1.2 if o.name=='Fluegelrad' and False else 0,0,rz.get(o.name,0.))
    else: o.hide_render=True
s_=src[src.index("bpy.ops.mesh.primitive_plane_add(size=80"):]; exec(s_.replace("c.location=(1,-19,4.2)","c.location=(0,-20,5.6)").replace("c.data.lens=27","c.data.lens=24"))
