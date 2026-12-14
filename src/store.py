"""A walk-in provision shop, based on childhood memory. Dimensions in metres.
The local retail entrance is (0,0,0.12). Positive Y points towards the stockroom.
"""
from math import tau,pi,sin,cos,sqrt,atan2
from random import Random
import geo as g

R=Random(7506)
choose,ran=R.choice,R.uniform
metal=('535d57','metal')
iron=('393731','rust')
steel=('a7ada8','metal')
wood=('74462c','wood')
walnut=('4f3224','wood')
ash=('b18959','wood')
cream=('dfcfaa','matte')
jade=('305c55','metal')
black=('24251f','matte')
bronze=('a07a48','metal')
milk=('e1dabb','matte')
wall=('a89c85','plaster')
ink='37291f'
red='a63326'
paper='ecd99c'
glass=('657c73','glass')
gleam=('cbdbca','glass')
gold='c49a51'

def tint(c,f):
    return ''.join('%02x'%min(255,max(0,round(int(c[i:i+2],16)*f))) for i in (0,2,4))

class Unit:
    def __init__(self,x,y,r=0):
        self.x,self.y,self.r=x,y,r
        self.c,self.s=cos(r),sin(r)
    def p(self,x,y,z):
        return self.x+x*self.c-y*self.s,self.y+x*self.s+y*self.c,z
    def at(self,x,y,r=0):
        return Unit(*self.p(x,y,0)[:2],self.r+r)
    def b(self,x,y,z,w,d,h,m,r=0):
        g.box(self.p(x,y,z),(w,d,h),m,self.r+r)
    def rbar(self,a,b,r,m,n=8):
        g.rod(self.p(*a),self.p(*b),r,m,n)
    def pipe(self,line,r,m,n=6):
        g.tube([self.p(*u) for u in line],r,m,n)
    def disk(self,x,y,z,h,r,m,n=12):
        self.rbar((x,y,z),(x,y,z+h),r,m,n)
    def oval(self,x,y,z,a,b,c,m,n=9,k=6):
        g.ball(self.p(x,y,z),(a,b,c),m,n,k)
    def face(self,a,b,c,d,m):
        g.quad(self.p(*a),self.p(*b),self.p(*c),self.p(*d),m)
    def sign(self,x,y,z,w,h,text,bg=paper,fg=ink,font=0,vert=False):
        g.sign(self.p(x,y,z),w,h,text,bg,fg,self.r,vert,font)
    def horizontal(self,x,y,z,w,h,label,bg,fg,font=0):
        a,b,c,d=g._stamp(w,h,label,bg,fg,False,font)
        code=g._col(('ffffff','sign'))
        for i,j in ((-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)):
            g._v(self.p(x+i*w*.5,y+j*h*.5,z),(0,0,1),code,(a if i<0 else c,d if j<0 else b))
    def skin(self,x,y,z,profile,m,n=12,lo=0,hi=tau):
        def pt(i,t):
            h,r=profile[t]
            a=lo+(hi-lo)*i/n
            return x+r*sin(a),y-r*cos(a),z+h
        for i in range(n):
            for j in range(len(profile)-1):
                self.face(pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1),m)
    def ring(self,x,y,z,r,w,m,n=20):
        self.skin(x,y,z,[(0,r),(w*.5,r+w*.4),(w,r)],m,n)
    def curved_label(self,x,y,z,r,h,angle,label,bg,fg,font=0,n=10):
        a,b,c,d=g._stamp(r*angle,h,label,bg,fg,False,font)
        q=g._col(('ffffff','sign'))
        for i in range(n):
            for u,v in ((0,0),(1,0),(1,1),(0,0),(1,1),(0,1)):
                t=(i+u)/n
                s=(t-.5)*angle
                g._v(self.p(x+r*sin(s),y-r*cos(s),z+(v-.5)*h),
                     (sin(s+self.r),-cos(s+self.r),0),q,(a+(c-a)*t,b if v else d))
    def blossoms(self,x,y,z,r,colour):
        for j in range(5):
            a=tau*j/5
            self.rbar((x+.51*r*sin(a),y,z+.51*r*cos(a)),(x+.51*r*sin(a),y-.004,z+.51*r*cos(a)),.357*r,colour,11)
        self.rbar((x,y-.004,z),(x,y-.008,z),.183*r,'e3b85c',10)
    def shell(self):
        # Shop remains open to the sidewalk. Separated structural bays and shutter tracks.
        b=self.b
        b(0,5,.073,8,10,.094,('a59c87','concrete'))
        for i in range(20):
            for j in range(25):
                b(-3.8+i*.4,j*.4+.2,.123,.397,.397,.006,(tint('adab9b',ran(.85,1.05)),'concrete'))
        for s in (-1,1):
            b(s*3.917,5,1.92,.163,10,3.66,wall)
            b(s*3.818,5,.269,.04,10,.29,('516c60','tile'))
            b(s*3.767,-.169,1.843,.433,.441,3.568,('c2a476','mosaic'))
            b(s*3.766,-.175,.395,.446,.464,.56,('756e61','concrete'))
            for x in (1.344,3.511):
                b(s*x,.01,1.602,.064,.143,2.961,metal)
                b(s*x,-.067,1.643,.026,.026,3,iron)
            b(s*2.408,.019,.496,2.142,.148,.762,('855135','wood'))
            b(s*2.408,.012,.894,2.143,.219,.052,wood)
            for j in range(5):
                b(s*(1.361+.527*j),0,1.614,.035,.088,1.458,wood)
            b(s*2.416,0,2.337,2.182,.157,.089,wood)
            self.rbar((s*3.752,-.133,3.475),(s*3.752,-2.274,2.763),.022,iron)
            self.rbar((s*3.752,-.168,2.057),(s*3.752,-2.182,2.775),.023,metal)
        b(0,9.87,1.92,8,.251,3.69,wall)
        b(0,5,3.696,8,10,.22,('beb7a7','plaster'))
        for x in (-2.415,0,2.415):
            w=2.614 if not x else 2.133
            n=9 if not x else 12
            for j in range(n):
                z=3.433-.079*j
                b(x,-.027,z,w,.139,.078,('6f837a','metal'))
                b(x,-.101,z-.03,w,.013,.014,('415a50','rust'))
                b(x,-.107,z+.021,w,.004,.006,steel)
            b(x,-.035,z-.044,w,.182,.058,iron)
            b(x,-.122,z-.041,.148,.027,.055,metal)
        b(0,-.005,3.493,7.4,.32,.315,metal)
        for x in (-3.24,-1.5,1.5,3.25):
            self.rbar((x,.11,3.458),(x,-2.208,2.843),.019,iron)
        # Faded fabric, staggered seams, bowed edges and beads of runoff.
        def aw(t,u):
            return (u-.5)*7.716,-.116-2.148*t,3.34-.616*t-.09*sin(pi*t)-.035*sin(pi*u)-.013*cos(124*u+2*t)
        for i in range(120):
            a,c=i/120,(i+1)/120
            clr='567b72' if i//5%2==0 else 'cabd91'
            for j in range(7):
                m=(tint(clr,ran(.923,1.029)),'cloth')
                self.face(aw(j/7,a),aw(j/7,c),aw((j+1)/7,c),aw((j+1)/7,a),m)
            def hem(u):
                x,y,z=aw(1,u)
                return x,y+.018*cos(91*u),z-.141-.052*sin(u*pi*24)**2
            self.face(aw(1,a),aw(1,c),hem(c),hem(a),(tint(clr,.93),'cloth'))
            self.rbar(hem(a),hem(c),.0042,('77573d','cloth'),4)
            if R.random()<.33:
                x,y,z=hem(a)
                self.oval(x,y,z-.006,.005,.005,.009,gleam,5,3)
        self.rbar((-3.853,-2.228,2.647),(3.853,-2.228,2.647),.021,metal)
        # Hand-lettered enamel blade and fascia. Red flowers are scenic guesses.
        b(0,-2.225,3.185,7.664,.054,.777,('4f3e33','rust'))
        b(0,-2.255,3.153,7.625,.008,.78,('e5d3ab','metal'))
        self.sign(0,-2.263,3.151,6.04,.747,'櫻 花 林 雜 貨 店','e5d3ab','832820',0)
        for s in (-1,1):
            self.blossoms(s*3.387,-2.269,3.149,.284,'b6544d')
            b(0,-2.268,3.153+s*.377,7.61,.022,.031,jade)
            b(s*3.366,-2.139,3.377,.052,.177,.06,metal)
            b(s*3.778,-2.268,3.153,.028,.022,.762,jade)
            b(s*3.367,-1.076,3.425,.066,1.969,.062,metal)
            for x in (.72,1.982,3.095,3.742):
                self.rbar((s*x,-2.287,3.514),(s*x,-2.3,3.514),.012,iron)
        for j in range(30):
            x=ran(-3.756,3.756)
            b(x,-2.283,2.781,ran(.004,.053),.009,ran(.007,.033),('654638','rust'))
        b(3.555,-1.012,4.988,.172,1.31,2.546,iron)
        for s in (-1,1):
            side=self.at(3.648*s if s==1 else 3.46,-1.01,s*pi/2)
            side.sign(0,0,4.988,1.263,2.44,'櫻花林','813029','efdda9',0,True)
            self.rbar((3.571,-1.166,4.937+s*1.02),(3.571,.05,4.937+s*1.02),.04,iron)
        # Flats above the store.
        b(0,5.43,8.287,7.994,9.13,9.08,wall)
        for level in range(3):
            z=3.767+level*3
            b(0,.245,z,7.989,1.673,.203,('b3a684','concrete'))
            for k in (-1,0,1):
                b(3.87*k,.312,z+1.565,.198,1.33,3.02,('bca57f','mosaic'))
            for s in (-1,1):
                cx=1.922*s
                b(cx,.772,z+1.385,3.186,.247,2.286,wood)
                for j in range(5):
                    x=cx+(j-2)*.607
                    b(x,.637,z+1.384,.571,.056,2.129,(choose(['374b4c','485656','354647']),'glass'))
                    b(x,.608,z+1.962,.597,.062,.038,metal)
                b(cx,-.431,z+.42,3.749,.16,.765,('91634e','tile'))
                b(cx,-.418,z+.821,3.749,.21,.076,('c2b999','concrete'))
                b(cx,-.424,z+1.151,3.749,.059,.055,jade)
                for j in range(24):
                    x=cx+(j-11.5)*.151
                    b(x,-.423,z+.979,.019,.025,.355,jade)
                if s==(1 if level==1 else -1):
                    self.rbar((cx-1.63,-.216,z+2.49),(cx+1.63,-.216,z+2.461),.011,steel)
                    for j,m in enumerate(['b6b396','728588','a88365','c6b49a']):
                        x=cx-1.27+j*.706
                        for i in range(16):
                            def end(q,t):
                                return (x+.572*q,-.242+.026*sin(19*q+2*t),z+2.473-t*(.68+.127*j+.03*cos(19*q)))
                            self.face(end(i/16,0),end((i+1)/16,0),end((i+1)/16,1),end(i/16,1),(m,'cloth'))
                        for dx in (.045,.474):b(x+dx,-.254,z+2.484,.022,.055,.108,ash)
        b(0,4.704,12.869,8,10.625,.212,('b5ac98','concrete'))
        b(0,-.427,13.293,7.982,.161,.72,wall)
        b(1.41,5.119,14.067,3.946,4.105,2.316,wall)
        b(1.41,5.12,15.277,4.164,4.21,.176,('afa895','concrete'))
        self.disk(-1.74,3.15,12.94,1.85,.658,steel,18)
        for z in (13.11,13.62,14.16,14.76):self.disk(-1.74,3.15,z,.029,.69,metal,18)
    def bottle(self,x,y,z,family=0,opened=False,n=9):
        # Returnable soda bottle (not a modern screw cap).
        colours=['3e6756','62432c','3c7061','7b5531']
        tone=tint(colours[family],ran(.8,1.12))
        self.skin(x,y,z,[(0,.029),(.01,.033),(.134,.033),(.157,.029),(.179,.019),(.205,.014),(.231,.013)],(tone,'glass'),n)
        self.ring(x,y,z+.224,.015,.007,('759483','glass'),n)
        if opened:
            self.disk(x,y,z+.227,.002,.011,black,n)
        else:
            self.disk(x,y,z+.23,.009,.015,('b63928' if family!=1 else 'cca74c','metal'),n)
        if not opened or ran(0,1)>.71:
            label=['黑松','沙士','汽水','醬油'][family]
            self.curved_label(x,y,z+.105,.0336,.044,1.884,label,'ebdbaf',red if family!=3 else ink,1,6)
        self.rbar((x-.021,y-.026,z+.032),(x-.021,y-.026,z+.074),.0017,gleam,4)
    def crate(self,x,y,z,shade,filled=True):
        b=self.b
        b(x,y,z+.012,.467,.344,.024,shade)
        for s in (-1,1):
            b(x+.231*s,y,z+.132,.019,.352,.251,shade)
            for h in (.062,.174):b(x,y+.169*s,z+h,.462,.015,.088,shade)
            for q in (-1,1):
                b(x+.224*s,y+.162*q,z+.145,.038,.032,.253,shade)
        self.sign(x,y-.179,z+.176,.294,.065,'黑松汽水',shade[0],'ebd5ac',1)
        if filled:
            for i in range(6):
                for j in range(4):
                    if ran(0,1)>.19:
                        self.bottle(x+(i-2.5)*.073,y+(j-1.5)*.077,z+.023,choose([0,0,1,2]),True,7)
    def cooler(self):
        # Distance glints and edge gaskets define the clear portions in this opaque renderer.
        b=self.b
        b(0,.329,1.021,1.119,.563,1.802,('b9c7b4','metal'))
        b(0,.032,1.162,1.033,.044,1.393,('42615b','glass'))
        for j in range(4):
            z=.511+.312*j
            b(0,-.063,z,1.007,.224,.024,steel)
            for i in range(10):
                if (i+j*2)%13:
                    self.bottle(-.428+i*.095,-.054,z+.013,(j+int(i>6))%3)
        for s in (-1,1):
            b(s*.53,-.081,1.153,.071,.234,1.48,steel)
            b(s*.504,-.184,1.165,.019,.03,1.42,iron)
            b(s*.234,-.172,1.18,.006,.004,1.302,gleam)
        for z in (.478,1.809):
            b(0,-.155,z,1.11,.082,.048,steel)
        b(0,-.122,1.919,1.111,.136,.191,('8b3726','metal'))
        self.sign(0,-.195,1.921,.997,.153,'黑 松 汽 水','9b3525','efe3c1',1)
        for j in range(8):b(0,-.014,.206+j*.026,.823,.138,.01,metal)
        b(.46,-.24,1.176,.035,.048,.409,steel)
        for k in range(360):
            x,z=ran(-.493,.493),ran(.531,1.79)
            r=ran(.001,.0065)
            if abs(x)<.25 and k%4:continue
            self.oval(x,-.176,z,r,r*.65,1.41*r,gleam,5,3)
            if k%9==3:self.rbar((x,-.177,z),(x+.003,-.177,z+ran(.016,.051)),.0013,('849b9a','glass'),4)
    def freezer(self):
        b=self.b
        b(0,0,.547,1.644,.72,.854,('d6cfad','metal'))
        b(0,-.364,.586,1.619,.026,.478,('72989a','metal'))
        self.sign(0,-.385,.593,1.564,.337,'手 工 冰 棒','72989a','f2e9c4',0)
        b(0,0,.974,1.682,.776,.044,steel)
        for i in range(2):
            x=(i-.5)*.815
            b(x,0,.999,.801,.702,.043,('495852','glass'))
            for s in (-1,1):
                b(x+s*.388,0,1.027,.018,.702,.035,steel)
                b(x,s*.341,1.027,.788,.018,.035,steel)
            b(x,-.26,1.041,.175,.042,.056,steel)
            if i==1:continue
            for j in range(6):
                for k in range(3):
                    tone=choose(['d8c398','8d4736','828444','e1c484'])
                    xx=x-.301+j*.119
                    yy=-.211+k*.207
                    b(xx,yy,1.029,.077,.151,.022,(tone,'matte'),.034*sin(j))
                    b(xx,yy-.084,1.026,.014,.058,.016,ash)
                    self.horizontal(xx,yy,1.041,.06,.084,{'8d4736':'紅豆','828444':'綠豆'}.get(tone,'牛奶'),tone,'ffebbb')
        for _ in range(118):
            x,y=ran(.044,.767),ran(-.317,.305)
            r=ran(.002,.007)
            self.oval(x,y,1.021,r,r*1.6,r,gleam,5,3)
    def packet(self,x,y,z,i=0,h=.196,w=.137):
        name,c,band,fg=[('科學麵','245492','f5e6b9','b3341f'),('乖乖','39834b','f2cf76','8e2419'),('花生糖','bc4331','e8d2a6','84241d'),('蝦條','c65e26','e3b73b','84211d'),('蜜餞','922f26','d49f51','5e2919'),('王子麵','edd068','f6dc84','ae2d19')][i]
        # Crimped packet edges and an inflated centre.
        shear=ran(-.12,.12)
        def pt(a,b,f):
            return (x+w*(a*.5*(1-.084*sin(b*pi))+shear*b),y+f*(.003+w*.23*sin(b*pi)*(1-.44*a*a)+.002*cos(17*b+10*a)),z+h*b+.007*a*b)

        rows=[0,.09,.24,.51,.81,.92,1]
        for aa,bb in zip(rows,rows[1:]):
            for f in (-1,1):
                for u,v in [(-1,-.65),(-.65,.65),(.65,1)]:
                    self.face(pt(u,aa,f),pt(v,aa,f),pt(v,bb,f),pt(u,bb,f),(tint(c,ran(.88,1.05)) if aa not in (0,.92) else band,'matte'))
                self.face(pt(f,aa,-1),pt(f,aa,1),pt(f,bb,1),pt(f,bb,-1),(c,'matte'))
        self.sign(x+.6*w*shear,y-.24*w-.003,z+.614*h,.847*w,.244*h,name,band,fg,1)
        self.sign(x+.33*w*shear,y-.229*w,z+.331*h,.503*w,.103*h,['香脆可口','奶油椰子','手工精製','香酥','甘甜','乾吃'][i],c,'f3deb7' if i in (0,1,2,3,4) else ink,0)
    def jar(self,x,y,z,index):
        name,shade,cc,h,levels=[
            ('蜜餞','754d49',['622823','723320','83432e','502522'],.267,6),
            ('水果糖','357976',['e0aa29','b8372a','dd8443','ebdeaf','569c72'],.254,5),
            ('花生糖','a43225',['c19e5c','c68038','d6ad63'],.299,7),
            ('牛奶糖','425d81',['efdcac','f7eaca','dcc591'],.237,5)
        ][index]
        r=.099
        profile=[(.007,.087),(.019,r),(.035,r+.001),(h-.06,r),(h-.028,.078),(h-.009,.078)]
        self.disk(x,y,z,.013,.093,glass,24)
        self.ring(x,y,z+.013,.097,.009,gleam,28)
        self.ring(x,y,z+h-.028,.076,.009,gleam,28)
        self.skin(x,y,z,profile,('77968d','glass'),14,1.508,tau-1.508)
        self.skin(x,y,z,profile,('99aea5','glass'),6,1.26,1.515)
        self.skin(x,y,z,profile,('99aea5','glass'),6,-1.515,-1.26)
        for a,w in ((-.857,.063),(-.792,.017),(.813,.032),(.995,.009),(.438,.014)):
            self.skin(x,y,z,profile,gleam,1,a,a+w)
        for a,d in [(-.725,.053),(.829,.019)]:
            self.skin(x,y,z,[(h-.082,.101),(h-.06,.102),(h-.031,.081)],('eee9d7','light'),3,a,a+d)
            self.skin(x,y,z,[(.009,.095),(.021,.101),(.052,.102)],('cfdacf','light'),3,a,a+d*.68)
        self.skin(x,y,z,[(.021,.1),(.024,.101)],('dfe7d9','light'),14,-.69,-.285)
        self.skin(x,y,z,[(h-.025,.079),(h-.022,.079)],('dbe2de','light'),13,-.77,.17)
        self.disk(x,y,z+h-.012,.022,.083,(shade,'metal'),28)
        self.ring(x,y,z+h-.012,.084,.005,bronze,28)
        self.disk(x,y,z+h+.009,.005,.071,(tint(shade,.81),'metal'),26)
        self.disk(x,y,z+h+.012,.019,.026,(shade,'metal'),18)
        self.ring(x,y,z+h+.025,.027,.006,(shade,'metal'),18)
        for j in range(levels):
            for k in range(13):
                a=k*tau/13+j*.26+ran(-.025,.025)
                dx=sin(a)*.078
                dy=-cos(a)*.078
                t=z+.032+j*.029+ran(-.0075,.0075)
                c=(tint(choose(cc),ran(.79,1.09)),'matte')
                if index<2:self.oval(x+dx,y+dy,t,.019,.018,.016,c,6,4)
                else:self.b(x+dx,y+dy,t,ran(.028,.039),ran(.024,.031),ran(.023,.031),c,a+ran(-.78,.66))
        for j in range(12):
            a=j*2.38
            self.oval(x+.015*sqrt(j)*sin(a),y+.015*sqrt(j)*cos(a),z+.017+levels*.029+ran(-.004,.011),.021,.019,.017,(choose(cc),'matte'),7,4)
        self.curved_label(x,y,z+.115,.104,.068,1.29,'',shade,'efdfac')
        self.curved_label(x,y,z+.115,.105,.059,1.19,name,'f2ddb5','803025',2)
    def lottery(self):
        b=self.b
        b(0,0,1.24,.482,.149,.592,('935328','matte'))
        b(0,-.076,1.24,.493,.019,.605,('b52e1b','matte'))
        b(0,-.088,1.269,.461,.004,.486,('e1aa42','matte'))
        self.sign(0,-.094,1.456,.424,.089,'幸 運 抽 抽 樂','ac2b20','ffeb90',2)
        self.sign(0,-.094,.994,.406,.061,'一 抽 一 元','b52e1b','ffeb90',2)
        for j in range(5):
            for i in range(6):
                x,z=(i-2.5)*.073,1.37-j*.073
                punched=(i,j) in ((0,1),(5,4),(3,3),(2,2),(2,1),(4,2))
                h=ran(.3,1.1)
                for t,r,m in ((.09,.033,'b44b1d'),(.092,.031,choose(['f1d093','f2dea5','f3e7c3']) if not punched else '3a251b')):
                    self.rbar((x,-t+.002,z),(x,-t,z),r,m,16)
                if punched:
                    for k in range(6):
                        a=tau*k/6
                        def p(b,d,w):
                            return self.p(x+d*sin(b),-.093-w,z+d*cos(b))
                        g.tri(p(a,.032,0),p(a+.93,.032,0),p(a+.45,ran(.011,.028),ran(0,.012)),('e5c583','matte'))
                else:
                    self.sign(x,-.093,z,.033,.023,str(i+1+6*j),'f2dea5',red,1)
    def candybox(self):
        b=self.b
        b(0,0,.962,.305,.215,.018,cream)
        b(0,.109,1.053,.304,.009,.193,('ab3123','matte'))
        self.sign(0,.102,1.102,.289,.075,'飛壘口香糖','ab3123','edda87',1)
        for s in (-1,1):
            b(s*.153,0,.991,.005,.218,.077,cream)
            self.face((s*.153,.102,1.024),(s*.195,.085,1.066),(s*.181,-.062,1.039),(s*.153,-.088,1.024),('b23421','matte'))
        b(0,-.109,.987,.312,.009,.052,('b63823','matte'))
        self.sign(0,-.115,.987,.263,.045,'飛 壘 口 香 糖','b63823','f8de87',1)
        for j in range(5):
            for i in range(6):
                for k in range(1+int(R.random()<.64)):
                    if j<2 and i<2 or (k==1 and ran(0,1)<.37):continue
                    f=self.at((i-2.5)*.048+ran(-.003,.003),(j-2)*.039+ran(-.005,.005),ran(-.374,.318))
                    z=.984+k*.026
                    f.b(0,0,z,.045,.031,.025,('b83923','matte'))
                    f.horizontal(0,0,z+.0129,.034,.021,'飛壘','ebd588','b13721',1)
                    for s in (-1,1):f.b(.02*s,0,z+.001,.003,.033,.026,('436993','matte'))
    def till(self):
        b=self.b
        b(0,0,.955,.317,.232,.014,('476563','cloth'))
        for k in range(2):
            x=(k-.5)*.148
            b(x,0,.966,.146,.217,.01,('e5d5a6','matte'))
            for j in range(12):
                b(x,.071-.015*j,.9718,.131,.00056,.0008,'729b96')
                if j<(7 if k else 10):
                    for i in range(4):b(x-.044+.026*i,.079-.015*j,.972,ran(.008,.019),.0014,.0006,ink,ran(-.21,.16))
            for i in range(4):b(x+.012+.019*i,0,.9717,.0006,.196,.0006,red)
        self.rbar((.021,-.082,.977),(.128,.039,.977),.004,'ba5730',6)
        self.rbar((.128,.039,.977),(.137,.048,.977),.002,walnut,6)
        self.disk(0,-.217,.948,.009,.099,('933624','metal'),24)
        self.skin(0,-.217,.946,[(.001,.096),(.024,.113),(.028,.111),(.01,.095)],('c7563e','metal'),30)
        self.ring(0,-.217,.969,.112,.004,('e5b872','metal'),30)
        for i in range(17):
            a=i*2.392
            d=.018*sqrt(i)
            x,y=d*sin(a),-.217+d*cos(a)
            m=choose([bronze,bronze,steel])
            self.disk(x,y,.956,.0028,.012 if m==steel else .009,m,15)
            self.ring(x,y,.9588,.008,.0009,m,14)
    def counter(self):
        b=self.b
        b(.635,3.262,.279,3.55,.682,.307,wood)
        b(.635,3.571,.662,3.55,.047,.536,walnut)
        for j in range(5):
            x=-.784+j*.71
            b(x,2.918,.285,.678,.019,.237,ash)
            b(x,2.905,.289,.618,.011,.194,wood)
            b(x,2.887,.336,.072,.036,.025,bronze)
        for j in range(6):
            b(-1.125+j*.704,2.939,.675,.04,.036,.539,wood)
            b(-1.105+j*.704,2.937,.679,.009,.009,.448,steel)
            b(-1.109+j*.704,2.925,.679,.004,.003,.448,gleam)
        for z in (.424,.656,.915):
            b(.635,3.262,z,3.575,.71,.029,ash)
            b(.635,2.9,z,3.572,.025,.041,wood)
            b(.635,2.886,z+.014,3.557,.005,.005,bronze)
        b(.635,3.25,.938,3.599,.761,.019,('826047','wood'))
        b(.635,2.866,.944,3.6,.012,.008,gleam)
        for i in range(73):
            b(ran(-1.148,2.41),ran(2.876,3.59),.9476,ran(.009,.071),ran(.0007,.003),.0002,choose(['a58965','694229','6e472b']),ran(-.11,.12))
        self.at(-.836,3.284,.112).lottery()
        for i,(x,y) in enumerate([(-.45,3.052),(-.168,3.141),(.472,3.121),(.763,3.034)]):
            self.at(x,y,ran(-.08,.16)).jar(0,0,.948,i)
        self.at(.138,3.06,-.092).candybox()
        for px,py,a in [(-.135,2.953,.17),(-.051,2.936,-.33),(.353,3.008,-.34)]:
            f=self.at(px,py,a)
            f.b(0,0,.961,.046,.031,.025,('b83923','matte'))
            f.horizontal(0,0,.9738,.039,.026,'飛壘','ebd588','b13721',1)
        self.at(1.165,3.29,.08).till()
        for i in range(6):
            for j in range(3):
                px=-.101+i*.158
                self.at(px,3.37+.091*j+ran(-.006,.006),ran(-.24,.22)).packet(0,0,.949,[0,0,1,5,0,3][i],ran(.243,.296),.152)
        for i in range(4):
            for j in range(4):
                self.at(1.589+.193*i,3.037+.15*j,.038).packet(0,0,.947,[2,4,1,3][i],.252,.191)
        for x,t in [(-.461,'一粒一元'),(.365,'兩粒一元'),(1.711,'一包五元')]:
            b(x,2.85,.922,.183,.012,.076,('dad0b0','matte'))
            self.sign(x,2.841,.919,.174,.061,t,'e8d399','752a17',2)
        # Pencil cups, exercise books, marbles, spinning tops and boxed crayons.
        for j in range(4):
            x=-.966+.124*j
            self.disk(x,3.083,.67,.094,.053,(choose(['998b68','935238','7a9288']),'metal'),12)
            for k in range(12):
                a=2.4*k
                c=choose(['e5b856','ab3f29','345578','54926c'])
                p=(x+.047*sin(a),3.083+.047*cos(a),ran(.82,.871))
                self.rbar((x+.025*sin(a),3.083+.025*cos(a),.74),p,.005,c,6)
                self.disk(*p,.009,.004,cream,6)
        for i in range(4):
            x=-.268+.165*i
            for j in range([7,9,5,10][i]):
                m=choose(['539183','a13924','d9a643','456c7a'])
                f=self.at(x+ran(-.008,.008),3.08+ran(-.007,.007),ran(-.115,.093))
                f.b(0,0,.68+.018*j,.146,.193,.018,(m,'matte'))
                f.b(0,-.096,.68+.018*j,.141,.005,.012,cream)
                if j==7+i:f.horizontal(0,0,.6893+.018*j,.117,.037,'國語作業簿',m,'fff2d3',0)
        for i in range(6):
            x=.375+i*.099
            self.skin(x,3.044,.669,[(0,.003),(.032,.017),(.067,.045),(.085,.038),(.087,.005)],ash)
            self.ring(x,3.044,.731,.043,.012,('a33529','matte'),14)
            self.disk(x,3.044,.752,.02,.007,wood,8)
        for i in range(2):
            x=.536+i*.293
            b(x,3.028,.456,.284,.185,.034,wood)
            for j in range(33):
                self.oval(x+ran(-.122,.122),ran(2.96,3.107),.488,.014,.014,.014,(choose(['b44f39','549d7d','447499','dae3ba']),'glass'),6,4)
        for z,count in ((.672,6),(.441,14)):
            for i in range(count):
                x=2.246-.237*i
                name,col=choose([('彩色筆','aa4b33'),('蠟筆','b2732a'),('橡皮擦','41747f'),('鉛筆盒','558260')])
                for j in range(R.randint(2,4)):
                    f=self.at(x,ran(3.055,3.102),ran(-.05,.05))
                    f.b(0,0,z+.025+j*.046,.208,.155,.045,(col,'matte'))
                    f.sign(0,-.078,z+.025+j*.046,.197,.041,name,col,'f8e9bb')
    def shelf(self,w=1.96,detail=0):
        b=self.b
        b(0,.187,1.175,w,.039,2.10,walnut)
        for i in (-1,1):b(i*(w*.5-.024),0,1.175,.051,.44,2.10,wood)
        for k in range(7):
            z=.185+k*.332
            b(0,0,z,w,.44,.037,ash)
            b(0,-.223,z,w,.028,.041,wood)
            if k==6:continue
            n=int((w-.11)/.147)
            for j in range(n):
                if ran(0,1)<.076:continue
                x=(j-(n-1)/2)*((w-.11)/n)
                f=self.at(x+ran(-.004,.004),ran(-.142,-.048),ran(-.19,.17))
                i=(k+j//3+detail+int(ran(0,1)<.181))%6
                if detail==1 and k in (2,3,4):
                    f.packet(0,0,z+.019,i,ran(.191,.277))
                elif detail and k==1:
                    f.bottle(0,0,z+.019,choose([0,0,1,3]),False,8)
                elif k in (0,2,4) and detail:
                    body,head,name=[('9d4532','f7e9be','牛奶糖'),('6b834f','f2da91','綠豆粉'),('e3bc77','994c23','奶粉'),('a23824','f5d795','紅茶'),('ebd9b7','375869','煉乳'),('935631','f9d993','麥片')][i]
                    h=ran(.16,.24)
                    f.disk(0,0,z+.02,h,.062,(body,'metal'),10)
                    f.curved_label(0,0,z+.02+h*.62,.063,.056,1.976,name,body,head,1,6)
                    f.disk(0,0,z+.02+h,.009,.063,steel,10)
                else:
                    body,head,name=[('a35840','f7e9be','餅乾'),('556a4c','f2da91','麥茶'),('c39963','893c24','紅糖'),('983624','f5d795','紅茶'),('cebc93','3b5057','麵粉'),('935631','f9d993','麥片')][i]
                    h=ran(.171,.272)
                    f.b(0,0,z+.019+h*.5,.137,.126,h,(body,'matte'))
                    f.sign(0,-.064,z+.019+h*.64,.129,.065,name,body,head)
                    if detail:f.b(0,-.064,z+.04,.13,.004,.018,(head,'matte'))
            if detail and k%2:self.sign(.21,-.24,z,.122,.047,choose(['一包五元','一包十元','每罐十元']),paper,ink,2)
    def room(self):
        b=self.b
        for x in (-2.921,-.971,.979,2.929):self.at(x,9.491).shelf(1.88,0)
        for s in (-1,1):
            for j in range(4):self.at(s*3.55,1.436+j*1.994,-s*pi/2).shelf(1.954,2 if j<2 else 0)
        self.at(-.169,4.892).shelf(1.915,1)
        self.at(1.747,4.892).shelf(1.915,2)
        for x in (-.169,1.747):self.at(x,5.31,pi).shelf(1.915,0)
        for s in (-1,1):
            for j in range(4):
                xx=s*(1.52+.218*j)
                y=.34+.061*j
                self.disk(xx,y,1.337,1.976,.004,bronze,5)
                for k in range(5):
                    z=1.324+k*.19
                    self.at(xx,y,ran(-.23,.24)).packet(0,0,z,(j+int(s==1))%6,.173,.136)
                    b(xx,y,z+.179,.028,.028,.048,ash)
            b(s*2.109,.555,.712,1.314,.714,1.166,wood)
            b(s*2.109,.555,1.296,1.357,.735,.037,ash)
            for j in range(7):
                for k in range(2):self.at(s*(1.526+.181*j),.65+.125*k,pi).packet(0,0,1.316,(j//2)%6,.227,.178)
            for x in (s*1.65,s*2.262,s*2.902):
                self.rbar((x,.134,2.941),(x,.139,3.52),.003,steel)
                b(x,.134,2.668,.552,.012,.554,cream)
                self.at(x,.143,pi).sign(0,0,2.668,.545,.544,['冰','糖','麵'][int((abs(x)-1.62)/.601)],'d7c397','a23725',2)
        # Chipped lacquer prices on a reused piece of board.
        b(1.554,4.619,2.564,1.289,.039,.751,walnut)
        b(1.554,4.594,2.563,1.223,.017,.68,('28443c','matte'))
        for j,t in enumerate(['紅豆冰棒　一枝五元','黑松汽水　一瓶五元','科 學 麵　一包五元','口 香 糖　一個一元']):
            self.sign(1.56,4.58,2.797-j*.155,1.129,.13,t,'28443c','e9deb1',2)
        for x in (.973,2.16):self.disk(x,4.62,2.917,.674,.004,iron,6)
        x,y,z=-.226,4.693,2.62
        self.rbar((x,y,z),(x,y+.136,z),.273,wood,28)
        self.rbar((x,y-.016,z),(x,y,z),.241,cream,30)
        for j in range(12):
            a=tau*j/12
            self.rbar((x+.18*sin(a),y-.02,z+.18*cos(a)),(x+.22*sin(a),y-.02,z+.22*cos(a)),.008,black,5)
        for a,d in ((pi,.203),(tau*4.5/12,.157)):
            self.rbar((x,y-.03,z),(x+d*sin(a),y-.03,z+d*cos(a)),.011,black,7)
        self.disk(x,y+.092,2.861,.73,.016,iron)
        for x in (-1.899,1.933):
            for y in (1.533,3.899,6.939):
                b(x,y,3.396,1.272,.161,.068,('c1bda5','metal'))
                for s in (-1,1):
                    self.disk(x+s*.477,y,3.415,.179,.007,metal)
                    self.rbar((x-.586,y+s*.037,3.353),(x+.586,y+s*.037,3.353),.018,('ddd9bf','light'))
        for i in range(5):
            x=-2.986+i*.012
            self.at(x,2.105,ran(-.06,.06)).crate(0,0,.127+i*.271,('7d4f36','wood'),i==4)
    def frontage(self):
        self.at(2.049,-.762,-.029).cooler()
        self.at(-2.342,-.617,.054).freezer()
        for s in (-1,1):
            for j in range(3):
                f=self.at(s*3.366,-.718-.048*j,ran(-.06,.06))
                f.crate(0,0,.122+j*.271,choose([('9e3d28','matte'),('896438','wood')]),j==2)
        for j in range(2):
            f=self.at(2.96,-1.24-.054*j,.088)
            f.crate(0,0,.12+j*.271,('933e24','matte'),j==1)
        for j in range(6):self.bottle(2.684+.078*j,-1.558+ran(-.04,.04),.122,j%2,True)
        for j in range(5):
            self.bottle(-1.406,-.323-.087*j,.12,j%2,True)
        b=self.b
        for s in (-1,1):
            b(s*3.761,-.396,1.729,.297,.012,.812,cream)
            self.sign(s*3.76,-.409,1.731,.266,.761,'代售郵票' if s<0 else '冰涼汽水','e5d5aa','922b23',2,True)


    def occluded_wood(self):
        """Bake soft contact darkening in the grain below small counter objects."""
        import numpy as np
        # Millimetre-scale features survive low-resolution global shadow maps.
        # The top sheet is continuous, so overlapping penumbras have no seams.
        xs=np.arange(-1.162,1.437,.008)
        ys=np.arange(2.871,3.626,.008)
        xs=np.unique(np.r_[xs,np.arange(-.182,.007,.0035),np.arange(.31,.406,.0035)])
        ys=np.unique(np.r_[ys,np.arange(2.897,3.051,.0035)])
        xs=xs[np.r_[True,np.diff(xs)>.00022]]
        ys=ys[np.r_[True,np.diff(ys)>.00022]]
        y,x=np.meshgrid(ys,xs)
        factor=np.ones_like(x)
        def contact(px,py,r,d=0,a=0,step=.01,power=.40):
            u,v=x-px,y-py
            if d:
                dx=abs(u*cos(a)+v*sin(a))-r
                dy=abs(v*cos(a)-u*sin(a))-d
                distance=np.hypot(np.maximum(dx,0),np.maximum(dy,0))
            else:distance=np.maximum(0,np.hypot(u,v)-r)
            # A slightly wider penumbra falls away from the shopfront.
            fade=np.clip(1-distance/(step*(1+.31*np.tanh(v*60))),0,1)
            factor[:]*=1-power*fade*fade
        for cx,cy in ((-.45,3.052),(-.168,3.141),(.472,3.121),(.763,3.034)):
            contact(cx,cy,.097,step=.044,power=.47)
        for cx,cy,a in ((-.135,2.953,.17),(-.051,2.936,-.33),(.353,3.008,-.34)):
            contact(cx,cy,.023,.0155,a,.014,.57)
        contact(.138,3.06,.157,.114,-.092,.026,.51)
        contact(-.666,3.067,.092,.058,.163,.026,.46)
        contact(-.836,3.284,.241,.086,.112,.035,.46)
        contact(1.182,3.073,.105,step=.031,power=.59)
        contact(1.165,3.29,.16,.115,.08,.022,.42)
        contact(.32,3.463,.478,.115,0,.048,.31)
        palette=[g._col((tint('826047',q/200),'wood')) for q in range(201)]
        colors=np.rint(factor*200).astype(int)
        # Keep original wood shader and world projection. Each duplicated vertex
        # shares its shade with adjacent faces; GLB export merges the duplicates.
        rows=[]
        for i,cx in enumerate(xs):
            row=[(self.p(cx,cy,.94782),(0,0,1),palette[colors[i,j]]) for j,cy in enumerate(ys)]
            if rows:
                for j in range(len(row)-1):
                    if min(colors[i-1,j],colors[i,j],colors[i-1,j+1],colors[i,j+1])==200:continue
                    for t in (rows[j],row[j],row[j+1],rows[j],row[j+1],rows[j+1]):g._v(*t)
            rows=row

    def fern(self,x,y,z):
        self.skin(x,y,z,[(0,.111),(.163,.161),(.186,.162),(.188,.15)],('9c5433','rust'),24)
        self.ring(x,y,z+.15,.162,.03,('b67348','matte'),24)
        self.disk(x,y,z+.159,.005,.149,walnut,18)
        for i in range(3):
            a=tau*i/3
            self.rbar((x+.162*sin(a),y+.162*cos(a),z+.167),(x,y,2.821),.004,iron,5)
        self.rbar((x,y,2.821),(x,-.14,3.181),.012,iron,7)
        for i in range(46):
            a=i*2.398
            w=ran(.01,.033)
            r=ran(.126,.39)
            drop=.149+r*ran(.68,1.41)
            h=ran(.186,.346)
            color=choose(['62792a','6d8732','39572a','446526','5e7726'])
            def P(t,v):
                d=.063+t*r
                e=v*w*(1.11-.986*t**3)
                return x+d*sin(a)+e*cos(a),y+d*cos(a)-e*sin(a),z+.153+h*t*(2-t)-drop*t**3+.01*abs(v)
            for j in range(8):
                for v in (-1,1):
                    self.face(P(j/8,0),P(j/8,v),P((j+1)/8,v),P((j+1)/8,0),(tint(color,.81 if v<0 else 1.14),'leaf'))
                if i%3==0:self.rbar(P(j/8,0),P((j+1)/8,0),.0018,('b4b374','leaf'),4)
            if i%4==0:self.oval(*P(1,0),.003,.003,.006,gleam,5,3)
    def wear(self):
        # Flattened irregular pigment patches for rubbed varnish, boot scuffs and drops.
        def mark(x,y,z,rx,ry,c,angle=0,n=9):
            center=self.p(x,y,z)
            ring=[]
            for i in range(n):
                a=tau*i/n
                dx=rx*sin(a)*ran(.68,1.19)
                dy=ry*cos(a)*ran(.73,1.28)
                ring.append(self.p(x+dx*cos(angle)-dy*sin(angle),y+dx*sin(angle)+dy*cos(angle),z))
            for i in range(n):g.tri(center,ring[i],ring[i-1],c)
        b=self.b
        b(0,.013,.128,2.629,.073,.008,iron)
        for j in range(3):b(0,.028-j*.018,.133,2.625,.008,.002,steel)
        for side in (-1,1):
            for i in range(18):
                b(side*1.344,-.071,ran(.191,1.58),ran(.003,.024),.012,ran(.003,.018),choose([bronze,iron,steel]))
            for i in range(49):
                x=side*ran(1.441,3.344)
                b(x,-.059,ran(.172,.81),ran(.002,.017),.005,ran(.012,.08),choose([ash,walnut]))
        for n in range(4):
            x0=ran(-1.01,.6)
            for j in range(8):
                y=-1.51+.438*j+ran(-.036,.039)
                z=.1215 if y<0 else .1268
                x=x0+.18*(j%2)+.189*sin(.76*j+n*5)
                if abs(x)>1.18:continue
                c=('746d5e' if y>0 else '706e63','concrete')
                for k in range(7):
                    if ran(0,1)<.24:continue
                    mark(x+ran(-.012,.013),y+.023*k,z+ran(0,.0004),ran(.013,.043),ran(.002,.011),c,ran(-.195,.24))
        for k in range(270):
            x=ran(-2.81,2.73);y=ran(-2.47,.88)
            if abs(x)>1.26 and y>-.9:continue
            r=ran(.002,.022)
            mark(x,y,.1218 if y<0 else .1271,r,r*ran(.4,1.2),(choose(['756d5c','717062','575848']),'glass'),n=6)
        # Drip line at leading edge of the canvas.
        for k in range(12):
            x=ran(-3.54,3.54)
            for j in range(13):
                r=ran(.007,.051)
                mark(x+ran(-.14,.14),-2.256+ran(-.044,.056),.1216+ran(0,.0007),r,r*ran(.39,1.03),('696b60','glass'))
        for k in range(160):
            x,y=ran(-1.081,2.342),ran(2.888,3.122)
            mark(x,y,.9481,ran(.002,.028),ran(.0006,.0043),choose([ash,walnut,('a17652','wood')]),ran(-.203,.184),6)
        for k in range(95):
            x=ran(-1.104,2.369)
            b(x,2.857,ran(.919,.943),ran(.002,.019),.006,ran(.002,.009),choose([ash,wood,walnut]))
        for x,y in ((-.703,2.985),(.975,3.027),(.994,3.038)):
            for k in range(41):
                a=tau*k/41
                if ran(0,1)<.21:continue
                mark(x+.043*sin(a),y+.043*cos(a),.9489,.005,.0018,('654431','wood'),a,6)
        for x,y in ((-.446,3.052),(-.168,3.141),(.472,3.121),(.763,3.034)):
            for j in range(14):
                a=ran(-1.4,1.4)
                z=ran(.969,1.117)
                if abs(a)<.68 and 1.024<z<1.101:continue
                self.oval(x+.101*sin(a),y-.101*cos(a),z,.0019,.0018,ran(.002,.005),gleam,5,3)
        # Narrow foil ends beside a just-opened candy. Twisted, unprinted interior.
        for px,py,a in ((-.638,2.914,-.28),(.56,2.932,.37)):
            f=self.at(px,py,a)
            for j in range(9):
                def foil(u,v):
                    return (.079*(u-.5),v*.019,.9484+.0034*(1+cos(19*u+v*.43))+.003*v*v)
                f.face(foil(j/9,-1),foil((j+1)/9,-1),foil((j+1)/9,1),foil(j/9,1),steel if j not in (0,1,8) else ('ab4826','matte'))
        # A faded handwritten reminder on the inside of the refrigerator.
        f=self.at(2.049,-.762,-.029).at(0,.621,pi)
        f.b(0,0,1.319,.491,.016,.279,('d6bd8a','matte'))
        f.sign(0,-.012,1.363,.436,.102,'汽水空瓶','dfcd95',ink,2)
        f.sign(0,-.012,1.25,.436,.103,'請放門口','dfcd95',red,2)
        for x in (-.198,.197):f.b(x,-.012,1.451,.041,.005,.067,cream)

def build(x,y):
    R.seed(7506)
    obj=Unit(x,y)
    obj.shell()
    obj.frontage()
    obj.counter()
    obj.room()
    obj.wear()
    obj.occluded_wood()
    # One open-front box at the counter makes the noodle bag readable at child height.
    f=obj.at(-.666,3.055,.163)
    f.packet(0,0,.949,0,.222,.154)
    f.b(0,.014,.955,.182,.108,.015,cream)
    for side in (-1,1):f.b(.088*side,.014,.982,.006,.108,.053,cream)
    f.b(0,-.041,.974,.182,.004,.048,('315172','matte'))
    f.sign(0,-.044,.974,.161,.043,'一包五元','305572','f4e7c7',2)
    # Small edge seams on the cardboard gum carton.
    f=obj.at(.138,3.06,-.092)
    for side in (-1,1):
        f.b(side*.15,.101,1.068,.003,.002,.162,cream)
        f.b(side*.151,-.114,.989,.002,.001,.048,cream)
    for z in (1.142,1.055):
        f.b(0,.101,z,.302,.0015,.002,('e5c571','matte'))
    for j in range(5):
        f.b(0,.103,1.017+j*.002,.283,.0005,.0007,('752819','matte'))
    obj.fern(2.908,-1.343,1.893)
