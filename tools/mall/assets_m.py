import cv2, numpy as np, os, shutil, glob, sys
src=open('/home/claude/work/assets.py').read(); exec(src[src.index("def imp("):src.index("small={")]); T='/home/claude/dl/tex/'; G='/home/claude/depot-9/assets/mall/'
for d in('tex','decal','cards','props','audio'): os.makedirs(G+d,exist_ok=True)
S={k:'mx_'+k for k in 'terrazzo karo karo2 schach schwarz rosaf weissf teppich kinot rosa mint creme nacht petrol weiss decke messing stahl pink blau gelb gruen rot baelle garage'.split()}; S.update(parkett='herringbone_parquet',bahn='laminate_floor_02',kletter='climbing_wall',gitter='metal_grate_rusty',rollo='painted_metal_shutter',marmor='marble_01',noppen='metal_plate_02',gummi='mx_schwarz')
big={'terrazzo','decke','garage','parkett','bahn','teppich','marmor'}
for n,s in S.items():
    z=1024 if n in big else 512
    for k,sf,w,q in(('c','diff',z,.8),('n','nor_gl',z//(2 if n in('decke','terrazzo','teppich') else 1),.72),('r','rough',z//2,.7)):
        p=f'{G}tex/{n}_{k}.jpg'
        if os.path.exists(p) and '--all' not in sys.argv: continue
        a=cv2.imread(f'{T}{s}/1k/{s}_{sf}_1k.jpg')
        if a is None: print('fehlt',s,sf); a=np.full((64,64,3),(255,128,128) if k=='n' else 160,np.uint8)
        cv2.imwrite(p,cv2.resize(a,(w,w),interpolation=cv2.INTER_AREA),[1,95]); imp(p,q=q)
use=set(__import__('re').findall(r'"mat": "(?:decal|schirm)_(\w+)"',open('lvl/patches.json').read()))
for n in sorted(use):
    im=cv2.imread(f'decal/{n}.png',-1); h,w=im.shape[:2]; k=min(1,1024/w); w2,h2=int(round(w*k/4)*4),int(round(h*k/4)*4); cv2.imwrite(G+f'decal/{n}.png',cv2.resize(im,(w2,h2),interpolation=cv2.INTER_AREA)); imp(G+f'decal/{n}.png')
for n in('palme','farn','kraut1'): shutil.copy(f'cards/{n}.png',G+f'cards/{n}.png'); imp(G+f'cards/{n}.png',q=.75)
for x in glob.glob('out/props/*.jpg'): n=os.path.basename(x); shutil.copy(x,G+'props/'+n); imp(G+'props/'+n,q=.75)
for g in(0,1,2): [(shutil.copy(f'out/{n}{g}.png',G+f'{n}{g}.png'),imp(G+f'{n}{g}.png',q=.93 if n=='light' else .85,mip=False)) for n in('light','sun')]
for n in glob.glob('out/pano_*.png'): b=os.path.basename(n); shutil.copy(n,G+b); imp(G+b,q=.85)
shutil.copy('out/sky.jpg',G+'sky.jpg'); imp(G+'sky.jpg',q=.85,mip=False)
for n in('level.glb','props.glb','props.json','probes.json','probes.bin','rides.glb'): shutil.copy('out/'+n,G+n)
for n in('level.json','collision.bin'): shutil.copy('lvl/'+n,G+n)
