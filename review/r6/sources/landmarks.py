"""Bade Road • 1986. Fixed-world geometry, metres. References in notes/landmarks.md."""
from geo import *
import geo
from math import sin,cos,pi,tau,sqrt
from random import Random
rng=Random(7586)
r=rng.uniform; pick=rng.choice
con=('b3ad9c','concrete')
dark=('786e60','concrete')
ter=('c9bd9f','mosaic')
grit=('c4bfac','concrete')
steel=('787770','metal')
al=('b4ae9e','metal')
red=('9e4134','rust')
jade=('3d655d','metal')
iron=('433f38','rust')
blue=('405863','metal')
gold=('b49961','metal')
black=('2e2a28','metal')
clay=('974d35','tile')
white=('d7cdb6','tile')
wood=('8f6340','wood')
tan=('dbc7a4','concrete')
copper=('805539','metal')
glass=('394944','glass')
earth=('6e5943','concrete')
def B(x,y,z,w,d,h,M,t=0):box((x,y,z),(w,d,h),M,t)
def R(a,b,r,M,n=8):rod(a,b,r,M,n)
def S(x,y,z,w,h,txt,bg='e0d2ad',fg='38342b',north=0,font=0):
    sign((x,y,z),w,h,txt,bg,fg,north*pi,False,font)
def marquee(x,y,z,w,h,txt,north=False):
    # A unique high-resolution print for each cornice. The fixed relief lighting
    # follows the west sun; its horizontal direction reverses at the north gate.
    from PIL import ImageChops, ImageFilter
    step=176
    W=step*len(txt)
    H=step
    mask=Image.new('L',(W,H))
    for i,ch in enumerate(txt):
        a=geo._letter(ch,0).crop((20,19,160,159))
        mask.paste(a.resize((step,step),Image.Resampling.LANCZOS),(step*i,0))
    def shift(m,dx,dy):
        dst=Image.new('L',m.size)
        dst.paste(m,(dx,dy))
        return dst
    # Dark bronze on cream mosaic at TTV, light brass on the theatre facade.
    direction=-1 if north else 1
    base=Image.new('RGB',(W,H),'#cdc1a2' if north else '#996749')
    shade=shift(mask,direction*6,6).filter(ImageFilter.GaussianBlur(3.3))
    base.paste('#382b20',(0,0,W,H),shade.point(lambda k: k*.53))
    for j in range(4,0,-1):
        base.paste('#231e19' if north else '#61422b',(0,0,W,H),shift(mask,direction*j,j))
    base.paste('#332f29' if north else '#f1d698',(0,0,W,H),mask)
    diff=ImageChops.subtract
    highlight=diff(mask,shift(mask,2*direction,2))
    lowlight=diff(mask,shift(mask,-direction,-2))
    base.paste('#8e805f' if north else '#fff6cc',(0,0,W,H),highlight)
    base.paste('#1f1b18' if north else '#b08451',(0,0,W,H),lowlight)
    x0=7
    y0=geo._top+6
    geo._top+=H+12
    assert geo._top<geo.atlas.height and W+14<geo.atlas.width
    geo.atlas.paste(base,(x0,y0))
    normal=(0,-direction,0)
    mat=geo._col(('ffffff','sign'))
    for u,v in ((-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)):
        pt=(x+direction*w*u*.5,y,z+h*v*.5)
        uv=((x0+.5+(W-1)*(1+u)*.5)/geo.atlas.width,(y0+.5+(H-1)*(1-v)*.5)/geo.atlas.height)
        geo._v(pt,normal,mat,uv)
def C(x,y,z,r0,h,M,n=12):R((x,y,z),(x,y,z+h),r0,M,n)
def L(x,y,z,dx,dy,dz,M,n=8,k=5):ball((x,y,z),(dx,dy,dz),M,n,k)
def stained_leaf(x,y,z,angle,size,M):
    u=size*cos(angle);v=size*sin(angle)
    quad((x-u,y-v,z),(x-.38*v,y+.38*u,z+size*.19),(x+u,y+v,z+size*.08),(x+v*.38,y-u*.38,z+size*.2),M)
def pool(x,y,z,w,h,color):
    # Wet fringe round a shallow depression. Geometry remains fixed in world space.
    local=Random(int(x*391-y*531))
    q=local.random()*tau
    edge=[]
    rim=[]
    for j in range(81):
        a=j*tau/81
        d=1+.15*cos(3*a+q)+.096*sin(6*a-2*q)+.092*cos(9*a-.4)+local.uniform(-.047,.047)
        dx=w*d*cos(a)
        dy=h*d*sin(a)
        t=local.uniform(.74,.94)
        edge.append((x+dx,y+dy,z))
        rim.append((x+t*dx,y+t*dy,z))
    for j in range(81):
        quad(edge[j-1],edge[j],rim[j],rim[j-1],(color,'road'))
        tri((x,y,z),rim[j-1],rim[j],('706a59','glass'))
    for j in [6,11,57]:
        u,v,_=rim[j]
        stained_leaf(u,v,z+.002,local.random()*tau,.071,('856a38','leaf'))
def blooms(x,y,z,height,flower=False):
    for i in range(14):
        t=i*2.401+r(-.21,.21); c,s=cos(t),sin(t)
        H=height*r(.53,1.13)
        d=height*r(.28,.82)
        m=(pick(['526032','394828','727839','466036','263a1d','657038']),'leaf')
        def pt(v,j):
            w=.19*H*sin(pi*v)*j
            return (x+v*d*c+w*s,y+v*d*s-w*c,z+H*(2.35*v-1.88*v*v)-abs(w)*.49)
        for k in range(4):
            for j in (-1,1):
                q=k*.25
                quad(pt(q,0),pt(q+.25,0),pt(q+.25,j),pt(q,j),m)
    if flower:
        c=pick(['ce6441','c53e3b','df9d47','ebd397'])
        for k in range(4):
            u=x+r(-.127,.127);v=y+r(-.127,.127)
            L(u,v,z+height*r(.53,.78),.064,.068,.05,(c,'leaf'),6,3)
