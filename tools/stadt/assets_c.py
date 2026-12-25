from PIL import Image as PI
import shutil,os,json,glob,cv2,numpy as np
G='/home/claude/depot-9/assets/stadt/'; [os.makedirs(G+d,exist_ok=True) for d in('tex','licht','audio')]
IMG='[remap]\n\nimporter="image"\ntype="Image"\n\n[deps]\n\nsource_file="res://%s"\n\n[params]\n\n'
def bild(src,dst,q=None):   # als Image importieren (kommt in Textur-Arrays)
    shutil.copy(src,G+dst); p='assets/stadt/'+dst
    if not os.path.exists(G+dst+'.import'): open(G+dst+'.import','w').write(IMG%p)
L=json.load(open('tex/lagen.json'))
for n in L:   # Farbe mit Maske bzw. Normale mit Leuchtmaske als WebP
    for k,q in(('a',88),('n',90)): PI.open(f'tex/{n}_{k}.png').save('/tmp/_a.webp',quality=q,exact=True,method=6); bild('/tmp/_a.webp',f'tex/{n}_{k}.webp')
json.dump(dict(lagen=L),open(G+'lagen.json','w'))
src=open('/home/claude/work/assets.py').read(); exec(src[src.index("def imp("):src.index("small={")])
for i in range(16): shutil.copy(f'out/schatten_{i:02d}.png',G+f'licht/schatten_{i:02d}.png'); imp(G+f'licht/schatten_{i:02d}.png',q=1.,mip=False)
shutil.copy('tex/laub.png',G+'laub.png'); imp(G+'laub.png',q=1.,mip=True)
for n in('himmel','lampen'): shutil.copy(f'out/{n}.png',G+f'licht/{n}.png'); imp(G+f'licht/{n}.png',q=1.,mip=False)
for n in('stadt.glb','dinge.glb','collision.bin','moebel.bin','roh.json','sonne.json','himmel.npy'): os.path.exists('out/'+n) and shutil.copy('out/'+n,G+n)
np.load('out/himmel.npy').astype('<f4').tofile(G+'himmel.bin'); os.remove(G+'himmel.npy')
print('ok',sum(os.path.getsize(f) for f in glob.glob(G+'**/*',recursive=True) if os.path.isfile(f))/1e6,'MB')
