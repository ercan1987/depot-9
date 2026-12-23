from karte import *; import sys
E={'mall':[('ug',-5.2,-1.5),('eg',-1.3,4.2),('og1',4.7,9.2),('og2',9.7,14.4),('te',14.8,19.4),('da',19.8,24)],'halle':[('keller',-7.2,-1.5),('eg',-.3,4.3),('gal',4.6,7.9),('boden',8,12.9)],'park':[('tunnel',-5.4,-1.6),('platz',-2.7,3.9)]}
n=sys.argv[1]; w=Welt(*LV[n]); G=[w.karte(a,b,f'/tmp/k_{n}_{e}.png') for e,a,b in E[n]]
cols=2; r=[np.hstack(G[i:i+cols]+[np.zeros_like(G[0])]*(cols-len(G[i:i+cols]))) for i in range(0,len(G),cols)]; cv2.imwrite('/tmp/g.png',np.vstack(r)); print(np.vstack(r).shape)
