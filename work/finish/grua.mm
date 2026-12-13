// An offscreen depth and holdout renderer. Geometry, visibility and matrices
// are evaluated by Blender at the same shutter centre as Cycles.
#import <Foundation/Foundation.h>
#import <Metal/Metal.h>
#include <cstdio>
#include <cstring>
#include <vector>
#include <simd/simd.h>
using namespace std;
static id<MTLDevice> gpu;
static id<MTLCommandQueue> queueA;
static id<MTLRenderPipelineState> pipeline;
static id<MTLTexture> film;
static id<MTLTexture> zbuff;
static id<MTLCommandBuffer> cmd;
static id<MTLRenderCommandEncoder> enc;
static id<MTLDepthStencilState> test;
static MTLRenderPassDescriptor* panel;
static int w,h;
struct Item{id<MTLBuffer> pts,idx;int count;};
static vector<Item> objects;
static const char* shader=R"METAL(
#include <metal_stdlib>
using namespace metal;
struct Path{float4 clip [[position]];float dist;};
vertex Path world(uint point [[vertex_id]],
                  const device packed_float3* model [[buffer(0)]],
                  constant float4x4 &mvp [[buffer(1)]]){
 float4 q=mvp*float4(float3(model[point]),1.f);
 float z=q.w;
 // NDC z as reversed infinite projection for long telephoto paths.
 q.z=.0625f;
 return {q,z};
}
fragment half rangeP(Path ray [[stage_in]]){return half(min(48000.f,ray.dist));}
)METAL";
extern "C" int initialise(int W,int H){@autoreleasepool{
 w=W;h=H;
 gpu=MTLCreateSystemDefaultDevice();queueA=[gpu newCommandQueue];
 NSError *e=nil;auto lib=[gpu newLibraryWithSource:[NSString stringWithUTF8String:shader] options:nil error:&e];
 if(!lib){NSLog(@"%@",e);return -1;}
 auto pipe=[[MTLRenderPipelineDescriptor alloc] init];
 pipe.vertexFunction=[lib newFunctionWithName:@"world"];
 pipe.fragmentFunction=[lib newFunctionWithName:@"rangeP"];
 pipe.colorAttachments[0].pixelFormat=MTLPixelFormatR16Float;
 pipe.depthAttachmentPixelFormat=MTLPixelFormatDepth32Float;
 pipeline=[gpu newRenderPipelineStateWithDescriptor:pipe error:&e];
 if(!pipeline){NSLog(@"%@",e);return -2;}
 auto depth=[[MTLDepthStencilDescriptor alloc] init];
 depth.depthCompareFunction=MTLCompareFunctionGreater;depth.depthWriteEnabled=YES;
 test=[gpu newDepthStencilStateWithDescriptor:depth];
 auto desc=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatR16Float width:W height:H mipmapped:NO];
 desc.usage=MTLTextureUsageRenderTarget;desc.storageMode=MTLStorageModeShared;
 film=[gpu newTextureWithDescriptor:desc];desc.pixelFormat=MTLPixelFormatDepth32Float;
 desc.storageMode=MTLStorageModeMemoryless;
 zbuff=[gpu newTextureWithDescriptor:desc];
 panel=[MTLRenderPassDescriptor renderPassDescriptor];
 panel.colorAttachments[0].loadAction=MTLLoadActionClear;
 panel.colorAttachments[0].clearColor=MTLClearColorMake(65504.,0.,0.,1.);
 panel.colorAttachments[0].texture=film;panel.colorAttachments[0].storeAction=MTLStoreActionStore;
 panel.depthAttachment.texture=zbuff;panel.depthAttachment.clearDepth=0.;
 panel.depthAttachment.loadAction=MTLLoadActionClear;
 panel.depthAttachment.storeAction=MTLStoreActionDontCare;
 return (zbuff&&test&&pipeline)?1:-3;
}}
extern "C" void beginScene(){@autoreleasepool{
 cmd=[queueA commandBuffer];enc=[cmd renderCommandEncoderWithDescriptor:panel];
 [enc setRenderPipelineState:pipeline];[enc setDepthStencilState:test];[enc setCullMode:MTLCullModeNone];
}}
extern "C" int vertexData(int item,int n,float* points,int nf,unsigned int* face){@autoreleasepool{
 if(item<0){item=(int)objects.size();objects.emplace_back();}
 auto &g=objects.at(item);
 if(points){
  if(!g.pts||g.pts.length!=12ul*n)g.pts=[gpu newBufferWithLength:12ul*n options:MTLResourceStorageModeShared];
  memcpy(g.pts.contents,points,12ul*n);
 }
 if(face){g.idx=[gpu newBufferWithBytes:face length:12ul*nf options:MTLResourceStorageModeShared];g.count=nf*3;}
 return item;
}}
extern "C" void project(int item,float* mvp){
 auto &g=objects[item];
 [enc setVertexBuffer:g.pts offset:0 atIndex:0];[enc setVertexBytes:mvp length:64 atIndex:1];
 [enc drawIndexedPrimitives:MTLPrimitiveTypeTriangle indexCount:g.count indexType:MTLIndexTypeUInt32 indexBuffer:g.idx indexBufferOffset:0];
}
extern "C" int readDepth(void* dest){@autoreleasepool{
 [enc endEncoding];enc=nil;
 [cmd commit];[cmd waitUntilCompleted];
 if(cmd.status==MTLCommandBufferStatusError){NSLog(@"%@",cmd.error);return -1;}
 [film getBytes:dest bytesPerRow:2*w fromRegion:MTLRegionMake2D(0,0,w,h) mipmapLevel:0];
 cmd=nil;return (int)objects.size();
}}
extern "C" void shutdownGPU(){
 objects.clear();panel=nil;film=nil;zbuff=nil;cmd=nil;test=nil;pipeline=nil;queueA=nil;gpu=nil;
}

