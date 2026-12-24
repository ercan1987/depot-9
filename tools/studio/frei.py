# Freiraum der Bahn: Abstand der Fahrgäste zur Kollision (ohne Bahnteile)
import numpy as np
S_=open('studio_build.py').read().split("if __name__=='__main__'")[0]; g={}; exec(S_,g); TC,TU_,TR2,NT,TT_=[g[k] for k in('TC','TU_','TR2','NT','TT_')]
h={}; exec(S_.replace("'bahn_s.py',","").replace("'fern_s.py','deko_s.py','inhalt_s.py'",""),h); T=np.concatenate([t for s,t in h['L'].col]); mn=T.min(1);mx=T.max(1)
def segd(P,T):
    a,b,c=T[:,0],T[:,1],T[:,2]; ab=b-a;ac=c-a;ap=P-a; d1=(ab*ap).sum(1);d2=(ac*ap).sum(1);bp=P-b;d3=(ab*bp).sum(1);d4=(ac*bp).sum(1);cp=P-c;d5=(ab*cp).sum(1);d6=(ac*cp).sum(1)
    va=d3*d6-d5*d4;vb=d5*d2-d1*d6;vc=d1*d4-d3*d2; den=va+vb+vc; den=np.where(abs(den)<1e-12,1,den); v=vb/den;w=vc/den; q=a+ab*v[:,None]+ac*w[:,None]; ins=(v>=0)&(w>=0)&(v+w<=1); D=np.where(ins,np.linalg.norm(P-q,axis=1),1e9)
    for p0,e in((a,ab),(a,ac),(b,c-b)): t=np.clip(((P-p0)*e).sum(1)/np.maximum((e*e).sum(1),1e-12),0,1); D=np.minimum(D,np.linalg.norm(P-p0-e*t[:,None],axis=1))
    return D.min()
for i in range(0,NT,3):
    for hh,r,s in((1.1,.75,0),(1.9,.5,0),(.45,.3,.6),(.45,.3,-.6)):
        P=TC[i]+TU_[i]*hh+TR2[i]*s; m=((mn<P+1.2)&(mx>P-1.2)).all(1)
        if m.any():
            d=segd(P,T[m])
            if d<r: print(i,[round(float(v),1) for v in TC[i]],hh,round(float(d),2))
steil=[(i,[round(float(v),1) for v in TC[i]],round(float(TU_[i][1]),2)) for i in range(0,NT,6) if TU_[i][1]<.7 and not(g['i_l0']-8<i<g['i_l1']+9)]; print('Schräglage',steil)
