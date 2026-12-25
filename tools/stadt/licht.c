// Schattenhöhen je Sonnenstand und Himmelssicht je Höhe aus der Höhenkarte
#include <math.h>
#include <stdlib.h>
static inline float at(const float*H,int w,int h,float x,float y){ int i=(int)x,j=(int)y; if(i<0||j<0||i>=w-1||j>=h-1) return 0; float a=x-i,b=y-j; const float*p=H+j*w+i; return (p[0]*(1-a)+p[1]*a)*(1-b)+(p[w]*(1-a)+p[w+1]*a)*b; }
void schatten(const float*H,int w,int h,float dx,float dy,float tn,float hmax,float*S){ // dx,dy: Schritt zur Sonne in Zellen, tn: Höhengewinn je Schritt
  for(int j=0;j<h;j++) for(int i=0;i<w;i++){ float m=0; float x=i+dx*1.6f,y=j+dy*1.6f,z=tn*1.6f; while(z<hmax&&x>=0&&y>=0&&x<w&&y<h){ float v=at(H,w,h,x,y)-z; if(v>m)m=v; x+=dx;y+=dy;z+=tn; } S[j*w+i]=m; } }
void himmel(const float*H,int w,int h,int f,const float*Y,int ny,float res,float*O){ int W=w/f,Q=h/f; const int A=20;
  for(int j=0;j<Q;j++) for(int i=0;i<W;i++) for(int k=0;k<ny;k++){ float sum=0; float px=i*f+f*.5f,py=j*f+f*.5f; float hh=H[(int)py*w+(int)px]; float y0=Y[k]>hh?Y[k]:hh+.4f;
    for(int a=0;a<A;a++){ float c=cosf(6.2831853f*(a+.5f)/A),s=sinf(6.2831853f*(a+.5f)/A),t=0,st=1.5f,d=1.5f; while(d<260){ float v=(at(H,w,h,px+c*d,py+s*d)-y0)/(d*res); if(v>t)t=v; d+=st; st*=1.07f; } sum+=1.f/(1.f+t*t); }  // cos²-gewichtete Sicht
    O[(j*W+i)*ny+k]=sum/A; } }
