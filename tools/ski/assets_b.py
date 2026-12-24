import cv2, numpy as np, os, shutil, glob, sys
src=open('/home/claude/work/assets.py').read(); exec(src[src.index("def imp("):src.index("small={")]); T='/home/claude/dl/tex/'; G='/home/claude/depot-9/assets/ski/'
for d in('tex','decal','cards','props','audio'): os.makedirs(G+d,exist_ok=True)
from scene_b import S0,MF; S={k:v for k,v in S0.TEX.items() if isinstance(v,str)}; S.update(steg='wooden_planks',gelb='px_gelb',piste='wx_piste')
big={'schnee','gletscher','eis','fels','blockholz','brett','putz','planks'}; use={__import__('re').sub(r'"','',m) for m in __import__('re').findall(r'"mat": "(\w+)"',open('lvl/patches.json').read())}; print('ohne Textur:',[m for m in use if m not in S and not m.startswith(('decal_','neon_')) and not os.path.exists(f'/home/claude/depot-9/assets/tex/{m}_c.jpg')])
for n,s in S.items():
    if n=='gelaende': continue
    if n not in use and n not in('steg','gelb','piste','zebra','frot','fblau','fgrau','stahl','sperr','brett','brettw','brettb','brettr','fels','folie','frosch') or n not in('gelb','steg',*MF) and os.path.exists(f'/home/claude/depot-9/assets/tex/{n}_c.jpg'): continue
    z=1024 if n in big else 512
    for k,sf,w,q in(('c','diff',z,.8),('n','nor_gl',z if n in big or n in('wellblech','alu') else z//2,.72),('r','rough',z//2,.7)):
        p=f'{G}tex/{n}_{k}.jpg'
        if os.path.exists(p) and '--all' not in sys.argv: continue
        cv2.imwrite(p,cv2.resize(cv2.imread(f'{T}{s}/1k/{s}_{sf}_1k.jpg'),(w,w),interpolation=cv2.INTER_AREA),[1,95]); imp(p,q=q)
for n in sorted({m[6:] for m in use if m.startswith('decal_')}):
    im=cv2.imread(f'decal/{n}.png',-1); h,w=im.shape[:2]; k=min(1,1024/w); w2,h2=int(round(w*k/4)*4),int(round(h*k/4)*4); cv2.imwrite(G+f'decal/{n}.png',cv2.resize(im,(w2,h2),interpolation=cv2.INTER_AREA)); imp(G+f'decal/{n}.png')
import json
for n in('tanne','rinde','fernbaum'): shutil.copy(f'cards/{n}.png',G+f'cards/{n}.png'); imp(G+f'cards/{n}.png',q=.75)
for x in glob.glob('out/props/*.jpg'): n=os.path.basename(x); shutil.copy(x,G+'props/'+n); imp(G+'props/'+n,q=.75)
for g in(0,1,2): [(shutil.copy(f'out/{n}{g}.png',G+f'{n}{g}.png'),imp(G+f'{n}{g}.png',q=.93 if n=='light' else .85,mip=False)) for n in('light','sun')]
for n in glob.glob('out/pano_*.png'): b=os.path.basename(n); shutil.copy(n,G+b); imp(G+b,q=.85)
shutil.copy('out/sky.jpg',G+'sky.jpg'); imp(G+'sky.jpg',q=.85,mip=False)
for n in('level.glb','props.glb','props.json','probes.json','probes.bin','rides.glb','fern.bin','fernbaum.json','schollen.json'): os.path.exists('out/'+n) and shutil.copy('out/'+n,G+n)
for n in('level.json','collision.bin'): shutil.copy('lvl/'+n,G+n)

shutil.copy('out/maske.png',G+'maske.png'); imp(G+'maske.png',q=.9)
for n in('brett_o','brett_u'): shutil.copy(f'out/{n}.png',G+n+'.png'); imp(G+n+'.png',q=.85)
shutil.copy('out/winter.glb',G+'winter.glb')
