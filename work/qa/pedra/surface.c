/* CPU triangle rasterisation, depth in camera metres. Vertices projected to pixel centre indices, +z forward. */
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef struct {float x,y,z;} V3;
typedef struct {float x,y;} V2;
typedef struct {int a,b,c;} F3;
static inline int imax(int a,int b){return a>b?a:b;}
static inline int imin(int a,int b){return a<b?a:b;}
static inline float fclip(float a,float b,float c){return a<b?b:a>c?c:a;}
void raster(int w,int h, int n, const V3 *p, const F3 *tri, int32_t *id, float *z, V2 *bary){
 for(int i=0;i<n;i++) {
   F3 t=tri[i];V3 a=p[t.a],b=p[t.b],c=p[t.c];
   if(a.z<0.01||b.z<0.01||c.z<0.01)continue;
   int xl=imax(0,ceilf(fminf(a.x,fminf(b.x,c.x))));
   int xr=imin(w-1,floorf(fmaxf(a.x,fmaxf(b.x,c.x))));
   int yt=imax(0,ceilf(fminf(a.y,fminf(b.y,c.y))));
   int yb=imin(h-1,floorf(fmaxf(a.y,fmaxf(b.y,c.y))));
   if(xl>xr||yt>yb)continue;
   float ux=b.x-a.x,uy=b.y-a.y,vx=c.x-a.x,vy=c.y-a.y,det=ux*vy-uy*vx;
   if(fabsf(det)<1.e-7)continue;
   ux/=det;uy/=det;vx/=det;vy/=det;
   float za=1.f/a.z,zb=1.f/b.z,zc=1.f/c.z;
   for(int y=yt;y<=yb;y++) {
    float dy=y-a.y;
    for(int x=xl;x<=xr;x++){
     float dx=x-a.x;
     float r=dx*vy-dy*vx,s=dy*ux-dx*uy,u=1-r-s;
     if(r<-.000003f||s<-.000003f||u<-.000003f)continue;
     int k=x+y*w;
     float zz=1.f/(u*za+r*zb+s*zc);
     if(zz>=z[k])continue;
     z[k]=zz;id[k]=i;
     if(bary)bary[k]=(V2){r*zb*zz,s*zc*zz};
    }
   }
 }
}
void sample_atlas(int count, int tw,int th, const uint8_t *tex, const V2 *uv, const F3 *tri,const uint8_t *material,const int32_t *id,const V2 *bary,uint8_t *color){
 for(int k=0;k<count;k++){
  int i=id[k];if(i<0)continue;
  F3 t=tri[i];V2 a=uv[t.a],b=uv[t.b],c=uv[t.c];float r=bary[k].x,s=bary[k].y,u=1-r-s;
  float xp=fclip((a.x*u+b.x*r+c.x*s)*tw-.5f,.0f,tw-1.001f),yp=fclip((1.f-a.y*u-b.y*r-c.y*s)*th-.5f,.0f,th-1.001f);
  int x=(int)xp,y=(int)yp;float tx=xp-x,ty=yp-y;
  const uint8_t *q=tex+((material[i]*th+y)*tw+x);
  float v=(1-ty)*((1-tx)*q[0]+tx*q[1])+ty*((1-tx)*q[tw]+tx*q[tw+1]);
  color[k]=(uint8_t)(v+.5f);
 }
}
typedef struct {float fx,x0,y0,k1,k2;} Lens;
typedef struct {int w,h;const Lens *lens;const uint8_t *mask; const float *z;} Raster;
static inline V3 interp3(V3 a,V3 b,V3 c,float r,float s) {
 float u=1-r-s;
 return (V3){a.x*u+b.x*r+c.x*s, a.y*u+b.y*r+c.y*s, a.z*u+b.z*r+c.z*s};
}
static inline int project3(const Raster *cam,V3 p,V2 *dest){
 if(p.z<.8f)return -1;
 float xx=p.x/p.z, yy=p.y/p.z;
 float r2=xx*xx+yy*yy;
 if(r2>3.24f)return -1;
 const Lens *l=cam->lens;
 float ff=l->fx*(1.f+r2*(l->k1+l->k2*r2));
 if(ff<=.14f*l->fx)return -1;
 float x=xx*ff+l->x0,y=yy*ff+l->y0;
 if(x<.5f||x>cam->w-1.501f||y<.5f||y>cam->h-1.501f)return -1;
 int i=(int)(y+.5f)*cam->w+(int)(x+.5f);
 if(dest)*dest=(V2){x,y};return i;
}
static inline int visible(const Raster *cam,V3 p,V2 *dest,float pad){
 int i=project3(cam,p,dest);if(i<0)return -1;
 float dz=p.z-cam->z[i];
 if(fabsf(dz)>(pad+1.36f*p.z/cam->lens->fx))return -1;
 return i;
}
static const V2 samples[7]={{.333333f,.333333f},{.079f,.079f},{.842f,.079f},{.079f,.842f},{.46f,.46f},{.08f,.46f},{.46f,.08f}};
void visibility(int w,int h,int n,int nv,const Lens *L,const V3 *p,const F3 *tri,const float *z,const uint8_t *mask,const float *inc,uint8_t *ratio,float *fw,float *vw){
 Raster cam={w,h,L,mask,z};
 for(int k=0;k<n;k++){
  F3 t=tri[k];V3 a=p[t.a],b=p[t.b],c=p[t.c];
  int count=0;float weight=0;
  for(int j=0;j<7;j++){
   int i=visible(&cam,interp3(a,b,c,samples[j].x,samples[j].y),NULL,.012f);
   if(i<0)continue;
   count++;weight+=mask[i]*(1.f/(255*7));
  }
  ratio[k]=count;fw[k]=weight*inc[k];
  if(fw[k]<=0)continue;
  if(vw[t.a]<fw[k])vw[t.a]=fw[k];
  if(vw[t.b]<fw[k])vw[t.b]=fw[k];
  if(vw[t.c]<fw[k])vw[t.c]=fw[k];
 }
 for(int j=0;j<nv;j++){
  int i=visible(&cam,p[j],NULL,.026f);
  vw[j]=i<0?0:vw[j]*(mask[i]/255.f);
 }
}
static inline float lerpimg(const float *im,int w,V2 xy){
 int x=(int)xy.x,y=(int)xy.y;float dx=xy.x-x,dy=xy.y-y;const float *a=im+x+y*w;
 return (1-dy)*((1-dx)*a[0]+dx*a[1])+dy*((1-dx)*a[w]+dx*a[w+1]);
}
typedef struct {float weighted,weight,peak;} Collect;
void bake(int w,int h,int n,int S,const Lens *L,const V3 *p,const F3 *tri,const float *z,const uint8_t *mask,const float *inc,const float *hi,const V2 *uv,const uint8_t *m,Collect *out,uint8_t *shell){
 Raster cam={w,h,L,mask,z};
 for(int k=0;k<n;k++){
  F3 t=tri[k];V3 a=p[t.a],b=p[t.b],c=p[t.c];
  V2 at=uv[t.a],bt=uv[t.b],ct=uv[t.c];
  float ax=at.x*S-.5f, ay=(1-at.y)*S-.5f;
  float bx=bt.x*S-.5f, by=(1-bt.y)*S-.5f;
  float cx=ct.x*S-.5f, cy=(1-ct.y)*S-.5f;
  int xl=imax(0,ceilf(fminf(ax,fminf(bx,cx)))),xr=imin(S-1,floorf(fmaxf(ax,fmaxf(bx,cx))));
  int yt=imax(0,ceilf(fminf(ay,fminf(by,cy)))),yb=imin(S-1,floorf(fmaxf(ay,fmaxf(by,cy))));
  if(xl>xr||yt>yb)continue;
  float ux=bx-ax,uy=by-ay,vx=cx-ax,vy=cy-ay,det=ux*vy-uy*vx;
  if(fabsf(det)<1.e-7f)continue;
  ux/=det;uy/=det;vx/=det;vy/=det;
  const float face=inc[k];if(!shell&&face<.002f)continue;
  for(int y=yt;y<=yb;y++) {
   float dy=y-ay;
   for(int x=xl;x<=xr;x++){
    float dx=x-ax;
    float r=dx*vy-dy*vx,s=dy*ux-dx*uy,u=1-r-s;
    if(r<-.000003f||s<-.000003f||u<-.000003f)continue;
    int dst=x+S*(y+S*m[k]);if(shell)shell[dst]=1;
    if(face<.002f)continue;
    V2 xy;int i=visible(&cam,interp3(a,b,c,r,s),&xy,.008f);
    if(i<0||!mask[i])continue;
    float qi=face*(mask[i]/255.f);if(qi<=.002f)continue;
    float weight=(qi*qi)*(qi*qi);
    Collect *sample=out+dst;
    float val=lerpimg(hi,w,xy);
    sample->weight+=weight;sample->weighted+=val*weight;
    sample->peak=fmaxf(qi,sample->peak);
   }
  }
 }
}
