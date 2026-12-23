import cv2, numpy as np, os, shutil, glob, sys
src=open('/home/claude/work/assets.py').read(); exec(src[src.index("def imp("):src.index("small={")]); T='/home/claude/dl/tex/'; G='/home/claude/depot-9/assets/hafen/'
for d in('tex','decal','cards','props','audio'): os.makedirs(G+d,exist_ok=True)
S=dict(kai='hangar_concrete_floor',weg='asphalt_04',dock='hx_dock',rumpf='hx_rumpf',unter='hx_unter',deck='hx_deck',dweiss='hx_weiss',weissm='hx_weiss',orange='hx_orange',kran='hx_kran',hblau='hx_blau',grau='hx_grau',uboot='hx_uboot',ltrot='hx_ltrot',ltweiss='white_plaster_02',zebra='hx_zebra',backstein='large_red_bricks',mblau='blue_painted_planks',planke='worn_planks',schwarz='mx_schwarz',gelb='px_gelb',rot='px_rot',steg='wooden_planks',pflaster='patterned_paving',markise='px_markise',markise2='px_markise2',markise3='px_markise3',**{k:'hx_'+k for k in 'cr cb cg co cw ct cp'.split()})
big={'kai','weg','dock','rumpf','deck','pflaster','steg'}; use={__import__('re').sub(r'"','',m) for m in __import__('re').findall(r'"mat": "(\w+)"',open('lvl/patches.json').read())}; print('ohne Textur:',[m for m in use if m not in S and not m.startswith(('decal_','neon_')) and not os.path.exists(f'/home/claude/depot-9/assets/tex/{m}_c.jpg')])
for n,s in S.items():
    if n not in use and n not in('steg','orange','kran','zebra','rumpf','dweiss','unter','co','ct','cp'): continue
    z=1024 if n in big else 512
    for k,sf,w,q in(('c','diff',z,.8),('n','nor_gl',z if n in big or n[0]=='c' else z//2,.72),('r','rough',z//2,.7)):
        p=f'{G}tex/{n}_{k}.jpg'
        if os.path.exists(p) and '--all' not in sys.argv: continue
        cv2.imwrite(p,cv2.resize(cv2.imread(f'{T}{s}/1k/{s}_{sf}_1k.jpg'),(w,w),interpolation=cv2.INTER_AREA),[1,95]); imp(p,q=q)
for n in sorted({m[6:] for m in use if m.startswith('decal_')}):
    im=cv2.imread(f'decal/{n}.png',-1); h,w=im.shape[:2]; k=min(1,1024/w); w2,h2=int(round(w*k/4)*4),int(round(h*k/4)*4); cv2.imwrite(G+f'decal/{n}.png',cv2.resize(im,(w2,h2),interpolation=cv2.INTER_AREA)); imp(G+f'decal/{n}.png')
import json
for n in sorted({c[0] for c in json.load(open('lvl/deko.json'))['cards']}): shutil.copy(f'cards/{n}.png',G+f'cards/{n}.png'); imp(G+f'cards/{n}.png',q=.75)
for x in glob.glob('out/props/*.jpg'): n=os.path.basename(x); shutil.copy(x,G+'props/'+n); imp(G+'props/'+n,q=.75)
for g in(0,1,2): [(shutil.copy(f'out/{n}{g}.png',G+f'{n}{g}.png'),imp(G+f'{n}{g}.png',q=.93 if n=='light' else .85,mip=False)) for n in('light','sun')]
for n in glob.glob('out/pano_*.png'): b=os.path.basename(n); shutil.copy(n,G+b); imp(G+b,q=.85)
shutil.copy('out/sky.jpg',G+'sky.jpg'); imp(G+'sky.jpg',q=.85,mip=False)
for n in('level.glb','props.glb','props.json','probes.json','probes.bin','rides.glb'): shutil.copy('out/'+n,G+n)
for n in('level.json','collision.bin'): shutil.copy('lvl/'+n,G+n)
