static void movie(Engine &r,NSString *file,int last) {
    NSError *err=nil;NSURL *url=[NSURL fileURLWithPath:file];
    AVAssetWriter *writer=[[AVAssetWriter alloc] initWithURL:url fileType:AVFileTypeMPEG4 error:&err];
    check(writer!=nil,err.description);
    NSDictionary *props=@{AVVideoAverageBitRateKey:@56000000,AVVideoExpectedSourceFrameRateKey:@24,AVVideoMaxKeyFrameIntervalKey:@48,AVVideoAllowFrameReorderingKey:@NO};
    NSDictionary *spec=@{AVVideoCodecKey:AVVideoCodecTypeHEVC, AVVideoWidthKey:@(r.w),AVVideoHeightKey:@(r.h),AVVideoCompressionPropertiesKey:props,AVVideoColorPropertiesKey:@{AVVideoColorPrimariesKey:AVVideoColorPrimaries_ITU_R_709_2,AVVideoTransferFunctionKey:AVVideoTransferFunction_ITU_R_709_2,AVVideoYCbCrMatrixKey:AVVideoYCbCrMatrix_ITU_R_709_2}};
    auto input=[AVAssetWriterInput assetWriterInputWithMediaType:AVMediaTypeVideo outputSettings:spec];
    input.expectsMediaDataInRealTime=NO;input.mediaTimeScale=24000;
    auto adaptor=[AVAssetWriterInputPixelBufferAdaptor assetWriterInputPixelBufferAdaptorWithAssetWriterInput:input sourcePixelBufferAttributes:@{(id)kCVPixelBufferPixelFormatTypeKey:@(kCVPixelFormatType_32BGRA),(id)kCVPixelBufferWidthKey:@(r.w),(id)kCVPixelBufferHeightKey:@(r.h),(id)kCVPixelBufferMetalCompatibilityKey:@YES,(id)kCVPixelBufferIOSurfacePropertiesKey:@{}}];
    [writer addInput:input];writer.shouldOptimizeForNetworkUse=YES;
    check([writer startWriting],writer.error.description);[writer startSessionAtSourceTime:kCMTimeZero];
    CVMetalTextureCacheRef cache;check(CVMetalTextureCacheCreate(NULL,NULL,r.d,NULL,&cache)==kCVReturnSuccess,@"metal cache");
    for(int i=0;i<last;i++)@autoreleasepool{
        while(!input.readyForMoreMediaData){check(writer.status==AVAssetWriterStatusWriting,writer.error.description);usleep(1000);}
        CVPixelBufferRef pix=NULL;CVMetalTextureRef ref=NULL;
        check(CVPixelBufferPoolCreatePixelBuffer(NULL,adaptor.pixelBufferPool,&pix)==0,@"pixel buffer");
        check(CVMetalTextureCacheCreateTextureFromImage(NULL,cache,pix,NULL,MTLPixelFormatBGRA8Unorm,r.w,r.h,0,&ref)==0,@"surface");
        auto cmd=r.render(route.at(i),i,CVMetalTextureGetTexture(ref),true);[cmd commit];[cmd waitUntilCompleted];check(!cmd.error,cmd.error.description);
        check([adaptor appendPixelBuffer:pix withPresentationTime:CMTimeMake(i,24)],writer.error.description);
        CFRelease(ref);CVPixelBufferRelease(pix);
        if((i+1)%48==0||i==last-1)logtime([[NSString stringWithFormat:@"encoded %d/%d",i+1,last] UTF8String]);
    }
    [writer endSessionAtSourceTime:CMTimeMake(last,24)];[input markAsFinished];
    auto done=dispatch_semaphore_create(0);
    [writer finishWritingWithCompletionHandler:^{dispatch_semaphore_signal(done);}];
    dispatch_semaphore_wait(done,DISPATCH_TIME_FOREVER);CFRelease(cache);
    check(writer.status==AVAssetWriterStatusCompleted,writer.error.description);logtime("movie closed");
}
