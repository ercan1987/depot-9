# Nachmittagshimmel über dem Garten: Wolkenbild wiederverwendet, Sonne steht bei u=.5
import cv2,numpy as np,shutil
a=cv2.imread('/home/claude/flug/out/sky.jpg'); H,W=a.shape[:2]; f=a.astype('f').sum(2); f=cv2.GaussianBlur(f[:H//2],(0,0),25); u=int(np.argmax(f.max(0))); a=np.roll(a,W//2-u,1); cv2.imwrite('out/sky.jpg',a,[1,92]); l=cv2.resize(a,(1024,512),interpolation=cv2.INTER_AREA)[...,::-1].astype('f')/255; l=np.where(l>.04045,((l+.055)/1.055)**2.4,l/12.92); l=l*(1+1.6*l.mean(2,keepdims=True)**2); np.save('lvl/himmel.npy',l); print(l.mean((0,1)),l.max())
