#include <math.h>
/* líneas de campo potencial: cargas q en p (y sus imágenes en la superficie fuente). x0: semillas; s: sentido */
static void B(int n,const double*q,const double*p,double RS,const double*x,double*b){double y[3]={x[0],x[1],x[2]},r=sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]),f=1;int k;
 if(r>RS){f=RS/r;for(k=0;k<3;k++)y[k]*=f;} double bx=0,by=0,bz=0;
 #pragma omp simd reduction(+:bx,by,bz)
 for(int i=0;i<n;i++){double dx=y[0]-p[3*i],dy=y[1]-p[3*i+1],dz=y[2]-p[3*i+2],d2=dx*dx+dy*dy+dz*dz+4e-4,w=q[i]/(d2*sqrt(d2));bx+=w*dx;by+=w*dy;bz+=w*dz;}
 if(r>RS){double c=(y[0]*bx+y[1]*by+y[2]*bz)/(RS*RS);bx=y[0]*c;by=y[1]*c;bz=y[2]*c;} b[0]=bx;b[1]=by;b[2]=bz;}
void lineas(int n,const double*q,const double*p,double RS,int m,const double*x0,double rmax,double ds,int N,double*out,int*len,int*sg){
 #pragma omp parallel for schedule(dynamic)
 for(int j=0;j<m;j++){double x[3],b[3],y[3];int k,i;for(k=0;k<3;k++)x[k]=x0[3*j+k];B(n,q,p,RS,x,b);double br=x[0]*b[0]+x[1]*b[1]+x[2]*b[2];int s=br>0?1:-1;sg[j]=s;
  for(i=0;i<N;i++){for(k=0;k<3;k++)out[3*((long)j*N+i)+k]=x[k];double r=sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]);if((i&&r<1)||r>rmax){i++;break;}
   double h=ds*(r<1.15?.5:1);B(n,q,p,RS,x,b);double u=sqrt(b[0]*b[0]+b[1]*b[1]+b[2]*b[2])+1e-300;for(k=0;k<3;k++)y[k]=x[k]+.5*s*h*b[k]/u;B(n,q,p,RS,y,b);u=sqrt(b[0]*b[0]+b[1]*b[1]+b[2]*b[2])+1e-300;for(k=0;k<3;k++)x[k]+=s*h*b[k]/u;}
  len[j]=i;}}
