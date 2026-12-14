from geo import *
from math import sin,cos,pi,tau
import random
G=random.Random(612)
u=G.uniform;pick=G.choice
iron=('4e4941','rust');silver=('978e7b','metal');ash=('897e70','concrete');stain=('655d52','concrete')
def mid(a,b):return tuple((x+y)/2 for x,y in zip(a,b))
def sag(a,b,k=.64,d=.014):
    tube([tuple(x+(y-x)*i/12-(4*k*(1-i/12)*(i/12) if j==2 else 0) for j,(x,y) in enumerate(zip(a,b))) for i in range(13)],d,('24211d','matte'),4)
def pole(x,y,height=9.4):
    rod((x,y,0),(x,y,height),.137,ash,20)
    for h in [.32,1.8,5.4,height-2.42,height-.82,height-.32]:
        rod((x,y,h),(x,y,h+.07),.15,iron,10)
    for j in range(6):
        rod((x,y,.38+j*.19),(x,y,.47+j*.19),.143,('373027' if j%2 else 'c39235','matte'),20)
    for h in [height-.8,height-2.4]:
        box((x,y,h),(1.86,.09,.12),('584330','wood'))
        for off in [-.74,-.32,.32,.74]:
            rod((x+off,y,h),(x+off,y,h+.196),.038,iron)
            for j in range(3):
                z=h+.09+.043*j
                rod((x+off,y,z),(x+off,y,z+.026),.07,('706754','metal'))
    if u(0,1)>.4:
        rod((x+.42,y,5.63),(x+.42,y,6.55),.26,silver,14)
        for h in [5.66,6.29,6.51]:
            rod((x+.42,y,h),(x+.42,y,h+.046),.29,iron,14)
            box((x+.3,y,h),(.61,.135,.077),iron)
    s=-1 if x>0 else 1
    tube([(x,y,5.36),(x+s*.68,y,5.84),(x+s*1.14,y,5.84)],.033,silver)
    ball((x+s*1.17,y,5.82),(.38,.2,.1),silver,12,6)
    ball((x+s*1.17,y,5.76),(.324,.17,.074),'ded3b3',12,5)
import shops as sh, bikes
def tree(x,y,H=8,rich=True):
    r=random.Random(round(391*x+4917*y));v=r.uniform
    # Layered whorls with forked limbs and sprays of sun and shade leaves.
    close=rich and (x<-34 and 15<y<207 or 125<x<188 and -240<y<-177 or -126<x<-42 and 206<y<224 or 292<x<340 and y<60)
    medium=rich and (abs(x)<30 or y<=220)
    dark,mid,light=r.choice([('283c28','556a32','819144'),('243d2b','445d34','708642'),('333b22','666c2e','99a647'),('244133','425b2b','637931')])
    bark=(r.choice(['544939','60513c','453e36','70604d']),'wood')
    def at(a,t,d,z):return (a[0]+d*cos(t)*H,a[1]+d*sin(t)*H,a[2]+z*H)
    root=(x,y,-.01)
    stem=at(root,v(0,6),.028,v(.214,.337))
    def limb(a,b,ra,rb):
        if not close:
            rod(a,b,ra,bark,5);return
        from geo import _norm,_cross,_sub
        axis=_norm(_sub(b,a));i=_norm(_cross(axis,(1,0,0)));j=_cross(axis,i)
        for k in range(8):
            t=tau*k/7
            uv=[x*cos(t)+y*sin(t) for x,y in zip(i,j)]
            P,Q=[tuple(z+q*u for z,u in zip(p,uv)) for p,q in [(a,ra),(b,rb)]]
            if k:quad(lastP,P,Q,lastQ,bark)
            lastP,lastQ=P,Q
    limb(root,stem,H*.033,H*.021)
    for i in range(6 if close and (x,y)!=(-67,74) else 0):
        a=i*2.39+.35*sin(x+y+i)
        foot=at(root,a,.042,.022)
        toe=at(root,a+.22,.066,.011)
        limb(at(root,a,.019,.054),foot,.013*H,.0075*H)
        limb(foot,toe,.0075*H,.0049*H)
        limb(toe,at(root,a+.4,.10,-.012),.0049*H,.001*H)
    head=at(stem,v(0,6),.043,.251)
    limb(stem,head,.021*H,.009*H)
    for k in range(9 if close else 5):
        a=k*2.4+v(-.33,.33)
        joint=tuple(A+(B-A)*(k%6)/6 for A,B in zip(stem,head))
        elbow=at(joint,a,v(.047,.132),v(.037,.152))
        crotch=at(elbow,a+v(-.79,.79),v(.048,.138),v(.045,.144))
        limb(joint,elbow,H*.014,H*.009)
        limb(elbow,crotch,H*.0096,H*.0058)
        for j in range(4 if close else 3):
            t=a+j*1.71
            base=at(crotch,t,v(.076,.176),v(-.011,.206))
            limb(crotch,base,.0057*H,.0028*H)
            for l in range(6 if close else (4 if medium else 2)):
                angle=t+l*2.4
                tip=at(base,angle,v(.04,.15),v(.01,.146))
                if close:rod(base,tip,.0026*H,bark,4)
                shade=r.choice([dark,mid,mid,light])
                for m in range(38 if close else (19 if medium else 11)):
                    c=at(tip,v(0,6.28),v(.001,.112),v(-.062,.054))
                    w=v(.069,.158) if close else v(.15,.37) if medium else v(.28,.58)
                    d=v(0,tau);dx,dy=w*cos(d),w*sin(d);h=v(-.9,.85)*w
                    X,Y,Z=c
                    quad((X-dx,Y-dy,Z-h),(X+.53*dy,Y-.53*dx,Z+w*.28),(X+dx,Y+dy,Z+h),(X-.47*dy,Y+.47*dx,Z+w*.1),(r.choice([shade,mid,shade,light if h>0 else dark]),'leaf'))

