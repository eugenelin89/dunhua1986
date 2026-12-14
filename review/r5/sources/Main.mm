#include <algorithm>
#import <Cocoa/Cocoa.h>
#import <MetalKit/MetalKit.h>
#import <AVFoundation/AVFoundation.h>
#import <simd/simd.h>
#include <vector>
#include <string>
#include <fstream>
#include <chrono>
#include <cmath>
#include <unistd.h>
using namespace simd;
using namespace std;
using Tex=id<MTLTexture>;
using Cmd=id<MTLCommandBuffer>;
using Pipe=id<MTLRenderPipelineState>;
using Mat=simd_float4x4;
struct Frame {Mat view,sun; float4 eye,right,up,front;};
struct Cam {float3 p,t;float fov;};
static vector<Cam> route;
static void check(bool q,NSString *s){if(!q){NSLog(@"%@",s);exit(1);}}
static NSData *data(NSString *p){NSData *a=[NSData dataWithContentsOfFile:p];check(a!=nil,p);return a;}
static double start=CFAbsoluteTimeGetCurrent();
static void logtime(const char *s){printf("%6.2fs %s\n",CFAbsoluteTimeGetCurrent()-start,s);fflush(stdout);}
static Mat rows(float4 a,float4 b,float4 c,float4 d){return transpose(Mat{a,b,c,d});}
static float4 axis(float3 u,float3 p){return float4{u.x,u.y,u.z,-dot(u,p)};}
static float3 focusPoint={90,76,8};
static float sunExtent=505;
static Mat lightMatrix(float3 L) {
    float3 center=focusPoint,right=normalize(cross(L,float3{0,0,1})),up=normalize(cross(right,L));
    float dist=719;
    return rows(axis(right/sunExtent,center),axis(up/sunExtent,center),axis(-L/(2*dist),center+L*dist),float4{0,0,0,1});
}
static const float3 sunlight=normalize(float3{-.87,.187,.494});
static Frame view(Cam a,int w,int h,float ix,bool reflect){
    float3 f=normalize(a.t-a.p),r=normalize(cross(f,float3{0,0,1})),u=cross(r,f);
    if(reflect){a.p.z*=-1;r.z*=-1;u.z*=-1;f.z*=-1;}
    float s=tanf(a.fov*M_PI/360), sy=s*h/w;
    float4 fw=axis(f,a.p);
    Mat m=rows(axis(r/s,a.p),axis(u/sy,a.p),fw*1.00004f-float4{0,0,0,.075},fw);
    return {m,lightMatrix(sunlight),{a.p.x,a.p.y,a.p.z,s},{r.x,r.y,r.z,1.f/w},{u.x*sy,u.y*sy,u.z*sy,1.f/h},{f.x,f.y,f.z,reflect?-2-ix:ix}};
}
struct Engine{
    int w,h; id<MTLDevice> d; id<MTLCommandQueue> q; id<MTLLibrary> lib;
    Tex depth,color,mir,mird,sun,field,maps,letters,skyMap,output;
    id<MTLBuffer> vb;NSUInteger vc;
    Pipe shadow,sky,scene,post;id<MTLDepthStencilState> ds;
    Tex tex(MTLPixelFormat fmt,int x,int y,bool sampleOnly=false){
        auto t=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:fmt width:x height:y mipmapped:sampleOnly];
        t.usage=sampleOnly?MTLTextureUsageShaderRead:(MTLTextureUsageShaderRead|MTLTextureUsageRenderTarget);
        t.storageMode=sampleOnly?MTLStorageModeShared:MTLStorageModePrivate;
        return [d newTextureWithDescriptor:t];
    }
    Tex image(NSString *file,int x,int y){
        Tex t=tex(MTLPixelFormatRGBA8Unorm,x,y,true);
        @autoreleasepool{
            NSData *a=data(file);check(a.length==x*y*4,file);
            [t replaceRegion:MTLRegionMake2D(0,0,x,y) mipmapLevel:0 withBytes:a.bytes bytesPerRow:4*x];
            auto cmd=[q commandBuffer];auto bl=[cmd blitCommandEncoder];[bl generateMipmapsForTexture:t];[bl endEncoding];[cmd commit];
        }
        return t;
    }
    Pipe make(NSString* vert,NSString* frag,MTLPixelFormat fmt,bool dep){
        auto p=[MTLRenderPipelineDescriptor new];
        p.vertexFunction=[lib newFunctionWithName:vert];if(frag)p.fragmentFunction=[lib newFunctionWithName:frag];
        p.colorAttachments[0].pixelFormat=fmt;
        if(fmt==MTLPixelFormatBGRA8Unorm){
            auto a=p.colorAttachments[0];a.blendingEnabled=YES;
            a.sourceRGBBlendFactor=MTLBlendFactorBlendColor;
            a.destinationRGBBlendFactor=MTLBlendFactorOneMinusBlendColor;
        }
        if(dep)p.depthAttachmentPixelFormat=MTLPixelFormatDepth32Float;
        NSError *err=nil; auto result=[d newRenderPipelineStateWithDescriptor:p error:&err];
        check(result!=nil,err.description);return result;
    }
    void depthPass(Cmd cmd,Tex dest,Mat m){
        auto p=[MTLRenderPassDescriptor renderPassDescriptor];auto z=p.depthAttachment;
        z.texture=dest;z.loadAction=MTLLoadActionClear;z.storeAction=MTLStoreActionStore;z.clearDepth=1;
        auto e=[cmd renderCommandEncoderWithDescriptor:p];
        [e setRenderPipelineState:shadow];[e setDepthStencilState:ds];
        [e setVertexBuffer:vb offset:0 atIndex:0];[e setVertexBytes:&m length:sizeof(m) atIndex:1];
        [e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:vc];[e endEncoding];
    }
    id<MTLAccelerationStructure> accel;
    void traceSetup(){
        if(!d.supportsRaytracing)return;
        auto geom=[MTLAccelerationStructureTriangleGeometryDescriptor descriptor];
        geom.vertexBuffer=vb;geom.vertexStride=36;geom.vertexFormat=MTLAttributeFormatFloat3;geom.triangleCount=vc/3;geom.opaque=YES;
        auto desc=[MTLPrimitiveAccelerationStructureDescriptor descriptor];
        desc.geometryDescriptors=@[geom];
        auto sizes=[d accelerationStructureSizesWithDescriptor:desc];
        accel=[d newAccelerationStructureWithSize:sizes.accelerationStructureSize];
        auto scratch=[d newBufferWithLength:sizes.buildScratchBufferSize options:MTLResourceStorageModePrivate];
        auto cmd=[q commandBuffer];auto enc=[cmd accelerationStructureCommandEncoder];
        [enc buildAccelerationStructure:accel descriptor:desc scratchBuffer:scratch scratchBufferOffset:0];
        [enc endEncoding];[cmd commit];[cmd waitUntilCompleted];check(!cmd.error,cmd.error.description);logtime("reflection geometry");
    }
    void bake(){
        NSError* err=nil;auto bake=[d newComputePipelineStateWithFunction:[lib newFunctionWithName:@"skyBake"] error:&err];check(bake!=nil,err.description);
        Tex temp=tex(MTLPixelFormatDepth32Float,4096,4096);
        int N=24;
        for(int i=0;i<N;i++)@autoreleasepool{
            float z=(i+.5)/N,phi=i*2.39996,r=sqrtf(1-z*z);
            float3 dir={r*cosf(phi),r*sinf(phi),z};
            Frame f={};f.view=lightMatrix(dir);f.front={dir.x,dir.y,dir.z,0};f.right={float(i),1.f/N,0,0};
            auto cmd=[q commandBuffer];depthPass(cmd,temp,f.view);
            auto e=[cmd computeCommandEncoder];[e setComputePipelineState:bake];
            [e setTexture:field atIndex:0];[e setTexture:temp atIndex:1];[e setBytes:&f length:sizeof(f) atIndex:0];
            [e dispatchThreads:MTLSizeMake(field.width,field.height,field.depth) threadsPerThreadgroup:MTLSizeMake(8,8,2)];
            [e endEncoding];[cmd commit];if(i%6==5)[cmd waitUntilCompleted];
        }
        auto c=[q commandBuffer];depthPass(c,sun,lightMatrix(sunlight));[c commit];[c waitUntilCompleted];check(!c.error,c.error.description);logtime("skylight and sunlight");
    }
    struct Block{int start,count;float3 lo,hi;};
    vector<Block> bins;
    void init(int W,int H,bool quick){
        w=W;h=H;d=MTLCreateSystemDefaultDevice();check(d!=nil,@"Metal device unavailable");
        q=[d newCommandQueue];NSError *err=nil;
        NSString *shader=[NSString stringWithContentsOfFile:@"src/street.metal" encoding:NSUTF8StringEncoding error:&err];
        MTLCompileOptions *opts=[MTLCompileOptions new];opts.preprocessorMacros=@{@"RAYS":@(d.supportsRaytracing?1:0)};
        lib=[d newLibraryWithSource:shader options:opts error:&err];check(lib!=nil,err.description);if(!w)return;
        shadow=make(@"depthV",nil,MTLPixelFormatInvalid,true);
        sky=make(@"screen",@"clouds",MTLPixelFormatRGBA16Float,true);
        scene=make(@"sceneV",@"shade",MTLPixelFormatRGBA16Float,true);
        post=make(@"screen",@"finish",MTLPixelFormatBGRA8Unorm,false);
        auto state=[MTLDepthStencilDescriptor new];state.depthCompareFunction=MTLCompareFunctionLess;state.depthWriteEnabled=YES;ds=[d newDepthStencilStateWithDescriptor:state];
        @autoreleasepool{
            NSData *bytes=data(@"build/geometry.bin");vc=bytes.length/36;
            vb=[d newBufferWithBytes:bytes.bytes length:bytes.length options:MTLResourceStorageModeShared];
        }
        ifstream binFile("build/bins.txt");Block b;
        float ax,ay,az,bx,by,bz;
        while(binFile>>b.start>>b.count>>ax>>ay>>az>>bx>>by>>bz){b.lo={ax,ay,az};b.hi={bx,by,bz};bins.push_back(b);}
        check(!bins.empty(),@"spatial index");
        check(vb!=nil,@"scene buffer failed");printf("%lu triangles\n",vc/3);
        skyMap=image(@"build/sky.bin",2048,1024);
        letters=image(@"build/letters.bin",4096,8192);maps=image(@"build/maps.bin",2048,2048);
        auto t=[MTLTextureDescriptor new]; t.textureType=MTLTextureType3D;
        t.width=952;t.height=864;t.depth=56;t.pixelFormat=MTLPixelFormatRGBA16Float;t.storageMode=MTLStorageModePrivate;t.usage=MTLTextureUsageShaderRead|MTLTextureUsageShaderWrite;
        field=[d newTextureWithDescriptor:t];check(field!=nil,@"field failed");
        int S=quick?4096:8192;
        sun=tex(MTLPixelFormatDepth32Float,S,S);depth=tex(MTLPixelFormatDepth32Float,w,h);
        color=tex(MTLPixelFormatRGBA16Float,w,h);mir=tex(MTLPixelFormatRGBA16Float,w/3,h/3);mird=tex(MTLPixelFormatDepth32Float,w/3,h/3);
        auto o=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:MTLPixelFormatBGRA8Unorm width:w height:h mipmapped:NO];o.usage=MTLTextureUsageRenderTarget|MTLTextureUsageShaderRead;o.storageMode=MTLStorageModeShared;
        output=[d newTextureWithDescriptor:o];logtime("buffers");traceSetup();bake();
    }
    void pass(Cmd cmd,Tex c,Tex z,Frame &f,bool reflect){
        auto p=[MTLRenderPassDescriptor renderPassDescriptor];auto a=p.colorAttachments[0];a.texture=c;a.loadAction=MTLLoadActionDontCare;a.storeAction=MTLStoreActionStore;
        p.depthAttachment.texture=z;p.depthAttachment.loadAction=MTLLoadActionClear;p.depthAttachment.clearDepth=1;p.depthAttachment.storeAction=reflect?MTLStoreActionDontCare:MTLStoreActionStore;
        auto e=[cmd renderCommandEncoderWithDescriptor:p];[e setRenderPipelineState:sky];[e setFragmentTexture:skyMap atIndex:5];[e setFragmentBytes:&f length:sizeof(f) atIndex:1];
        [e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];
        [e setRenderPipelineState:scene];[e setVertexBuffer:vb offset:0 atIndex:0];[e setVertexBytes:&f length:sizeof(f) atIndex:1];[e setDepthStencilState:ds];
        if(accel){[e setFragmentAccelerationStructure:accel atBufferIndex:2];[e setFragmentBuffer:vb offset:0 atIndex:3];}
        [e setFragmentTexture:sun atIndex:0];[e setFragmentTexture:field atIndex:1];[e setFragmentTexture:maps atIndex:2];[e setFragmentTexture:letters atIndex:3];[e setFragmentTexture:reflect?maps:mir atIndex:4];
        auto mt=transpose(f.view);
        float4 planes[5]={mt.columns[3]+mt.columns[0],mt.columns[3]-mt.columns[0],mt.columns[3]+mt.columns[1],mt.columns[3]-mt.columns[1],mt.columns[2]};
        int start=0,count=0;
        for(const auto &b:bins){
            float3 mid=(b.hi+b.lo)*.5f, halfSpan=(b.hi-b.lo)*.5f;
            bool seen=true;
            for(auto p:planes) if(dot(p.xyz,mid)+p.w+dot(simd_abs(p.xyz),halfSpan)<0){seen=false;break;}
            if(!seen)continue;
            if(count&&start+count!=b.start){[e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:start vertexCount:count];count=0;}
            if(count==0)start=b.start;
            count+=b.count;
        }
        if(count)[e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:start vertexCount:count];
        [e endEncoding];
    }
    Cmd render(Cam center,float ix,Tex dest,bool sampled=false){
        auto cmd=[q commandBuffer];
        float targetExtent=center.p.z>50?342.f:109.f;
        if(sunExtent!=targetExtent || (targetExtent<200 && distance(center.p,focusPoint)>48)){
            focusPoint=center.p;sunExtent=targetExtent;
            if(sunExtent>200)focusPoint={-10,105,20};
            depthPass(cmd,sun,lightMatrix(sunlight));
        }
        int passes=sampled?4:1;
        const float2 jitter[4]={{-.125f,-.375f},{.375f,-.125f},{-.375f,.125f},{.125f,.375f}};
        for(int passIndex=0;passIndex<passes;passIndex++){
        Cam a=center;
        if(sampled){
            float off=(passIndex-1.5f)*.098f;
            int next=int(ix)+(off<0?-1:1);
            if(next>=0 && next<route.size() && distance(route[next].p,center.p)<.6f && dot(normalize(route[next].t-route[next].p),normalize(center.t-center.p))>.97f){
                a.p=center.p+(route[next].p-center.p)*fabsf(off);a.t=center.t+(route[next].t-center.t)*fabsf(off);
            }
        }
        Frame m=view(a,w/3,h/3,ix,true),f=view(a,w,h,ix,false);
        if(sampled){
            float2 shift=jitter[passIndex];
            float focus=length(a.t-a.p);
            float2 offset=focus<9.f ? float2{shift.y,-shift.x}*.007f:float2{0,0};
            float3 aperture=f.right.xyz*offset.x+normalize(f.up.xyz)*offset.y;
            Cam lens=a;lens.p+=aperture;
            f=view(lens,w,h,ix,false);m=view(lens,w/3,h/3,ix,true);
            for(int i=0;i<4;i++){
                f.view.columns[i].x+=shift.x*2.f/w*f.view.columns[i].w;
                f.view.columns[i].y-=shift.y*2.f/h*f.view.columns[i].w;
            }
        }
        pass(cmd,mir,mird,m,true);pass(cmd,color,depth,f,false);
        auto p=[MTLRenderPassDescriptor renderPassDescriptor];auto b=p.colorAttachments[0];b.texture=dest;b.loadAction=passIndex?MTLLoadActionLoad:MTLLoadActionDontCare;b.storeAction=MTLStoreActionStore;
        auto e=[cmd renderCommandEncoderWithDescriptor:p];[e setRenderPipelineState:post];float wgt=1.f/(passIndex+1);
        [e setBlendColorRed:wgt green:wgt blue:wgt alpha:1.f];[e setFragmentTexture:color atIndex:0];[e setFragmentTexture:depth atIndex:1];[e setFragmentBytes:&f length:sizeof(f) atIndex:1];
        [e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];[e endEncoding];}
        return cmd;
    }
    void still(int frame,NSString *file){
        auto cmd=render(route.at(frame),frame,output,true);[cmd commit];[cmd waitUntilCompleted];check(!cmd.error,cmd.error.description);
        NSBitmapImageRep *rep=[[NSBitmapImageRep alloc] initWithBitmapDataPlanes:nil pixelsWide:w pixelsHigh:h bitsPerSample:8 samplesPerPixel:4 hasAlpha:YES isPlanar:NO colorSpaceName:NSDeviceRGBColorSpace bytesPerRow:w*4 bitsPerPixel:32];
        unsigned char *ptr=rep.bitmapData;[output getBytes:ptr bytesPerRow:w*4 fromRegion:MTLRegionMake2D(0,0,w,h) mipmapLevel:0];
        for(int i=0;i<w*h;i++)std::swap(ptr[i*4],ptr[i*4+2]);
        check([[rep representationUsingType:NSBitmapImageFileTypePNG properties:@{}] writeToFile:file atomically:YES],file);
        logtime(file.UTF8String);
    }
};
#include "Movie.inc"
#include "Walk.inc"
int main(int argc,char **argv){@autoreleasepool{
    bool app=[[NSBundle mainBundle].bundlePath hasSuffix:@".app"];
    if(app){NSString* base=[NSBundle mainBundle].resourcePath;chdir(base.fileSystemRepresentation);}
    ifstream in("build/path.txt");Cam a;
    float x,y,z,X,Y,Z,fov;while(in>>x>>y>>z>>X>>Y>>Z>>fov)route.push_back(Cam{float3{x,y,z},float3{X,Y,Z},fov});
    string mode=(app||argc<2)?"walk":argv[1];Engine engine;
    if(argc==2 && string(argv[1])=="--selftest")mode="selftest";
    if(mode=="check"){engine.init(0,0,true);return 0;}
    check(route.size()==1440,@"bad camera file");
    if(mode=="walk"||mode=="selftest"){walk(engine,mode=="selftest");return 0;}
    if(mode=="movie"){engine.init(3840,2160,false);movie(engine,@(argv[2]),argc>3?atoi(argv[3]):1440);return 0;}
    int width=atoi(argv[2]);engine.init(width,width*9/16,width<1920);
    for(int i=4;i<argc;i++)@autoreleasepool{int frame=atoi(argv[i]);engine.still(frame,[NSString stringWithFormat:@"%s/%04d.png",argv[3],frame]);}
    return 0;
}}
