#include <math.h>
static inline int m(int a){return a&63;}
void fb(const float*P,float*o,long n,int oc,const float*G){for(long i=0;i<n;i++){float s=0,t=0,a=1,f=1;for(int q=0;q<oc;q++){float x=P[3*i]*f+q*7.3f,y=P[3*i+1]*f+q*7.3f,z=P[3*i+2]*f+q*7.3f;float X=floorf(x),Y=floorf(y),Z=floorf(z);float u=x-X,v=y-Y,w=z-Z;u=u*u*(3-2*u);v=v*v*(3-2*v);w=w*w*(3-2*w);int a0=m((int)X),b0=m((int)Y),c0=m((int)Z),a1=m(a0+1),b1=m(b0+1),c1=m(c0+1);
#define g(i,j,k) G[((i)*64+(j))*64+(k)]
float r=((g(a0,b0,c0)*(1-u)+g(a1,b0,c0)*u)*(1-v)+(g(a0,b1,c0)*(1-u)+g(a1,b1,c0)*u)*v)*(1-w)+((g(a0,b0,c1)*(1-u)+g(a1,b0,c1)*u)*(1-v)+(g(a0,b1,c1)*(1-u)+g(a1,b1,c1)*u)*v)*w;s+=a*r;t+=a;a*=.53f;f*=2.03f;}o[i]=s/t;}}
