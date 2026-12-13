// 4K. Frame processor retiming with explicit cut boundaries.
// RGB 16LE on pipes; 16bit half float on Apple IOSurfaces. The variable
// phase map is in original Cycles exposure numbers. Never work over a cut.
#import <Foundation/Foundation.h>
#import <VideoToolbox/VideoToolbox.h>
#import <CoreVideo/CoreVideo.h>
#import <Accelerate/Accelerate.h>
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <iostream>
#include <fstream>
#include <cmath>
#include <chrono>
#include <algorithm>
using namespace std;
using FP=VTFrameProcessorFrame;
using CFG=VTFrameRateConversionConfiguration;
using PAR=VTFrameRateConversionParameters;
using Mode=VTFrameRateConversionParametersSubmissionMode;
using Clock=chrono::steady_clock;
using u16=uint16_t;
using halfpixel=__fp16;
static int W,H;
static double age(Clock::time_point t){return chrono::duration<double>(Clock::now()-t).count();}
struct Slot {
 CVPixelBufferRef b=NULL;
 void make(){
    NSDictionary *atts=@{(NSString*)kCVPixelBufferIOSurfacePropertiesKey:@{}, (NSString*)kCVPixelBufferMetalCompatibilityKey:@YES};
    if(CVPixelBufferCreate(kCFAllocatorDefault,W,H,kCVPixelFormatType_64RGBAHalf,(__bridge CFDictionaryRef)atts,&b)!=kCVReturnSuccess)abort();
    CVBufferSetAttachment(b,kCVImageBufferColorPrimariesKey,kCVImageBufferColorPrimaries_ITU_R_709_2,kCVAttachmentMode_ShouldPropagate);
    CVBufferSetAttachment(b,kCVImageBufferTransferFunctionKey,kCVImageBufferTransferFunction_sRGB,kCVAttachmentMode_ShouldPropagate);
 }
 FP *wrap(int32_t i){return [[FP alloc] initWithBuffer:b presentationTimeStamp:CMTimeMake(i,24000)];}
 ~Slot(){if(b)CVBufferRelease(b);}
 void read(u16* buf,int i){
    size_t sz=3UL*W*H;
    if(fread(buf,2,sz,stdin)!=sz){fprintf(stderr,"Short read %d\n",i);exit(4);}
    CVPixelBufferLockBaseAddress(b,0);
    auto *dst=(halfpixel*)CVPixelBufferGetBaseAddress(b);
    size_t step=CVPixelBufferGetBytesPerRow(b)/2;
    dispatch_apply(6,dispatch_get_global_queue(QOS_CLASS_UTILITY,0),^(size_t j){
     for(size_t y=H*j/6;y<H*(j+1)/6;y++){
       u16 *p=buf+y*W*3;
       halfpixel* q=dst+y*step;
       for(int x=0;x<W;++x){
          q[0]=float(p[0])*(1.f/65535.f);q[1]=float(p[1])*(1.f/65535.f);
          q[2]=float(p[2])*(1.f/65535.f);q[3]=1.f;
          p+=3;q+=4;
       }
     }
    });
    CVPixelBufferUnlockBaseAddress(b,0);
 }
 void emit(u16* buf,int serial,float src){
    CVPixelBufferLockBaseAddress(b,kCVPixelBufferLock_ReadOnly);
    auto *dst=(halfpixel*)CVPixelBufferGetBaseAddress(b);
    size_t step=CVPixelBufferGetBytesPerRow(b)/2;
    dispatch_apply(6,dispatch_get_global_queue(QOS_CLASS_UTILITY,0),^(size_t j){
     for(size_t y=H*j/6;y<H*(j+1)/6;y++){
       u16 *p=buf+y*W*3;halfpixel* q=dst+y*step;
       for(int x=0;x<W;++x){
          for(int ch=0;ch<3;ch++)p[ch]=min(65535.f,max(0.f,float(q[ch])*65535.f+.5f));
          p+=3;q+=4;
       }
     }
    });
    CVPixelBufferUnlockBaseAddress(b,kCVPixelBufferLock_ReadOnly);
    size_t sz=3UL*W*H;
    if(fwrite(buf,2,sz,stdout)!=sz)exit(7);
 }
};
int main(int argc,const char** argv){@autoreleasepool{
 if(argc<6)return 2;
 W=atoi(argv[1]);H=atoi(argv[2]);
 int lo=atoi(argv[3]),hi=atoi(argv[4]);
 ifstream input(argv[5]);
 vector<double> map; double d;
 while(input>>d)map.push_back(d);
 if(!map.size()||!is_sorted(map.begin(),map.end())||map.front()<lo-1.e-5||map.back()>hi+1.e-5){fprintf(stderr,"Bad timecodes\n");return 4;}
 auto t0=Clock::now();
 CFG *conf=[[CFG alloc] initWithFrameWidth:W frameHeight:H usePrecomputedFlow:NO qualityPrioritization:VTFrameRateConversionConfigurationQualityPrioritizationQuality revision:[VTFrameRateConversionConfiguration defaultRevision]];
 auto engine=[[VTFrameProcessor alloc] init];NSError *e=nil;
 if(!conf||![engine startSessionWithConfiguration:conf error:&e]){NSLog(@"Session failed: %@",e);return 5;}
 Slot src[2],target[8];src[0].make();src[1].make();
 vector<u16> buf(3ul*W*H);
 size_t pos=0;int last=-100,flow=0;
 src[0].read(buf.data(),lo);
 double vtm=0.;
 for(int a=lo;a<=hi;a++){@autoreleasepool{
    int p=(a-lo)&1;
    auto &prev=src[p],&next=src[p^1];
    if(a<hi)next.read(buf.data(),a+1);
    while(pos<map.size()&&map[pos]-a<.00001){prev.emit(buf.data(),pos,a);pos++;}
    if(a==hi)break;
    size_t start=pos;
    while(pos<map.size()&&map[pos]<a+.99999)pos++;
    if(start<pos){
       int s0=(a-lo)*1000;
       auto *A=prev.wrap(s0),*B=next.wrap(s0+1000);
       NSMutableArray *frames=[NSMutableArray array],*phase=[NSMutableArray array];
       for(size_t i=start;i<pos;i++){
          float v=map[i]-a;
          auto &dst=target[i-start];
          if(!dst.b)dst.make();
          [frames addObject:dst.wrap(s0+clamp((int)round(1000.f*v),1,999))];
          [phase addObject:@(v)];
       }
       Mode mode=(last==a-1)?VTFrameRateConversionParametersSubmissionModeSequential:VTFrameRateConversionParametersSubmissionModeRandom;
       auto par=[[PAR alloc] initWithSourceFrame:A nextFrame:B opticalFlow:nil interpolationPhase:phase submissionMode:mode destinationFrames:frames];
       auto now=Clock::now();e=nil;
       if(!par||![engine processWithParameters:par error:&e]){NSLog(@"Frames %d <-> %d conversion %@ phase %@",a,a+1,e,phase);return 6;}
       vtm+=age(now);
       last=a;flow+=pos-start;
       for(size_t i=start;i<pos;i++)target[i-start].emit(buf.data(),i,map[i]);
    }
    if(a==lo||(a-lo)%12==11)fprintf(stderr,"Frame %d in %d out %zu flow %d %.3fs work %.3fs VT\n",a,a-lo+1,pos,flow,age(t0),vtm);
 }}
 [engine endSession];
 fprintf(stderr,"Done %d to %d, %zu pictures, %d in-betweens, %.3f sec elapsed, %.3f sec VT\n",lo,hi,pos,flow,age(t0),vtm);
 if(pos!=map.size())return 7;
 return 0;
}}

