#include <metal_stdlib>
using namespace metal;
#if RAYS
#include <metal_raytracing>
using namespace metal::raytracing;
#endif
struct Frame {float4x4 view, sun; float4 eye, right, up, front;};
struct V {packed_float3 p,n;uchar4 color;float u,v;};
struct Hit {float4 pos [[position]]; float3 world,normal;float3 base; float2 uv;uint mat [[flat]];};
vertex float4 depthV(device const V *v [[buffer(0)]],constant float4x4 &m [[buffer(1)]],uint i [[vertex_id]]) {return m*float4(float3(v[i].p),1);}
vertex Hit sceneV(device const V *v [[buffer(0)]],constant Frame &f [[buffer(1)]],uint i [[vertex_id]]) {
    V a=v[i];float3 p=a.p;
    float time=(f.front.w<0?-2.-f.front.w:f.front.w)/24.;
    if(a.color.w==8 || a.color.w==7){
        float breeze=sin(1.73*time+.42*p.x+.71*p.y)+.37*sin(4.08*time+p.z*3.2+p.y);
        p.xy+=float2(.90,.36)*breeze*(a.color.w==8?.038:.009)*smoothstep(.24,2.3,p.z);
    }
    if(all(abs(p.xy-float2(152,-211))<float2(.386,.234)) && p.z>.349 && p.z<2.773){
        float a=.071*sin(2.09*time),y=p.y+211,z=p.z-2.764;
        p.y=-211+y*cos(a)-z*sin(a);p.z=2.764+y*sin(a)+z*cos(a);
    }
    return {f.view*float4(p,1),p,float3(a.n),float3(a.color.xyz)/255.f,float2(a.u,a.v),uint(a.color.w)};
}
constexpr sampler lin(coord::normalized, address::clamp_to_edge,filter::linear);
constexpr sampler rep(coord::normalized,address::repeat,filter::linear,mip_filter::linear,max_anisotropy(4));
constexpr sampler pc(coord::normalized,address::clamp_to_edge,filter::linear,compare_func::less_equal);
constant float3 low=float3(-158,-270,-.5),high=float3(405,246,22);
kernel void skyBake(texture3d<half,access::read_write> field [[texture(0)]],depth2d<float> depth [[texture(1)]],constant Frame &f [[buffer(0)]],uint3 id [[thread_position_in_grid]]) {
    float3 p=mix(low,high,(float3(id)+.5)/float3(field.get_width(),field.get_height(),field.get_depth()));
    float3 q=(f.view*float4(p,1)).xyz;
    float vis=depth.sample_compare(pc,q.xy*float2(.5,-.5)+.5,q.z-.00013);
    float4 value=f.right.x==0 ? float4(0):float4(field.read(id));
    field.write(half4(value+float4(f.front.xyz,1)*vis*f.right.y),id);
}
float hash(float2 p) {
    float3 a=fract(float3(p.xyx)*float3(.1031,.1030,.0973));
    a+=dot(a,a.yzx+33.33);
    return fract((a.x+a.y)*a.z);
}
float noise(float2 p){
    float2 i=floor(p),b=fract(p);b=b*b*(3.-2.*b);
    return mix(mix(hash(i),hash(i+float2(1,0)),b.x),mix(hash(i+float2(0,1)),hash(i+1.),b.x),b.y);
}
float fbm(float2 p){return noise(p)*.52+noise(2.07*p)*.26+noise(4.25*p)*.14+noise(8.9*p)*.08;}
float3 sky(float3 d,float3 L,texture2d<half> sphere){
    // Rotate/warp the sky so its solar disk falls on the directional shadow axis.
    float u=fract(.59961+(atan2(d.y,d.x)-atan2(L.y,L.x))*.15915494);
    float h=asin(clamp(d.z,.0,1.));
    float v=.5-h*.31831-.047*min(h/.49,1.)*saturate((1.57-h)/1.06);
    float4 rgbe=float4(sphere.sample(lin,float2(u,v),level(0)));
    float3 hdr=rgbe.xyz*exp2(rgbe.a*255.-128.);
    float3 haze=float3(.79,.84,.864);
    return mix(haze,min(float3(11.),hdr*2.6+float3(.072,.07,.056)),smoothstep(-.06,.31,d.z)*.93);
}
vertex float4 screen(uint i [[vertex_id]]){ return float4(float2(i==1?3:-1,i==2?3:-1),1,1); }
fragment half4 clouds(float4 pos [[position]],constant Frame &f [[buffer(1)]],texture2d<half> sphere [[texture(5)]]){
    float2 u=pos.xy*float2(f.right.w,f.up.w)*2.-1;
    return half4(half3(sky(normalize(f.eye.w*f.right.xyz*u.x-f.up.xyz*u.y+f.front.xyz),normalize(float3(-.87,.187,.494)),sphere)),1);
}
float3 haze(float3 c,float3 p,float3 eye){
    float d=distance(p,eye);
    return mix(c,float3(.48,.58,.69),1.-exp(-.00032*d-.0000013*d*d));
}
fragment half4 shade(Hit v [[stage_in]], constant Frame &f [[buffer(1)]], depth2d<float> sun [[texture(0)]], texture3d<half> field [[texture(1)]],texture2d<half> maps [[texture(2)]],texture2d<half> letters [[texture(3)]],texture2d<half> mirror [[texture(4)]],texture2d<half> sphere [[texture(5)]]
#if RAYS
, primitive_acceleration_structure scene [[buffer(2)]], device const V* verts [[buffer(3)]]
#endif
) {
    float3 p=v.world,eye=f.eye.xyz;
    if(f.front.w<0 && (p.z<=.16 || v.mat==13))discard_fragment();
    float3 n=normalize(v.normal+float3(0,0,.00001)),V=normalize(eye-p);
    if(dot(n,V)<0)n=-n;
    float3 L=normalize(float3(-.87,.187,.494));
    float2 t=abs(n.z)>.69?p.xy:float2(abs(n.x)>abs(n.y)?p.y:p.x,p.z);
    uint k=v.mat;float3 b=v.base;
    float4 grain=float4(maps.sample(rep,t*.29));
    if(k==13){
        float2 bent=t*.43+float2(noise(t*.22),noise(t*.3))*.124;
        grain=mix(grain,float4(maps.sample(rep,float2(.811*bent.x-.585*bent.y,.585*bent.x+.811*bent.y))),.49);
    }
    float4 wash=float4(maps.sample(rep,t*.108+float2(.25,.123)));
    float3 R=reflect(-V,n);
    float fresnel=pow(1.-saturate(dot(V,n)),4.);
    float spec=.035, gloss=24,wet=0,shine=0;
    float3 reflected=0;
    float inside=max(float(p.x>-120&&p.x< -36&&p.y>81.2&&p.y<157.),float(p.x>144.5&&p.x<152.5&&p.y< -241.));
    float patina=1.+.30*(grain.g-.5)+.27*(wash.a-.5);
    // Rain drains in broken runnels below tile courses and around concrete footing.
    if(k==0||k==1||k==4||k==5||k==10){
        float drip=noise(float2(t.x*22.+wash.b*.67,t.y*.49));
        float footing=(1.-smoothstep(.05,.74,p.z+.18*wash.b))*(1.-abs(n.z));
        patina*=1.-.18*footing-.072*(1.-.97*inside)*smoothstep(.46,.72,drip*.54+.46*wash.g)*(1.-abs(n.z));
        b=mix(b,b*float3(.76,.86,.62),footing*wash.a);
    }
    if(k==14){
        b=float3(letters.sample(rep,v.uv).rgb);
        b*=.94+.28*(grain.b-.5);
    } else if(k==13){
        float2 w=t*float2(.93,1.44);
        float nearGutter=p.y>206. && p.y<218. ? 1.-smoothstep(.35,2.7,abs(abs(p.y-212.)-3.01)):0.;
        float slow=fbm(t*float2(.23,.11)+7.3);
        float mask=fbm(w*.87)*.61+noise(t*1.28)*.24+.15*wash.b+.07*(grain.r-.5);
        mask+=.17*(nearGutter-.14)+.32*(slow-.48);
        wet=smoothstep(.45,.57,mask);
        float tracks=abs(abs(p.y-212.)-.94);
        b*=1.-.085*(1.-smoothstep(.12,.46,tracks+wash.b*.22))*(p.y>206. && p.y<218.);
        float3 albedo=mix(float3(.91,.97,.994),float3(1,.92,.79),wash.g);
        b*=albedo*(.97+.69*(grain.r-.5)+.24*(wash.r-.5)+.18*(wash.b-.5))*(1.-.35*smoothstep(.44,.75,mask));
        float2 offset=(grain.gb-.5)*.002+(wash.br-.5)*.006;
        float2 uv=v.pos.xy*float2(f.right.w,f.up.w);
        if(f.front.w>=0)reflected=float3(mirror.sample(lin,uv+offset).rgb);
        shine=wet*(.119+.61*pow(1.-abs(V.z),3.));
        spec=.02+.35*wet; gloss=96;
    } else if(k==3){
        float streak=noise(t*float2(24,.32));
        reflected=mix(float3(.049,.074,.087),sky(R,L,sphere)*.60,smoothstep(-.18,.62,R.z-.10+wash.g*.09));
        reflected*=.53+.36*wash.a+.12*streak;
        shine=.13+.43*pow(1.-abs(dot(n,V)),3.);
        spec=.6;gloss=120;
    } else if(k==4||k==5||k==10){
        float2 uv=t*(k==4?float2(10,20):(k==5?float2(50):float2(4.3,14)));
        if(k==10)uv.x+=.5*fmod(floor(uv.y),2.);
        float2 part=abs(fract(uv)-.5),aa=max(float2(.001),fwidth(uv)*.54);
        float2 grout=smoothstep(.45-aa,.45+aa,part);
        float weight=1.-smoothstep(.38,1.15,max(aa.x,aa.y));
        float rand=hash(floor(uv));
        b*=patina*(1.+.16*(rand-.5)*weight);
        b=mix(b,k==10?float3(.60,.56,.50):float3(.36,.34,.30),weight*max(grout.x,grout.y)*.62);
        spec=k==10?.008:.19;gloss=65;
    } else if(k==6||k==9||k==2){
        float streak=noise(t*float2(92,2.7));
        float growth=sin(131.*t.y+12.*wash.r+7.*noise(t*float2(1.2,8.)))*.043;
        b*=patina*(1.+(streak-.5)*(k==6?.23:.10)+(k==6?growth:0.));
        if(k==9)b=mix(b,float3(.36,.19,.103),smoothstep(.53,.72,grain.g*.6+wash.b*.4)*.74);
        spec=k==2?.46:.065;gloss=48;
    } else if(k==8||k==15){
        b*=.78+.35*grain.r+.26*(wash.g-.5);
        if(k==15)b*=.81+.34*fbm(t*1.7)+.28*(noise(t*11.)-.5);
    } else if(k==7||k==12){
        b*=1.+.15*(grain.g-.5)+.1*(grain.b-.5);
        spec=k==12?.14:.025;
    } else {
        b*=patina*(1.+(k==1?.56:.33)*(grain.b-.5));
        float drip=noise(t*float2(14,.59));
        b*=1.-.115*(1.-.95*inside)*smoothstep(.56,.87,drip*.51+wash.g*.49);
    }
#if RAYS
    if ((k==3||k==2) && f.front.w>=0 && distance(p,eye)<105.) {
        float3 rr=normalize(R+float3(grain.b-.5,grain.g-.5,wash.g-.5)*(k==3?.012:.09));
        ray reflectedRay(p+n*.007,rr,.002f,160.f);
        intersector<triangle_data> tr;
        tr.assume_geometry_type(geometry_type::triangle);
        auto hit=tr.intersect(reflectedRay,scene);
        float3 trace=sky(rr,L,sphere);
        if(hit.type!=intersection_type::none) {
            auto a=verts[3*hit.primitive_id];
            float3 c=float3(a.color.xyz)/255.;
            if(a.color.w==14){
                auto b1=verts[3*hit.primitive_id+1],c1=verts[3*hit.primitive_id+2];
                float2 st=hit.triangle_barycentric_coord;
                float2 uv=float2(a.u,a.v)*(1.-st.x-st.y)+float2(b1.u,b1.v)*st.x+float2(c1.u,c1.v)*st.y;
                c=float3(letters.sample(rep,uv,level(2.f)).rgb);
            }
            float3 n2=float3(a.n);
            n2*=dot(n2,rr)>0.?-1.:1.;
            float3 pos2=p+rr*hit.distance;
            float3 q2=(f.sun*float4(pos2+n2*.03,1)).xyz;
            float sun2=sun.sample_compare(pc,q2.xy*float2(.5,-.5)+.5,q2.z-.00005);
            trace=haze(c*c*(float3(.34,.37,.40)+float3(1.4,1.25,1.1)*sun2*saturate(dot(n2,L))),pos2,p);
        }
        float fall=1.-smoothstep(72.,104.,distance(eye,p));
        reflected=mix(reflected,trace*(.84+.20*(grain.g-.5)),fall);
        shine=mix(shine,(k==3?.19:.048)+.44*pow(1.-abs(dot(n,V)),3.),fall);
    }
#endif
    if(k==1&&n.z>.85&&p.z<.58&&p.z>.035&&f.front.w>=0){
        float runoff=smoothstep(.40,.60,.58*fbm(t*.96)+wash.r*.32+grain.g*.10);
        b*=1.-.27*runoff;
        spec=.02+.21*runoff; gloss=84;
        reflected=float3(mirror.sample(lin,v.pos.xy*float2(f.right.w,f.up.w)+(grain.gr-.5)*.009).rgb);
        shine=runoff*(.027+.23*pow(1.-abs(V.z),3.));
    }
    if(k!=13&&k!=8&&k!=15)b*=1.-.30*exp(-max(p.z,0.)*4.)*(1.35-wash.a);
    float3 q=(f.sun*float4(p+n*.046,1)).xyz;
    float2 uv=q.xy*float2(.5,-.5)+.5;
    float lit=0.;
    for(int j=0;j<8;j++){
        float a=j*2.4;float2 ofs=float2(cos(a),sin(a))*sqrt(float(j)+.5)*.000061;
        lit+=sun.sample_compare(pc,uv+ofs,q.z-.000012);
    }
    lit*=.125;
    if(any(abs(q.xy)>.999))lit=.62;
    float4 a=float4(field.sample(lin,(p+.21*n-low)/(high-low)));
    float open=saturate(a.w*.55+dot(n,a.xyz)*.93);
    if(any(p<low)||any(p>high))open=.70;
    float3 env=float3(.113,.105,.094)+float3(.48,.589,.72)*open;
    float shop=(1.-smoothstep(3.4,4.6,abs(p.x-148.5)))*smoothstep(237.,241.,-p.y)*(1.-smoothstep(245.,251.,-p.y))*(1.-smoothstep(3.2,4.3,p.z));
    float room=(1.-smoothstep(4.5,6.,abs(p.x+70.)))*(1.-smoothstep(3.8,6.,abs(p.y-85.)))*(1.-smoothstep(3.4,4.4,p.z));
    env+=float3(.23,.191,.15)*shop*max(0.36,n.y)+room*float3(.16,.167,.154)*(.6+.48*abs(n.y));
    // The two classroom openings form broad sources. Fade from the sill to the aisle.
    float rim=exp(-.46*abs(p.y-88.94))+exp(-.64*abs(p.y-81.52));
    float aperture=smoothstep(.38,1.2,p.z)*(1.-smoothstep(2.6,3.6,p.z));
    float band=.63+.37*smoothstep(-.97,.14,sin(2.77*(p.x+65.78)));
    env+=room*rim*band*(.23+.4*aperture)*float3(.83,.86,.86)*(1.+.58*n.z);
    env+=shop*float3(.204,.185,.161)*(.32+.68*max(0.,n.z))*(1.-smoothstep(.2,2.43,abs(p.x-148.5)));
    float ndl=dot(n,L);
    float direct=lit*max(0.,ndl);
    if(k==8)direct=lit*(.36+.64*abs(ndl));
    float3 al=pow(clamp(b,.001,1.),float3(2.12));
    float3 sunColor=float3(1.73,1.47,1.13);
    float3 color=al*(env+direct*sunColor);
    color+=spec*lit*pow(saturate(dot(R,L)),gloss)*sunColor;
    color+=al*.1*open*max(0.,n.z);
    if(k==7||k==8||k==12)color+=.039*fresnel*sqrt(al)*(.58+open);
    if(k==8)color+=.10*lit*al*float3(1.06,1.16,.64);
    if(k==11)color=al*1.07;
    color=mix(color,reflected,shine);
    return half4(half3(haze(color,p,eye)),1);
}
float distZ(float z){return .075/(1.00004-z);}
fragment half4 finish(float4 pos [[position]],constant Frame &f [[buffer(1)]],texture2d<half> image [[texture(0)]], depth2d<float> depth [[texture(1)]]) {
    float2 px=float2(f.right.w,f.up.w),u=pos.xy*px;
    float3 c=float3(image.sample(lin,u).rgb);
    float z=distZ(depth.sample(lin,u));
    float occ=0, angle=hash(floor(pos.xy))*6.28;
    float3 avg=0;
    for(int i=0;i<12;i++){
        float a=angle+i*2.39996;
        float2 r=float2(cos(a),sin(a));
        float radius=i<5?.006+.013*i:.081+(i-5)*.055;
        float2 o=r*radius/(z*f.eye.w)*float2(.50,.8889);
        float dz=z-distZ(depth.sample(lin,u+o));
        float attenuation=smoothstep(.0,.52,radius/max(.002,z*px.x));
        dz*=attenuation;
        occ+=smoothstep(.009,.19,dz/radius)*(1.-smoothstep(radius*.6,radius*2.,dz));
        avg+=float3(image.sample(lin,u+px*r*(.7+i*.65)).rgb);
    }
    c*=1.-1.03*occ/12.;
    float3 hazeGlow=avg/12.;
    c=mix(c,hazeGlow,.044)+.060*max(hazeGlow-.58,float3(0));
    float2 uv=u-.5;
    float market=1.-smoothstep(3.,9.,distance(f.eye.xy,float2(148.5,-243)));
    float exposure=mix(1.04,1.34,market)+.11*(1.-smoothstep(4.,7.,distance(f.eye.xy,float2(-71,84))));
    c*=exposure*(1.-.45*dot(uv,uv));
    c=(c*(2.51*c+.03))/(c*(2.43*c+.59)+.14);
    c=mix(float3(dot(c,float3(.25,.65,.1))),c,.89);
    c=pow(saturate(c),float3(.45455));
    c=c*float3(.997,.996,.982)+float3(.006,.009,.016)+(hash(pos.xy+f.front.w)-.5)*.009;
    c*=1.-smoothstep(1400.,1439.,f.front.w);return half4(half3(c),1.);
}