def bed(x,y,length,width,z=.11,flowers=True):
    B(x,y,z+.144,length,width,.29,clay)
    B(x,y,z+.297,length+.046,width+.046,.066,ter)
    B(x,y,z+.329,length-.21,width-.21,.04,earth)
    n=max(1,int(length/.418))
    for i in range(n):
        xx=x+(i-(n-1)*.5)*(length-.22)/n
        blooms(xx,y+r(-.103,.103),z+.34,r(.37,.69),flowers and i%3!=1)
def bench(x,y,z=.1,face=1):
    for dx in (-.713,.713):
        B(x+dx,y,z+.204,.183,.55,.409,dark)
        B(x+dx,y+.179*face,z+.593,.17,.153,.53,con)
        B(x+dx,y,z+.043,.247,.591,.083,dark)
    B(x,y,z+.438,1.937,.53,.083,grit)
    B(x,y+.189*face,z+.703,1.931,.104,.153,grit)
    B(x,y+.189*face,z+.866,1.931,.104,.111,grit)
    for dx in (-.72,.72):
        R((x+dx,y+.118*face,z+.704),(x+dx,y+.239*face,z+.704),.019,steel)
def lamp(x,y,z=.13):
    C(x,y,z,.143,.19,dark);C(x,y,z+.18,.089,.7,jade)
    C(x,y,z+.8,.047,2.92,jade)
    C(x,y,z+3.58,.121,.13,jade)
    L(x,y,z+3.88,.195,.195,.246,('e1decd','matte'),12,7)
    C(x,y,z+4.06,.179,.04,iron); C(x,y,z+4.1,.05,.067,jade)
def swing(x,y):
    # The animated seat has a unique bounding box, separate from the rigid pivots.
    for dx in (-1.03,1.03):
        for dy in (-1.22,1.22):
            C(x+dx,y+dy,.081,.137,.13,dark)
            R((x+dx,y+dy,.173),(x+dx,y,2.858),.05,jade,10)
            for z0,z1,m in [(.207,.275,iron),(.286,.314,('8e5535','rust')),(1.004,1.073,steel),(2.681,2.755,red)]:
                def p(z):return (x+dx,y+dy*(2.858-z)/2.685,z)
                R(p(z0),p(z1),.053,m,10)
            for d in [-.088,.088]:
                C(x+dx+d,y+dy,.208,.016,.021,iron,6)
        R((x+dx,y-.83,1.031),(x+dx,y+.83,1.031),.025,jade)
    R((x-1.153,y,2.843),(x+1.153,y,2.843),.059,red,12)
    for dx in (-.302,.302):
        X=x+dx
        R((X-.053,y,2.843),(X+.053,y,2.843),.068,steel,10)
        C(X,y,2.775,.021,.07,iron)
        # Alternating welded links. The top edge is at z=2.771.
        for i in range(43):
            z=2.734-i*.054
            def link(j):
                t=j*tau/8
                return (X+.015*sin(t)*(i%2),y+.015*sin(t)*(1-i%2),z+.033*cos(t))
            tube([link(j) for j in range(9)],.0038,('524e43','metal'),4)
        C(X,y,.387,.017,.078,steel)
        C(X,y,.438,.027,.023,iron)
    for dy in [-.064,.064]:
        B(x,y+dy,.407,.642,.123,.062,wood)
    for dx in [-.287,.287]:
        B(x+dx,y,.37,.069,.252,.023,iron)
        for dy in [-.08,.08]: C(x+dx,y+dy,.435,.014,.01,steel)
def slide(x,y):
    # Terrazzo slide with curved runout, solid cheeks and painted tubular handrails.
    B(x,y+1.958,1.558,1.386,1.13,.191,ter)
    for dx in (-.591,.591):
        B(x+dx,y+1.958,.854,.193,1.11,1.45,clay)
        R((x+dx,y+1.39,2.258),(x+dx,y+2.56,2.258),.031,jade)
        for k in range(4):C(x+dx,y+1.39+k*.39,1.593,.024,.659,jade)
        R((x+dx,y+2.528,2.26),(x+dx,y+4.364,.824),.034,jade)
        C(x+dx,y+4.354,.09,.025,.741,jade)
    for j in range(9):
        h=.162*(9-j)
        B(x,y+2.621+.204*j,.089+h*.5,1.311,.209,h,grit)
        B(x,y+2.707+.204*j,.09+h,1.315,.046,.026,ter)
    def pt(k,dx,h):
        u=k/24
        return (x+dx,y+1.406-u*3.794,1.646-1.325*(u*u*(3-2*u))+h)
    for j in range(24):
        for x0,x1,z0,z1,mat in [(-.53,.53,0,0,ter),(-.53,.53,-.162,-.162,con)]:
            quad(pt(j,x0,z0),pt(j,x1,z1),pt(j+1,x1,z1),pt(j+1,x0,z0),mat)
        for k in [-1,1]:
            for x0,z0,x1,z1,mat in [(.529,.0,.529,.217,grit),(.529,.217,.681,.217,ter),(.681,.217,.681,-.167,clay),(.681,-.167,.529,-.167,con)]:
                quad(pt(j,k*x0,z0),pt(j,k*x1,z1),pt(j+1,k*x1,z1),pt(j+1,k*x0,z0),mat)
            R(pt(j,k*.616,.23),pt(j+1,k*.616,.23),.042,('b3ad99','concrete'))
    B(x,y-1.873,.173,1.282,.913,.164,dark)
    B(x,y+.051,.392,1.135,.273,.526,dark)
    B(x,y-2.394,.26,1.347,.051,.142,grit)
