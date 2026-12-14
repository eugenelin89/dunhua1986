"""1986 Taipei storefronts. All geometry is generated in metres, in a local frame facing south."""
from geo import *
import geo
import math, random
from math import sin,cos,pi
R = random.Random(1986)
pick=R.choice
rand=R.uniform
rail=('514942','metal')
iron=('373634','rust')
brass=('a98352','metal')
tin=('918e80','metal')
dust=('908677','concrete')
shadow='251f1c'
wood=('794c33','wood')
teak=('49301f','wood')
paper=('ddd4b6','cloth')
terracotta=('a15337','concrete')
brick=('9c5640','brick')
aqua=('628275','wood')
tiles=['c9b99e','b4b9a9','c7c7bb','bcb198','c5ac81','d2beaf','acafa6','c9c4ae','b6aca3']
palette=[('eee3c8','a32d22'),('ae3827','f6e4ad'),('33564e','f4e3ae'),('f3dfb0','243e56'),('903125','efda84'),('ede2ca','22241f'),('2d5572','efdfc4')]
# All store names are set dressing.
shops=[
('永祥商店','菸酒雜貨','日用百貨　食油　罐頭',0),
('新光照相館','照相','證件快照　沖洗放大',1),
('建成五金行','五金','水電材料　家用五金',5),
('松山西藥房','西藥房','中西藥品　衛生材料',0),
('福記牛肉麵','牛肉麵','水餃　榨菜肉絲麵',1),
('明德鐘錶行','鐘錶','精修各國名錶',2),
('春發米店','白米','蓬萊米　在來米',4),
('雅美理髮廳','理髮','理髮　修面　洗髮',6),
('吉興電器行','電器','電視機　冰箱　電扇',0),
('宏益書局','書局','文具用品　參考書',2),
('龍泉茶莊','茶莊','凍頂烏龍　包種茶',4),
('光明洗衣店','洗衣','乾洗　染整　熨燙',3),
('美華布莊','布莊','各式花布　學生制服',1),
('萬福餅舖','餅舖','訂製喜餅　糕餅',0),
('永興車行','車行','自行車　修理',6),
('協和棉被店','棉被','訂製棉被　床單',3),
('老張麵店','切仔麵','陽春麵　餛飩湯',0),
('錦華百貨行','百貨','服飾　日用品',1),
('隆昌水電行','水電','承裝　修理',6),
('東昇皮鞋店','皮鞋','手工皮鞋　訂做',4),
('南興木器行','木器','桌椅　傢俱',2),
('一心印刷所','印刷','名片　喜帖',3),
('榮華麵包店','麵包','西點　蛋糕',0),
('佳音唱片行','唱片','唱片　錄音帶',6),
('三合豆漿店','豆漿','燒餅　油條　飯糰',1),
('日新玻璃行','玻璃','玻璃　明鏡',5),
('光華眼鏡行','眼鏡','驗光　配鏡',3),
('義成蔘藥行','蔘藥','南北藥材　四季補品',4),
('新生鞋行','鞋行','男鞋　女鞋',6),
('嘉興銀樓','銀樓','金銀飾品',1),
('林記鎖匙店','刻印','刻印　配鎖',0),
('長青文具行','文具','文具　紙張',3),
('東方西服號','西服','量身訂製',2),
('永盛汽車材料行','汽車材料','汽車零件　百貨',5),
('德昌行','雜糧','糧食　油品',1),
('仁愛診所','診所','內科　小兒科',0),
('小博士租書店','漫畫出租','武俠小說　漫畫',5),
('三和布行','布行','棉布　毛料',4),
('朝日電機行','電機','馬達修理',6),
('松泰食品行','食品','糖果　餅乾',1),
]
def axis(x,y,r):
    global ox,oy,ca,sa,rot
    ox,oy,ca,sa,rot=x,y,round(cos(r)),round(sin(r)),r
def p(x,y,z):
    return (ox+x*ca-y*sa,oy+x*sa+y*ca,z)
def b(x,y,z,w,d,h,m,r=0):
    box(p(x,y,z),(w,d,h),m,rot+r)
def a(x,y,z,u,v,q,t,m,n=6):
    rod(p(x,y,z),p(u,v,q),t,m,n)
def g(x,y,z,rx,ry,rz,m):
    ball(p(x,y,z),(rx,ry,rz),m,8,5)
def q(v0,v1,v2,v3,m):
    quad(p(*v0),p(*v1),p(*v2),p(*v3),m)
def s(x,y,z,w,h,txt,bg,fg,r=0,vert=False,font=0):
    sign(p(x,y,z),w,h,txt,bg,fg,rot+r,vert,font)
