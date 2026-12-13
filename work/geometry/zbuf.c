#include <math.h>
#include <stdint.h>
void zbuffer(int w,int h,int n,float *vert,int32_t *face,float *depth,int32_t *index){
 for(int i=0;i<n;i++){
  float *A=vert+3*face[i*3],*B=vert+3*face[i*3+1],*C=vert+3*face[i*3+2];
  float x1=B[0]-A[0],x2=C[0]-A[0],y1=B[1]-A[1],y2=C[1]-A[1],z1=B[2]-A[2],z2=C[2]-A[2],det=x1*y2-x2*y1;
  if(fabsf(det)<.0001f)continue;
  int minx=fmaxf(ceilf(fminf(A[0],fminf(B[0],C[0]))),0),maxx=fminf(floorf(fmaxf(A[0],fmaxf(B[0],C[0]))),w-1),miny=fmaxf(ceilf(fminf(A[1],fminf(B[1],C[1]))),0),maxy=fminf(floorf(fmaxf(A[1],fmaxf(B[1],C[1]))),h-1);
  for(int y=miny;y<=maxy;y++)for(int x=minx;x<=maxx;x++){
   float tx=x-A[0],ty=y-A[1],u=(tx*y2-ty*x2)/det,v=(ty*x1-tx*y1)/det;
   if(u<-.00001f||v<-.00001f||u+v>1.00001f)continue;
   float z=A[2]+u*z1+v*z2;int k=x+y*w;
   if(z>depth[k]){ depth[k]=z; index[k]=i; }
  }
 }
}
