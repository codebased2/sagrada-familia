// Orthographic or rectilinear camera-space projective tester for registered texture vertices.
// Rasterize at pixel centres. Keep ID barycentric weights for triangulated correspondence.
#include <cmath>
#include <cstdint>
#include <algorithm>
#include <limits>
extern "C" void tri_perspective(int w,int h,int count,const float* xyz,const int32_t* f, int32_t* faces,float* depth,float* weights,int perspective=0) {
    for(int i=0;i<w*h;i++){faces[i]=-1;depth[i]=std::numeric_limits<float>::max();}
    for (int t=0;t<count;++t){
        auto A=xyz+f[3*t]*3,B=xyz+f[3*t+1]*3,C=xyz+f[3*t+2]*3;
        if (perspective && std::min({A[2],B[2],C[2]})<=.002f)continue;
        float ux=B[0]-A[0],uy=B[1]-A[1],vx=C[0]-A[0],vy=C[1]-A[1];
        float d=ux*vy-uy*vx;
        if(std::abs(d)<1e-8f)continue;
        int x0=std::max(0,int(std::floor(std::min({A[0],B[0],C[0]}))));
        int y0=std::max(0,int(std::floor(std::min({A[1],B[1],C[1]}))));
        int x1=std::min(w-1,int(std::ceil(std::max({A[0],B[0],C[0]}))));
        int y1=std::min(h-1,int(std::ceil(std::max({A[1],B[1],C[1]}))));
        for(int y=y0;y<=y1;y++) {
            float k=y+.5f-A[1];
            for(int x=x0;x<=x1;x++){
                float j=x+.5f-A[0],b=(vy*j-vx*k)/d,c=(ux*k-uy*j)/d,a=1.f-b-c;
                if (a<-.000001f || b<-.000001f || c<-.000001f)continue;
                float z=a*A[2]+b*B[2]+c*C[2];
                if(perspective) {
                    a/=A[2];b/=B[2];c/=C[2];
                    z=1.f/(a+b+c);
                    a*=z;b*=z;c*=z;
                }
                int offset=x+y*w;
                if(z>=depth[offset])continue;
                depth[offset]=z;
                faces[offset]=t;
                weights[offset*3]=a;
                weights[offset*3+1]=b;
                weights[offset*3+2]=c;
            }
        }
    }
}
