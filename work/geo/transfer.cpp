// CASA DE LLUM. Radiance transfer coefficients through degree two, and a
// shorter-range visibility channel. A visibility sample has a finite radius
// and is cosine-weighted on the local hemisphere. Coefficients are divided by
// pi (one unit of constant indirect radiance has a white diffuse response).
// Build with clang++ -std=c++17 -O3 -ffp-contract=fast -pthread.
#include <cmath>
#include <algorithm>
#include <vector>
#include <array>
#include <iostream>
#include <fstream>
#include <chrono>
#include <thread>
#include <atomic>
#include <stdexcept>
using std::vector;
using std::min;
using std::max;
struct V{
    float x,y,z;
    float at(int i)const{return i==0?x:i==1?y:z;}
    V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
    V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
    V operator*(float a)const{return {x*a,y*a,z*a};}
    V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
    float dot(V q)const{return x*q.x+y*q.y+z*q.z;}
    V norm()const{float l=dot(*this);return (l>1.e-30f)?(*this)*(1.f/std::sqrt(l)):V{0,0,1};}
    V inv() const{
        auto rec=[](float x){return std::abs(x)<1.e-20f?std::copysign(1.e20f,x):1.f/x;};
        return {rec(x),rec(y),rec(z)};
    }
};
struct Ray{V o,d,inv;};
struct Index{int a,b,c;};
struct Face{
    V p,u,v,m;
    Face(V a,V b,V c):p(a),u(b-a),v(c-a),m((a+b+c)*(1.f/3)){}
    inline float hit(const Ray& r,float near,float t)const{
        V q=r.d.cross(v);
        float det=u.dot(q);
        if(std::abs(det)<1.e-13f)return t;
        float ir=1.f/det;
        V start=r.o-p;
        float x=start.dot(q)*ir;
        if(x<0.f || x>1.f)return t;
        V c=start.cross(u);
        float y=r.d.dot(c)*ir;
        if(y<0.f || y+x>1.f)return t;
        float h=v.dot(c)*ir;
        return (h>near && h<t)?h:t;
    }
};
struct Node{
    V lo{1.e28f,1.e28f,1.e28f},hi{-1.e28f,-1.e28f,-1.e28f};
    int count=0,offset=-1,axis=-1;
    void include(V p){
        lo={min(lo.x,p.x),min(lo.y,p.y),min(lo.z,p.z)};
        hi={max(hi.x,p.x),max(hi.y,p.y),max(hi.z,p.z)};
    }
    inline bool intersects(const Ray& r,float t)const{
        V a=lo-r.o,b=hi-r.o,d=r.inv;
        float l=a.x*d.x,h=b.x*d.x;
        float x=min(l,h),y=max(l,h);
        l=a.y*d.y;h=b.y*d.y;
        x=max(x,min(l,h));y=min(y,max(l,h));
        l=a.z*d.z;h=b.z*d.z;
        x=max(x,min(l,h));y=min(y,max(l,h));
        return x<t && y>0.f && x<=y;
    }
};
struct Tree{
    vector<Node> nodes;
    vector<Face> faces;
    void build(int i,int start,int end){
        Node n,m;
        for(int k=start;k<end;k++){
            const Face& f=faces[k];
            n.include(f.p);n.include(f.p+f.u);n.include(f.p+f.v);
            m.include(f.m);
        }
        if(end-start<=5){
            n.count=end-start;n.offset=start;
            nodes[i]=n;return;
        }
        V span=m.hi-m.lo;
        int axis=span.x>span.y?0:1;
        if(span.at(axis)<span.z)axis=2;
        n.axis=axis;
        int z=(start+end)/2;
        std::nth_element(faces.begin()+start,faces.begin()+z,faces.begin()+end,[=](const Face&a,const Face&b){return a.m.at(axis)<b.m.at(axis);});
        n.offset=int(nodes.size());
        nodes.resize(n.offset+2);
        nodes[i]=n;
        build(n.offset,start,z);build(n.offset+1,z,end);
    }
    float nearest(Ray ray,float near,float far) const{
        int todo[64];int k=1;todo[0]=0;
        float t=far;
        while(k){
            const Node& node=nodes[todo[--k]];
            if(!node.intersects(ray,t))continue;
            if(node.count){
                for(int j=0;j<node.count;j++)t=faces[j+node.offset].hit(ray,near,t);
                if(t<near*2.15f)return t;
            }else{
                bool reverse=ray.d.at(node.axis)<0.f;
                todo[k++]=node.offset+!reverse;
                todo[k++]=node.offset+reverse;
            }
        }
        return t;
    }
};
struct Lobe{float c[10]={};};
static V basis1(V n){return (std::abs(n.z)>.95f?V{0,1,0}:V{0,0,1}).cross(n).norm();}
float sq(float x){return x*x;}
int main(int argc,char **argv){
    if(argc!=8){std::cerr<<"transfer src.bin dest.bin rays length bias workers invert\n";return 1;}
    auto start=std::chrono::steady_clock::now();
    std::ifstream file(argv[1],std::ios::binary);
    if(!file)throw std::runtime_error("input unavailable");
    int32_t nv=0,nf=0;
    file.read((char*)&nv,4);file.read((char*)&nf,4);
    if(nv<3||nv>20000000||nf<1||nf>40000000)throw std::runtime_error("bounds");
    vector<V> v(nv),N(nv,V{0,0,0});
    vector<Index> idx(nf);
    file.read((char*)v.data(),nv*sizeof(V));file.read((char*)idx.data(),nf*sizeof(Index));
    if(!file)throw std::runtime_error("truncated");
    auto rays=std::stoi(argv[3]);float len=std::stof(argv[4]);float eps=std::stof(argv[5]);
    auto workers=max(1,min(24,std::stoi(argv[6])));
    const float flip=std::stoi(argv[7])?-1.f:1.f;
    Tree scene;
    for(auto tri:idx){
        Face f(v.at(tri.a),v.at(tri.b),v.at(tri.c));
        V n=f.u.cross(f.v)*flip;
        if(n.dot(n)<1.e-29f)continue;
        scene.faces.push_back(f);
        for(int k:{tri.a,tri.b,tri.c})N[k]=N[k]+n;
    }
    scene.nodes.resize(1);scene.build(0,0,int(scene.faces.size()));
    vector<V> samples;
    constexpr float pi=3.141592653589793238f;
    for(int j=0;j<rays;j++){
        float u=(.5f+j)/rays;
        float x=std::sqrt(u);
        float a=2.39996322972865332f*j;
        samples.push_back({std::cos(a)*x,std::sin(a)*x,std::sqrt(1-u)});
    }
    vector<Lobe> result(nv);
    std::atomic<int> cursor=0;
    auto work=[&](){
        int part;
        while((part=cursor.fetch_add(96))<nv)for(int i=part;i<min(nv,part+96);i++){
            V n=N[i].norm(),t=basis1(n),b=n.cross(t),p=v[i]+n*eps;
            float *q=result[i].c;
            for(auto s:samples){
                V d=t*s.x+b*s.y+n*s.z;
                float h=scene.nearest({p,d,d.inv()},eps*.65f,len);
                float u=min(1.f,h/len);
                float atten=1.f-sq(1.f-u);
                float fine=min(1.f,u*7.5f);
                float a=atten/rays;
                q[0]+=.2820947918f*a;
                q[1]+=.4886025119f*d.y*a;
                q[2]+=.4886025119f*d.z*a;
                q[3]+=.4886025119f*d.x*a;
                q[4]+=1.0925484306f*d.x*d.y*a;
                q[5]+=1.0925484306f*d.y*d.z*a;
                q[6]+=.3153915653f*(3*d.z*d.z-1)*a;
                q[7]+=1.0925484306f*d.x*d.z*a;
                q[8]+=.5462742153f*(d.x*d.x-d.y*d.y)*a;
                q[9]+=(1.f-sq(1.f-fine))/rays;
            }
        }
    };
    vector<std::thread> threads;
    for(int i=0;i<workers;i++)threads.emplace_back(work);
    for(auto& t:threads)t.join();
    std::ofstream dest(argv[2],std::ios::binary);
    dest.write((const char*)result.data(),nv*sizeof(Lobe));
    if(!dest)throw std::runtime_error("failed to write transfer");
    std::cerr<<nv<<" vertices "<<nf<<" faces "<<size_t(nv)*rays<<" rays in "<<std::chrono::duration<float>(std::chrono::steady_clock::now()-start).count()<<" s\n";
}