def park(tree):
    B(157,-211,.027,43.985,40.997,.074,('73763e','grass'))
    # Public paths along four edges plus a cross path and lightly worn play area.
    for x,y,w,d in [(157,-229,41.212,2.3),(157,-193,41.22,2.3),(137,-211,2.21,36.3),(177,-211,2.21,36.3),(148.5,-221.2,3.266,20.6),(157,-218,40.37,2.79),(163,-205.6,2.33,25.39)]:
        B(x,y,.071,w,d,.052,('928b7c','concrete'))
    for j in range(8):
        B(148.5,-230.756+1.488*j,.094,3.29,1.476,.024,(pick(['a39989','a9a596','a89e8d']),'road'))
    for j in range(18):
        B(137.75+j*2.275,-218,.095,2.262,2.82,.022,('aeaa9e','road'))
    for x,y,w,d in [(153.12,-210.73,16.836,11.251),(154.875,-201,13.379,6.674)]:
        B(x,y,.088,w,d,.047,('bdab87','road'))
        for side in [-1,1]:
            B(x+w*.5*side,y,.095,.1,d,.111,dark)
            B(x,y+d*.5*side,.095,w,.123,.111,dark)
    # The centre between the two southern gateposts lines up with the shop.
    saved=rng.getstate()
    for side in (-1,1):
        xx=148.52+side*2.62
        B(xx,-228.858,1.028,.554,.728,1.965,con)
        B(xx,-228.858,.248,.615,.782,.282,dark)
        B(xx,-228.858,1.981,.588,.764,.126,clay)
        B(xx,-228.858,2.085,.683,.856,.103,ter)
        X=xx+side*1.931
        B(X,-228.975,.924,3.336,.482,1.669,clay)
        B(X,-228.975,1.814,3.422,.529,.115,ter)
        B(X,-229.226,1.224,3.069,.052,.913,('586059','concrete'))
        S(X,-229.263,1.226,2.971,.825,'敦化公園','374d47','f1da9d',font=2)
        for dx in (-1.469,1.469):
            for dz in (-.377,.377):
                R((X+dx,-229.264,1.226+dz),(X+dx,-229.281,1.226+dz),.022,gold)
        bed(X,-229.704,3.47,.887,.097)
    rng.setstate(saved)
    for x,w in [(156.8,8.29),(142.1,3.92),(168.6,8.48)]:bed(x,-226.889,w,1.154,.066)
    bed(157.656,-220.364,5.482,.936,.067)
    for x,y,face in [(143,-219.981,-1),(156.77,-216.935,1),(164.99,-219.841,-1),(152.656,-204.923,-1),(142,-194.067,1),(168.398,-194.97,1)]:
        bench(x,y,.105,face)
    for x,y in [(145,-223),(159.612,-214.74),(166.184,-199.727),(140,-196)]:lamp(x,y,.059)
    saved=rng.getstate()
    # Low pipe rails between concrete posts, open at the paths.
    for y,sections in [(-231.071,[(135.46,146.177),(150.762,178.401)]),(-191.257,[(135.46,161.3),(164.5,178.401)])]:
        for a,b in sections:
            N=round((b-a)/2.394)
            for j in range(N+1):
                x=a+(b-a)*j/N
                B(x,y,.282,.142,.162,.472,con)
                B(x,y,.516,.161,.179,.052,ter)
                B(x,y,.112,.188,.202,.138,dark)
            R((a,y,.381),(b,y,.381),.028,jade)
    for x in [135.412,178.515]:
        for a,b in [(-231.071,-219.826),(-216.207,-191.257)]:
            n=round((b-a)/2.372)
            for j in range(1,n):
                y=a+(b-a)*j/n
                B(x,y,.288,.173,.154,.467,con)
            R((x,a,.381),(x,b,.381),.028,jade)
    for x in (146.716,150.268):
        for j in range(8):B(x,-230.751+1.477*j,.085,.174,1.451,.111,dark)
        for y in (-228.471,-224.821,-220.225):
            B(x,y,.139,.219,.636,.024,black)
            for j in range(16):B(x,y-.285+j*.038,.151,.227,.017,.02,iron)
    for x,y in [(147.409,-223.044),(149.624,-225.179),(150.391,-218.849),(154.591,-217.023),(147.312,-216.363),(151.019,-212.183),(145.863,-211.061),(157.469,-213.608)]:
        for j in range(22):
            xx,yy=x+r(-.445,.445),y+r(-.176,.176)
            stained_leaf(xx,yy,.116,r(-3,3),r(.031,.11),(pick(['6f4b29','857140','65502b','75412f','70623b']),'leaf'))
    for x,y,sx,sy in [(151.978,-210.474,.64,.51),(152.083,-211.48,.719,.448),(157.318,-213.247,.94,.539),(145.252,-211.301,.61,.824)]:
        rim=[]
        for j in range(51):
            t=tau*j/51
            q=1+.087*sin(t*3-.4)+.125*cos(5*t)+r(-.103,.103)
            rim.append((x+cos(t)*sx*q,y+sin(t)*sy*q,.115))
        for j in range(51):
            tri((x,y,.115),rim[j-1],rim[j],('977a53','road'))
    # An abandoned sand pail and its wire bail under the bench.
    C(156.391,-217.114,.114,.122,.188,red,18)
    C(156.391,-217.114,.302,.131,.024,('d1aa61','matte'),18)
    C(156.391,-217.114,.323,.109,.006,('573c2a','concrete'),18)
    tube([(156.391+.126*cos(j*pi/15),-217.114-.089*sin(j*pi/15),.27+.095*sin(j*pi/15)) for j in range(16)],.006,steel)
    for j in range(51):
        blooms(139+j*.672,r(-195.95,-195.32),.066,r(.84,1.52),j%7==0)
    for j in range(14):
        blooms(143+r(-.24,.24),-215.6+j*.576,.066,r(.31,.78),j%4==2)
    for x,y in [(145.302,-211.2),(152.604,-205.842),(160.102,-207.32),(167.5,-211)]:
        for j in range(5):
            a=r(0,tau)
            blooms(x+cos(a)*r(.36,.75),y+sin(a)*r(.36,.74),.115,r(.17,.42))
    for x,y in [(150.902,-221.344),(146.354,-222.735)]:
        for j in range(4):blooms(x+r(-.3,.3),y+r(-.41,.41),.065,r(.18,.48),j%6==3)
    pool(148.785,-225.054,.111,.843,.371,'817861')
    pool(149.647,-218.418,.111,.94,.381,'817861')
    pool(154.596,-214.587,.118,.96,.481,'816a50')
    pool(151.733,-211.149,.123,.302,.133,'816a50')
    pool(147.931,-213.292,.118,.794,.314,'816a50')
    rng.setstate(saved)
    swing(152,-211)
    slide(157.55,-210.333)
    # Small cuboid climbing frame with mixed faded finishes.
    for x in range(3):
        for y in range(3):
            u=149.643+.877*x;v=-202.348+.868*y
            C(u,v,.11,.031,2.314,jade)
            L(u,v,2.433,.044,.044,.049,red)
            for j in range(4):
                h=.687+j*.577
                if x<2: R((u,v,h),(u+.877,v,h),.026,red)
                if y<2: R((u,v,h),(u,v+.868,h),.026,blue)
    # Seesaw at rest.
    for dy in [-.194,.194]:C(155.735,-201.651+dy,.109,.086,.699,jade)
    R((155.735,-201.927,.8),(155.735,-201.372,.8),.058,steel)
    R((153.793,-201.651,.32),(157.677,-201.651,1.432),.094,wood,10)
    for x,z in [(153.796,.329),(157.678,1.43)]:
        B(x,-201.651,z+.09,.439,.326,.066,wood)
        C(x,-201.651,z+.16,.026,.227,red)
        R((x,-201.833,z+.39),(x,-201.454,z+.39),.027,red)
    # Patches of loose topsoil and shallow hollows underneath the seat.
    for x,y in [(151.954,-210.505),(152.137,-211.433),(157.54,-213.14)]:
        L(x,y,.113,.483,.265,.009,('786142','road'),16,4)
    for i in range(570):
        x=r(138,175.8);y=r(-229,-193)
        z=.119 if (y<-216.34 or x<161.99) else .079
        stained_leaf(x,y,z,r(-3,3),r(.024,.111),(pick(['82723e','82652e','786d38','8f864c','49622f']),'leaf'))
    for i in range(2400):
        x,y=r(138.34,175.4),r(-227.79,-194.5)
        if -219.51<y<-216.27 or 161.702<x<164.36 or (145<x<161.5 and y>-216.34 and y<-197.42) or (146.8<x<150.2 and y<-217.15):continue
        h=r(.071,.206)
        for j in [-1,0,1]:
            dx=r(-.048,.048)
            tri((x+dx,y,.059),(x+dx+.024,y,.059),(x+dx+.041*j,y+.022,h),(pick(['7e853f','414d26','606a35','596b40']),'grass'))
    for x,y,h in [(141,-224,7.8),(152.7,-225.191,6.2),(167,-224,8.4),(173,-222,7.8),(139.9,-215,8.3),(145.3,-211.2,7.2),(152.6,-205.84,9.4),(160.1,-207.32,8.7),(167.5,-211,6.6),(172.52,-206.9,7.5),(141.7,-201,6.3),(146,-195.4,8.9),(157.3,-195.1,6.3),(170,-195.3,7.4)]:
        tree(x,y,h)
