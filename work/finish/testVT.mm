#include <Foundation/Foundation.h>
#include <VideoToolbox/VideoToolbox.h>
#include <cstdio>
#include <initializer_list>
int main(){ @autoreleasepool {
 for(int w: {1440,3840}){
 auto c=[[VTFrameRateConversionConfiguration alloc] initWithFrameWidth:w frameHeight:w*9/16 usePrecomputedFlow:NO qualityPrioritization:VTFrameRateConversionConfigurationQualityPrioritizationQuality revision:VTFrameRateConversionConfiguration.defaultRevision];
 NSLog(@"Support %d config %@ %@",VTFrameRateConversionConfiguration.supported,c.sourcePixelBufferAttributes,c.destinationPixelBufferAttributes);
 for(NSNumber *n in c.frameSupportedPixelFormats){ unsigned f=__builtin_bswap32([n unsignedIntValue]);fprintf(stderr,"fourcc %.4s\n",(char*)&f);}
 }
}}
