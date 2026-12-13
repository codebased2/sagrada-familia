#include <metal_stdlib>
using namespace metal;
struct P {
 float4 right,up,front,sun;  // .w = lens, focus, ISO, power
 float4 time,envA,envB,skyGain,air;  // time = s, scene f, noise, mix
 float4 theory,airbody,look,stock,paint,credits,tempo,light,colour,wind,raw;
};
constexpr sampler simple(coord::normalized,filter::linear,address::clamp_to_edge);
constexpr sampler nearestS(coord::normalized,filter::nearest,address::clamp_to_edge);
constexpr sampler pan(coord::normalized,filter::linear,address::repeat);
inline float Y(float3 c){return dot(c,float3(.2126,.7152,.0722));}
inline float3 vec3(float k){return float3(k,k,k);}
inline float2 dims(texture2d<half> tex){return float2(tex.get_width(),tex.get_height());}
inline float3 value(texture2d<half> tex,float2 uv){return float3(tex.sample(simple,uv).xyz);}
inline float hash(uint2 i, uint seed){
 uint bits=(i.x*0xb5297a4du+i.y*0x68e31da4u)^seed;
 bits^=bits>>16;bits*=0x7feb352du;bits^=bits>>15;bits*=0x846ca68bu;bits^=bits>>16;
 return float(bits&0x00ffffffu)/16777216.f;
}
kernel void first(constant P &p [[buffer(0)]],device const packed_ushort3 *inputRGB [[buffer(1)]],texture2d<half,access::write> base [[texture(0)]],texture2d<half> z [[texture(4)]],uint2 pix [[thread_position_in_grid]]){
 const float2 uv=(float2(pix)+.5)/float2(base.get_width(),base.get_height());
 float3 c=float3(inputRGB[pix.y*base.get_width()+pix.x])*(1.f/65535.f);
 float d=p.theory.x<0.f?0.f:float(z.sample(nearestS,uv).x);
 base.write(half4(float4(c,d)),pix);
}
// Analytic pinhole and hemisphere. Wind is a translation in the tangent
// plane of a cloud deck. Use actual angular coordinates for the projection.
inline float3 sphere(texture2d<half> dome,float3 ray,float4 rot){
 float2 xy=ray.xy+rot.yz*max(ray.z,0.f);
 float u=.5f-atan2(xy.y,xy.x)*(1.f/(2*M_PI_F))-rot.x;
 float v=.5f-atan2(max(.001f,ray.z)*rot.w,length(xy))*(1.f/M_PI_F);
 return float3(dome.sample(pan,float2(u,v)).xyz);
}
inline float3 printsky(float3 x,texture3d<half> lut){
 float3 t=clamp(sqrt(max(x,0.f))*.25f,0.f,1.f);
 return float3(lut.sample(simple,(.5f+t*64.f)/65.f).rgb);
}
inline float3 clouds(constant P &p,float3 ray,texture2d<half> sunA,texture2d<half> sunB,texture3d<half> lut){
 float3 a=sphere(sunA,ray,p.envA);
 float3 b=sphere(sunB,ray,p.envB);
 float h=clamp(ray.z*.957f,.0f,1.f);
 float3 cloud=mix(a,b,p.time.w);
 float brightness=max(.04f,Y(cloud));
 cloud=max(float3(.005),mix(vec3(brightness),cloud,p.theory.z));
 // Prevent blown-out cumulus turning the entire radiance range milky.
 float l=pow(brightness,p.theory.y); 
 cloud=cloud*(l/brightness);
 cloud*=p.skyGain.xyz*(1.f-.22f*h);
 // Amber Mie lobe about the projected sun azimuth. Below a shallow
 // cloud base the transition is governed by scattering, not the plate.
 float angle=dot(normalize(ray.xy+float2(.00001f)),normalize(p.sun.xy+float2(.00001f)));
 float towards=pow(saturate(angle),6.f);
 float energy=smoothstep(.01f,3.7f,p.sun.w);
 float setting=1.f-smoothstep(.047f,.34f,p.sun.z);
 float3 nearh=p.air.xyz*(1.f-.121f*(1.f-towards));
 nearh+=energy*towards*mix(float3(.157,.154,.147),float3(.63,.291,.091),setting);
 float horizon=smoothstep(-.023f,p.air.w,h);
 float t=horizon*(.80f+.2f*smoothstep(.016f,.33f,h));
 float lobe=pow(saturate(dot(ray,p.sun.xyz)),31.f)*energy;
 cloud+=lobe*mix(float3(.296,.238,.189),float3(.661,.299,.119),setting);
 cloud*=1.f+.19f*setting*energy*float3(.69f,.05f,-.24f);
 float3 sky=printsky(mix(nearh,cloud,t),lut);
 return sky;
}
// Preserve the supersampled cables and leaves. The point-sampled metal
// holdout only chooses which part of the image contains the real horizon.
// Recover subpixel sky coverage against the Cycles signal on each side.
inline float matte(texture2d<half> tex,float2 uv,float3 c,float2 invwh,float d,float size,thread float3& backing){
 constexpr float2 offsets[8]={float2(-1,0),float2(1,0),float2(0.,-1),float2(0.,1),float2(-.75,-.75),float2(.75,-.75),float2(-.75,.75),float2(.75,.75)};
 bool isSky=d>56000.;
 float3 light=0.f,low=0.f;
 float mass=0.f,wall=0.f;
 float farS=0.f,farW=0.f;
 for(int i=0;i<8;i++){
   float4 n=float4(tex.sample(nearestS,uv+offsets[i]*invwh*size));
   float mask=step(56000.f,n.w);
   light+=n.rgb*mask;mass+=mask;
   low+=n.rgb*(1.f-mask);wall+=1.f-mask;
 }
 if(mass==0.f&&!isSky){backing=c;return 0.f;}
 if(wall==0.f&&isSky){
   float3 sky=light*.125f;
   float err=length(c-sky);
   // Recognize very thin cables that crossed between two holdout samples.
   if(err<.055f){backing=c;return 1.f;}
   float t=clamp(1.f-(err-.035f)/.53f,0.f,1.f);
   backing=mix(sky,c,t*t*t);
   return t;
 }
 float3 avSky=mass>.5?light/mass:c;
 float3 avWall=wall>.5?low/wall:c;
 float3 best=avSky;
 float3 bestLow=avWall;
 float key=0.f;
 for(int i=0;i<8;++i){
   float4 n=float4(tex.sample(nearestS,uv+offsets[i]*invwh*size*2.68f));
   if(n.w>56000.f){
     float w=1.f/(.18f+length(n.rgb-avSky));
     best+=n.rgb*w;farS+=w;
   }else{
     bestLow+=n.rgb;farW+=1;
   }
 }
 best/=1.f+farS;
 bestLow/=1.f+farW;
 if(mass<.5f&&farS<.5f){backing=c;return 0.f;}
 if(mass<.5f)avSky=best;
 float3 sg=mix(avSky,best,.78f);
 float3 fg=mix(avWall,bestLow,.46f);
 float3 dir=sg-fg;
 float delta=length(dir);
 float proj=dot(c-fg,dir)/max(1.e-6f,dot(dir,dir));
 float err=length(c-sg);
 float a=clamp(proj,0.f,1.f);
 float chrom=length(c-mix(fg,sg,a));
 float k=smoothstep(.001f,.13f,delta);
 float edge=mix(isSky?.87f:.12f,a,k);
 if(err<.033)edge=mix(edge,1.f,smoothstep(.033f,.005f,err)*k);
 edge*=1.f-smoothstep(.053f,.24f,chrom);
 backing=mix(sg,c,1.f-smoothstep(.01f,.043f,err));
 return edge;
}
kernel void negative(constant P &p [[buffer(0)]],texture2d<half> tex [[texture(0)]],texture2d<half,access::write> stage [[texture(1)]],texture2d<half> sunA [[texture(5)]],texture2d<half> sunB [[texture(6)]],texture3d<half> lut [[texture(7)]],uint2 pix [[thread_position_in_grid]]){
 float2 wh=dims(tex),inv=1.f/wh,uv=(float2(pix)+.5f)*inv;
 float4 src=float4(tex.read(pix));
 float3 c=src.rgb;
 float d=src.w;
 float lx=(uv.x-.5f)*36.f;
 float ly=(.5f-uv.y)*20.25f;
 float3 dir=normalize(p.right.xyz*lx+p.up.xyz*ly+p.front.xyz*p.right.w);
 float alt=dir.z;
 float3 ambient=p.airbody.rgb;
 float sky=0.;
 float3 original=c;
 if(p.theory.x>0.f && alt>-.054f){
    float r=clamp(wh.x*.000973f,1.31f,4.12f);
    sky=matte(tex,uv,c,inv,d,r,original);
    float blend=saturate(sky*p.theory.x*smoothstep(-.052f,.024f,alt));
    if(blend>.0005f){
      float3 target=clouds(p,dir,sunA,sunB,lut);
      float3 offset=target-original;
      // Suppress matte chatter in low contrast gradients near the horizon.
      c+=clamp(offset,-.54f,.46f)*blend;
    }
 }
 float tr=smoothstep(65.f,993.f,min(d,1800.f));
 float mist=smoothstep(80.f,541.f,d);
 float rim=pow(saturate(dot(dir,p.sun.xyz)),13.f);
 if(p.theory.x>=0.f){
    float3 tint=p.airbody.rgb;
    float u=clamp(d/1900.f,0.f,1.f);
    float model=mix(.18f,.037f,smoothstep(-.028f,.063f,alt));
    float airColumn=(1.f-exp(-max(.0f,d-36.f)*.00165f))*(1.f-sky);
    // Ground to sky tie. Soften the sea line behind the urban terrain.
    c=mix(c,tint,p.airbody.w*airColumn*(1.f-.56f*smoothstep(.0f,.25f,alt)));
    c+=p.light.xyz*rim*p.light.w*(1.f+.52f*sky)*(.13f+.87f*max(tr,sky));
    c+=p.wind.xyz*tr*(1.f-sky);
    // Turbulent light at the boundary of sea and sky. Avoid a hard line
    // where the world shader begins behind the distant terrain mesh.
    float band=(1.f-smoothstep(0.f,.044f,abs(alt+.0035f)))*smoothstep(970.f,3000.f,d);
    c=mix(c,p.airbody.rgb,p.wind.w*band);
    if(p.raw.y>.001f){
        // Let the sea keep its direction and its ripple of sun, but carry
        // the air column continuously across the end of the city mesh.
        float2 b=normalize(dir.xy+float2(0.00001f));
        float contour=alt+.0045f+.0021f*sin(9.f*b.x+4.2f*b.y);
        float tail=1.f-smoothstep(.011f,.082f,abs(contour));
        float distant=smoothstep(1040.f,2943.f,d)*tail;
        float g=dot(b,normalize(p.sun.xy+float2(.000001f)));
        float h=.5f+.5f*sin(12.31f*b.x+19.97f*b.y+.12f*p.time.x);
        float3 layer=p.airbody.rgb*(.919f+.032f*h+.054f*saturate(g)+.76f*contour);
        float3 disk=clamp(c-layer,0.f,1.f);
        layer+=disk*.11f*saturate(p.sun.w*.41f);
        c=mix(c,layer,p.raw.y*distant);
        sky=mix(sky,smoothstep(-.048f,.099f,alt),p.raw.y*distant);
    }
    if(p.paint.z>.001f && d>1300.f && d<32000.f){
        // Recover the contour from the survey and the camera, in metres.
        // A cooler layer of oblique light reaches the top of the range
        // above the marine inversion, with some extinction by distance.
        float h=p.paint.w+alt*d;
        float profile=smoothstep(32.f,291.f,h);
        float trans=smoothstep(1430.f,3230.f,d)*(1.f-smoothstep(5660.f,12800.f,d));
        float skimming=smoothstep(.004f,.051f,alt);
        float3 layer=p.airbody.rgb*(.863f+.053f*smoothstep(5200.f,8300.f,d));
        layer-=float3(.211,.133,.054)*(.73*profile+.27*skimming);
        float3 tint=mix(c,layer,.223f+.275f*profile);
        tint-=float3(.063,.045,.024)*(.44f+.56f*profile);
        c=mix(c,tint,p.paint.z*trans*(1.f-sky*.86f));
    }
    if(p.raw.z>.01f&&d>137.f&&d<1460.f&&alt<.03f){
        // Shear off a blue specular spike on the unlit brick chimneys.
        // Estimate the patch colour on a ring at constant angular size.
        float range=smoothstep(137.f,251.f,d)*(1.f-smoothstep(972.f,1460.f,d));
        float oddity=max(smoothstep(.674f,.838f,Y(c)),smoothstep(.014f,.096f,c.b-c.g));
        if(oddity*range>.001f){
            float3 neighbourhood=0.f;
            float weights=.0001f;
            for(int j=0;j<14;j++){
                float angle=(float(j)+.3f)*2.3999632f;
                float2 o=float2(cos(angle),sin(angle))*(.0073f+float(j)*.00231f);
                float3 a=value(tex,uv+o*float2(1,1.778f));
                float w=1.f-smoothstep(.703f,.861f,Y(a));
                w*=1.f-smoothstep(.024f,.097f,a.b-a.g);
                neighbourhood+=a*w;
                weights+=w;
            }
            if(weights>.012f){
                float3 contour=neighbourhood/weights;
                float y=Y(c);
                float limit=Y(contour)+.055f;
                float3 warm=contour+(min(y,limit)-Y(contour));
                float cold=smoothstep(.012f,.094f,c.b-c.g);
                float lighter=smoothstep(.061f,.261f,y-Y(contour));
                float active=max(max(.973f*cold,lighter*oddity),smoothstep(.739f,.882f,y));
                c=mix(c,warm,range*saturate(active)*p.raw.z);
            }
        }
    }
    if(p.credits.x>.001f && d>671.f){
        // The last red band behind the city is interrupted by high cloud.
        // Bend the cloud deck down to the sea. Preserve the actual
        // reflection and let it bloom in the camera's vertical field.
        float3 offset=normalize(float3(dir.xy,max(.01f,alt+.093f)));
        float3 airy=sphere(sunB,offset,p.envB);
        float patch=clamp(log2(max(.02f,Y(airy))),-2.91f,2.9f);
        float maritime=1.f-smoothstep(.001f,.054f,abs(alt+.011f));
        float above=smoothstep(-.017f,.028f,alt);
        float band=exp(-abs(alt-.013f)*17.3f);
        float r=(1.f-smoothstep(.0f,.93f,uv.x))*.74f+.12f;
        float gain=p.credits.x*smoothstep(727.f,3200.f,d);
        c+=gain*band*mix(float3(.027f,.002f,-.009f),float3(.161f,.055f,-.007f),r)*(.947f+patch*.26f);
        c+=gain*sky*float3(.061f,.049f,.033f)*patch*above;
        c-=gain*sky*(1.f-band)*float3(.028f,.039f,.024f);
    }
    if(p.credits.w>.001f && sky>.01f && alt>-.008f){
        float3 re=normalize(float3(dir.xy,alt*.902f+.061f));
        float3 flow=pow(max(float3(.005f),sphere(sunA,re,p.envA)),float3(.583f));
        float energy=saturate((Y(flow)-.658f)*1.79f);
        float k=p.credits.w*sky*smoothstep(-.008f,.048f,alt);
        c+=mix(float3(-.065f,-.052f,-.036f),float3(.107f,.066f,.034f),energy)*k;
    }
    if(p.credits.y>.0f && d>227.f && d<4600.f){
        float city=p.credits.y*smoothstep(147.f,427.f,d);
        float light=smoothstep(.119f,.453f,Y(c));
        c=mix(c,c*float3(1.04f,.99f,.896f),light*city);
        c+=float3(.0078f,.009f,.011f)*city*smoothstep(276.f,1981.f,d);
        float violet=smoothstep(.065f,.178f,c.b-c.g)*smoothstep(.091f,.192f,c.b-c.r);
        if(violet>.001f && sky<.5f){
           float3 ceil=float3(c.g*.81f,c.g*.996f,c.g+.052f);
           c=mix(c,min(ceil,float3(.077f,.091f,.151f)),violet*city);
        }
    }
    if(p.raw.w>.001f){
        // Dawn after the dedication and the star. Transform into the same
        // blue hour as the outgoing shot before the first direct light arrives.
        float k=p.raw.w;
        float y=Y(c);
        float3 hue=float3(.661f,.711f,.87f);
        float3 predawn=mix(vec3(y),c,.568f)*hue*.649f+float3(.004f,.012f,.027f);
        float sunward=saturate(dot(normalize(dir.xy+.000001f),normalize(p.sun.xy+.00001f)));
        float rim=pow(sunward,3.51f)*smoothstep(63.f,1033.f,d)*exp(-abs(alt)*15.4f);
        predawn+=float3(.107f,.047f,.011f)*rim;
        predawn+=float3(.144f,.069f,.011f)*smoothstep(.69f,.92f,max(0.f,c.r))*(1.f-sky);
        c=mix(c,predawn,k);
    }
 }
 if(p.raw.x>0.f){
    if(p.raw.x<1.5)c=float3(sky,sky,sky);
    else if(p.raw.x<2.5)c=mix(c,float3(.18,1.,.12),sky*.65f);
    else c=vec3(clamp(log2(max(1.f,d))/11.f,.0f,1.f));
 }
 stage.write(half4(float4(max(.0f,c),sky)),pix);
}
kernel void local(constant P &p [[buffer(0)]],texture2d<half> tex [[texture(1)]],texture2d<half,access::write> low [[texture(2)]],uint2 pix [[thread_position_in_grid]]){
 float2 wh=dims(tex);
 float2 uv=(float2(pix)*4.f+2.f)/wh;
 float4 sample=0;
 for(int x=-1;x<=1;x+=2)for(int y=-1;y<=1;y+=2){
    float3 c=value(tex,uv+float2(x,y)/wh);
    sample+=float4(c,pow(saturate((max(c.x,max(c.y,c.z))-.697f)*3.15f),1.713f));
 }
 low.write(half4(sample*.25f),pix);
}
kernel void soften(texture2d<half> tex [[texture(2)]],texture2d<half,access::write> blurred [[texture(3)]],uint2 pix [[thread_position_in_grid]]){
 float2 wh=dims(tex);float2 uv=(float2(pix)+.5f)/wh;
 float4 v=0.f;float ksum=0;
 float2 rad=(wh.x/960.f)/wh;
 for(int x=-2;x<=2;x++)for(int y=-2;y<=2;y++){
   float k=exp(-float(x*x+y*y)*.362f);
   v+=k*float4(tex.sample(simple,uv+float2(x,y)*rad*2.174f));ksum+=k;
 }
 blurred.write(half4(v/ksum),pix);
}
kernel void printFilm(constant P &p [[buffer(0)]],texture2d<half> tex [[texture(1)]],texture2d<half> lo [[texture(3)]],texture2d<float> letters [[texture(8)]],device packed_ushort3 *dest [[buffer(2)]],uint2 pix [[thread_position_in_grid]]){
 float2 wh=dims(tex);
 float2 uv=(float2(pix)+.5f)/wh;
 float4 center=float4(tex.read(pix));
 float3 c=center.rgb;
 float sky=center.a;
 float2 r=uv-.5f;
 float2 v=r*float2(1.f,.837f);
 float edge=dot(v,v);
 float2 m=float2(1.f/3840.f,1.f/2160.f);
 float2 aberration=r*m*(.49f+2.f*edge);
 float3 outside=value(tex,uv+aberration),inside=value(tex,uv-aberration);
 c.r=mix(c.r,outside.r,.391f);
 c.b=mix(c.b,inside.b,.458f);
 float rho=1.504f;
 float3 mean=(value(tex,uv+float2(m.x*rho,0.f))+value(tex,uv-float2(m.x*rho,0.f))+value(tex,uv+float2(0.f,m.y*rho))+value(tex,uv-float2(0.f,m.y*rho)))*.25f;
 float4 blur=float4(lo.sample(simple,uv));
 float Y0=Y(c);
 float3 base=c;
 float high=Y(c-mean);
 float mid=Y(c-blur.rgb);
 float detail=(1.f-.94f*sky)*smoothstep(.011f,.125f,Y0)*(1.f-smoothstep(.86f,1.f,Y0));
 c+=p.stock.y*detail*clamp(high*.411f+mid*.121f,-.039f,.039f);
 // Low-density print diffusion, warm halation only at the highlight shoulder.
 c+=float3(.069f,.025f,.012f)*blur.w*p.stock.z*(1.f-pow(saturate(Y0),2.f));
 c+=clamp(blur.rgb-c,0.f,1.f)*p.stock.z*.018f;
 c*=exp2(p.look.x*.413f);
 float y=Y(c);
 float sat=p.look.y;
 float deep=1.f-smoothstep(.095f,.536f,y);
 float highkey=smoothstep(.297f,.961f,y);
 float3 co=c-y;
 float warm=saturate((c.x-c.z)*4.6f);
 // Skin / limestone and shadows are kept independent of neutral highlights.
 co*=sat*(1.f-p.colour.x*warm*(1.f-sky));
 co+=p.look.w*(float3(-.018f,.008f,.026f)*deep+float3(.029f,.006f,-.022f)*highkey)*(1.f-.69f*sky)*smoothstep(.008f,.117f,y);
 co+=p.colour.yzw*(1.f-sky)*(1.f-.5f*deep);
 float3 a=y+co;
 // Medium-contrast S with a smooth toe, preserving specular detail.
 float k=p.look.z*(1.f-.42f*sky);
 a+=k*(a-.411f)*a*(1.f-a)*4.f;
 c=(max(0.f,a)*.978f+.0067f);
 c+=vec3(.0082f)*(1.f-smoothstep(.0f,.117f,y));
 c*=1.f-p.stock.x*(edge*.27f+edge*edge*1.67f);
 // Corner burn to keep the small calendar legible. No panel or graphic box.
 float2 mark=(uv-float2(.061,.067))*float2(5.217,5.727);
 float burn=p.paint.x*exp(-dot(mark,mark)*1.314f);
 c*=1.f-burn;
 float top=smoothstep(.17f,1.f,1.f-uv.y);
 c*=1.f-p.theory.w*top*top*(.356f+.644f*sky);
 float aTone=clamp(Y(c),0.f,1.f);
 uint seed=uint(p.time.z)*0x45d9f3bu;
 float g=hash(pix,seed)+hash(pix+uint2(577u,3091u),seed)-1.f;
 float coarse=hash(pix/2,seed^0x452bd32du)-.5f;
 float density=.383f+1.73f*sqrt(aTone*(1.f-aTone));
 c+=density*(g+.43f*coarse)*p.stock.w;
 // end fades, transitions through silver and darkness
 c=mix(p.tempo.yzw,c,p.tempo.x);
 if(p.raw.x>0.f)c=base;
 if(p.paint.y>0.f){
    float4 type=letters.read(pix);
    c=mix(c,type.rgb,type.a*p.paint.y);
 }
 dest[pix.y*uint(wh.x)+pix.x]=packed_ushort3(ushort3(clamp(c,0.f,1.f)*65535.f+.5f));
}
