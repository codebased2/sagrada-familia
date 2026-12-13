// Perspective-correct visibility and world-position buffer for registering
// a rectilinear photograph to an incomplete architectural triangle survey.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <vector>
using namespace std;
struct v3 { float x,y,z; };
struct v2 { float u,v; };
extern "C" void draw(const v3* p,const v2 *uv, const int* idx,const int* page, int n, const uint8_t *tex,int htex, int width, int height, float *dist,int *fid, uint8_t* image, v3 *wpos, const v3 *world) {
    for(int j=0;j<n;++j) {
        const int *f=&idx[3*j];const auto& a=p[f[0]];const auto& b=p[f[1]];const auto& c=p[f[2]];
        if(min({a.z,b.z,c.z})<.01f)continue;
        int left=max(0,int(ceilf(min({a.x,b.x,c.x})))),right=min(width-1,int(floorf(max({a.x,b.x,c.x}))));
        int y0=max(0,int(ceilf(min({a.y,b.y,c.y})))),y1=min(height-1,int(floorf(max({a.y,b.y,c.y}))));
        if(right<left||y1<y0)continue;
        float xac=a.x-c.x, xbc=b.x-c.x, yac=a.y-c.y, ybc=b.y-c.y;
        float area=xac*ybc-xbc*yac;
        if(abs(area)<.0001f)continue;
        float ia=1.f/area;
        const uint8_t* sample=tex+page[j]*htex*htex*3;
        for(int y=y0;y<=y1;++y) {
            float dy=y-c.y;
            int pix=y*width+left;
            for(int x=left;x<=right;++x,++pix) {
                float dx=x-c.x;
                float u=(dx*ybc-xbc*dy)*ia;
                float v=(xac*dy-dx*yac)*ia;
                float w=1.f-u-v;
                if(min({u,v,w})<-.000003f)continue;
                u/=a.z;v/=b.z;w/=c.z;
                float z=1.f/(u+v+w);
                if(z>=dist[pix])continue;
                dist[pix]=z;fid[pix]=j;
                u*=z;v*=z;w*=z;
                if(wpos){
                    const auto &A=world[f[0]],&B=world[f[1]],&C=world[f[2]];
                    wpos[pix]={A.x*u+B.x*v+C.x*w,A.y*u+B.y*v+C.y*w,A.z*u+B.z*v+C.z*w};
                }
                if(image){
                    const auto &A=uv[f[0]],&B=uv[f[1]],&C=uv[f[2]];
                    float tx=(A.u*u+B.u*v+C.u*w)*htex-.5f;
                    float ty=(1.f-A.v*u-B.v*v-C.v*w)*htex-.5f;
                    int ix=clamp(int(tx),0,htex-2),iy=clamp(int(ty),0,htex-2);
                    tx=clamp(tx-ix,0.f,1.f);ty=clamp(ty-iy,0.f,1.f);
                    const uint8_t *base=sample+(iy*htex+ix)*3;
                    for(int i=0;i<3;++i) {
                        float q0=base[i]*(1-tx)+base[i+3]*tx;
                        float q1=base[i+htex*3]*(1-tx)+base[i+htex*3+3]*tx;
                        image[pix*3+i]=uint8_t(roundf(q0*(1.f-ty)+q1*ty));
                    }
                }
            }
        }
    }
}
