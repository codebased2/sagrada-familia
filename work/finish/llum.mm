// Digital finishing for the film. All math is at the actual shutter centre. One
// 16-bit RGB stream in and out. No H.26x intermediate between the effects.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <cstdio>
#include <cstring>
#include <cstdint>
static id<MTLDevice> gpu;
static id<MTLCommandQueue> queueA;
static id<MTLTexture> base,stage,lo1,lo2,depth,sky[2],lut,caption;
static id<MTLComputePipelineState> passes[5];
static id<MTLBuffer> inBuff,outBuff;
static int w,h;
static const int plan[5]={1,1,4,4,1};
static const char *names[5]={"first","negative","local","soften","printFilm"};
static id<MTLTexture> make(int x,int y,MTLPixelFormat fmt=MTLPixelFormatRGBA16Float){
 auto desc=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:fmt width:x height:y mipmapped:NO];
 desc.usage=MTLTextureUsageShaderRead|MTLTextureUsageShaderWrite;
 desc.storageMode=MTLStorageModeShared;
 return [gpu newTextureWithDescriptor:desc];
}
extern "C" int create(int W,int H,const char *kernel,const void *agx){
 @autoreleasepool{
 w=W;h=H;
 gpu=MTLCreateSystemDefaultDevice();queueA=[gpu newCommandQueue];
 if(!gpu||!queueA)return -1;
 NSError *err=nil;
 auto str=[NSString stringWithContentsOfFile:[NSString stringWithUTF8String:kernel] encoding:NSUTF8StringEncoding error:&err];
 if(!str){NSLog(@"%@",err);return -2;}
 auto lib=[gpu newLibraryWithSource:str options:nil error:&err];
 if(!lib){NSLog(@"%@",err);return -3;}
 for(int k=0;k<5;k++){
   auto fn=[lib newFunctionWithName:[NSString stringWithUTF8String:names[k]]];
   if(!fn)return -4;
   passes[k]=[gpu newComputePipelineStateWithFunction:fn error:&err];
   if(!passes[k]){NSLog(@"%@",err);return -5;}
 }
 inBuff=[gpu newBufferWithLength:w*h*6 options:MTLResourceStorageModeShared|MTLResourceCPUCacheModeWriteCombined];
 outBuff=[gpu newBufferWithLength:w*h*6 options:MTLResourceStorageModeShared];
 base=make(w,h);stage=make(w,h);lo1=make((w+3)/4,(h+3)/4);lo2=make((w+3)/4,(h+3)/4);
 depth=make(2880,1620,MTLPixelFormatR16Float);
 caption=make(w,h,MTLPixelFormatRGBA8Unorm);
 for(int j=0;j<2;j++)sky[j]=make(1,1);
 MTLTextureDescriptor *desc=[[MTLTextureDescriptor alloc] init];
 desc.textureType=MTLTextureType3D;
 desc.pixelFormat=MTLPixelFormatRGBA16Float;
 desc.width=65;desc.height=65;desc.depth=65;
 desc.storageMode=MTLStorageModeShared;desc.usage=MTLTextureUsageShaderRead;
 lut=[gpu newTextureWithDescriptor:desc];
 [lut replaceRegion:MTLRegionMake3D(0,0,0,65,65,65) mipmapLevel:0 slice:0 withBytes:agx bytesPerRow:65*8 bytesPerImage:65*65*8];
 if(!inBuff||!outBuff||!depth||!caption||!base||!stage||!lut)return -7;
 return 0;
 }}
extern "C" int skyDome(int slot,int width,int height,const void *data){
 @autoreleasepool{
 if(slot<0||slot>1)return -1;
 if([sky[slot] width]!=width||[sky[slot] height]!=height)sky[slot]=make(width,height);
 [sky[slot] replaceRegion:MTLRegionMake2D(0,0,width,height) mipmapLevel:0 withBytes:data bytesPerRow:width*8];
 return sky[slot]?0:-2;
 }}
extern "C" void setTitle(const void *data){
 @autoreleasepool{
 [caption replaceRegion:MTLRegionMake2D(0,0,w,h) mipmapLevel:0 withBytes:data bytesPerRow:w*4];
 }}
extern "C" void* raw(void){return [inBuff contents];}
extern "C" void* printPtr(void){return [outBuff contents];}
extern "C" int expose(const void* source,const void *z,const void *param,void* dest){
 @autoreleasepool{
 if(source)memcpy([inBuff contents],source,w*h*6);
 if(z)[depth replaceRegion:MTLRegionMake2D(0,0,2880,1620) mipmapLevel:0 withBytes:z bytesPerRow:2880*2];
 auto cmd=[queueA commandBuffer];
 for(int k=0;k<5;k++){
   auto enc=[cmd computeCommandEncoder];
   [enc setComputePipelineState:passes[k]];
   int t=k==0?0:(k==1?1:(k==2?2:3));
   [enc setTexture:base atIndex:0];
   [enc setTexture:stage atIndex:1];
   [enc setTexture:lo1 atIndex:2];
   [enc setTexture:lo2 atIndex:3];
   [enc setTexture:depth atIndex:4];
   [enc setTexture:sky[0] atIndex:5];
   [enc setTexture:sky[1] atIndex:6];
   [enc setTexture:lut atIndex:7];
   [enc setTexture:caption atIndex:8];
   [enc setBytes:param length:16*20 atIndex:0];
   [enc setBuffer:inBuff offset:0 atIndex:1];
   [enc setBuffer:outBuff offset:0 atIndex:2];
   int q=plan[k];int width=(w+q-1)/q,height=(h+q-1)/q;
   [enc dispatchThreads:MTLSizeMake(width,height,1) threadsPerThreadgroup:MTLSizeMake(16,8,1)];
   [enc endEncoding];
 }
 [cmd commit];[cmd waitUntilCompleted];
 if(cmd.status!=MTLCommandBufferStatusCompleted){NSLog(@"command %@",cmd.error);return -1;}
 if(dest)memcpy(dest,[outBuff contents],w*h*6);
 return 0;
 }}