def motor(x,y,ang,taxi=False,bus=False):
    P=bikes.Parking(x,y,ang); p=P.p; slab=P.slab
    glass=('334248','glass');paint=(pick(['965649','bda87e','6f8181','768d9a','d4ceb9','463e39']),'metal')
    if taxi:paint=(pick(['8d3824','496275','687965']),'metal')
    if bus:paint=('d7d1b9','metal')
    length=5.1 if bus else 2.19;w=1.18 if bus else .84
    slab((0,0,.52),(2*w,2*length,.39 if bus else .403),paint)
    slab((0,0,.28),(1.65*w,1.84*length,.13),('211f1f','matte'))
    if bus:
        slab((0,0,1.76),(2*w,2*length,2.14),paint)
        slab((0,0,1.16),(2*w+.01,2*length+.01,.334),('923429','metal'))
        slab((0,0,.82),(2*w+.03,2*length+.03,.08),('343e66','metal'))
        for s in (-1,1):
            for j in range(9):
                slab((s*(w+.01),j*1.11-4.44,2.06),(.044,1.01,.89),glass)
                slab((s*(w+.04),j*1.11-4.44,2.19),(.032,1.07,.038),silver)
            slab((0,s*(length+.01),2.02),(2.21,.03,1.19),glass)
        sign(p(0,length+.04,2.65),1.63,.264,'聯營公車','2c3637','e9dcb7',ang+pi)
    else:
        P.loft([[p(-w*s,Y,h),p(w*s,Y,h),p(w*s,Y,.68),p(-w*s,Y,.68),p(-w*s,Y,h)] for Y,h,s in [(-2.19,.73,.99),(-1.66,.83,1),(1.67,.81,1),(2.19,.73,.99)]],paint)
        P.loft([[p(-.785,Y,.77),p(-.675,Y*.586-.09,1.319),p(.675,Y*.586-.09,1.319),p(.785,Y,.77),p(-.785,Y,.77)] for Y in [-1.45,1.08]],glass)
        for s in (-1,1):
            Y=-1.45 if s<0 else 1.08
            quad(p(-.785,Y,.77),p(-.675,Y*.586-.09,1.319),p(.675,Y*.586-.09,1.319),p(.785,Y,.77),glass)
            for i in [-1,1]:P.pipe((.785*i,Y,.77),(.675*i,Y*.586-.09,1.319),.04,paint)
            P.pipe((.787*s,-.16,.776),(.68*s,-.16,1.32),.04,silver)
            slab((s*.849,0,.65),(.023,4.32,.032),silver)
            for a in (-1.16,-.01):slab((s*.85,a,.716),(.04,.154,.038),silver)
        slab((0,-.195,1.326),(1.383,1.529,.069),('ebe5d2','metal') if taxi else paint)
        if taxi:
            slab((0,-.18,1.43),(.524,.211,.155),'e1dcba')
            sign(p(0,-.069,1.43),.411,.138,'出租','eee5c7','92392a',ang+pi)
    for s in (-1,1):
        slab((0,s*(length+.043),.366),(2*w+.044,.12,.123),silver)
        slab((0,s*(length+.029),.598),(w,.032,.184),iron)
        for j in range(4):slab((0,s*(length+.055),.538+j*.04),(w,.02,.01),silver)
        for i in (-1,1):
            slab((i*w*.726,s*(length+.022),.62),(.321,.061,.162),('91261e' if s<0 else 'dbd6b1','glass'))
            yy=.62*length*s;z=.46 if bus else .298
            for radius,c,off in [(z,'252320',0),(z*.63,silver,.01),(z*.39,iron,.02),(z*.28,silver,.03)]:P.pipe((i*(w-.17),yy,z),(i*(w+.018+off),yy,z),radius,c,16)