# Original two-colour exhibition sheets, lightbox artwork and title cards. The
# shared texture atlas stores the printed matter without baking the lighting.
def prints():
    global tiles
    tiles={}
    y0=geo._top+7
    geo._top+=480
    x0=6
    assert geo._top<geo.atlas.height
    for i in range(6):
        W,H=(548,432) if i==0 else (336,448)
        cream='#f2e4ba'; ink='#262e37'; orange='#bb472c'
        bg=['#eee5cf','#282844','#cf3926','#e0d1ae','#dfd2b5','#165452'][i]
        tile=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(tile)
        def title(t,x,y,w,h,c,f=0):
            for n,ch in enumerate(t):
                glyph=geo._letter(ch,f).crop((17,18,162,163)).resize((int(w),int(h)),Image.Resampling.LANCZOS)
                tile.paste(c,(round(x+n*w),round(y)),glyph)
        if i==0:
            # Curved CRT silhouette, blue • green • red with a white lightning motif.
            d.rounded_rectangle((10,29,537,401),radius=51,fill='#18191c')
            colors=['#22427f','#208454','#c4332b']
            for X in range(24,525):
                Y=int(43+39*((X-274)/257)**2)
                d.line((X,Y,X,430-Y),fill=colors[min(2,(X-24)//167)])
            for k in range(2):
                x=47+165*k
                pts=[(x,135),(x+158,135),(x+158,187),(x+107,187),(x+107,295),(x+48,295),(x+48,187),(x,187)]
                d.polygon(pts,fill='#f6f1dd',outline='#202327',width=6)
            d.polygon([(360,135),(417,135),(444,223),(470,135),(528,135),(477,296),(410,296)],fill='#f6f1dd',outline='#202327',width=6)
            d.polygon([(42,343),(215,314),(207,335),(352,313),(337,331),(508,307),(308,358),(318,335),(163,365),(176,343)],fill='#fdf8dc',outline='#252525',width=4)
        if i==1:
            for j in range(59):
                t=j*tau/59
                d.line((168,199,168+500*cos(t),199+500*sin(t)),fill='#655878',width=2)
            title('台視歌唱比賽',53,21,39,32,cream,1)
            for k in range(5):
                u=49+k*60;v=138+int(20*cos(k*1.56))
                for radius,c in [(28,'#bd502a'),(23,'#f6a02f'),(17,'#fce9a1')]:
                    d.ellipse((u-radius,v-radius,u+radius,v+radius),fill=c)
            title('五燈獎',21,207,100,118,'#a93639',1)
            title('五燈獎',18,196,100,118,'#ffda76',1)
            for j in range(5): d.line([16,346+j*13,320,302+j*13],fill=cream,width=2)
            for j in range(4):
                u=46+j*65; v=377-j*8-(j%3)*13
                d.ellipse((u-10,v-5,u+8,v+6),fill=cream)
                d.line((u+8,v,u+8,v-39),fill=cream,width=4)
            title('歡迎報名參加',69,411,33,23,cream,0)
        if i==2:
            for j in range(14):
                t=j*tau/14
                d.polygon([(155,231),(155+480*cos(t),231+480*sin(t)),(155+480*cos(t+.134),231+480*sin(t+.134))],fill='#e28c35')
            d.ellipse((17,87,323,382),fill='#253c55')
            title('台視綜藝節目',46,18,41,34,'#f2ecd1',0)
            for x,y,txt in [(38,94,'強棒'),(74,222,'出擊')]:
                title(txt,x+6,y+8,121,137,orange,1)
                title(txt,x,y,121,137,'#ffe6a3',1)
            title('邀您一同動腦',67,396,34,29,cream,0)
        if i in (3,4,5):
            fg=ink if i!=5 else cream
            title('臺北市立社會教育館',24,21,32,27,fg,0)
            if i==3:
                d.ellipse((165,70,275,180),fill=orange)
                for j,c in enumerate(['#778475','#566b66','#324848']):
                    x=[(k*12,161+28*j+int(21*cos(k*.36+j*.8)+8*sin(k*1.58))) for k in range(30)]
                    d.polygon(x+[(347,285),(0,285)],fill=c)
                title('山水畫展',18,298,74,86,ink,2)
            if i==4:
                for j in range(16):
                    d.line((66+j*6,65,96+j*12,259),fill='#832e26',width=4+j%3)
                d.ellipse((157,89,262,201),fill=ink)
                d.ellipse((185,119,231,169),fill='#bb8744')
                title('絲竹雅集',17,281,76,92,'#8b3322',0)
            if i==5:
                for j in range(5):
                    d.rectangle((47+j*19,83+j*19,294-j*19,258-j*19),outline='#d49852',width=6)
                title('攝影聯展',16,286,75,84,cream,1)
            title('六月　歡迎參觀',39,397,37,29,fg,0)
        geo.atlas.paste(tile,(x0,y0))
        tiles[i]=(x0/geo.atlas.width,y0/geo.atlas.height,(x0+W)/geo.atlas.width,(y0+H)/geo.atlas.height)
        x0+=W+12
def poster(x,y,z,w,h,index,north=0):
    a,b,c,d=tiles[index]
    j=1 if not north else -1
    N=(0,-j,0)
    for u,v in ((-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)):
        geo._v((x+j*w*u*.5,y,z+h*v*.5),N,geo._col(('ffffff','sign')),(a if u<0 else c,d if v<0 else b))
def signboard(x,y,z,north,arts):
    a=1 if north else -1
    for dx in [-1.841,1.841]:
        C(x+dx,y,z,.066,2.37,jade)
        C(x+dx,y,z,.135,.244,dark)
    B(x,y,z+1.457,4.122,.128,1.915,jade)
    B(x,y,z+2.448,4.359,.463,.093,iron)
    B(x,y,z+2.516,4.254,.323,.051,steel)
    S(x,y+.073*a,z+2.16,1.442,.294,'展覽公告欄' if arts else '節目預告','325047','f3e6ae',north)
    for k in range(4):
        xx=x+(k-1.5)*.967
        if not arts and k>=2:
            # The two outer papers are visitor notices, avoiding tiled duplicates.
            bg,fg=(('d7c7a2','513b2c') if k==2 else ('783934','e9dac3'))
            B(xx,y+.074,z+1.329,.806,.017,1.079,(bg,'matte'))
            rows=(['觀眾須知','錄影入場','請憑票券','依序入座','保持安靜'] if k==2 else
                  ['台視服務','來賓請至','警衛室','辦理登記','謝謝合作'])
            for j,txt in enumerate(rows):
                S(xx,y+.091,z+1.684-.179*j,.662 if not j else .711,.127 if j else .167,txt,bg,fg,1,0)
        elif arts and k==3:
            B(xx,y-.075,z+1.311,.779,.019,1.03,('ddd2ac','matte'))
            S(xx,y-.089,z+1.675,.572,.112,'開館時間','ddd2ac','832a21')
            for h,txt in enumerate(['上午九時','至下午五時','週一休館','請保持安靜']):
                S(xx,y-.089,z+1.456-.129*h,.488,.093,txt,'ddd2ac','2d3528')
        else:
            poster(xx,y+.079*a,z+1.326,.821,1.09,(k+3) if arts else (1+k%2),north)
        for dx in (-.368,.369):
            R((xx+dx,y+.073*a,z+1.833),(xx+dx,y+.095*a,z+1.833),.009,gold)
def windows(x,y,z,w,h,n,north=False):
    a=1 if north else -1
    B(x,y,z,w,.133,h,black)
    for j in range(n):
        u=x+(j-(n-1)*.5)*w/n
        B(u,y+.077*a,z,w/n-.053,.036,h-.122,(pick(['35423e','2e3937','464846','334140','475351']),'glass'))
        B(u-w/n*.5,y+.084*a,z,.071,.182,h,steel)
        if rng.random()<.125:
            B(u,y+.112*a,z+h*.243,w/n-.135,.026,h*.365,('ada995','cloth'))
    B(x+w*.5,y+.086*a,z,.067,.181,h,steel)
    for t in (-.5,.318,.5): B(x,y+.094*a,z+t*h,w+.074,.155,.084,steel)
    B(x,y+.112*a,z-h*.5-.051,w+.186,.359,.102,dark)
def plaza(x,y,w,d):
    B(x,y,.047,w,d,.145,('a49b8b','concrete'))
    n=int(w/2.711);m=int(d/2.711)
    for j in range(n):
        for k in range(m):
            B(x+(j-(n-1)*.5)*w/n,y+(k-(m-1)*.5)*d/m,.112,w/n-.012,d/m-.012,.025,(pick(['a29d8f','98978b','a39e8e','afac9a']),'concrete'))
    for j in range(163):
        stained_leaf(x+r(-w*.49,w*.49),y+r(-d*.49,d*.49),.128,r(0,tau),r(.026,.081),('786644','leaf'))
def hall(tree):
    B(339,58,.05,113.93,91.923,.127,('868577','concrete'))
    plaza(339,23,113.9,21.98)
    # Theatre volume and recessed foyer on the Bade Road frontage.
    tile=('ae7658','tile')
    wall=('b69776','mosaic')
    B(322,62,12.476,52.703,58.285,24.72,tile)
    B(322,75,23.346,31.347,21.757,14.841,wall)
    B(322,75,30.77,31.855,22.522,.356,con)
    B(322,62,24.714,53.193,59.07,.55,con)
    B(322,30,15.358,52.831,7.128,18.313,tile)
    B(322,26.311,6.312,53.136,.351,.57,con)
    B(322,26.283,24.463,53.356,.423,.481,con)
    for j in range(26):
        u=296.64+j*2.033
        B(u,26.333,15.484,.067,.277,17.655,('936445','tile'))
    for j in range(8):
        B(322,26.33,7.842+j*2.08,52.781,.257,.061,('8d614b','tile'))
    for x in [296.64,301.764,342.266,347.36]:
        B(x,29.36,3.361,1.147,6.73,6.348,wall)
        B(x,29.36,.574,1.207,6.81,.95,dark)
    for x in [302.787,341.237]:
        B(x,26.156,14.361,3.888,.288,6.448,('513a2a','metal'))
        poster(x,25.995,14.361,3.679,6.173,3 if x<317 else 5)
    # Horizontal return and deep ceramic-clad overhead marquee.
    B(322,27.434,5.68,42.144,10.425,.684,dark)
    B(322,27.428,5.91,42.432,10.641,1.233,('726457','matte'))
    B(322,22.014,5.816,42.208,.163,1.196,('4a4036','metal'))
    S(322,21.924,5.831,6.78,.862,'文化活動中心','493e34','eddca9',font=0)
    for k in range(17):
        B(302.04+2.49*k,25.593,5.274,.138,6.771,.072,steel)
        B(302.04+2.49*k,25.334,5.202,.572,.566,.047,('c7c4ab','matte'))
    B(322,26.101,9.267,28.721,.338,2.711,('956347','tile'))
    marquee(322,25.916,9.353,24.731,1.776,'臺北市立社會教育館')
    for k in range(4):
        B(322,21.638+.36*k,.17+.078*k,38.651,1.552-.289*k,.105+.156*k,grit)
    B(322,28.21,.418,38.631,10.954,.617,ter)
    for side in (-1,1):
        for x in [322+side*8.21,322+side*16.725]:
            B(x,24.134,3.02,.741,.849,4.613,wall)
            B(x,24.134,1.078,.791,.897,.681,con)
            B(x,24.134,5.061,.951,.951,.316,tile)
        for x in [322+side*8.194,322+side*18.301]:
            R((x,20.81,1.038),(x,22.837,1.733),.036,steel)
            for j in range(4):C(x,21.031+j*.462,.183+j*.152,.025,.919,steel)
        xx=322+side*13.145
        B(xx,29.682,2.833,5.773,6.446,4.693,clay)
        windows(xx,26.454,2.381,3.83,1.738,3)
        S(xx,26.423,3.871,2.07,.478,'售票處' if side<0 else '服務臺','663b2a','f2dfb2')
        B(xx,26.236,1.49,4.036,.772,.117,con)
        for j in [-1,1]:
            R((xx+j*.483,26.148,1.893),(xx+j*.483,26.258,1.893),.113,black,20)
    for j in range(12):
        x=322+(j-5.5)*1.338
        B(x,31.208,3.01,1.279,2.94,4.641,black)
        windows(x,29.678,3.008,1.292,4.297,1)
        B(x,29.467,1.072,1.309,.113,.254,('79523c','metal'))
        B(x,29.441,3.263,1.302,.127,.092,copper)
        xx=x+(.494 if j%2==0 else -.494)
        R((xx,29.33,1.606),(xx,29.33,2.64),.029,gold)
        for z in [1.621,2.621]:R((xx,29.334,z),(xx,29.592,z),.025,gold)
    for x in [311.91,332.002]:
        signboard(x,23.049,.728,0,True)
    # Administration, workshops and gallery wing.
    B(371,58,11.9,45.343,60.388,23.59,white)
    for i in range(6):
        z=2.372+i*3.807
        for j in range(7):
            x=352.144+j*6.278
            windows(x,27.735,z,5.521,2.472,4)
            B(x-3.059,27.561,z,.372,1.136,3.892,tile)
        B(371,27.401,z+1.569,45.76,1.835,.385,con)
    B(371,58,23.768,45.94,61.118,.422,con)
    B(369,67,25.018,15.94,17.35,3.735,dark)
    for x in (291,302,342,355,367,382):
        bed(x,20.142,7.165,1.239,.12)
        bench(x,17.802,.124,1)
    for x,y,h in [(289,16,8.4),(297,25,8.8),(349,16.5,8.3),(361,17.99,6.9),(381,23,9.7)]:tree(x,y,h)
    for x in [299.4,339.7,368.6,387]:lamp(x,16.548)
    for x,y in [(310.255,16.08),(318.029,19.666),(323.994,18.71),(333.136,15.89)]:
        pool(x,y,.131,1.52,.456,'7b7568')
    bed(331.538,19.833,3.916,.912,.126)
    for x in [315.154,328.846,325.998,318.002]:
        C(x,23.652,.73,.29,.071,dark)
        C(x,23.652,.794,.295,.401,clay,16)
        C(x,23.652,1.181,.343,.091,ter,16)
        C(x,23.652,1.26,.288,.034,earth,16)
        blooms(x,23.652,1.277,.955)
    for j in range(4):
        x=319.771+1.48*j
        C(x,26.5,.73,.153,.043,steel)
        C(x,26.5,.77,.027,.902,al)
        L(x,26.5,1.667,.068,.068,.068,gold)
        if j!=3:
            tube([(x+k*.148,26.5,1.609-.267*sin(k*pi/10)) for k in range(11)],.031,('862f24','cloth'))

def studio_wing(x,west):
    n=10 if west else 11
    H=n*4.06+.992
    wall=('b9af95','mosaic') if west else ('b5aa90','tile')
    stripe=('7c5340','tile') if west else ('425f5b','tile')
    B(x,-57.31,H/2,27.394,42.91,H,wall)
    B(x,-57.31,H-.083,27.916,43.441,.465,grit)
    B(x+2,-62,H+1.572,12.534,18.2,3.412,con)
    B(x+2,-62,H+3.371,13.089,18.934,.276,grit)
    # Sound stages have few street openings. Offices flank the glazed end.
    for side in [-1,1]:
        B(x+side*13.618,-54.72,H*.478,1.157,35.163,H*.957,wall)
        for k in range(n):
            z=2.441+k*4.06
            B(x+side*13.798,-60,z,.131,31.623,.137,grit)
            for u in (-72,-69,-42,-39):
                B(x+side*14.211,u,z,.045,1.9,1.82,glass)
                B(x+side*14.412,u,z+1.04,.612,2.17,.145,con)
    for k in range(1,n):
        z=k*4.06+2.303
        for j in range(3):
            xx=x+(j-1)*8.254
            if (k<3 and j!=1) or (k in (4,5,7) and j==0):
                B(xx,-35.671,z,7.58,.456,3.896,wall)
                for i in range(6):B(xx-3.411+1.369*i,-35.418,z,.223,.382,3.89,grit)
            else:
                windows(xx,-35.818,z,7.283,2.552,6,True)
        if west:
            B(x,-35.709,z-1.624,25.651,.384,.525,stripe)
        else:
            B(x,-35.42,z-1.661,26.775,.976,.898,stripe)
        B(x,-35.508,z+1.543,26.735,1.044,.186,con)
    for i in range(4):
        xx=x-12.429+i*8.286
        B(xx,-35.281,H*.52,.682,1.345,H*.949,grit)
        B(xx,-34.571,H*.56,.321,.094,H*.832,stripe)
    for j in (-1,1):
        xx=x+j*8.42
        B(xx,-35.779,2.235,7.326,.254,4.451,blue)
        for k in range(39):B(xx,-35.627,.173+.105*k,7.293,.054,.021,steel)
    windows(x,-35.656,2.331,6.985,3.833,5,True)
    B(x,-34.517,4.498,27.638,4.352,.421,dark)
    B(x,-32.31,4.473,27.721,.14,.477,grit)
    for dx in (-12.49,-4.012,4.012,12.49):
        B(x+dx,-32.96,2.253,.515,.562,4.465,wall)
        B(x+dx,-32.96,.475,.562,.61,.925,dark)
    label='第五攝影棚' if west else '第一攝影棚'
    S(x,-32.227,4.49,3.38,.388,label,'bcb29b','273730',1)
    # Antenna with triangulated support legs.
    for dz in [0,1.33,2.66,3.99,5.32]:
        for j in range(3):
            t=j*tau/3
            tx,ty=x+4+.87*cos(t),-57+.87*sin(t)
            ux,uy=x+4+.87*cos(t+tau/3),-57+.87*sin(t+tau/3)
            z=H+3.459+dz
            R((tx,ty,z),(tx,ty,z+1.335),.046,red)
            R((tx,ty,z),(ux,uy,z+1.335),.031,al)
            R((tx,ty,z+1.335),(ux,uy,z+1.335),.036,al)
    C(x+4,-57,H+10.1,.082,5.383,al)
    # Painted studio panels over the solid spandrel. No photographs or portraits.
    xx=x+(8.255 if west else -8.255)
    B(xx,-34.96,9.469,6.359,.373,8.007,dark)
    poster(xx,-34.749,9.47,6.09,7.758,1 if west else 2,1)
    B(x,-35.198,H-3.342,21.785,.911,5.296,wall)
    S(x-1.685,-34.699,H-3.354,16.339,2.19,'臺灣電視公司','b7ae9e','283530',1,0)
    poster(x+8.373,-34.683,H-3.317,3.822,3.108,0,1)
def construction():
    # A partially complete centre wing in between the two working studios.
    for i in range(8):
        z=i*3.984+.204
        B(123,-61.473,z,28.061,33.143,.294,dark)
        for j in range(5):
            xx=109.441+6.79*j
            B(xx,-60.483,z+3.764,.46,30.994,.396,dark)
            for k in range(5):
                y=-45.445-7.559*k
                B(xx,y,z+1.998,.701,.687,3.952,con)
        B(123,-45.506,z+3.698,27.63,.661,.66,con)
        if i%3!=1:
            for j in range(4):
                x=112.928+6.73*j
                for k in range(3):
                    B(x,-45.946,z+.517+k*.74,5.172,.473,.726,('91543e','brick'))
    for j in range(5):
        for k in (-1,1):
            C(109.44+j*6.79+.257*k,-45.45,31.811,.025,2.014,iron)
            C(109.44+j*6.79+.257*k,-45.17,31.811,.022,1.864,iron)
    for k in range(2):
        y=-43.53+k*.922
        for j in range(14):
            u=109.541+2.069*j
            C(u,y,.108,.037,32.893,iron if j%2 else steel)
            if j<13:
                for i in range(8):
                    z=i*3.95+.411
                    R((u,y,z),(u+2.069,y,z+3.899),.026,iron)
                    R((u,y,z+3.899),(u+2.069,y,z),.024,steel)
        for j in range(16):
            z=.564+j*2
            R((109.38,y,z),(136.713,y,z),.029,steel)
            if k==0: B(123,y+.326,z-.041,27.771,.756,.125,wood)
    # Corrugated construction fence narrowed at the two wings.
    B(123,-35.449,1.367,26.713,.15,2.597,('527870','metal'))
    for k in range(194):
        B(109.813+k*.1368,-35.347,1.376,.049,.068,2.621,('698982','metal'))
    for k in [-1,1]:
        B(123+k*13.39,-39.98,1.408,.133,9.304,2.651,jade)
        for y in (-35.431,-37.611,-39.617,-41.762): C(123+13.38*k,y,.131,.079,2.86,iron)
    B(123,-35.439,2.734,26.763,.261,.139,al)
    B(123,-35.239,1.817,7.343,.127,1.194,('605747','wood'))
    S(123,-35.162,1.818,7.142,.985,'中央大樓新建工程','d6c596','703724',1)
def television(tree):
    B(123,-51,.05,89.978,77.943,.13,dark)
    plaza(123,-24.983,89.961,25.945)
    studio_wing(94.167,True)
    studio_wing(151.69,False)
    construction()
    # Local guard house and service returns. The forecourt keeps its open street edge.
    for side in [-1,1]:
        x=123+side*43.4
        B(x,-54,.741,.318,66.914,1.535,('939080','concrete'))
        for j in range(10): B(x,-22.8-6.711*j,1.044,.461,.451,2.028,ter)
        B(123+side*35.175,-20.9,.588,16.758,.39,1.058,('ac885e','tile'))
        B(123+side*35.175,-20.9,1.122,16.946,.541,.12,con)
        for j in range(58):
            B(123+side*(26.946+.286*j),-20.9,1.568,.031,.049,.943,iron)
        B(123+side*35.191,-20.91,2.033,16.712,.105,.071,steel)
    # A temporary site entrance between the occupied wings.
    for x in [116.1,130.6]:
        B(x,-24.239,2.34,.983,2.451,4.496,('b5a588','mosaic'))
        B(x,-24.237,.482,1.053,2.526,.763,dark)
        B(x,-24.251,3.876,1.664,3.613,.453,con)
    B(123.346,-24.23,4.676,17.963,3.529,1.742,('756655','matte'))
    B(123.346,-24.23,5.608,18.219,3.876,.174,al)
    B(123.346,-22.393,4.677,17.66,.194,1.522,('d1c9ab','mosaic'))
    marquee(122.307,-22.279,4.696,13.179,1.336,'臺灣電視公司',True)
    poster(129.955,-22.272,4.678,1.922,1.462,0,1)
    for k in range(5):
        B(117.58+k*2.831,-24.311,3.779,.944,.208,.063,('e2d9bf','matte'))
    for x in (117.443,128.843):
        for k in range(6):
            u=x+(k-2.5)*.229
            for j in (0,1):
                d=(1-2*j)*.236
                R((u-d,-24.443,.216),(u+d,-24.443,1.517),.026,steel)
        B(x,-24.447,1.58,1.765,.086,.124,blue)
        B(x,-24.447,.209,1.776,.103,.135,steel)
        for k in (-1,1):R((x+k*.719,-24.535,.207),(x+k*.719,-24.32,.207),.103,black)
    B(113.063,-24.46,1.798,4.746,3.473,3.432,white)
    B(113.063,-24.46,3.564,5.313,4.124,.192,dark)
    windows(113.043,-22.721,2.07,3.951,1.51,4,True)
    S(113.063,-22.685,3.134,1.467,.314,'警衛室','e2d4af','342e26',1,0)
    S(116.085,-22.981,2.431,.573,.264,'１０','25496c','d4d6bf',1,1)
    for x in [119.224,127.4]:
        C(x,-23.9,.126,.145,.163,dark)
        C(x,-23.9,.261,.091,.746,iron)
        C(x,-23.9,.909,.094,.151,('c99949','metal'))
        L(x,-23.9,1.068,.094,.094,.08,iron)
    B(113.033,-22.392,1.293,4.156,.681,.09,con)
    for j in range(3):
        B(112.177,-22.251,1.362+j*.046,.342,.234,.044,('cebb99','matte'),.12*j)
    for x,y in [(108.023,-21.608),(134.061,-21.201)]:signboard(x,y,.123,1,False)
    for x in [94.1,105.192,115.133,131.616,141.43,153.768]:
        bed(x,-29.682,5.833,.984,.123)
    for x in [99.291,140.669,151.36]:lamp(x,-17.75)
    for x,y in [(137.2,-15.1),(127.026,-19.883),(120.342,-21.1),(115.762,-18.879)]:
        pool(x,y,.131,1.507,.481,'726d65')
    for x in (112.228,131.801):
        bed(x,-21.943,2.871,.813,.126)
    for x,y,h in [(90,-17.461,6.28),(106.14,-16.253,7.01),(156.88,-18.6,8.152)]:tree(x,y,h)

def build(tree):
    rng.seed(7586)
    prints()
    def greens(x,y,h):
        # A lighter crown is sufficient for background trees.
        full=(x,y) in {(141,-224),(152.7,-225.191),(145.3,-211.2),(152.6,-205.84),(160.1,-207.32),(297,25),(349,16.5)}
        if full: tree(x,y,h)
        else: tree(x,y,h,False)
    park(greens);hall(greens);television(greens)
