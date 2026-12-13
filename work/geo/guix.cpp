// Orthogonal casting mould, millimetre scales used in the miniature.
#include <algorithm>
#include <cmath>
#include <cstdlib>
extern "C" void depth(float *v,int *f,int n,float *image,int W,int H,float pitch,float x0,float y0) {
    for(int j=0;j<n;j++) {
        float x[3],y[3],z[3];
        for(int i=0;i<3;i++) {
            int k=f[j*3+i]*3;
            x[i]=(v[k+1]-x0)/pitch;y[i]=(v[k+2]-y0)/pitch;z[i]=v[k];
        }
        float y1=y[1]-y[2],x1=x[1]-x[2],y2=y[0]-y[2],x2=x[0]-x[2];
        float a=y1*x2-y2*x1;
        if(fabs(a)<1e-5f||std::abs(a)>5000)continue;
        int l=std::max(0,int(ceilf(std::min({x[0],x[1],x[2]}))));
        int r=std::min(W-1,int(floorf(std::max({x[0],x[1],x[2]}))));
        int b=std::max(0,int(ceilf(std::min({y[0],y[1],y[2]}))));
        int t=std::min(H-1,int(floorf(std::max({y[0],y[1],y[2]}))));
        for(int iy=b;iy<=t;iy++)for(int ix=l;ix<=r;ix++) {
            float u=(y1*(ix-x[2])-x1*(iy-y[2]))/a;
            float k=(x2*(iy-y[2])-y2*(ix-x[2]))/a;
            if(u>=-1e-4f&&k>=-1e-4f&&u+k<=1.0001f) {
                float d=u*z[0]+k*z[1]+(1.-u-k)*z[2];
                image[ix+iy*W]=std::max(image[ix+iy*W],d);
            }
        }
    }
}
