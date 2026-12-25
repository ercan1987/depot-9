BECK=dict(brunnen=(-20.,-150.,11.,11.,2.4,2.1,10.9),bowl=(327.,82.,9.,8.,2.7,2.4,5.5),nieren=(327.,101.,8.,5.6,2.2,1.7,4.6),hof=(-128.,-95.,9.,6.,2.2,1.6,4.6))
def beckf(k): cx,cz,rx,rz,R,H,e=BECK[k]; return sg.box(cx-rx,cz-rz,cx+rx,cz+rz).buffer(-e).buffer(e,quad_segs=8)
LOECHER=[beckf(k).buffer(-.02) for k in BECK]
