"""Unbadged 1970s two-wheelers. Local +y is forward, road surface at z=0."""
from math import pi, tau, sin, cos
from random import Random
from geo import rod, quad, tube, box, sign

tire=('201f1b','matte')
rubber=('292822','matte')
alloy=('abaea9','metal')
rim=('d1d0be','metal')
frame=('292c26','metal')
grease=('534a3d','metal')
red=('942821','glass')
lens=('d4c9aa','glass')

class Parking:
    def __init__(self,x,y,rot):
        self.x,self.y,self.rot=x,y,rot
        self.u,self.v=cos(rot),sin(rot)
        self.rand=Random(round(1000*(x+7*y)))
    def p(self,x,y,z):
        return (self.x+self.u*x-self.v*y,self.y+self.v*x+self.u*y,z)
    def pipe(self,a,b,r,m,n=7):
        rod(self.p(*a),self.p(*b),r,m,n)
    def curve(self,line,r,m,n=6):
        tube([self.p(*p) for p in line],r,m,n)
    def slab(self,p,d,m):
        box(self.p(*p),d,m,self.rot)
    def loft(self,rows,m):
        for i,j in zip(rows,rows[1:]):
            for k in range(len(i)-1):
                quad(i[k],i[k+1],j[k+1],j[k],m)
    def shell(self,sections,m,squareness=.7,n=18):
        # Cast or pressed panels with rounded transverse sections.
        def q(v):
            return abs(v)**squareness*(1 if v>=0 else -1)
        self.loft([[self.p(dx+rx*q(cos(tau*i/n)),y,z+rz*q(sin(tau*i/n))) for i in range(n+1)] for y,z,rx,rz,dx in sections],m)
    def ring(self,y,z,R,r,m,N=36,k=8,shift=0,aspect=1):
        self.loft([[self.p(shift+r*aspect*cos(tau*i/k),(R+r*sin(tau*i/k))*sin(tau*j/N)+y,(R+r*sin(tau*i/k))*cos(tau*j/N)+z) for i in range(k+1)] for j in range(N+1)],m)
    def fender(self,y,z,r,w,lo,hi,m,n=24):
        def pt(t,s):
            a=lo+t*(hi-lo)
            d=r+w*(1-s*s)*.485
            return (s*w,y+d*sin(a),z+d*cos(a))
        self.loft([[self.p(*pt(t/n,(i-3)/3)) for i in range(7)] for t in range(n+1)],m)
        for s in (-1,1):
            self.curve([pt(t/n,s) for t in range(n+1)],.003,alloy,4)
    def wheel(self,y,z,heavy,body):
        if heavy:
            self.ring(y,z,.165,.038,tire,38,10,aspect=1.11)
            self.ring(y,z,.126,.017,alloy,28,6,aspect=1.76)
            self.pipe((-.023,y,z),(.023,y,z),.121,body,28)
            self.pipe((-.039,y,z),(.039,y,z),.078,grease,20)
            self.pipe((-.044,y,z),(.044,y,z),.054,alloy,18)
            for i in range(6):
                a=tau*i/6
                self.pipe((-.033,y+.095*cos(a),z+.095*sin(a)),(.033,y+.095*cos(a),z+.095*sin(a)),.009,alloy,6)
            for s in (-1,1):
                self.ring(y,z,.161,.0034,rubber,32,4,shift=.042)
        else:
            self.ring(y,z,.324,.0175,tire,38,7)
            self.ring(y,z,.304,.0093,alloy,36,6,aspect=1.3)
            self.pipe((-.035,y,z),(.035,y,z),.022,grease)
            for j in range(32):
                a,b=tau*j/32,tau*(j+3)/32
                s=1 if j%2 else -1
                self.pipe((s*.032,y+.019*sin(b),z+.019*cos(b)),(0,y+.298*sin(a),z+.298*cos(a)),.00128,alloy,4)
        self.pipe((-.069,y,z),(.069,y,z),.012,alloy,7)

