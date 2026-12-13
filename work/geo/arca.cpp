// Casa de Llum. Depth acquisition on the Nativity. No Blender runtime dependency.
// Plane sweep in a calibrated rectified light field, exposure-robust two-scale NCC.
// Constant memory in depth. Worker owns two cache-sized bands, all operations are local.
#include <cmath>
#include <algorithm>
#include <array>
#include <thread>
#include <vector>
#include <atomic>
#include <cstdint>
#include <cstring>
using namespace std;

struct Camera {
    // Data in float32. Full lens in native pixel space, correct focal after downsampling.
    const float *pixels;
    int w,h;
    float R[9],T[3],f,x0,y0,k1,k2;
    inline float sample(float x,float y,float z) const {
        float X=R[0]*x+R[1]*y+R[2]*z+T[0];
        float Y=R[3]*x+R[4]*y+R[5]*z+T[1];
        float Z=R[6]*x+R[7]*y+R[8]*z+T[2];
        if (Z<.24f) return -1;
        float inv=1.f/Z;
        X*=inv;Y*=inv;
        float r2=X*X+Y*Y;
        float k=f*(1.f+r2*(k1+r2*k2));
        float u=x0+X*k,v=y0+Y*k;
        if (u<1 || v<1 || u>=float(w-2) || v>=float(h-2)) return -1;
        int i=int(u),j=int(v);
        u-=i;v-=j;
        const float *p=pixels+j*w+i;
        return (p[0]*(1-u)+p[1]*u)*(1-v)+(p[w]*(1-u)+p[w+1]*u)*v;
    }
};
struct Sums {
    float a,b,ab,aa,bb;
    inline Sums operator-(const Sums& o) const {
        return {a-o.a,b-o.b,ab-o.ab,aa-o.aa,bb-o.bb};
    }
    inline Sums operator+(const Sums& o) const {
        return {a+o.a,b+o.b,ab+o.ab,aa+o.aa,bb+o.bb};
    }
    inline float ncc(float n) const {
        float aa0=max(0.f,aa-a*a/n);
        float bb0=max(0.f,bb-b*b/n);
        // Intensity is the natural log of the 8-bit value plus black floor.
        float gain=(aa0+n*.00084f)*(bb0+n*.00084f);
        return (ab-a*b/n)/sqrtf(gain);
    }
};
inline float box(const Sums *p,int w,int r) {
    int l=r+1;
    return (p[w*r+r]-p[w*r-l]+p[-w*l-l]-p[-w*l+r]).ncc((2*r+1)*(2*r+1));
}
struct Result {float x,peak,gap,curv;};
extern "C" void find(const Camera *cam, const float *ref, int w,int h,float y0,float z0,float ppm, const float *center, float base, float start,float step,int planes,int rad,Result *out,int nt) {
    constexpr int DX=144,DY=96;
    int cols=(w+DX-1)/DX,rows=(h+DY-1)/DY;
    atomic<int> tile(0);
    auto worker=[&](){
        int R=rad+1;
        int W=DX+2*R,H=DY+2*R;
        int n=W*H;
        vector<Sums> data(n);
        vector<float> offset(n);
        vector<float> full(planes*DX*DY);
        vector<float> ys(W),zs(H);
        while(true) {
            int t=tile++;
            if(t>=cols*rows) break;
            int x0=(t%cols)*DX,a0=(t/cols)*DY;
            int ww=min(w-x0,DX),hh=min(h-a0,DY);
            for(int j=0;j<H;j++)for(int i=0;i<W;i++){
                int p=clamp(j+a0-R,0,h-1)*w+clamp(i+x0-R,0,w-1);
                offset[j*W+i]=ref[p];
            }
            for(int l=0;l<planes;l++) {
                float X=start+step*l,k=(X-center[0])/(base-center[0]);
                for(int i=0;i<W;i++)ys[i]=center[1]+k*(y0+(i+x0-R+.5f)/ppm-center[1]);
                for(int j=0;j<H;j++)zs[j]=center[2]+k*(z0-(j+a0-R+.5f)/ppm-center[2]);
                for(int j=0;j<H;j++) {
                    Sums sum={};
                    for(int i=0;i<W;i++) {
                        float a=offset[j*W+i],b=cam->sample(X,ys[i],zs[j]);
                        // Centre to reduce cancellation error in the summed area table.
                        a-=4.f;b-=4.f;
                        sum=sum+Sums{a,b,a*b,a*a,b*b};
                        data[j*W+i]=j?sum+data[(j-1)*W+i]:sum;
                    }
                }
                auto *dest=full.data()+l*DX*DY;
                for(int j=0;j<hh;j++)for(int i=0;i<ww;i++) {
                    auto *p=data.data()+(j+R)*W+i+R;
                    float sc=.697f*box(p,W,rad)+.303f*box(p,W,max(2,rad/2));
                    dest[j*DX+i]=clamp(sc,-1.f,1.f);
                }
            }
            for(int j=0;j<hh;j++)for(int i=0;i<ww;i++) {
                const float *s=full.data()+j*DX+i;
                float best=-1;int idx=0;
                for(int l=0;l<planes;l++) {
                    float q=s[l*DX*DY];if(q>best){best=q;idx=l;}
                }
                int safe=clamp(idx,1,planes-2);
                float a=s[(safe-1)*DX*DY],b=s[(safe+1)*DX*DY];
                float der=2*best-a-b;
                float dx=clamp((b-a)/(2*max(.00001f,der)),-.5f,.5f);
                float other=-1;
                for(int l=0;l<planes;l++)if(abs(l-idx)*step>=.412f)other=max(other,s[l*DX*DY]);
                if(idx<1 || idx>planes-2)best=-1;
                if(offset[(j+R)*W+i+R]<0)best=-1;
                out[(a0+j)*w+i+x0]={start+step*(idx+dx),best,best-other,der};
            }
        }
    };
    vector<thread> threads;
    for(int i=0;i<nt;i++)threads.emplace_back(worker);
    for(auto &t:threads)t.join();
}
// Rasterize in the rectified image of the first camera. The nearest physical surface is the largest X.
// Triangles producing unsupported jumps can be excluded before projection.
extern "C" void envelope(const float *v,const int *f,int n,int w,int h,float *map,int *surface){
    for(int k=0;k<n;k++) {
        const float *p=v+f[3*k]*3,*q=v+f[3*k+1]*3,*r=v+f[3*k+2]*3;
        int x0=max(0,int(floorf(min(p[0],min(q[0],r[0])))));
        int x1=min(w-1,int(ceilf(max(p[0],max(q[0],r[0])))));
        int y0=max(0,int(floorf(min(p[1],min(q[1],r[1])))));
        int y1=min(h-1,int(ceilf(max(p[1],max(q[1],r[1])))));
        float x2=q[0]-p[0],y2=q[1]-p[1];
        float x3=r[0]-p[0],y3=r[1]-p[1];
        float det=x2*y3-x3*y2;
        if(abs(det)<.0001f)continue;
        float inv=1.f/det;
        for(int j=y0;j<=y1;j++)for(int i=x0;i<=x1;i++) {
            float u=((i-p[0])*y3-(j-p[1])*x3)*inv,vv=((j-p[1])*x2-(i-p[0])*y2)*inv;
            if(u<-.0001f || vv<-.0001f || u+vv>1.0001f)continue;
            float d=p[2]+u*(q[2]-p[2])+vv*(r[2]-p[2]);
            if(map[j*w+i]<d){map[j*w+i]=d;surface[j*w+i]=k;}
        }
    }
}
