from daw import *
# Zwei vorhandene CC0-Bandaufnahmen kräftiger gemastert
for f,o,cut in(('flesh.mp3','m6',None),('fast.ogg','m7',None)):
    x=rd('/home/claude/dl/mus/'+f,2).astype(float); n=len(x); n=min(n,int(105*SR)); x=x[:n].copy(); x[-int(1.5*SR):]*=np.linspace(1,0,int(1.5*SR))[:,None]; y=hp(x,35); y=shelf(shelf(y,110,2.5,False),5000,4.); y=peak(y,350,-2,.8); y=comp(y,-20,2.5,4,.15); m=y.mean(1,keepdims=True); y=m+(y-m)*1.25
    for _ in range(3): z=limit(np.tanh(y*.9)/.9); y=y*10**((-11.5-loud(z))/20)
    z=limit(np.tanh(y*.9)/.9); import scipy.io.wavfile as W; W.write('/tmp/m.wav',SR,(z*32767).astype(np.int16)); subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/m.wav','-c:a','libvorbis','-q:a','4',o+'.ogg']); print(o,'%.0fs'%(len(z)/SR),loud(z),bands(z),os.path.getsize(o+'.ogg')//1024)