def roads():
    box((0,0,-.06),(3200,3200,.118),('666461','road'))
    paint=('c3ba9e','concrete')
    for z in (0,390):
        for s in [-1,1]:
            for x in range(43,500,9):
                for d in [-1,1]:
                    box((s*x,z+d*3.46,.001),(3.35,.107,.004),paint)
                    box((s*x,z+d*.123,.001),(9,.09,.004),('c89532','concrete'))
        R=12 if z==0 else 15
        rod((0,z,-.01),(0,z,.21),R,ash,64)
        rod((0,z,.21),(0,z,.43),R-.28,('55613a','grass'),64)
        rod((0,z,.42),(0,z,1.3),3,ash,32)
        for i in range(57):
            a=i*tau/57; ball(((R-1.29)*cos(a),z+(R-1.29)*sin(a),.58),(1.08,.91,u(.38,.84)),(pick(['364d27','586428','435a31']),'grass'),6,4)
    for s in (-1,1):
        for y0,y1 in ((-334,-46),(44,340),(435,643)):
            y=(y0+y1)/2
            box((s*14.6,y,.082),(14,y1-y0,.18),ash)
            box((s*14.6,y,.183),(13.42,y1-y0-.7,.032),('636d38','grass'))
            for X in [3.42,25.55]:
                for Y in range(y0,y1,9):box((X*s,Y,.001),(.11,3.6,.004),paint)
            for j,yy in enumerate(range(y0+4,y1-3,9)):
                for xx in [10.17,18.8]:
                    tree(s*xx+u(-.65,.65),yy+u(-.86,.86),u(8.4,14),-5<yy<220)
                if j%3==0:
                    X=s*20.8
                    rod((X,yy,.13),(X,yy,9.15),.089,silver)
                    tube([(X,yy,9.06),(X+s*.48,yy,9.44),(X+s*1.66,yy,9.47)],.051,silver)
                    ball((X+s*1.7,yy,9.39),(.47,.24,.118),silver)
        for yy in [-164,107,302,545]:box((s*33,yy,.056),(4,293 if yy==-164 else (198 if yy==107 else (171 if yy==302 else 265)),.128),('afa694','concrete'))
        for i in range(2):
            for a,b in ((-520,-154),(-144,-35),(35,175),(185,407),(420,630)):
                box(((a+b)*.5,10.5*s+390*i,.055),(b-a,3,.13),('ad9f8e','concrete'))
        for x in (-41,41):
            for j in range(10):box((x,s*(j*.76+.82),.002),(3.3,.364,.006),paint)
    for y in (207.5,216.5):box((-90,y,.056),(110,3,.128),('978e81','concrete'))
    for i in range(102):
        X=-141+i*1.03
        for y in [209.03,214.97]:
            box((X,y,.068),(1.025,.181,.137),pick([ash,stain]))
            if i%6==1:
                yy=y+(.265 if y<212 else -.265)
                box((X,yy,.005),(.724,.34,.013),'333129')
                for j in range(14):box((X-.333+.05*j,yy,.021),(.018,.337,.02),iron)
    for x,y,txt,angle in [(-38,10.11,'八德路二段',0),(-33,205,'敦化北路',pi/2),(-37.8,215.5,'敦化北路四巷',pi/2),(171,-9.66,'八德路三段',pi),(-36,379,'南京東路三段',0)]:
        rod((x,y,0),(x,y,3.34),.043,silver)
        box((x,y,3),(2.01,.08,.416),silver,angle)
        for a in [angle,angle+pi]:sign((x+.045*sin(a),y-.045*cos(a),3),1.952,.38,txt,'2c5e47','eae8cb',a)
    for y,xs in [(215.25,[-142,-119,-91,-68,-45]),(-9.45,[194,220,243,272,294,319,339,363,383])]:
        for i,X in enumerate(xs):
            pole(X,y)
            if i:
                for k in range(5):
                    o=.28*(k-2);z=8.82 if k<3 else 7.16
                    sag((xs[i-1],y+o,z),(X,y+o,z),u(.4,.89),.015)
    for x in [-141,-122,-101,-85,-70,-56,-43]:tree(x,207.66,u(6.98,10.1))
    for i in range(500):
        x=u(-142,-34);y=pick([u(209.16,210.18),u(213.67,214.88)])
        d=u(0,tau);a=.097*cos(d);b=.097*sin(d)
        quad((x-a,y-b,.006),(x-b*.34,y+a*.34,.02),(x+a,y+b,.004),(x+b*.29,y-a*.29,.013),(pick(['857636','806847','986838','c7ad62']),'leaf'))
    for x,y in [(-68,211.4),(-111,212),(-84,3.7),(139,-3.2),(301,5.6)]:
        rod((x,y,0),(x,y,.008),.357,iron,36)
        for j in range(-6,7):box((x,y+j*.052,.012),(2*(.34**2-(j*.052)**2)**.5,.018,.007),stain)
    for x,y,a in [(-87,214.23,.56),(-90,214.17,.54),(-70,214.02,1.24),(-102,214.21,.93),(181,-7.6,2.9),(-33,115,.24),(181,-221,-.42)]:
        bikes.scooter(x,y,a)
    for x,y,a in [(-94.6,214.18,1.31),(-74.8,214.19,1.29),(-34,76,.03),(-33,125,.14),(310,-6.8,.31)]:
        bikes.bike(x,y,a)
    for x,y,a in [(-27,72,pi),(28,137,0),(-27,146,pi),(27,47,0),(69,-7.62,-pi/2),(172,-7.62,-pi/2),(256,7.5,pi/2),(331,-7.31,-pi/2),(-28,193,pi),(127,-236,0),(197,-195,pi),(-129,213,-pi/2)]:
        motor(x,y,a,x in (69,-28,127))
    for x,y,a in [(-25.4,46,pi),(25.5,178,0),(211,-6.89,-pi/2)]:motor(x,y,a,bus=True)
    for yy in range(188,236,8):tree(32,yy,u(9,13))
    for xx in [-33,32]:
        rod((xx,211,.04),(xx,211,7.4),.096,iron,12)
        for signum in [-1,1]:
            X=xx+signum*.78
            rod((xx,211,7.38),(X,211,7.41),.047,iron)
            ball((X,211,7.36),(.42,.27,.101),silver)
    # Uneven seams, storm runnels, repairs and moss where the arcade drains.
    for x0,y0,w,z in [(-144,215.31,105,.124),(-143,206.2,101,.123),(129,-240.58,46,.123)]:
        for j in range(int(w/1.92)):
            x=x0+1.92*j
            box((x,y0+1.27,z),(.009,2.55,.003),stain)
            if j%3:
                for n in range(G.randint(3,12)):
                    a=x+u(-.61,.62);b=y0+u(0,2.7)
                    quad((a-.043,b,z+.003),(a+.006,b+.024,z+.008),(a+.063,b-.02,z+.007),(a-.006,b-.021,z+.008),(pick(['94843a','836938','656133','584735']),'leaf'))
    for X,Y in [(-93.7,215.7),(-96.66,215.59),(-103,215.5),(-85.46,215.63),(-109,215.69),(153.25,-238.92),(155.65,-239.2)]:
        sh.axis(X,Y,0 if Y>0 else pi)
        for j in range(3):
            sh.plant(j*.375,u(.08,.42),.126,u(.89,1.85))
    for x,y in [(-97.21,217.71),(-96.72,217.68),(-93.5,217.7),(-93.2,217.32)]:
        sh.axis(x,y,0)
        sh.b(0,0,.27,.46,.342,.267,('9d7849','wood'))
        for j in [-1,1]:
            sh.b(0,j*.175,.338,.47,.013,.058,sh.wood)
            sh.b(j*.058,-.176,.27,.055,.01,.265,'c4ad80')
    for X in (-82,-90,-100,-106,-114):
        for i in range(4):
            x=X+u(-.82,.82);y=u(210.7,213.7)
            for j in range(9):
                q=x+u(-.092,.126);r=y+u(.014,.061)
                quad((x,y,.004),(q,r,.004),(q+.011,r,.004),(x+.012,y,.004),('3f3930','road'));x=q;y=r