def bike(x,y,rot=0):
    p=Parking(x,y,rot)
    body=(p.rand.choice(['242c2a','433331','2c4444','5e3931','304538']),'metal')
    leather=(p.rand.choice(['33261c','131912','694735']),'matte')
    lady=p.rand.random()<.6
    p.wheel(-.536,.341,False,body)
    p.wheel(.536,.341,False,body)
    p.fender(-.536,.341,.356,.028,-2.02,1.07,body)
    p.fender(.536,.341,.356,.028,-1.81,.82,body)
    for s in (-1,1):
        # Rear triangle, fork, mudguard struts and luggage carrier.
        p.pipe((s*.049,-.536,.341),(s*.026,-.111,.285),.011,body)
        p.pipe((s*.049,-.536,.341),(0,-.237,.786),.011,body)
        p.curve([(s*.049,.536,.341),(s*.043,.481,.402),(s*.035,.408,.714),(0,.405,.726)],.013,body)
        p.pipe((s*.051,.536,.341),(s*.026,.179,.343),.0028,alloy)
        p.pipe((s*.053,-.536,.341),(s*.026,-.892,.343),.0028,alloy)
        p.curve([(s*.058,-.536,.341),(s*.081,-.709,.745),(s*.081,-.392,.745),(s*.058,-.536,.341)],.006,body)
        p.curve([(s*.078,-.723,.747),(s*.074,-.302,.747),(0,-.228,.784)],.007,body)
        p.curve([(0,.347,1.012),(.115*s,.329,1.03),(.227*s,.298,1.077),(.273*s,.115,1.069)],.011,alloy)
        p.pipe((.242*s,.23,1.073),(.274*s,.108,1.068),.016,leather)
        p.curve([(.236*s,.247,1.076),(.227*s,.244,1.028),(.258*s,.135,1.025)],.006,alloy)
        p.curve([(.227*s,.244,1.028),(.202*s,.423,1.043),(.058*s,.453,.937),(0,.411,.748)],.0026,tire,4)
        # Pedals, stand and seat springs.
        p.pipe((.066*s,-.111,.285),(.071*s,-.111+.101*s,.285+.113*s),.01,alloy)
        p.slab((.119*s,-.111+.101*s,.285+.113*s),(.091,.064,.019),rubber)
        p.pipe((.065*s,-.295,.814),(.065*s,-.282,.865),.023,grease)
        p.pipe((.065*s,-.295,.814),(0,-.245,.826),.004,alloy)
    p.pipe((-.062,-.536,.341),(-.079,-.52,.241),.008,body)
    p.pipe((-.079,-.52,.241),(-.24,-.624,.004),.008,grease)
    for j in range(6):
        p.pipe((-.079,-.709+.073*j,.745),(.079,-.709+.073*j,.745),.0058,body)
    p.slab((0,-.725,.727),(.058,.022,.038),red)
    p.pipe((-.075,-.111,.285),(.075,-.111,.285),.022,grease)
    p.ring(-.111,.285,.091,.007,alloy,24,5,.056)
    p.pipe((.057,-.111,.361),(.057,-.536,.393),.016,body)
    p.pipe((.056,-.111,.198),(.056,-.536,.302),.0037,grease)
    p.pipe((.056,-.536,.341),(.056,-.554,.345),.007,grease)
    for j in range(5):
        p.pipe((.056,-.111,.285),(.056,-.111+.086*sin(j*tau/5),.285+.086*cos(j*tau/5)),.006,alloy)
    p.pipe((0,-.111,.285),(0,-.235,.784),.016,body)
    p.pipe((0,-.235,.784),(0,-.256,.873),.012,alloy)
    p.pipe((0,-.111,.285),(0,.405,.726),.017,body)
    p.pipe((0,.405,.726),(0,.366,.899),.021,body)
    p.pipe((0,.366,.87),(0,.347,1.023),.014,alloy)
    p.pipe((0,-.231,.773 if not lady else .402),(0,.379,.83 if not lady else .79),.015,body)
    p.shell([(-.378,.88,.001,.001,0),(-.348,.88,.084,.023,0),(-.286,.885,.092,.031,0),(-.166,.886,.032,.019,0),(-.119,.889,.023,.019,0),(-.105,.89,.001,.001,0)],leather)
    p.pipe((.104,.317,1.028),(.104,.317,1.061),.025,rim,10)
    if lady:
        # Open wire basket flared at the top.
        for j in range(24):
            a=j*tau/24
            p.pipe((.139*cos(a),.598+.106*sin(a),.764),(.169*cos(a),.598+.127*sin(a),.993),.002,grease,4)
        for j in range(5):
            p.curve([((.139+j*.0075)*cos(i*tau/19),.598+(.106+j*.00525)*sin(i*tau/19),.764+j*.05725) for i in range(20)],.003 if j in (0,4) else .0017,grease,4)
        for s in (-1,1):
            p.pipe((s*.057,.536,.342),(s*.118,.634,.767),.0045,alloy)
            p.pipe((0,.372,.874),(s*.044,.488,.87),.0045,grease)
        for q in range(-3,4):
            p.pipe((q*.03,.526,.766),(q*.03,.67,.766),.002,grease,4)
        for q in range(-2,3):
            p.pipe((-.109,.598+q*.037,.766),(.109,.598+q*.037,.766),.002,grease,4)
    else:
        p.pipe((0,.403,.826),(0,.534,.826),.053,body,15)
        p.pipe((0,.534,.826),(0,.543,.826),.05,lens,15)

