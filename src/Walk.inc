// Vertical collision samples on a 10 cm lattice, generated directly from the scene.
static const int W=6200,H=7100;
static vector<unsigned char> cells;
static int cell(float x,float y){
    int u=int((x+180)*10),v=int((y+264)*10);
    return u<4||v<4||u>=W-4||v>=H-4?-1:v*W+u;
}
static float ground(float x,float y){int i=cell(x,y);return i<0?0:cells[i]*.01f;}
static bool onPath(float x,float y){
    int i=cell(x,y);if(i<0)return false;
    for(int dx=-1;dx<=1;dx++)for(int dy=-1;dy<=1;dy++)if(cells[i+dy*W+dx]==255)return false;
    return true;
}
static void navigation(Engine &r){
    cells.resize(W*H);
    const float *src=(const float*)r.vb.contents;
    for(int j=0;j<r.vc;j+=3){
        auto p=src+9*j;
        float a=p[2],b=p[11],c=p[20];
        float hi=std::max({a,b,c}),lo=std::min({a,b,c});
        if(hi<=.02||lo>=1.76f)continue;
        if(hi<.64f && hi-lo<.002f && p[5]>.9f){
            int x0=std::max(0,int(10*(180+std::min({p[0],p[9],p[18]})))),x1=std::min(W-1,int(10*(180+std::max({p[0],p[9],p[18]}))));
            int y0=std::max(0,int(10*(264+std::min({p[1],p[10],p[19]})))),y1=std::min(H-1,int(10*(264+std::max({p[1],p[10],p[19]}))));
            if(x1-x0<2 || y1-y0<2)continue;
            for(int y=y0;y<=y1;y++) for(int x=x0;x<=x1;x++){
                unsigned char &v=cells[y*W+x]; v=std::max(v,(unsigned char)roundf(hi*100));
            }
        }else if(hi>=.64f && lo<=1.76f){
            for(int k=0;k<3;k++){
                const float *a=p+9*k,*b=p+9*((k+1)%3);
                if(std::max(a[2],b[2])<.64||std::min(a[2],b[2])>1.76)continue;
                int n=1+int(17*std::max(fabs(a[0]-b[0]),fabs(a[1]-b[1])));
                for(int l=0;l<=n;l++){
                    float t=float(l)/n,z=a[2]+t*(b[2]-a[2]);
                    if(z<.64||z>1.76)continue;
                    int ix=cell(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1]));
                    if(ix>=0)cells[ix]=255;
                }
            }
        }
    }
}
@interface WalkView:MTKView<MTKViewDelegate>{
@public Engine *engine;Cam cam;float yaw,pitch;bool keys[256],fly,adult;double t0;int preset;
}
@end
@implementation WalkView
-(BOOL)acceptsFirstResponder{return YES;}
-(void)resetPose:(int)i{
    static int presets[]={72,216,309,588,696,840,984,1128,1240,1398};
    cam=route.at(presets[i]);float3 dir=normalize(cam.t-cam.p);yaw=atan2f(dir.x,dir.y);pitch=asinf(dir.z);fly=i==0;cam.fov=76;preset=i;
    [self updateTitle];
}
-(void)updateTitle{
    NSString *where=fly?@"自由視角   Q / E 降升":(adult?@"成人 1.65 m":@"學童 1.28 m");
    self.window.title=[NSString stringWithFormat:@"敦化  1986     ·     %@     ·     WASD 移動     拖曳轉向     1–9、0 換景     C 身高     F 飛行     R 復位",where];
}
-(void)keyDown:(NSEvent*)e {
    if(e.keyCode==53||((e.modifierFlags&NSEventModifierFlagCommand)&&e.keyCode==12)){[NSApp terminate:nil];return;}
    NSString *ch=e.charactersIgnoringModifiers.lowercaseString;
    if(!ch.length)return;
    unsigned c=[ch characterAtIndex:0];
    if(c<256)keys[c]=true;
    if(!e.isARepeat){
        if(c>='1'&&c<='9')[self resetPose:c-'1'];
        if(c=='0')[self resetPose:9];if(c=='c'){adult=!adult;[self updateTitle];}if(c=='r')[self resetPose:preset];
        if(c=='f'){
            if(fly&&!onPath(cam.p.x,cam.p.y))[self resetPose:2];
            else {fly=!fly;[self updateTitle];}
        }
    }
}
-(void)keyUp:(NSEvent*)e{NSString *s=e.charactersIgnoringModifiers.lowercaseString;if(s.length){unsigned c=[s characterAtIndex:0];if(c<256)keys[c]=false;}}
-(void)mouseDragged:(NSEvent*)e{yaw+=.004*e.deltaX;pitch=std::clamp(pitch-float(.004*e.deltaY),-1.46f,1.46f);}
-(void)scrollWheel:(NSEvent*)e{cam.fov=std::clamp(cam.fov-float(.7*e.scrollingDeltaY),40.f,98.f);}
-(void)mtkView:(MTKView*)view drawableSizeWillChange:(CGSize)size{}
-(void)drawInMTKView:(MTKView*)view{
    @autoreleasepool {
        auto output=view.currentDrawable;if(!output)return;
        double now=CFAbsoluteTimeGetCurrent();float dt=std::clamp(float(now-t0),.0001f,.065f);t0=now;
        if(!view.window.isKeyWindow)memset(keys,0,sizeof(keys));
        yaw+=dt*1.21*(keys['l']-keys['j']);pitch=std::clamp(pitch+dt*1.21f*(keys['i']-keys['k']),-1.46f,1.46f);
        float3 f={sinf(yaw),cosf(yaw),0},r={f.y,-f.x,0};
        float3 delta=f*float(keys['w']-keys['s'])+r*float(keys['d']-keys['a']);
        delta*=dt*(fly?7.6f:2.08f)*(([NSEvent modifierFlags]&NSEventModifierFlagShift)?2.3f:1.f);
        if(fly||onPath(cam.p.x+delta.x,cam.p.y))cam.p.x+=delta.x;
        if(fly||onPath(cam.p.x,cam.p.y+delta.y))cam.p.y+=delta.y;
        if(fly)cam.p.z=std::clamp(cam.p.z+dt*5.f*(keys['e']-keys['q']),.47f,190.f);
        else cam.p.z+=std::min(1.f,dt*5.f)*((adult?1.65f:1.28f)+ground(cam.p.x,cam.p.y)-cam.p.z);
        cam.t=cam.p+f*cosf(pitch)+float3{0,0,sinf(pitch)};
        auto cmd=engine->render(cam,fmodf(float(now-start)*24,1340),output.texture);[cmd presentDrawable:output];[cmd commit];
    }
}
@end
@interface WalkDelegate:NSObject<NSApplicationDelegate>
@end
@implementation WalkDelegate
-(BOOL)applicationShouldTerminateAfterLastWindowClosed:(NSApplication*)app{return YES;}
@end
static void walk(Engine &r,bool test){
    NSApplication *app=[NSApplication sharedApplication];[app setActivationPolicy:test?NSApplicationActivationPolicyAccessory:NSApplicationActivationPolicyRegular];
    WalkDelegate *delegate=[WalkDelegate new];app.delegate=delegate;
    r.init(1536,864,true);navigation(r);
    NSRect rect=NSMakeRect(0,0,1152,648);
    NSWindow *win=[[NSWindow alloc] initWithContentRect:rect styleMask:NSWindowStyleMaskTitled|NSWindowStyleMaskClosable|NSWindowStyleMaskMiniaturizable|NSWindowStyleMaskResizable backing:NSBackingStoreBuffered defer:NO];
    win.releasedWhenClosed=NO;win.contentAspectRatio=NSMakeSize(16,9);
    WalkView *v=[[WalkView alloc] initWithFrame:rect device:r.d];v->engine=&r;v.autoResizeDrawable=NO;v.drawableSize=CGSizeMake(r.w,r.h);v.preferredFramesPerSecond=30;v.delegate=v;
    win.contentView=v;[v resetPose:2];
    if(test){
        v.paused=YES;
        for(int i=0;i<10;i++)@autoreleasepool{
            [v resetPose:i];
            printf("preset %d  %.2f %.2f  free=%d\n",i+1,v->cam.p.x,v->cam.p.y,onPath(v->cam.p.x,v->cam.p.y)); fflush(stdout);check(onPath(v->cam.p.x,v->cam.p.y),@"blocked walking preset");
            auto cmd=r.render(v->cam,0,r.output);[cmd commit];[cmd waitUntilCompleted];check(!cmd.error,cmd.error.description);
        }
        check(!onPath(-35.4,91.6)&&onPath(-35,98)&&onPath(148.5,-241.5)&&!onPath(720,20),@"walking limits");
        int bad=0;for(int i=144;i<1440;i++){float3 p=route[i].p;if(!onPath(p.x,p.y)){if(bad++%6==0)printf("close %d %.3f %.3f\n",i,p.x,p.y);}}
        printf("close frames %d\n",bad);
        check(bad==0,@"camera clearance");
        // Verify connectivity without flying, on the same grid and with the same clearance.
        vector<unsigned char> connected(cells.size());
        vector<int> queue{cell(-35,98)};
        connected[queue[0]]=1;
        for(size_t k=0;k<queue.size();k++){
            for(int step:{1,-1,W,-W}){
                int j=queue[k]+step;
                if(connected[j]||!onPath((j%W+.5f)/10-180,(j/W+.5f)/10-264))continue;
                connected[j]=1;queue.push_back(j);
            }
        }
        for(int i=1;i<10;i++){
            [v resetPose:i];
            int j=cell(v->cam.p.x,v->cam.p.y);
            printf("walkable from school gate to %d = %d\n",i+1,connected[j]);
            check(connected[j],@"isolated walking preset");
        }
        logtime("walk view initialized / 10 presets rendered / walkway bounds passed");return;
    }
    [win center];[win makeKeyAndOrderFront:nil];[win makeFirstResponder:v];[app activateIgnoringOtherApps:YES];[app run];(void)delegate;
}
