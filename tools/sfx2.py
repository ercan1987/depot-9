# Erfolgs-Sounds: Trick-Pling, saubere Landung, Combo-Akkorde, Hallenpublikum
import subprocess, numpy as np
src=open('/home/claude/work/sfx.py').read().split('# Rollen')[0]; exec(src)
D='/home/claude/dl/mus/s/'
def rd(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',D+f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,np.float32).astype(float)
def rs(x,k): return np.interp(np.arange(0,len(x)-1,k),np.arange(len(x)),x)
nrm=lambda x:x/np.sqrt((x**2).mean()+1e-9)
bell=lambda f,d,k:modes(d,[f,f*2.01,f*3.0,f*4.2],[k,k*1.5,k*2.2,k*3],[1,.5,.28,.14])
wood=lambda d,f,k:modes(d,[f,f*1.83,f*2.71,f*4.2],[k,k*1.4,k*2,k*3],[1,.6,.4,.25]); click=lambda d,a,b,k:bp(nz(d),a,b)*ex(d,k)
def pluck(f,d,k):  # warmer gezupfter Ton
    t=T(d); return sum(np.sin(2*np.pi*f*h*t+h)*np.exp(-t*k*(1+.55*h))/h**1.15 for h in range(1,9))*np.clip(t*900,0,1)
# Trick erkannt: kurzer Ton, wird im Spiel mit jedem Combo-Trick höher
save('trick',rev(pad(.32,(0,pluck(523.25,.3,9)),(0,bell(1046.5,.2,20)*.35),(0,click(.03,2500,9000,160)*.35)),.3,.10),.6)
# saubere Landung: satter Schlag + heller Schnapp
save('clean',rev(pad(.5,(0,wood(.25,165,20)*1.5),(0,modes(.25,[62],[15],[1.8])),(0,click(.16,400,4200,40)),(.03,click(.05,3000,9500,90)*.7),(.035,bell(1568,.4,10)*.45),(.075,bell(2349,.38,11)*.30)),.4,.16),.8)
def chord(notes,step,d,k): return [(i*step,pluck(f,d,k)+.35*bell(f*2,d,k*1.6)) for i,f in enumerate(notes)]
save('bank_1',rev(pad(.8,*chord((523,659,784),.055,.6,6)),.4,.16),.6)
sub=lambda:pad(.6,(0,modes(.5,[55,82],[9,12],[1.6,.7])))
save('bank_2',rev(pad(1.2,(0,sub()*1.2),*chord((392,523,659,784,1047),.06,.9,4.2)),.5,.2),.7)
bn=pad(2.2,(0,sub()*1.9),(0,click(.4,200,3500,12)*.8),*chord((262,392,523,659,784,1047,1319),.055,1.7,2.6),(.44,sum(pluck(f,1.6,2.4) for f in(523,659,784,1047))*.7)); save('bank_3',rev(bn,.7,.24),.8)
# Publikum
ap=rd('applause.wav'); ch=rd('cheers.ogg'); ye=rd('yeah1.ogg'); sh=rd('shout.ogg')
e=np.sqrt(np.convolve(ap**2,np.ones(SR)/SR,'same')); i0=int(np.argmax(e[SR:len(e)-6*SR]))+SR; print('Applaus lautester Teil bei %.1fs, Anfragen'%(i0/SR),[round(len(x)/SR,2) for x in(ap,ch,ye,sh)])
apx=nrm(hp(ap[max(0,i0-SR):],160)); chx=nrm(hp(ch,140)); yx=nrm(hp(ye,120))
def env(x,a,r): t=np.arange(len(x))/SR; L=len(x)/SR; return x*np.clip(t/a,0,1)*np.clip((L-t)/r,0,1)**1.4
def crowd(d,na,nc,yell):
    y=np.zeros(n(d))
    def add(t,x,g):
        i=n(t); m=min(len(x),len(y)-i); y[i:i+m]+=x[:m]*g
    add(0,env(apx[:n(d)],.18,d*.55),na)
    for t,k,g in nc: add(t,env(rs(chx,k),.03,.7),g)
    for t,k,g in yell: add(t,env(rs(yx,k),.02,.3),g)
    return y
save('crowd_1',rev(crowd(1.7,.35,[(0,1.04,.8)],[]),.5,.3),.6)
save('crowd_2',rev(crowd(3.2,.8,[(0,1.0,.9),(.35,.86,.6)],[(.25,1.05,.45)]),.6,.3),.75)
save('crowd_3',rev(crowd(5.4,1.0,[(0,1.0,1.0),(.25,.84,.8),(.8,1.12,.6),(1.6,.93,.55)],[(.2,1.0,.6),(1.1,.88,.45)]),.7,.32),.9)
# Mitleid beim Sturz: abfallendes „Ooh“ aus Stimmen (Formanten)
t=T(1.5); y=np.zeros(len(t))
for v in range(14):
    f0=R.uniform(110,290)*(1-.22*np.clip((t-.25)/1.1,0,1))*(1+.012*np.sin(2*np.pi*R.uniform(4,6)*t+R.random()*6)); x=S.sawtooth(2*np.pi*np.cumsum(f0)/SR+R.random()*6)+.25*nz(1.5)
    f1,f2=R.uniform(420,520),R.uniform(780,950); x=sum(S.lfilter(*S.iirpeak(f,q,fs=SR),x)*g for f,q,g in((f1,5,1),(f2,7,.6),(2600,9,.12))); a=R.uniform(0,.14); y+=x*np.clip((t-a)/.12,0,1)*np.clip((1.5-t)/.9,0,1)**1.3
save('ooh',rev(y,.7,.35),.55)