def scooter(x,y,rot=0):
    p=Parking(x,y,rot)
    body=(p.rand.choice(['78a0a1','65786e','7a3932','476064','c2bd9a','859d9f']),'metal')
    leather=(p.rand.choice(['292320','312823','2a2923']),'matte')
    p.wheel(-.592,.203,True,body)
    p.wheel(.592,.203,True,body)
    # Raked head tube and trailing fork.
    p.pipe((-.069,.592,.203),(-.073,.489,.248),.03,alloy)
    p.pipe((-.073,.489,.248),(0,.389,.891),.031,grease)
    p.pipe((0,.414,.69),(0,.377,.917),.038,body)
    p.fender(.592,.203,.233,.086,-1.44,1.05,body,30)
    for s in (-1,1):
        p.pipe((s*.041,-.565,.2),(s*.053,-.267,.372),.024,grease)
        p.pipe((s*.068,.088,.208),(s*.107,.006,.013),.012,grease)
        p.pipe((s*.095,.006,.013),(s*.159,.006,.013),.013,rubber)
    # Curved skirt, side pods and saddle.
    p.shell([(-.882,.417,.005,.014,0),(-.805,.431,.113,.157,0),(-.635,.473,.155,.181,0),(-.323,.475,.167,.19,0),(-.158,.43,.136,.184,0),(-.077,.369,.091,.156,0),(-.021,.277,.057,.071,0),(.021,.243,.054,.024,0)],body,.68,24)
    for s in (-1,1):
        p.shell([(-.838,.43,.015,.019,s*.105),(-.756,.437,.081,.094,s*.128),(-.649,.437,.102,.135,s*.146),(-.422,.427,.114,.158,s*.149),(-.293,.412,.077,.145,s*.158),(-.216,.4,.015,.076,s*.134)],body,.86,22)
        p.curve([(s*.205,-.739,.462),(s*.243,-.632,.461),(s*.259,-.426,.441),(s*.237,-.311,.41)],.005,rim)
        if s>0:
            for j in range(6):
                p.pipe((.249+j*.0016,-.607+j*.027,.442),(.236+j*.0019,-.587+j*.027,.501),.0058,grease)
    p.shell([(-.785,.668,.023,.012,0),(-.761,.681,.129,.045,0),(-.69,.687,.164,.06,0),(-.32,.687,.157,.062,0),(-.171,.678,.128,.059,0),(-.127,.669,.093,.042,0),(-.113,.67,.012,.014,0)],leather,.53,22)
    for s in (-1,1):
        p.curve([(s*.132,-.754,.664),(s*.163,-.688,.66),(s*.159,-.323,.661),(s*.128,-.167,.653)],.003,rim)
        p.pipe((s*.165,-.665,.612),(s*.165,-.804,.716),.008,alloy)
    p.pipe((-.165,-.804,.716),(.165,-.804,.716),.008,alloy)
    p.pipe((.131,-.755,.163),(.131,-.356,.177),.041,grease)
    p.pipe((.131,-.803,.163),(.131,-.732,.163),.017,alloy)
    p.slab((0,-.828,.56),(.146,.052,.096),rim)
    p.slab((0,-.864,.56),(.13,.037,.078),red)
    p.slab((0,-.878,.539),(.095,.016,.008),('ae4231','glass'))
    # Taipei heavy motorcycle plate style 1978–83, synthetic running number.
    p.slab((0,-.888,.448),(.213,.013,.115),('d0cdb0','metal'))
    sign(p.p(0,-.896,.452),.204,.062,'02-%05d'%p.rand.randrange(1000,99000),'d0cdb0','29271f',rot,False,1)
    for s in (-1,1):
        p.pipe((.067*s,-.894,.49),(.067*s,-.898,.49),.006,grease)
    p.slab((-.034,-.896,.404),(.024,.002,.015),('8f6231','matte'))
    p.slab((-.004,-.896,.404),(.024,.002,.015),('8b4044','matte'))
    # Footboard rising into a pressed bowed shield.
    strips=[(-.207,.245,.182,.006),(.196,.245,.202,.006),(.267,.269,.209,.02),(.307,.34,.218,.035),(.353,.574,.23,.069),(.346,.766,.228,.062),(.342,.82,.19,.06),(.342,.845,.109,.052)]
    def f(j,u):
        y,z,w,b=strips[j]
        return (u*w,y+b*(1-u*u),z)
    p.loft([[p.p(*f(j,i/7-1)) for i in range(15)] for j in range(len(strips))],body)
    p.slab((0,-.014,.233),(.367,.408,.021),body)
    p.pipe((-.122,.072,.214),(.122,.072,.214),.019,grease)
    for s in (-1,1): p.curve([f(j,s) for j in range(len(strips))],.007,alloy)
    p.curve([f(7,i/7-1) for i in range(15)],.007,alloy)
    for i in range(7):
        p.pipe(((i-3)*.051,-.13,.251),((i-3)*.051,.199,.251),.006,rubber)
    p.shell([(.17,.283,.043,.049,0),(.281,.316,.066,.094,0),(.387,.561,.053,.175,0),(.417,.642,.04,.109,0),(.437,.66,.003,.016,0)],body)
    p.pipe((0,.424,.62),(0,.448,.62),.048,rim,18)
    for j in range(-2,3): p.slab((0,.449,.62+j*.012),(.062,.003,.004),grease)
    p.shell([(.275,.93,.022,.018,0),(.302,.929,.078,.058,0),(.391,.931,.097,.089,0),(.471,.939,.077,.079,0)],body,.85,22)
    p.pipe((0,.463,.94),(0,.486,.94),.078,rim,24)
    p.pipe((0,.486,.94),(0,.491,.94),.069,lens,24)
    p.pipe((0,.347,.997),(0,.341,1.01),.043,rim,18)
    p.pipe((0,.341,1.01),(0,.34,1.014),.039,('63746d','glass'),18)
    for s in (-1,1):
        p.pipe((s*.069,.361,.925),(s*.223,.323,.939),.031,body,12)
        p.pipe((s*.216,.325,.939),(s*.339,.296,.944),.02,rubber,10)
        p.curve([(s*.213,.33,.947),(s*.236,.379,.948),(s*.337,.354,.952)],.006,rim)
        p.curve([(s*.174,.347,.952),(s*.18,.389,1.041),(s*.271,.396,1.137)],.005,rim)
        p.pipe((s*.273,.397,1.138),(s*.269,.374,1.138),.059,alloy,20)
        p.pipe((s*.269,.374,1.138),(s*.268,.371,1.138),.054,('829392','glass'),20)
