# Texturen ins Spiel kopieren + Import-Einstellungen
import cv2, numpy as np, os, shutil, glob, math, json
from scene_tex import TEX,T
G='/home/claude/game/assets/'
def imp(path,mode=1,q=.8,mip=True,nc=False):
    r=path.replace('/home/claude/game/','res://')
    open(path+'.import','w').write(f'''[remap]

importer="texture"
type="CompressedTexture2D"

[deps]

source_file="{r}"

[params]

compress/mode={mode}
compress/high_quality=false
compress/lossy_quality={q}
compress/normal_map=0
compress/channel_pack=0
mipmaps/generate={"true" if mip else "false"}
mipmaps/limit=-1
roughness/mode=0
process/fix_alpha_border=true
process/premult_alpha=false
process/size_limit=0
detect_3d/compress_to=0
''')
small={'steel','girder','rust','tread','tiles','wagon','paint'}
def put(name,src):
    z=512 if name in small else 1024
    def rd(k): 
        f=f'{T}{src}/1k/{src}_{k}_1k.jpg'; return cv2.imread(f) if os.path.exists(f) else None
    c=rd('diff'); 
    if name=='steel': c=(c.mean(2,keepdims=True)*np.array([.98,1,1.04])*.75+c*.25).clip(0,255).astype(np.uint8)
    for k,a,s,q in(('c',c,z,.8),('n',rd('nor_gl'),z,.75),('r',rd('rough') if rd('rough') is not None else rd('arm'),z//2,.7)):
        if a is None: a=np.full((8,8,3),(255,128,128) if k=='n' else 200,np.uint8); s=8; print('ohne',name,k)
        p=f'{G}tex/{name}_{k}.jpg'; cv2.imwrite(p,cv2.resize(a,(s,s),interpolation=cv2.INTER_AREA),[1,95]); imp(p,q=q)
for n,s in TEX.items():
    if n!='plaster': put(n,s)
put('shutter','painted_metal_shutter' if os.path.exists(T+'painted_metal_shutter') else 'worn_shutter')
# Kiste
p=cv2.imread(T+'weathered_planks/1k/weathered_planks_diff_1k.jpg'); a=cv2.resize(p[:512,:512],(256,256)).astype(float); 
for x in(0,224): a[:,x:x+32]=cv2.resize(p[512:1024,600:664],(32,256)); 
for y in(0,224): a[y:y+32]=np.rot90(cv2.resize(p[512:1024,700:764],(32,256)))
for x in(32,223): a[:,x-1:x+1]*=.4
for y in(32,223): a[y-1:y+1]*=.4
q=f'{G}tex/crate_c.jpg'; cv2.imwrite(q,a); imp(q)
rng=np.random.default_rng(3)
def noise(n,o0=4,oc=6):
    a=np.zeros((n,n))
    for o in range(oc): k=o0*2**o; g=rng.random((k,k)); g=np.pad(g,((2,2),(2,2)),'wrap'); u=cv2.resize(g,(n*(k+4)//k,)*2,interpolation=cv2.INTER_CUBIC); m=(u.shape[0]-n)//2; a+=u[m:m+n,m:m+n]/2**o
    return (a-a.min())/(a.max()-a.min())
q=f'{G}tex/grime.png'; cv2.imwrite(q,(noise(512)*255).astype(np.uint8)); imp(q,q=.8)
from PIL import Image,ImageDraw,ImageFont
f=lambda s:ImageFont.truetype('fonts/Anton.ttf',s)
c=Image.new('RGB',(256,128),(44,96,58)); d=ImageDraw.Draw(c); d.rectangle((8,8,247,119),outline=(190,215,170),width=5); d.ellipse((86,18,170,110),outline=(190,215,170),width=5); d.text((112,14),'9',font=f(70),fill=(225,240,205)); d.text((18,20),'50',font=f(30),fill=(190,215,170)); d.text((205,70),'50',font=f(30),fill=(190,215,170)); q=f'{G}tex/cash.png'; c.save(q); imp(q)
c=Image.new('RGB',(384,256),(38,36,40)); d=ImageDraw.Draw(c); d.rounded_rectangle((24,18,360,176),12,fill=(236,226,200)); d.rectangle((24,60,360,86),fill=(226,96,40)); d.rectangle((24,92,360,102),fill=(236,186,54)); d.text((44,16),'MIXTAPE  A',font=f(34),fill=(30,28,30)); d.rounded_rectangle((96,108,288,166),24,fill=(38,36,40)); [d.ellipse((x-22,115,x+22,159),fill=(240,240,235)) for x in(126,258)]; [d.ellipse((x-9,128,x+9,146),fill=(38,36,40)) for x in(126,258)]; d.polygon([(90,256),(116,200),(268,200),(294,256)],fill=(66,62,68)); q=f'{G}tex/tape.png'; c.save(q); imp(q)
for x in glob.glob('decal/*.png'):
    n=os.path.basename(x); im=cv2.imread(x,cv2.IMREAD_UNCHANGED); 
    if n!='oel.png' and not n.startswith('_'): cv2.imwrite(G+'decal/'+n,cv2.resize(im,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA))
    elif n=='oel.png': cv2.imwrite(G+'decal/'+n,im)
    if not n.startswith('_'): imp(G+'decal/'+n)
for x in glob.glob('out/props/*.jpg'): n=os.path.basename(x); shutil.copy(x,G+'props/'+n); imp(G+'props/'+n,q=.75)
for n in('light.png','sun.png'): shutil.copy('out/'+n,G+n); imp(G+n,mode=1,q=.93 if n=='light.png' else .85,mip=False)
for n in('pano_hall.png','pano_yard.png'):
    if os.path.exists('out/'+n): shutil.copy('out/'+n,G+n); imp(G+n,q=.85)
# Himmel (LDR, Sonne hell)
a=cv2.imread('/home/claude/dl/hdri/brick_factory_02/brick_factory_02_2k.hdr',cv2.IMREAD_UNCHANGED); a=np.clip(a*.62,0,1); a=np.where(a<.0031308,a*12.92,1.055*a**(1/2.4)-.055); q=G+'sky.jpg'; cv2.imwrite(q,(a*255).astype(np.uint8),[1,95]); imp(q,q=.85,mip=False)
for n in('level.glb','props.glb','props.json','probes.json','probes.bin'): shutil.copy('out/'+n,G+n)
for n in('level.json','collision.bin'): shutil.copy('lvl/'+n,G+n)
for n in('skater.glb','board.glb'): shutil.copy('char/'+n,G+n)
for n in('Anton.ttf','BarlowB.ttf','BarlowSB.ttf','Marker.ttf'): shutil.copy('fonts/'+n,G+'fonts/'+n)
