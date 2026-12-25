# Panoramen wie die Lichtkarten abgleichen (aus den rohen EXR-Fassungen)
import re,cv2,numpy as np,os,shutil
src=open('post_k.py').read(); i=src.index('def wb('); exec(src[i:src.index("os.makedirs('out/props'",i)])
for n,g in(('saal',4.),('aussen',4.),('gruft',2.),('spiegel',4.)):
    r=f'lvl/pano_{n}_roh.png'
    if not os.path.exists(r): shutil.copy(f'out/pano_{n}.png',r)
    a=cv2.imread(r)[...,::-1].astype('f')/255; a=wb(a*a*g); cv2.imwrite(f'out/pano_{n}.png',(np.sqrt(np.clip(a/g,0,1))*255+.5).astype(np.uint8)[...,::-1])