def plant(x,y,z,S=1):
    pot=pick([terracotta,('84796c','concrete'),('815440','plaster')])
    a(x,y,z,x,y,z+.24*S,.13*S,pot,10)
    a(x,y,z+.20*S,x,y,z+.25*S,.155*S,pot,10)
    a(x,y,z+.25*S,x,y,z+.26*S,.135*S,shadow,10)
    z+=.25*S
    for i in range(15):
        ang=rand(0,6.28)
        dx,dy=cos(ang)*S,sin(ang)*S
        S1=rand(.25,.78)
        l=rand(.14,.43)
        m=(pick(['364623','63753b','32492b','798943','8c9554']),'leaf')
        def blade(t,k):
            radius=.047*max(0.,sin(t*pi))**.75*(.92+.26*cos(i))
            return (x+dx*l*t+dy*radius*k,y+dy*l*t-dx*radius*k,
                    z+S*(1.71*S1*t-(1.04*S1+.065)*t*t-radius*abs(k)*.42))
        for side in [-1,1]:
            for j in range(5):
                t=j*.2
                q(blade(t,0),blade(t,side),blade((j+1)/5,side),blade((j+1)/5,0),m)
def drape(x,y,z,w,h,m,edge=False):
    phase=rand(0,3)
    def knot(i,j):
        return (x+w*(i/18-.5)+j*.026*cos(phase+i*.18),
            y+.027*cos(i*1.68+phase+.2*j)+.014*sin(i*2.32)*j,
            z-j*h-.041*sin(i*pi/18)+j*.017*cos(i*.9+phase))
    breaks=[0,.52,.879,.902,.933,.946,1] if edge else [0,.5,1]
    for i in range(18):
        for j,t in enumerate(breaks[:-1]):
            u=breaks[j+1]
            tex=(('ab604b' if phase<1.42 else '586f70'),'cloth') if edge and j in (2,4) else m
            q(knot(i,t),knot(i+1,t),knot(i+1,u),knot(i,u),tex)
def window(x,y,z,w,h,frame,bars=False):
    b(x,y+.002,z,w,.052,h,teak)
    n=4 if w>1.9 else 3
    for i in range(n):
        u=x-w*.5+(i+.5)*w/n
        b(u,y-.033,z,w/n-.027,.027,h-.09,(pick(['2e3839','3c4541','455353','353536','353e3f','4b504e']),'glass'))
        if R.random()<.22:
            drape(u,y-.051,z+h/2-.06,w/n-.05,h-.18,(pick(['847c69','847467','535c56']),'cloth'))
        b(u-w/n/2,y-.064,z,.043,.064,h,frame)
    b(x+w/2,y-.064,z,.05,.06,h,frame)
    for dz in [-h/2,h*.27,h/2]:
        b(x,y-.064,z+dz,w+.05,.063,.056,frame)
    b(x,y-.068,z-h/2-.045,w+.23,.18,.083,dust)
    if bars:
        for i in range(1,int(w*7)):
            xx=x-w/2+i*w/int(w*7)
            b(xx,y-.165,z,.017,.023,h,iron)
        for dz in [-h/2,-.17,.17,h/2]:
            b(x,y-.164,z+dz,w,.028,.025,iron)
        for xx in [x-w/2,x+w/2]:
            b(xx,y-.138,z,.023,.135,h,iron)
def doorplate(x,y,z,number):
    b(x,y,z,.207,.018,.15,('afb9ae','metal'))
    s(x,y-.014,z,.194,.139,str(number),'1f4468','f0f2e6',font=1)
def barber_pole(x,y,z):
    m=('dfdbca','matte')
    for j in [0,1]:
        a(x,y,z+j*.782-.066,x,y,z+j*.782+.064,.124,rail,16)
        b(x,y+.132,z+.781*j,.063,.356,.048,rail)
    a(x,y,z,x,y,z+.779,.10,m,20)
    for j in range(5):
        def knot(t,r):
            an=t*2*pi+j*pi
            return (x+.105*cos(an),y+.105*sin(an),z+.056+.11*j+t*.174+.058*r)
        for h in range(20):
            q(knot(h/20,0),knot((h+1)/20,0),knot((h+1)/20,1),knot(h/20,1),
              (('a13127' if j%2==0 else '345a73'),'matte'))
    g(x,y,z+.915,.133,.133,.125,tin)
