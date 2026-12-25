# ================= Regal: drei Böden auf 13, 24 und 35 m, Buchrampen, Regal-Quarter, Halfpipe obenauf
Zn('Regal'); zb_=RZ-.6
for x0,x1 in((SHX0-1.,SHX0),(SHX1,SHX1+1.)): L.box(x0,x1,0,R3-.8,SHZ,RZ,'kiefer',skip='bts',dens=3.4)
L.box(SHX0,SHX1,0,.8,SHZ+.6,RZ,'kiefer',skip='bs',dens=4)
RP1=((-53.,R1,51.4),(-27.,R2,51.4)); RP2=((-23.,R2,45.2),(-49.,R3,45.2)); HO2=(-39.5,-27.,49.7,53.2); HO3=(-48.6,-36.,43.5,46.9)
for y,hs,x0,x1 in((R1,[],SHX0,SHX1),(R2,[HO2],SHX0,SHX1),(R3,[HO3],SHX0-1.,SHX1+1.)): K.slab(x0,x1,SHZ,RZ,y,'kiefer','kiefer',th=.8,hs=hs,edge='kiefer',dens=8,ud=3)
for y,sp in((R1,[(SHX0,-40.4),(-36.4,SHX1)]),(R2,[(SHX0,SHX1)]),(R3,[(SHX0,SHX1)])): [kante((a,y,SHZ),(b,y,SHZ),'Regalkante','kiefer',.08) for a,b in sp]
K.wall((SHX0,RZ-.02),(SHX1,RZ-.02),.8,R3-.8,(0,-1),'kiefer',dens=2.4)
auf(*RP1,3.2,'Buchrampe','rot',R1,(-1,),.5,'seiten',rmat='gelb'); auf(*RP2,3.2,'Buchrampe','blau',R2,(-1,1) if False else (1,),.5,'seiten',rmat='gelb')
gel((-39.5,49.6),(-27.2,49.6),R2,'Regalgeländer','gelb'); gel((-48.4,47.),(-36.,47.),R3,'Regalgeländer','gelb')
L.quarter((-18.8 if False else -19.4,R1,43.4),(-19.4,R1,49.2),(1,0,0),2.6,2.4,.8,'gruen',name='Regal-Quarter',dmat='kiefer',side_mat='seiten',dens=9,cop='gelb'); L.quarter((-56.6,R2,43.4),(-56.6,R2,53.),(-1,0,0),2.6,2.4,.8,'lila',name='Regal-Quarter',dmat='kiefer',side_mat='seiten',dens=9,cop='gelb')
for x,n in((-55.4,-1),(-20.6,1)): L.quarter((x,R3,47.6),(x,R3,53.8),(n,0,0),2.8,2.5,1.2,'tuerk',name='Regaldach-Halfpipe',dmat='kiefer',side_mat='seiten',dens=9,cop='gelb',back=True)
buecher(SHX0+.6,SHX1-.6,47.,.8,10.4,'n',11,6.); buecher(-26.6,-20.,53.4 if False else 50.6,R1,7.4,'n',5,2.6); buecher(-26.,-17.,50.8,R2,8.2,'n',8,2.8)
# liegende Bücher als Ledges
buch(-50.,-43.,43.2,46.4,R1,.9,'gelb','Regalbuch','w'); buch(-35.6,-30.,43.2,46.6,R1,.7,'blau','Regalbuch','e'); buch(-52.4,-46.,48.6,52.6,R2,.8,'rot','Regalbuch','w'); klotz(-40.,-36.4,49.4,53.,R3,1.2,'klg','Bauklotz'); K.ramp((-31.6,R3,51.2),(-36.4,R3+1.2,51.2),3.4,'klr',b=.4,base=R3,side='klr',dens=9)