def board(w,i,f,hanging,city):
    name,short,service,c=shops[i]
    bg,fg=palette[c]
    font=pick([0,1,0,2])
    if i in (6,10,13,27,32): name=name[::-1]
    hh=pick([.69,.78,.91,.81])
    y=-.097-.027*(i%5)
    # Undersized timber nameplates coexist with full-width tin light boxes.
    plank=i in (6,10,12,13,20,24,27,31,34)
    if plank: hh=.725
    if i==6: bg,fg='795332','eed9a7'
    if i==4: bg,fg='f1dbb4','8a2118'
    if i==12: bg,fg='38504a','e2d6ac'
    if i==27: bg,fg='39231a','d2ab6e'
    if i==24: bg,fg='e2c789','613422'
    x=(w*.035 if i%2 else -.15) if plank else 0
    bw=(w-.28 if i%3 else w-.63) if not plank else min(w-.92,.953*len(name))
    z=f-.456-.048*(i%4)+.056*int(plank)
    edge=wood if plank else rail
    b(x,y/2,z,bw,.025-y,hh,edge)
    b(x,y-.016,z,bw-.071,.014,hh-.074,(bg,'wood' if plank else 'metal'))
    s(x,y-.029,z,min(bw-.155,len(name)*hh*1.25),hh-.125,name,bg,fg,font=font)
    for side in [-1,1]:
        b(x,y-.025,z+side*(hh*.5-.022),bw+.017,.043,.036,teak if plank else tin)
        for v0 in [-1,1]:
            a(x+(bw*.5-.062)*side,y-.022,z+v0*(hh*.5-.059),
              x+(bw*.5-.062)*side,y-.043,z+v0*(hh*.5-.059),.009,rail)
    if plank:
        for k in [-1,1]:
            u=x+k*bw*.32
            b(u,-.016,f-.24,.055,.054,.592,rail)
    if hanging:
        v=rand(.71,1.00)
        ht=rand(1.89,2.45) if len(short)<4 else 2.82
        u=rand(.65,.9)
        X=-w*.5+.28
        Z=f+rand(-.03,.39)+ht*.43
        for dz in [-.39,.39]:
            b(X,-.4,Z+dz*ht,.047,.96,.051,iron)
            a(X,0,Z+dz*ht+.19,X,-.55,Z+dz*ht,.013,iron)
        b(X,-u,Z,.18,v,ht,rail)
        for side in [-1,1]:
            s(X+.095*side,-u,Z,v-.062,ht-.074,short,bg,fg,side*pi/2,True,font)
        a(X,0,Z+ht*.68,X,-u-.33,Z+.48*ht,.009,iron)
        b(X,-u,Z+ht*.5,.21,v+.037,.027,tin)
def shelf(x,y,z,w,i,decorate=True):
    if decorate:
        b(x,y+.12,z+1,w,.045,2,teak)
        for side in [-1,1]: b(x+side*w*.5,y,z+1,.04,.31,2,wood)
    colors=['8f3726','a9703d','987341','875b34','7b8b77','5e472d','a29b74','61715f','bab18b']
    for j in range(5):
        if decorate: b(x,y,z+j*.45,w,.33,.035,wood)
        u=x-w*.5+.03
        while u<x+w*.5-.18:
            h,d=rand(.15,.39),rand(.093,.18)
            c=pick(colors)
            if decorate: b(u+d*.5,y-.018,z+j*.45+.019+h*.5,d,.207,h,c)
            if R.random()<.66:
                accent=pick(colors)
                if decorate: b(u+d*.5,y-.125,z+j*.45+h*.48,d*.9,.012,h*.32,accent)
            u+=d+rand(.008,.047)
def hardware(x,y,z,w):
    # Paint tins face outwards. A short roll of hose hangs above the shelf.
    b(x,y+.21,z+1,w,.036,2,teak)
    for side in [-1,1]: b(x+side*w*.5,y,z+1,.039,.42,2,wood)
    for j in range(5):
        h=z+.421*j
        b(x,y,h,w,.442,.036,wood)
        for k in range(6):
            if (j*2+k)%8==2: continue
            xx=x+w*(k-2.5)*.157
            v=y-.079+.024*sin(k+j)
            tone=('8f3527','bc8a46','496d75','cbb283')[(j+k//4)%4]
            a(xx,v,h+.021,xx,v,h+.301,.108,(tone,'metal'),12)
            a(xx,v,h+.036,xx,v,h+.071,.111,tin,12)
            a(xx,v,h+.274,xx,v,h+.318,.111,tin,12)
            s(xx,v-.11,h+.178,.14,.116,'油漆','d5c18b','623825',font=1)
    for j in range(3):
        x0=x-.438
        points=[p(x0+.26*sin(k*pi/11),y-.31+j*.045,z+2.012+.269*cos(k*pi/11)) for k in range(23)]
        tube(points,.022,('456858','matte'),5)
    b(x-.438,y-.14,z+2.282,.063,.57,.055,rail)
    b(x-.438,y+.12,z+2.137,.063,.056,.336,rail)
def grocery(x,y,z,w,i):
    # Oil bottles, labelled tins and lidded jars. Hand-built profile of revolution.
    rng=random.Random(i+198)
    b(x,y+.138,z+1,w,.036,2,teak)
    for side in [-1,1]:
        b(x+side*w*.5,y,z+1,.04,.405,2,wood)
        for h in [.26,1.69]:
            b(x+side*w*.5,y-.209,z+h,.045,.018,.063,tin)
    def jar(x,y,h,r,H,bottle,label,product,L):
        mat=('315141','glass') if bottle else (('7d5737','glass') if L==3 else tin)
        cap=('b2311d','metal') if bottle else ('d7c9a7','metal')
        profile=[(1,.027,tin),(.98,.118,mat),(.991,.633,(label,'matte')),(.971,.725,mat)]
        if bottle: profile.extend([(.42,.81,mat),(.39,.944,mat),(.438,1.,cap)])
        else: profile.extend([(.934,.857,mat),(.91,.891,tin),(1.01,1,cap)])
        def point(j,R,H):
            t=j*pi/5
            return (x+r*R*cos(t),y+r*R*sin(t),h+H)
        R,U=.982,0
        for v,k,M in profile:
            for j in range(10): q(point(j,R,U),point(j+1,R,U),point(j+1,v,k*H),point(j,v,k*H),M)
            R,U=v,k*H
        for j in range(10):
            tri(p(x,y,h+H),p(*point(j,R,H)),p(*point(j+1,R,H)),cap)
        # Curve the paper texture around its jar. Each label has the same
        # font atlas coordinates as a flat tablet, but radial normals.
        angle=.178*sin(13.32*x+5*y)
        half_arc=min(.67,H*.098/r)
        fg='79221a' if label!='9c3823' else 'e2d4a6'
        u0,v0,u1,v1=geo._stamp(.084,.156,product,label,fg,True,0 if bottle else 1)
        for q0 in range(6):
            for di,dj in ((0,0),(1,0),(1,1),(0,0),(1,1),(0,1)):
                t=(q0+di)/6
                rad=angle+(t*2-1)*half_arc
                xyz=p(x+r*1.015*sin(rad),y-r*1.015*cos(rad),h+(.173+.414*dj)*H)
                norm=(sin(rad+rot),-cos(rad+rot),0)
                geo._v(xyz,norm,geo._col(('ffffff','sign')),(u0+(u1-u0)*t,v1 if not dj else v0))
    for j in range(5):
        h=z+j*.436+.023
        b(x,y,h-.015,w,.416,.036,wood)
        b(x,y-.207,h-.018,w-.039,.016,.047,('976242','wood'))
        K=(j+i)%5
        n=[8,12,9,7,11][K]
        items=['餅乾','醬油','肉鬆','花生','米酒'] if i==0 else ['菜脯','豆油','花生','梅子','醋']
        for k in range(n):
            if (j*5+k+i*2)%17==1: continue
            u=x+(w-.103)*((k+.5)/n-.5)
            v=y+rng.uniform(-.117,-.035)
            H=(.341,.324,.164,.312,.37)[K]*rng.uniform(.91,1.035)
            r=(w-.112)/n*rng.uniform(.365,.452)
            label=('c4ac6b','e5d5a1','9c3823','ddd0ac','e6c982')[(K+int(k>n*.62))%5]
            jar(u,v,h,r,H,K in (1,4),label,items[K],K)
            if K==2 and k%3: jar(u,v,h+H,r,H,False,label,items[K],K)
        if K%2==0:
            xx=x+(-.61 if K==0 else .23 if K==2 else -.22)
            b(xx,y-.231,h-.016,.212,.015,.111,paper)
            s(xx,y-.24,h-.016,.201,.105,items[K],'e4d1a8','453022',font=2)
def goods(x,y,z,w,i):
    # Small sets with a rounded CRT, side speaker and channel knobs.
    fat=1 if i==8 else 0
    b(x,y+.26,z+.94,w,.04,1.88,teak)
    for k in [-1,1]: b(x+w*.5*k,y,z+.93,.04,.59,1.89,teak)
    for j in range(4):
        h=z+.558*j+.11
        b(x,y,h,w,.614,.052,tin if not fat else wood)
        if fat:
            for k in range(2):
                xx=x+(k-.5)*.823
                if (j,k) in ((2,0),(3,1),(0,1)):
                    # Table radio with a fabric grille and a horizontal dial.
                    b(xx,y,h+.192,.589,.349,.307,('ac8f5f','wood'))
                    b(xx,y-.182,h+.193,.526,.04,.246,('473930','cloth'))
                    for g0 in range(9):
                        b(xx-.23+g0*.037,y-.201,h+.198,.011,.01,.191,wood)
                    b(xx+.181,y-.204,h+.241,.144,.019,.066,('cec795','matte'))
                    for g0 in [-1,1]:
                        a(xx+.182+g0*.044,y-.213,h+.138,xx+.182+g0*.044,y-.245,h+.138,.026,brass)
                    continue
                b(xx,y,h+.26,.683,.426,.45,teak if (j+k)%2 else wood)
                b(xx,y-.232,h+.26,.638,.044,.418,iron)
                b(xx+.24,y-.264,h+.26,.121,.039,.395,tin)
                for r in range(6):
                    b(xx+.24,y-.286,h+.091+r*.024,.102,.012,.013,iron)
                for r in [.305,.399]:
                    a(xx+.24,y-.274,h+r,xx+.24,y-.313,h+r,.037,rail,9)
                b(xx-.065,y-.259,h+.26,.442,.035,.341,('536059','glass'))
                g(xx-.065,y-.273,h+.26,.22,.061,.166,('606760','glass'))
        else:
            for k in range(7):
                u=x+(k-3)*.226
                g(u,y-.136,h+.091,.098,.103,.054,(('a76232' if (j+k)%2 else 'bc8448'),'matte'))
                if j%2==0:
                    g(u,y-.142,h+.134,.053,.061,.018,('e2b679','matte'))
    if not fat:
        for side in [-1,1]:
            for xx in [-1,1]:
                b(x+w*.5*xx,y+.28*side,z+.93,.034,.047,1.88,tin)
        b(x,y-.265,z+1.925,w+.035,.13,.131,wood)
        s(x,y-.336,z+1.923,1.04,.112,'麵包　西點','b18b62','452d1d',font=0)
def store(w,d,f,i,clad,city):
    name,short,service,c=shops[i]
    frame=pick([teak,aqua,wood,rail,tin])
    b(0,5.7,.051,w-.008,11.4,.104,('a59d8e','mosaic'))
    b(0,(d+2.1+11.5)/2,f*.5,w-.03,11.5-d-2.1,f,clad)
    b(0,d+2.08,1.66,w-.19,.12,3.11,shadow)
    b(0,d*.5+1.1,f-.19,w-.011,d+2.2,.31,dust)
    for side in [-1,1]:
        x=side*(w/2-.1)
        b(x,d+1,f*.5,.19,2.16,f,clad)
        b(x,d,1.67,.27,.31,3.23,clad)
        b(x,.22,f*.5,.19,.42,f,clad)
        b(x,.22,.32,.21,.44,.61,dust)
        b(x,.22,f-.69,.218,.44,.25,dust)
    b(0,d-.05,2.95,w-.33,.37,.65,frame)
    if i%4!=2 or i==22:
        s(0,d-.246,2.92,min(w-.47,.636*len(service)),.43,service,'d0c09d','64271c',font=0)
    if city:
        doorplate(w*.5-.147,d-.167,1.81,65+2*round(ox/5.925))
    else:
        doorplate(w*.5-.147,d-.167,1.81,2*int(abs(ox+oy)%60)+1)
    if i==7: barber_pole(-w*.5+.136,-.286,1.823)
    if i in (0,34):
        x=-w*.5+.108
        b(x,-.011,1.734,.18,.027,.886,('cbbe91','wood'))
        text='菸酒公賣' if i==0 else ('雜糧' if i==34 else '理髮')
        if i!=7: s(x,-.028,1.734,.164,.864,text,'e2d39c','773325',vert=True,font=2)
    if i in (4,16,24):
        # The price board is tied to the shop window mullions.
        x=-w*.225
        b(x,d-.149,1.506,1.39,.045,1.07,wood)
        items={4:['紅燒牛肉麵','清燉牛肉麵','水餃','小菜'],16:['切仔麵','米粉湯','燙青菜','油豆腐'],24:['燒餅油條','鹹豆漿','飯糰','蛋餅']}[i]
        for j,txt in enumerate(items):
            u=x+.453-j*.31
            s(u,d-.177,1.503,.236,.932,txt,'e3cdaa','6d241a',vert=True,font=0)
        for k in [-1,1]:
            a(x+k*.574,d-.151,2.03,x+k*.606,d-.123,2.441,.009,iron)
    if i in (12,18,25,28,31,37):
        color=pick(['737b72','657575','857561','80584b'])
        b(0,d,1.38,w-.34,.105,2.59,(color,'rust'))
        for j in range(32):
            b(0,d-.053,.15+j*.08,w-.36,.023,.016,('524c42','metal'))
        b(0,d-.09,.21,w-.36,.062,.11,iron)
    else:
        shelf(-w*.22,d+1.56,.12,w*.42,i)
        shelf(w*.29,d+1.55,.12,w*.30,i,i not in (0,2))
        if i==2: hardware(w*.29,d+1.55,.12,w*.3)
        if i==0: grocery(w*.29,d+1.55,.12,w*.30,i)
        ww=w*.44
        b(-w*.23,d,.46,ww,.18,.73,frame)
        window(-w*.23,d,1.72,ww,1.76,frame)
        b(w*.43,d+.02,1.39,.32,.121,2.6,frame)
        for dz in [.27,1.43,2.54]:
            b(w*.08,d+.44,dz,.05,.94,.067,frame)
        for dy in [0,.9]: b(w*.08,d+dy,1.4,.067,.067,2.49,frame)
        b(w*.08,d+.47,.65,.043,.9,.98,frame)
        b(w*.29,d+.89,.55,1.39,.51,.88,wood)
        b(w*.29,d+.89,1.,1.48,.57,.055,dust)
        if i%3!=1:
            for j in range(6):
                xx=w*.29-.48+.172*j
                a(xx,d+.76,1.03,xx,d+.76,1.22,.063,('6e5332','glass'),8)
                a(xx,d+.76,1.22,xx,d+.76,1.24,.066,brass,8)
        if i in (0,6,8,9,13,22,34,39):
            shelf(-w*.25,d-.28,.13,1.75,i,i not in (0,8,22,34))
            if i in (8,22): goods(-w*.25,d-.39,.13,1.75,i)
            elif i in (0,34): grocery(-w*.25,d-.317,.13,1.75,i)
    if R.random()<.69:
        plant(w*.5-.39,d-.51,.108,rand(.73,1.42))
    if i%3==1:
        x=w*.5-.52
        for j in range(3):
            b(x,d-.39,.25+.29*j,.48,.44,.28,('ab8057','wood'))
            b(x,d-.39,.25+.29*j,.08,.451,.283,('be996a','cloth'))
    if i%5==0:
        b(w*.47,d-.17,1.28,.15,.036,1.41,'a52920')
        s(w*.47,d-.195,1.28,.15,1.39,'生意興隆通四海','a7271f','241a16',vert=True,font=2)
    b(0,d*.54,f-.45,1.51,.19,.13,tin)
    a(-.69,d*.54,f-.55,.69,d*.54,f-.55,.035,('d6d5c2','matte'))
    board(w,i,f,(city and i%3!=2) or i in (0,3,4,7,9,13,16,21,24,35),city)
def laundry(w,y,z):
    col=['e3dcc6','888c93','b7ada2','ad7b62','d5d0c0','889693','c6c199','7b8896']
    a(-w*.4,y,z,w*.4,y,z,.013,rail)
    for xx in [-w*.39,w*.39]: a(xx,y,z,xx,y+.46,z+.36,.017,rail)
    u=-w*.36
    while u<w*.28:
        ww=rand(.36,.74)
        if u+ww>w*.39: break
        hh=rand(.54,1.23)
        drape(u+.5*ww,y,z-.008,ww-.069,hh,(pick(col),'cloth'),z<3.2 and ww>.44)
        for k in (.18,.82):
            b(u+k*ww,y-.016,z-.021,.027,.075,.119,wood)
        u+=ww+rand(.03,.19)
def terrace(w,z,i):
    # Independent seed keeps details on other addresses fixed.
    state=R.getstate()
    R.seed(937+i)
    X=w*.5-.21
    a(X,.15,z+.06,X,.61,z+.06,.049,dust)
    a(X,.61,z+.06,X,7.84,z+.06,.049,dust)
    a(X,7.84,z+.06,-1.1,7.84,z+.06,.049,dust)
    if i in (8,0,34,27,19,35,15,12,5):
        for x in [-1.713,1.713]:
            for y in [1.11,2.754]:
                b(x,y,z+.043,.398,.417,.086,dust)
                a(x,y,z+.082,x,y,z+1.738,.033,tin)
            a(x,.96,z+1.71,x,2.93,z+1.71,.028,tin)
        for y in (1.11,1.93,2.754):
            a(-1.86,y,z+1.695,1.86,y,z+1.695,.02,tin)
        for y in (1.11,2.754):
            for xx in [-1.19,-.253,.699]:
                drape(xx,y,z+1.68,rand(.526,.854),rand(.734,1.381),
                    (pick(['b58a6a','d5cdab','809199','bcb6a1','789994','a0675b']),'cloth'))
    if i in (3,22,6,2,13,18,17,10):
        X0,Y0=(-1.77,1.067) if i%2 else (-1.166,1.71)
        width=rand(2.37,3.759); depth=rand(2.76,4.13)
        color=pick([('69766f','metal'),('985f48','rust'),('7e8176','metal'),('53716d','metal')])
        for u in (X0,X0+width):
            for d in (0,depth):
                y=Y0+d
                h=z+1.996+.44*d/depth
                a(u,y,z,u,y,h,.034,rail)
                b(u,y,z+.08,.243,.235,.16,dust)
        for d in [0,depth/2,depth]:
            b(X0+width/2,Y0+d,z+1.955+.44*d/depth,width+.16,.056,.078,rail)
        for j in range(49):
            def knot(k,r):
                return (X0-.143+(width+.293)*k/49,Y0-.18+r*(depth+.36),z+1.98+.51*r+.05*(k%2))
            q(knot(j,0),knot(j+1,0),knot(j+1,1),knot(j,1),color)
    if i in (26,1):
        # A concrete cistern and plumbing replace two otherwise adjacent sheds.
        b(-.48,3.76,z+.327,1.995,1.463,.648,dust)
        b(-.48,3.76,z+.71,2.12,1.59,.141,('c5bbaa','concrete'))
        b(-.927,3.71,z+.813,.467,.474,.083,tin)
        a(.67,3.44,z+.067,.67,3.44,z+.897,.032,iron)
        a(.67,3.44,z+.897,.286,3.44,z+.897,.032,iron)
        a(.286,3.44,z+.897,.286,3.44,z+.757,.032,iron)
        a(.67,3.44,z+.067,w*.5-.21,3.44,z+.067,.032,iron)
        plant(-.32,1.638,z,.741)
        plant(.396,1.571,z,.962)
    if i in (5,8,22,3,34,12,4,19,9,2,16):
        x=-.5*w+.53
        b(x,2.41,z+.112,.462,3.516,.224,terracotta)
        b(x,2.41,z+.209,.493,3.573,.058,dust)
        for j in range(4): plant(x,1.15+j*.746,z+.244,rand(.84,1.37))
    if i in (7,16,24,1,4,13,6):
        b(.963,4.785,z+.177,1.33,.81,.368,('6c716c','concrete'))
        b(.963,4.785,z+.414,1.466,.893,.108,('bfbaae','concrete'))
        a(.726,4.785,z+.452,.726,4.785,z+.53,.158,rail)
    R.setstate(state)
def upper(w,depth,f,n,clad,i,city):
    # Tiled masonry spandrel, flat concrete roof, one stair bulkhead per pair.
    H=pick([2.89,3.05,3.15,3.02])
    roof=f+H*(n-1)
    bal=pick([True,True,False,True]) if not city else pick([True,False])
    enclosed=R.random()<.42
    setback=1.18 if bal else .25
    frame=pick([tin,aqua,teak,('a1947c','metal'),('56483a','wood')])
    trim=pick([clad,dust,('d4c8ae','tile'),('8f8170','concrete')])
    b(0,(depth+setback)/2,(f+roof)/2,w-.023,depth-setback,roof-f,clad)
    for side in [-1,1]:
        b(side*(w/2-.136),setback*.5,(roof+f)/2,.258,setback+.026,roof-f,clad)
    for j in range(n-1):
        z=f+j*H
        b(0,setback*.5,z,w-.008,setback+.28,.23,trim)
        b(0,-.139,z-.092,w-.013,.036,.064,dust)
        if bal:
            window(-w*.257,setback,z+1.30,w*.308,2.21,frame)
            window(w*.183,setback,z+1.55,w*.43,1.59,frame)
            if enclosed:
                b(0,.106,z+.53,w-.43,.17,.96,clad)
                b(0,.106,z+1.042,w-.39,.263,.09,trim)
            else:
                b(0,.105,z+.26,w-.45,.16,.34,clad)
                b(0,.105,z+1.052,w-.44,.069,.071,rail)
                b(0,.105,z+.53,w-.44,.03,.035,rail)
                for k in range(1,30):
                    xx=-(w-.46)/2+(w-.46)*k/30
                    b(xx,.105,z+.735,.022,.025,.618,rail)
            if R.random()<.29:
                for k in range(1,28):
                    xx=-(w-.46)/2+(w-.46)*k/28
                    b(xx,.105,z+H/2+.45,.017,.022,H-1.028,iron)
                for h in [1.33,2.46,2.68]:
                    b(0,.105,z+h,w-.44,.026,.029,iron)
            elif R.random()<.51: laundry(w,.24,z+2.36)
            if i==22 and j==1:
                # One balcony doubles as a drying area for the bakery apartment.
                snap=R.getstate()
                laundry(w*.85,.416,z+2.197)
                R.setstate(snap)
            if R.random()<.63:
                for k in range(R.randint(1,3)):
                    plant(-w*.39+k*.37,.122 if enclosed else .42,z+1.09 if enclosed else z+.12,rand(.64,1.03))
        else:
            for side in [-1,1]:
                window(side*w*.237,setback,z+1.49,w*pick([.342,.376]),1.65,frame,R.random()<.56)
            if R.random()<.33:
                xx=.29*w
                b(xx,.008,z+.961,.74,.61,.511,('c4b9a2','metal'))
                b(xx,-.3,z+.955,.61,.022,.39,iron)
                for k in range(10): b(xx,-.318,z+.78+k*.04,.616,.019,.017,tin)
                for k in [-1,1]:
                    a(xx+k*.29,-.269,z+.69,xx+k*.29,.268,z+.29,.019,rail)
        if j==0 and i in (0,7,16,22):
            # Corrugated sheet sun awnings, narrow folds at 7 cm pitch.
            for k in range(73):
                dx=(w-.32)/73
                u=-w*.5+.16+k*dx
                R.random() # preserve window and roof variation
                dd=.921
                color=('8b6b59','rust') if i%2 else ('678880','metal')
                v=z+.164+(k%2)*.026
                v2=z+.164+((k+1)%2)*.026
                q((u,.02,v),(u+dx,.02,v2),(u+dx,-dd,v2-.278),(u,-dd,v-.278),color)
            for side in (-1,1):
                a(side*w*.41,.025,z+.46,side*w*.41,-.85,z-.084,.015,iron)
    # Graded roof slab and coping, translucent drying lines, ribbed water cisterns.
    b(0,depth*.49-.1,roof,w+.024,depth+.42,.221,dust)
    for side in (-1,1):
        b(side*(w*.5-.12),depth/2,roof+.32,.162,depth,.64,dust)
    for y in [0,depth-.08]:
        b(0,y,roof+.353,w-.06,.18,.60,clad)
        b(0,y,roof+.676,w-.012,.26,.076,trim)
    x=w*.5-.208
    py=-.115
    a(x,py,.13,x,py,roof+.51,.054,pick([('979588','metal'),('876a51','rust'),('93927c','plaster')]),8)
    for k in range(n*2): a(x,py,.26+k*1.51,x,py,.319+k*1.51,.065,rail)
    # Reserve six sampler draws so the rest of the street stays stable.
    for _ in range(6): R.random()
    terrace(w,roof+.112,i)
    if i%3!=1:
        b(-.7,7.92,roof+1.18,2.78,3.87,2.31,clad)
        b(-.7,7.92,roof+2.366,3.08,4.21,.15,dust)
        b(-1.21,5.96,roof+1.13,.9,.089,2.03,frame)
        for k in range(4): b(-1.21,5.90,roof+1.71+.06*k,.72,.03,.036,rail)
        z=roof+2.45
        if i%2:
            a(-1.1,8,z,-1.1,8,z+1.42,.651,tin,18)
            for h in [.07,.41,1.,1.37]:
                a(-1.1,8,z+h,-1.1,8,z+h+.052,.682,rail,18)
            a(-1.1,8,z+1.42,-1.1,8,z+1.53,.238,tin,12)
            a(-1.1,8.655,z+.11,-1.1,8.655,z-.36,.027,rail)
        elif R.random()<.71:
            b(-.83,8,z+.66,1.99,1.97,1.32,dust)
            b(-.83,8,z+1.32,2.12,2.12,.13,clad)
    if i%4!=0:
        xx=rand(.5,2.02)
        h=roof+rand(2.9,5.1)
        a(xx,5,roof+.07,xx,5,h,.022,iron)
        a(xx-.91,5,h,xx+.91,5,h,.022,tin)
        for j in range(8):
            L=.812-j*.058
            u=xx-.91+.26*j
            a(u,5-L,h,u,5+L,h,.018,rail)
        for side in [-1,1]: a(xx,5,h-.57,xx+side*1.04,3,roof+.12,.007,iron)
    return H
def apartment(w,i,city=False,corner=False):
    f=3.75 if city else 3.49
    n=(4 if corner else pick([3,4,4,5,4])) if city else pick([2,3,3,4,4])
    clad=(pick(tiles),pick(['tile','concrete','mosaic','tile','plaster']))
    d=2.83 if city else pick([1.52,2.08,2.28,2.01])
    store(w,d,f,i,clad,city)
    H=upper(w,11.5,f,n,clad,i,city)
    return n,H,d,clad
