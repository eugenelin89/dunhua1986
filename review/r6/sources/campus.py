"""Dunhua elementary school. Metric surveyed envelope and inferred 1986 school furniture.
Scene X east, Y north. The south block's west door leads into a full classroom.
"""
from geo import *
import geo, random
from math import sin,cos,pi
R=random.Random(86605)
U=R.uniform
C=R.choice
tile=('b6aca0','tile')
pale='d5ccb2'
lime='e4dec8'
green=('658576','wood')
mint=('9fb1a1','tile')
con=('aaa596','concrete')
edge=('878478','concrete')
iron=('445b55','metal')
silver=('adae9f','metal')
wood=('88603d','wood')
gla=('30434a','glass')
dark=('3f352d','wood')
paper=('ebe3c6','matte')
def b(x,y,z,w,d,h,col,rot=0):box((x,y,z),(w,d,h),col,rot)
def post(x,y,z,h,r,col,n=8):rod((x,y,z),(x,y,z+h),r,col,n)

def patch(points,tile):
    """Allocate a padded custom tile in the shared atlas, vertices in BL,BR,TR,TL order."""
    w,h=tile.size
    cl=((h+39)//32)*32
    if cl not in geo._shelves or geo._shelves[cl][0]+w+12>L:
        geo._shelves[cl]=(5,geo._top+5)
        geo._top+=cl
    x,y=geo._shelves[cl];geo._shelves[cl]=(x+w+10,y)
    assert y+h<L*2
    atlas.paste(tile.resize((w+8,h+8)),(x-4,y-4))
    atlas.paste(tile,(x,y))
    n=geo._norm(geo._cross(geo._sub(points[1],points[0]),geo._sub(points[2],points[0])))
    for i in [0,1,2,0,2,3]:
        uv=((x+w*(i in (1,2)))/L,(y+h*(i in (0,1)))/(L*2))
        geo._v(points[i],n,geo._col(('ffffff','sign')),uv)

def letters(im,x,y,size,s,color,vert=False,font=0):
    for i,ch in enumerate(s):
        alpha=geo._letter(ch,font).crop((23,16,158,151)).resize((size,size),Image.Resampling.LANCZOS)
        im.paste('#'+color,(x+size*i*(not vert),y+size*i*vert,x+size*i*(not vert)+size,y+size*i*vert+size),alpha)

def frontgate():
    # Perimeter masonry, cast posts, recessed grilles along the street.
    for x,y,w,d in [(-143.84,109,.30,194),(-89.5,12.17,109,.32),(-89.5,205.85,109,.30)]:
        b(x,y,1.03,w,d,1.86,('a17460','brick'));b(x,y,2,w+.13,d+.13,.11,con)
        for j in range(int(max(w,d)/3.6)+1):
            a=j*3.6
            b(x-w/2+a if w>d else x,y-d/2+a if d>w else y,1.12,.42,.42,2.02,edge)
    for a,z in [(12,88.2),(102.18,206)]:
        n=round((z-a)/3.3)
        w=(z-a)/n
        for i in range(n):
            y=a+w*i
            b(-35.37,y+w/2,.51,.36,w,.81,('a6684b','brick'))
            b(-35.37,y+w/2,.94,.44,w,.085,edge)
            b(-35.37,y,1.13,.51,.48,2.05,tile)
            b(-35.37,y,2.17,.58,.54,.115,edge)
            for h in [1.08,1.85]: b(-35.37,y+w/2,h,.047,w,.052,iron)
            for j in range(13):b(-35.37,y+.35+(w-.70)*j/12,1.48,.031,.031,1.13,iron)
    # Ceramic facing, chiseled school name, masonry reveal and bronze details.
    b(-35.59,91.35,1.13,.75,6.78,2.04,('ac7456','tile'))
    b(-35.6,91.35,2.2,.94,6.9,.17,edge)
    b(-35.58,91.35,.232,1.00,6.81,.281,edge)
    b(-35.28,91.4,1.38,.21,5.87,.94,('645146','concrete'))
    b(-35.171,91.4,1.38,.042,5.75,.83,('d8cbb0','concrete'))
    sign((-35.144,91.4,1.4),5.54,.58,'臺北市松山區敦化國民小學','d8cbb0','34322b',pi/2,font=2)
    for y in (88.20,94.68,101.75):
        big=y!=88.20
        H=2.85 if big else 2.34
        b(-35.62,y,H/2+.11,1.1,.96,H,('b0a494','mosaic'))
        b(-35.62,y,.33,1.2,1.03,.45,edge)
        b(-35.62,y,H+.12,1.21,1.10,.18,con)
        b(-35.62,y,H-.09,1.16,1.02,.064,'79634b')
        if big:
            post(-35.62,y,H+.2,.13,.14,iron,12)
            ball((-35.62,y,H+.47),.225,('e0dbc5','matte'),16,10)
            # Iron gates folded back.
            sy=y+(.21 if y>95 else -.21)
            for h in (.37,.95,1.92,2.07):b(-37.55,sy,h,3.08,.061,.069,iron)
            b(-37.55,sy,.61,3.06,.04,.51,iron)
            for j in range(22):
                x=-36.06-j*.142
                b(x,sy,1.26,.034,.034,1.96,iron)
                ball((x,sy,2.23),.037,('7d7652','metal'),6,3)
            for x in (-39.025,-36.08):b(x,sy,1.25,.086,.093,2,iron)
    sign((-35.058,101.75,1.78),.41,.26,'２','264f85','ebece7',pi/2,font=1)
    # Watch house.
    x=-37.66;y=104.38
    b(x,y,.2,3.98,3.97,.18,edge)
    b(x,y,.74,3.25,3.58,.96,mint)
    b(x,y,2.94,4.13,4.15,.23,con)
    b(x,y,3.12,3.92,3.89,.16,pale)
    b(x,y,1.21,3.46,3.8,.098,con)
    for i in (-1,1):
        for j in (-1,1):b(x+1.52*i,y+1.69*j,2.01,.21,.21,1.64,pale)
        for j in range(-2,3):
            b(x+j*.58,y+1.705*i,2.02,.59,.067,1.54,green)
            b(x+j*.58,y+1.705*i,2.02,.53,.078,1.44,gla)
            b(x+1.534*i,y+j*.644,2.02,.08,.648,1.54,green)
            b(x+1.534*i,y+j*.644,2.02,.095,.58,1.44,gla)
    sign((-36.005,104,1.66),.92,.32,'警衛室','e3dcc4','313734',pi/2)
    sign((-37.6,102.57,.78),1.1,.31,'警衛室','ebe4cd','263a35')
    for i,color in enumerate(['bb422c','375997','d29726','498659','d8d6ba','bd5024']):
        u=-38.97+.155*i
        post(u,102.24,.18,1.26+.035*i,.018,wood)
        quad((u,102.24,1.42+.035*i),(u,102.24,1.15+.035*i),(u+.14,102.14,1.1+.035*i),(u+.18,102.09,1.34+.035*i),(color,'cloth'))
    b(-38.54,102.25,.51,1.14,.14,.08,wood)
    b(-38.54,102.25,.26,1.21,.18,.23,wood)
    # Threshold with steel rail and old drain.
    for x in [-35.90,-35.76]:b(x,98.2,.134,.027,6.12,.022,silver)
    b(-36.13,98.2,.122,.21,6.16,.013,'35362e')
    for i in range(103):b(-36.13,95.18+.059*i,.136,.21,.029,.023,edge)

def window(x,y,z,w,h,opened=False,fine=False):
    frame=C([green,('6d816b','wood'),('8a937d','wood')])
    b(x,y,z-h/2-.01,w+.16,.3,.085,con)
    n=round(w/.75)
    sw=w/n
    for i in range(n):
        u=x+(i-n/2+.5)*sw
        if i%2==0 and opened:
            if opened!=2:b(u,y+.08,z-.20,sw,.02,h-.42,('292929','matte'))
        else:
            v=y+(.042 if i%2 else -.016)
            if fine:
                for dx in [-1,1]:b(u+dx*(sw/2-.022),v,z-.2,.044,.068,h-.41,frame)
                for t in [-.5,.01,.5]:b(u,v,z-.2+(h-.41)*t,sw,.068,.048,frame)
                if opened!=2:b(u,v,z-.2,sw-.02,.028,h-.41,gla)
                else:
                    # Glass only on upper half; open sash below.
                    pane=C([gla,('778482','glass')])
                    if y<85 or i==1:b(u,v,z+.15,sw-.045,.024,.65,pane)
            else:
                b(u,v,z-.2,sw,.076,h-.41,frame)
                b(u,v,z-.2,sw-.055,.086,h-.52,C([gla,gla,('4b5556','glass'),('60655f','glass')]))
        if opened==2 and y>85 and i%2==0:
            b(u,y,z+h/2-.025,sw,.052,.052,frame)
            b(u,y,z+h/2-.37,sw,.052,.052,frame)
        else:
            b(u,y,z+h/2-.2,sw,.075,.40,frame)
            b(u,y,z+h/2-.2,sw-.059,.085,.32,gla)
    for dx in [-1,1]:b(x+dx*w*.5,y,z,.061,.12,h,frame)

def roomdoor(x,z,opened=False):
    # Opening on Y=81.5. Door slides parallel to wall.
    for a in (-.681,.681):b(x+a,81.49,z+1.16,.078,.22,2.32,green)
    b(x,81.5,z+2.32,1.44,.22,.104,green)
    b(x,81.38,z+2.44,2.53,.047,.074,wood)
    for k in [-1,1]:
        u=x+k*(.98 if opened else .33)
        b(u,81.37,z+1.13,.665,.07,2.26,green)
        for i in (1.45,1.95):b(u,81.37,z+i,.568,.084,.424,gla)
        for i in (.36,.893):
            b(u,81.37,z+i,.54,.083,.44,('738e77','wood'))
        for i in (-1,1):post(u-.23*k,81.37+.057*i,z+.95,.175,.015,silver)
    for k in (-1,0,1):b(x+k*.46,81.50,z+2.63,.416,.10,.44,gla)

def classroom_block(y,count):
    n=7
    start=-101.7
    main=y==79
    for lev in range(3):
        z=.54+3.58*lev
        b(-70.2,y+5,z-.113,63.4,10.42,.225,con)
        b(-70.2,y+5,z+3.43,63.61,10.82,.25,pale)
        b(-70.2,y+.12,z+3.09,63.54,.48,.53,pale)
        b(-70.2,y-.15,z+3.42,63.7,.2,.17,('9a795a','tile'))
        b(-70.2,y-.11,z+3.61,63.78,.55,.083,edge)
        if lev>0:
            b(-70.2,y+.14,z+.34,63,.15,.68,tile)
            for h in (.71,1.01):b(-70.2,y+.13,z+h,63,.229,.073,edge)
            for j in range(119):b(start+.535*j,y+.13,z+.86,.028,.039,.31,iron)
        else:
            for a in range(3):b(-70.2,y-.28-.27*a,.47-.14*a,63,.28,.139,con)
            b(-70.2,y+5,.23,63.1,10,.28,edge)
        for j in range(15):
            x=start+j*4.5
            b(x,y+.12,z+1.64,.39,.45,3.34,pale)
            b(x,y+.12,z+.59,.418,.465,1.2,mint)
            b(x,y+.12,z+.078,.45,.49,.16,edge)
            b(x,y+5,z+3.23,.31,9.96,.29,lime)
            if j%4==0:post(x-.28,y-.109,z-.27,3.64,.055,('666d65','metal'))
        b(-38.68,y+6.25,z+1.67,.18,7.58,3.36,pale)
        b(-38.56,y+6.25,z+.55,.10,7.58,1.14,mint)
        for j in range(n):
            x=start+j*9
            focus=main and lev==0 and j==3
            fine=main and lev==0 and j in [2,3,4]
            b(x,y+6.25,z+1.66,.17,7.5,3.32,lime)
            b(x,y+6.25,z+.54,.192,7.5,1.08,'92aa98')
            for yy in [y+2.50,y+9.91]:
                front=yy==y+2.5
                b(x+4.5,yy,z+3.06,9,.19,.52,pale)
                b(x+4.5,yy,z+.48,6.00 if front else 9,.183,.96,'a6b29c' if focus else mint)
                b(x+4.5,yy,z+.065,6 if front else 9,.205,.13,edge)
                for k in [-1,1]:
                    if front:
                        u=x+4.5+3.75*k
                        if fine:roomdoor(u,z,focus)
                        else:
                            b(u,yy,z+1.41,1.5,.19,2.84,green)
                            b(u,yy,z+1.76,1.26,.206,1.035,gla)
                            b(u,yy-.106,z+1.16,.042,.038,2.36,wood)
                            b(u,yy-.107,z+2.58,1.26,.036,.32,gla)
                    else:b(x+4.5+4*k,yy,z+1.88,1,.19,1.86,pale)
                w=5.58 if front else 6.64
                b(x+4.5,yy,z+1.88,.268,.19,1.86,pale)
                for k in [-1,1]:
                    b(x+4.5+(.25+w/2)*k,yy,z+1.88,.29,.19,1.86,pale)
                    b(x+4.5+(.25+w/2)*k,yy,z+.478,.29,.19,.956,'a6b29c' if focus else mint)
                    window(x+4.5+(.066+w/4)*k,yy,z+1.88,w/2-.14,1.84,2 if focus else (1 if R.random()<.45 else 0),fine)
            # Projecting enamel class plate. Double-sided to read on either approach.
            u=x+1.5
            b(u,y+2.15,z+2.31,.046,.514,.225,green)
            label='一二三四五六'[(count+lev)%6]+'年'+'五四三二一六七'[j]+'班'
            for side in (-1,1):sign((u+.027*side,y+2.15,z+2.31),.481,.186,label,'ebdec0','223c4c',side*pi/2)
            if fine:
                for a in [3.1,6.3]:
                    b(x+a,y+1.33,z+3.26,1.22,.16,.089,silver)
                    for d in [-.052,.052]:rod((x+a-.555,y+1.33+d,z+3.2),(x+a+.555,y+1.33+d,z+3.2),.018,paper,9)
    # Parapets and utility roof.
    for d in (.2,9.9):
        b(-70.20,y+d,11.54,63.37,.213,.63,pale)
        b(-70.20,y+d,11.89,63.42,.28,.091,edge)
    for x in (-101.65,-38.76):b(x,y+5.05,11.56,.21,9.64,.64,pale)
    # Service pipe, rain heads and roof access over the west stairs.
    for i in range(8):
        x=-99.7+7.5*i
        b(x,y+7.82,11.38,.174,.078,.22,edge)
        if i%3==0:
            b(x,y+4.4,11.44,1.42,.83,.368,con)
            b(x,y+4.4,11.64,1.56,.94,.052,silver)
    tube([(-99.92,y+7.82,11.50),(-44.20,y+7.82,11.50),(-44.20,y+7.82,13.92)],.043,iron)
    b(-98.6,y+2.77,12.51,4.14,3.64,2.52,pale)
    b(-98.6,y+2.77,13.86,4.41,3.91,.204,edge)
    b(-96.52,y+2.36,12.37,.073,1.12,2.19,green)
    for i in range(8):b(-100.0+.38*i,y+.93,13.09,.23,.068,.441,gla)
    b(-43,y+6,12.45,5,4.0,2.4,pale)
    b(-43,y+6,13.72,5.52,4.41,.14,edge)
    for x in (-43.9,-42.1):
        post(x,y+6,13.77,1.84,.75,silver,18)
        for h in (.16,.85,1.75):post(x,y+6,13.77+h,.052,.776,iron,18)

def blackboard():
    import numpy as np
    W,H=1452,416
    im=Image.new('RGB',(W,H),'#294541')
    d=ImageDraw.Draw(im)
    for _ in range(110):
        x=R.randint(0,W);y=R.randint(0,H)
        d.line((x,y,x+R.randint(-200,200),y+R.randint(-35,35)),fill=C(['#314844','#294640','#29423e']),width=R.randint(1,6))
    # The board was wiped in a hurry. Chalk ghosts sit beneath broad curved smears.
    for i,s in enumerate(['春眠不覺曉','處處聞啼鳥','夜來風雨聲','花落知多少']):
        letters(im,830-80*i,34,58,s,C(['b6c2b1','9eac9b']),True,2)
    letters(im,931,32,59,'春曉','bbc8b0',True,2)
    for k in (112,186,284):
        for _ in range(76):
            x=R.randint(442,630); y=k+R.randrange(-72,67)
            r=R.randint(240,463)
            d.arc((x-r,y,x+r,y+2*r),211+0,315,fill=C(['#4b6158','#465954','#394e48','#3f554d']),width=R.randint(1,4))
            d.line((x,y,x+R.randint(130,440),y+R.randint(-100,81)),fill=C(['#3e5551','#41574d','#3a5049']),width=R.randint(2,9))
    # Abraded areas where the eraser lifted only part of a stroke.
    for i,t in enumerate(['處處','風雨','落知']):
        letters(im,750-80*i,[34,150,92][i],58,t,['859a8f','728a7f','627b72'][i],True,2)
    d.arc((483,16,931,375),210,280,fill='#8da091',width=2)
    for j in range(326):
        px=R.randint(16,W-18);py=H-1-int(45*(j/326)**6)
        d.ellipse((px,py,px+2,py+2),fill='#afbbaa')
    letters(im,1378,14,38,'六月五日','ebe8d8',True,2)
    letters(im,1322,18,36,'星期四','ebebdf',True,2)
    letters(im,1240,21,42,'值日生','f6ce89',True,2)
    for i,t in enumerate(['十二號','廿八號']):letters(im,1233-i*57,186,36,t,'e8e2cd',True,2)
    d.line((1136,0,1134,416),fill='#abb7a4',width=3)
    letters(im,1060,18,44,'國語','e3b36c',True,2)
    letters(im,346,33,50,'家庭作業','f0d58d',True,2)
    letters(im,268,34,45,'生字兩行','e5e4d1',True,2)
    letters(im,203,38,45,'明帶水彩','e3e3c7',True,2)
    d.line((433,0,432,416),fill='#9fa998',width=3)
    r=np.random.default_rng(1986)
    nu=np.asarray(im).astype('f')
    nu+=r.normal(0,1,(H,W,1))*(nu[:,:,0:1]*.089+1)
    im=Image.fromarray(nu.clip(0,255).astype('uint8'))
    x=-65.904
    b(x+.05,85.15,1.99,.095,4.92,1.48,wood)
    patch([(x,87.54,1.31),(x,82.76,1.31),(x,82.76,2.67),(x,87.54,2.67)],im)
    b(x-.04,85.15,1.269,.13,4.87,.05,silver)
    for j in range(18):
        y=U(83.3,86.9)
        rod((x-.053,y,1.30),(x-.047,y+U(.025,.095),1.30),.007,C([paper,paper,'ddbe78','de9784']),8)
    b(x-.054,85.87,1.318,.077,.146,.039,'493a32')
    b(x-.054,85.87,1.342,.077,.146,.016,wood)
    b(-65.86,85.15,3.19,.062,2.52,.438,wood)
    sign((-65.897,85.15,3.19),2.45,.37,'禮　義　廉　恥','e5d8b8','29352d',-pi/2,font=2)
    grain=random.Random(198)
    for _ in range(255):
        u=grain.uniform(82.87,87.42);v=x-grain.uniform(.018,.097);r=grain.uniform(.001,.0047)
        tri((v,u,1.296),(v+r,u,1.296),(v,u+r*2,1.296),grain.choice([paper,'eac87c','bfba9a']))
    # Teacher's rostrum and wall clock.
    b(-66.41,85.28,.604,1.22,4.3,.128,wood)
    b(-66.52,85.16,1.084,.58,1.24,.83,wood)
    b(-66.52,85.16,1.521,.68,1.36,.058,('b28352','wood'))
    b(-66.58,85.09,1.573,.23,.31,.043,paper,.044)
    rod((-65.81,82.17,3.03),(-65.925,82.17,3.03),.227,wood,32)
    rod((-65.925,82.17,3.03),(-65.93,82.17,3.03),.20,paper,32)
    for i in range(12):
        a=i*pi/6
        rod((-65.934,82.17+sin(a)*.158,3.03+cos(a)*.158),(-65.934,82.17+sin(a)*.185,3.03+cos(a)*.185),.006,dark,5)
    for a,r in [(pi,.152),(3*pi/4,.11)]:rod((-65.939,82.17,3.03),(-65.939,82.17-sin(a)*r,3.03+cos(a)*r),.009,dark,6)

def textbook(x,y,z,angle=0,hw=False):
    def tr(a,b):return (x+a*cos(angle)-b*sin(angle),y+a*sin(angle)+b*cos(angle),z+.015)
    w,h=.153,.211
    b(x,y,z+.0065,h,w,.013,paper,angle)
    im=Image.new('RGB',(224,310),'#ceb77b' if hw else '#eee0b7')
    d=ImageDraw.Draw(im)
    if hw:
        d.rectangle((15,15,209,293),outline='#655438',width=4)
        d.rectangle((122,26,191,163),outline='#896b49',width=2)
        letters(im,133,42,34,'作業簿','443923',True)
        for yy in (216,246,276):d.line((40,yy,184,yy),fill='#715c36',width=1)
        letters(im,30,194,18,'四年二班','40372d')
    else:
        d.rectangle((4,5,218,302),outline='#516044',width=2)
        d.ellipse((16,52,85,121),fill='#d15632')
        for i,c in enumerate(['#719579','#336e67','#3a7383']):
            q=128+i*30
            d.polygon([(8,q),(47,q-11),(91,q+17),(138,q-8),(217,q+12),(217,295),(8,295)],fill=c)
        d.polygon([(62,215),(133,215),(124,227),(74,227)],fill='#8d391a')
        d.polygon([(95,149),(95,211),(64,211)],fill='#faf0c5')
        d.polygon([(99,151),(99,211),(129,211)],fill='#e4d3af')
        for i in range(9):d.line((28+7*i,235+4*i,105+8*i,235+4*i),fill='#639b9b',width=2)
        letters(im,58,16,18,'國民小學','2a4946')
        letters(im,154,32,49,'國語','1e3e39',True)
        letters(im,131,50,19,'第八冊','62351d',True)
        letters(im,47,271,18,'國立編譯館','f0e2b9')
    patch([tr(-h/2,w/2),tr(-h/2,-w/2),tr(h/2,-w/2),tr(h/2,w/2)],im)

def eased(center,size,r,col,upright=False):
    # Radiused corners cut in plan and 4mm chamfer on the visible face.
    x,y,z=center;w,d,h=size
    def outline(t,a):
        pts=[]
        for i,(dx,dy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for j in range(4):
                alpha=pi*(i/2+j/6)
                xx=dx*(w/2-r)+(r-a)*cos(alpha)
                yy=dy*(d/2-r)+(r-a)*sin(alpha)
                pts.append((x-t,y+xx,z+yy) if upright else (x+xx,y+yy,z+t))
        return pts
    A=outline(-h/2,0);B=outline(h/2-.004,0);D=outline(h/2,.004)
    for i in range(len(A)):
        if i>1:
            tri(A[0],A[i],A[i-1],col)
            tri(D[0],D[i-1],D[i],col)
        quad(A[i-1],A[i],B[i],B[i-1],col)
        quad(B[i-1],B[i],D[i],D[i-1],col)

def seat(x,y,focus=False):
    # Individual wooden desk with open-front drawer, mortised rails, separate chair.
    c=(C(['b47e4f','b7854e','a88356','ae8153','bb8d54']),'wood')
    d=(C(['715339','885334','815739','795639']),'wood')
    eased((x,y,1.18),(.429,.569,.04),.023,c)
    rod((x+.165,y-.147,1.199),(x+.165,y+.147,1.199),.003,d,5)
    for i in [-1,1]:b(x+i*.069,y,1.2002,.0018,.551,.0006,d)
    for i in (-1,1):
        for j in (-1,1):
            b(x+i*.149,y+j*.236,.856,.046,.049,.629,d)
        b(x,y+i*.236,1.082,.335,.055,.15,d)
        b(x,y+i*.236,.683,.332,.038,.049,d)
        for j in (-1,1):
            b(x+i*.109,y+j*.28,1.18,.018,.014,.012,d)
    b(x+.153,y,1.085,.043,.46,.15,d)
    b(x,y,1.009,.339,.43,.026,c)
    b(x+.147,y,.701,.041,.463,.052,d)
    if R.random()<.3:b(x-.06,y,1.04,.229,.182,.037,paper,.065)
    u=x-U(.295,.44)
    eased((u,y,.899),(.322,.343,.039),.023,c)
    for i in (-1,1):
        b(u-.139,y+i*.14,.861,.038,.038,.636,d)
        b(u+.127,y+i*.14,.717,.036,.036,.349,d)
        b(u,y+i*.14,.692,.27,.038,.038,d)
    eased((u-.141,y,1.162),(.365,.126,.035),.021,c,True)
    b(u-.14,y,.694,.038,.285,.042,d)
    for i in (-1,1):
        rod((u-.158,y+i*.14,1.163),(u-.162,y+i*.14,1.163),.0066,silver,8)
    scratch=random.Random(round(100*x+1000*y))
    for _ in range(scratch.randrange(1,7)):
        v=y+scratch.uniform(-.13,.11);z=scratch.uniform(1.121,1.219)
        tri((u-.159,v,z),(u-.159,v,z+.003),(u-.159,v+scratch.uniform(.009,.046),z+.007),scratch.choice([dark,'aa824f','714531']))
    if focus:
        textbook(x-.012,y+.074,1.201,-.048,True)
        textbook(x-.021,y-.031,1.218,.085)
        b(x+.014,y-.187,1.22,.205,.066,.037,('396581','metal'),-.18)
        b(x+.014,y-.187,1.238,.212,.071,.008,('6b98a4','metal'),-.18)
        b(x+.014,y-.187,1.244,.142,.037,.003,('e4ccb1','matte'),-.18)
        # Metal latch, printed pencil-case stripes and an old two-tone rubber.
        for a in [-1,1]:
            rod((x-.071,y-.174+a*.016,1.246),(x+.09,y-.204+a*.016,1.246),.002,'bb6443',6)
        b(x+.009,y-.223,1.236,.044,.009,.012,silver,-.18)
        b(x+.086,y+.183,1.212,.059,.023,.021,'d0c8a7',.41)
        b(x+.086,y+.183,1.214,.032,.025,.022,('61728a','matte'),.41)
        rod((x-.152,y+.166,1.207),(x+.011,y+.205,1.207),.004,'d7a652',6)
        # Metal latch, printed pencil-case stripes and an old two-tone rubber.
        for a in [-1,1]:
            rod((x-.071,y-.174+a*.016,1.246),(x+.09,y-.204+a*.016,1.246),.002,'bb6443',6)
        b(x+.009,y-.223,1.236,.044,.009,.012,silver,-.18)
        b(x+.086,y+.183,1.212,.059,.023,.021,'d0c8a7',.41)
        b(x+.086,y+.183,1.214,.032,.025,.022,('61728a','matte'),.41)
        rod((x-.152,y+.166,1.207),(x-.163,y+.163,1.207),.003,dark,6)
    elif R.random()<.20:b(x-.05,y+.048,1.21,.213,.156,.019,C([paper,'997d54','658379','ac9b70']),U(-.16,.22))

def indoor():
    blackboard()
    # Loosely gathered cotton curtains over the open north-facing sashes.
    rod((-73.78,88.735,3.47),(-66.57,88.735,3.47),.015,wood)
    for n,(x,sgn,wide) in enumerate([(-73.69,1,.52),(-70.29,-1,.36),(-70.11,1,.41),(-66.72,-1,.64)]):
        def drape(i,j):
            t=i/18
            g=[.98,.82,.63,.37,.68,.89][j]
            u=x+sgn*wide*t*g
            v=88.708+.076*sin(28*t+n+.29*j)*(.23+g)-.16*(j/5)**5
            z=[3.43,3.11,2.72,2.15,1.82,1.415][j]+.014*sin(7*t+j)+.004*j*cos(11*t)
            return u,v,z
        for i in range(18):
            if i%3==0:
                u,v,z=drape(i,0)
                rod((u,88.735,3.477),(u,v,z-.009),.008,silver,4)
            for j in range(5):
                quad(drape(i,j),drape(i+1,j),drape(i+1,j+1),drape(i,j+1),('dbd5b8','cloth'))
        b(x+wide*.16*sgn,88.668,2.151,wide*.41,.11,.055,('ab9365','cloth'))
    # Terrazzo floor with inserted brass dividers.
    b(-70.2,85.2,.541,8.82,7.18,.005,('b4ae99','matte'))
    for x in range(-74,-65):b(x,85.2,.544,.008,7.18,.002,'79725a')
    for y in range(82,89):b(-70.2,y,.544,8.82,.008,.002,'79725a')
    b(-74.57,85.3,2.317,.078,5.23,1.52,wood)
    b(-74.524,85.3,2.317,.038,5.106,1.38,('3b6156','cloth'))
    sign((-74.50,85.3,2.812),1.015,.253,'作品欣賞','3b6156','efdbc0',pi/2)
    for j in range(6):
        y=83.245+j*.81
        col=['e3c283','cadaae','ece1cb','bbd2c7','eab383','d9d6a1'][j]
        b(-74.49,y,2.213,.024,.62,.857,col)
        sign((-74.472,y,2.226),.377,.73,['勤學','知足','守時','誠信','互助','友愛'][j],col,'45413a',pi/2,True,2)
        for z in (1.827,2.59):ball((-74.463,y,z),.016,'a34c28')
    b(-74.59,85.25,.643,.066,7.25,.18,edge)
    for i in range(6):
        for y in (81.946,82.542,84.06,84.663,85.85,86.45,87.58,88.18):
            seat(-72.35+i*1.05+U(-.022,.022),y+U(-.018,.018),i==2 and y==84.06)
    wear=random.Random(771)
    for _ in range(57):
        u=wear.uniform(-74.1,-73.1);v=wear.uniform(81.74,86.91)
        tri((u,v,.546),(u+.013,v+.012,.546),(u+.038,v+wear.uniform(-.066,.072),.546),wear.choice(['978e80','b2a389','948b7c']))
    # A workbook is open on the neighbouring desk with slightly curled ruled pages.
    x,y=-70.35,84.699
    for side in (-1,1):
        b(x,y+.081*side,1.206,.216,.158,.009,paper)
        for j in range(9):
            v=y+side*(.025+j*.015)
            b(x,v,1.212,.184,.0016,.001,'597078')
        for i in range(4):
            a=i*.04;z=1.213+.013*sin(a*19)
            v=y+side*a;t=v+.04*side
            quad((x-.105,v,z),(x+.105,v,z),(x+.105,t,z+.006),(x-.105,t,z+.006),paper)
            for j in range(3):
                u=v+side*(j+.4)*.013
                b(x,u,z+.002+.002*j,.183,.0016,.001,'7f918e')
    # Fans and fluorescent fixtures, unlit.
    for x in [-72.1,-68.18]:
        for y in (83.45,86.95):
            post(x,y,3.27,.61,.022,silver)
            post(x,y,3.15,.148,.126,('7f8d78','metal'),16)
            for j in range(3):
                a=2*pi*j/3+x+y
                b(x+.371*cos(a),y+.371*sin(a),3.20,.58,.113,.022,('a4ad94','metal'),a)
    for x in (-72.08,-68.24):
        for y in (82.45,85.17,87.85):
            b(x,y,3.737,1.25,.23,.109,silver)
            for dy in (-.067,.067):rod((x-.58,y+dy,3.665),(x+.58,y+dy,3.665),.023,paper)
    # Notice board with two columns of distinct notices, paper pinheads.
    b(-76.12,81.223,2.23,2.29,.093,1.20,wood)
    b(-76.12,81.168,2.23,2.22,.04,1.12,('366255','cloth'))
    sign((-76.12,81.14,2.648),.63,.158,'布告欄','355c4b','ffdb84')
    for j,(txt,lines) in enumerate([
        ('通告',['夏季作息時間','午休請保持安靜','離開教室關燈','訓導處啟']),
        ('路隊',['放學依次排隊','請跟隨路隊旗','穿越馬路小心','遵守交通規則']),
        ('音樂會',['弦樂合奏','兒童合唱','學生活動中心','歡迎家長參加']),
        ('值日表',['星期一　二號','星期二　六號','星期三　八號','星期四　十二號']),
        ('榮譽榜',['整潔比賽','三年二班','四年六班','五年三班'])]):
        x=-76.96+.41*j;z=2.195+U(-.072,.06)
        color=C(['e3dcbd','d69e7c','c9c8b2','d7b977'])
        b(x,81.139,z,.337,.01,.49,color)
        page=Image.new('RGB',(212,308),'#'+color)
        d=ImageDraw.Draw(page)
        d.rectangle((9,8,203,298),outline='#735f47',width=2)
        letters(page,106-len(txt)*21,18,42,txt,'503931')
        d.line((19,66,193,66),fill='#735f47',width=2)
        for a,t in enumerate(lines):
            letters(page,162-46*a,81,24,t,'4a4535',True)
        if j in (0,1,4):
            d.rectangle((31,243,66,279),outline='#9b3824',width=3)
            letters(page,34,248,27,'印','9b3824')
        else:
            for a in range(4):d.ellipse((37+37*a,258,49+37*a,270),fill='#9f5333')
        patch([(x-.168,81.128,z-.244),(x+.168,81.128,z-.244),(x+.168,81.128,z+.244),(x-.168,81.128,z+.244)],page)
        for _ in range(7):R.random()
        ball((x,81.126,z+.222),.011,'ae391f')
    # Tin dustpan, straw brooms and enameled bucket.
    x=-74.82;y=80.995
    for dx in (-.19,.12):
        rod((x+dx,y,.65),(x+.11+dx,81.255,1.926),.018,wood)
        for j in range(18):
            rod((x+dx+U(-.157,.162),y+U(-.027,.031),.54),(x+dx+U(-.023,.02),y+.044,.824),.011,C(['ae8a53','95733e','cab175']),5)
        b(x+dx,y+.04,.795,.108,.067,.038,'68372a')
    b(x-.35,y-.22,.554,.317,.289,.016,iron)
    b(x-.35,y-.08,.60,.317,.021,.121,iron)
    post(x-.35,y-.08,.565,.735,.011,iron)
    for a in (-1,1):tri((x-.35+.151*a,y-.37,.555),(x-.35+.151*a,y-.08,.555),(x-.35+.151*a,y-.08,.668),iron)
    x=-74.42;y=80.72
    post(x,y,.545,.303,.149,('3b7471','metal'),20)
    post(x,y,.833,.018,.159,silver,20)
    post(x,y,.851,.002,.144,('213734','glass'),20)
    tube([(x+.149*cos(i*pi/10),y,.785+.20*sin(i*pi/10)) for i in range(11)],.004,silver,5)
def grounds():
    # Inferred paint on damp cinder track. Long curved arc follows the south parcel.
    b(-89.5,109,.039,109,194,.162,('9f9888','road'))
    x0,x1=-104.5,-67
    y=43.1
    def outline(r):
        return ([(x1+r*cos(i*pi/50),y+r*sin(i*pi/50)) for i in range(-25,26)]
              + [(x0+r*cos(i*pi/50),y+r*sin(i*pi/50)) for i in range(25,76)])
    def ribbon(r,dr,z,col):
        a=outline(r)
        t=outline(r+dr)
        for i in range(len(a)):
            quad((*a[i-1],z),(*t[i-1],z),(*t[i],z),(*a[i],z),col)
    a=outline(20)
    for i in range(len(a)):tri((-85,y,.126),(*a[i-1],.126),(*a[i],.126),('958e63','grass'))
    ribbon(20,5.62,.126,('9d6652','road'))
    for i in range(6):ribbon(20+i*1.12,.051,.133,('d6c8ae','concrete'))
    for i in range(5):
        for t in [0,.63]:
            b(-97.4+t+i*1.51,63.69+1.12*i,.139,.057,1.11,.009,'d1c3a7')
    for h in [-1,1]:
        for s in [-1,1]:
            b(-85.75+9*s,43.1+7.71*h,.13,.057,15.42,.009,'ded2b8')
            b(-85.75,43.1+15.42*s,.13,18,.056,.009,'ded2b8')
    for y in (35.39,50.81):
        for i in [-1,1]:
            x=-85.75+10.3*i
            tube([(x,y,.12),(x,y,3.06),(x-i*.94,y,3.34)],.066,iron,10)
            b(x-1.04*i,y,3.40,.081,1.745,1.04,'cec7ab')
            u=x-1.11*i
            for j in [-1,1]:
                b(u,y+.305*j,3.32,.016,.045,.42,'75473c')
                b(u,y,3.32+j*.21,.016,.656,.045,'75473c')
            u-=i*.23
            tube([(u+.227*cos(k*pi/7),y+.227*sin(k*pi/7),3.06) for k in range(15)],.011,'ac4727',5)
    # Flagpole and assembly stand.
    b(-82,76,.44,8.07,3.66,.665,('a38061','tile'))
    b(-82,76,.828,8.27,3.79,.149,edge)
    b(-82,76,.975,8.19,3.79,.15,con)
    for s in [-1,1]:
        b(-82+3.62*s,76.14,2.45,.356,.356,2.90,mint)
        b(-82+3.62*s,77.44,2.45,.356,.356,2.90,mint)
        b(-82+3.62*s,76.14,1.2,.438,.438,.34,edge)
        for i in range(5):
            b(-82+4.29*s+i*.30*s,75.7,.514-i*.077,.30,2.09,.78-i*.154,con)
    b(-82,77.446,2.457,7.13,.185,2.84,('d6cdb2','tile'))
    b(-82,75.99,3.977,8.74,4.3,.242,edge)
    b(-82,75.99,4.136,8.96,4.48,.126,con)
    b(-82,73.85,3.797,8.76,.202,.441,'9a6644')
    sign((-82,73.741,3.792),1.38,.384,'司令臺','8e553a','eee0a5',font=2)
    b(-82,77.287,2.95,4.45,.088,.614,wood)
    sign((-82,77.231,2.95),4.34,.529,'莊敬自強　處變不驚','e3d8b4','2b3d52',font=2)
    b(-82,75.32,1.56,1.23,.52,1.01,wood)
    b(-82,75.32,2.07,1.35,.665,.075,('b38759','wood'))
    for x in (-82.49,-81.51):b(x,75.042,1.54,.054,.042,.92,dark)
    for s in (-1,1):
        # Metal rails at the outer edges of the stage stairs.
        for i in range(5):
            u=-82+s*(4.29+.3*i)
            post(u,76.66,.904-.154*i,.79,.023,iron)
        rod((-82+s*4.29,76.66,1.694),(-82+s*5.49,76.66,1.078),.033,iron)
    for x in (-87.34,-76.59):
        b(x,73.23,.309,1.27,1.243,.34,con)
        b(x,73.23,.61,.87,.88,.3,tile)
        b(x,73.23,.84,.654,.65,.18,edge)
        post(x,73.23,.91,11.26,.064,silver,12)
        post(x,73.23,.93,2.26,.086,silver,12)
        ball((x,73.23,12.218),.11,('be9e5b','metal'),12,6)
        rod((x-.12,73.23,2.2),(x-.08,73.23,12.14),.006,paper,5)
        rod((x+.139,73.23,2.1),(x+.087,73.23,12.14),.005,paper,5)
        for i in [-1,1]:
            rod((x+.063,73.22,2.135),(x+.172,73.22,2.135+i*.11),.014,iron,6)
        tube([(x+.129+.038*cos(t*.88),73.23+.052*sin(t*.88),2.03+t*.008) for t in range(22)],.007,paper,6)
        tube([(x-.12,73.23,2.2),(x-.086,73.14,2.2),(x+.075,73.14,2.16),(x+.13,73.194,2.10)],.007,paper,6)
    # Weathered rubber dodgeball.
    q=(-70,70.9,.237)
    ball((-70,70.9,.121),(.098,.098,.004),('543d2b','matte'),18,4)
    # Soft earth and irregular stone surround around the trunk flare.
    post(-67,74,.118,.016,1.10,('5f4937','grass'),32)
    for j in range(27):
        a=j*2*pi/27
        b(-67+1.055*cos(a),74+1.055*sin(a),.179,.139,.238,.122,('8e674e','brick'),a)
        for k in range(3):
            t=.62+.27*sin(j*2.6+k*.45)
            u=-67+t*cos(a);v=74+t*sin(a)
            tri((u,v,.139),(u-.056,v+.035,.144),(u-.057,v-.027,.141),('aa7b39','leaf'))
    ball(q,.12,('bd4726','matte'),24,18)
    for i in range(-2,3):
        ra=.12*cos(i*.48)
        tube([(q[0]+ra*cos(k*pi/13),q[1]+.12*sin(i*.48),q[2]+ra*sin(k*pi/13)) for k in range(27)],.00188,'852f1f',4)
    # Exercise bars, a ladder slide and a climbing frame.
    for x in (-123,-126,-129):
        for s in (-1,1):post(x,66+s*.92,.12,1.17+(-x-123)*.113,.045,('8a422b','rust'))
        rod((x,65.08,1.29+(-x-123)*.113),(x,66.92,1.29+(-x-123)*.113),.032,silver)
    for i in range(5):
        for j in range(5):
            x=-139+i*.81;y=52+j*.8
            post(x,y,.12,2.21,.023,C([green,iron,'96482f']))
            for h in [.86,1.59,2.33]:
                if i<4:rod((x,y,h),(x+.81,y,h),.023,iron,6)
                if j<4:rod((x,y,h),(x,y+.8,h),.023,'9e793c',6)
    x=-138;y=36
    b(x,y,1.341,1,1.8,2.44,('a6bdb0','mosaic'))
    for i in range(13):b(x,y-.98-i*.24,1.29-i*.09,1.04,.247,2.34-i*.182,con)
    for s in [-1,1]:
        u=x+s*.46
        tube([(u,y-4,.56),(u,y-.8,2.95),(u,y+.92,2.95),(u,y+4.73,.43)],.115,('a27753','mosaic'))
    quad((x-.48,y+.83,2.56),(x+.48,y+.83,2.56),(x+.48,y+4.69,.30),(x-.48,y+4.69,.30),silver)

def wash(x,y):
    if x<-60:
        # A cotton cleaning cloth, draped across the basin's front lip.
        def clothpoint(i,j):
            a=i/16
            f=[.0,.03,.041,.047,.050,.046,.040][j]
            return (x-.97+.41*a+.013*sin(6*a+j),y-[.26,.325,.393,.405,.41,.423,.44][j]+f*sin(18*a+j*.36)*.5,[.913,.923,.916,.85,.779,.74,.61][j]+.008*sin(17*a)+j*.003*cos(27*a))
        for j in range(6):
            for i in range(16):
                col='9b6050' if j==4 else ('abb6a1' if i in (2,14) else 'ddd5bc')
                quad(clothpoint(i,j),clothpoint(i+1,j),clothpoint(i+1,j+1),clothpoint(i,j+1),(col,'cloth'))
        for u in (x-1.14,x,x+.57):
            for t in range(4):
                q=u+.044*sin(u+t)
                tri((q,y-.396,.857),(q+.021,y-.396,.865),(q+.019,y-.396,.712+.035*cos(t)),('647970','mosaic'))
    for s in (-1,1):
        b(x+s*1.19,y,.443,.236,.63,.66,mint)
    b(x,y,.72,3.05,.697,.143,mint)
    b(x,y,.799,2.93,.56,.02,('737c76','mosaic'))
    b(x,y+.328,1.02,3.08,.12,.78,mint)
    b(x,y-.334,.798,3.09,.12,.22,mint)
    for s in (-1,1):b(x+1.48*s,y,.796,.118,.671,.236,mint)
    for i in range(-2,3):
        u=x+i*.57
        tube([(u,y+.27,1.16),(u,y+.008,1.16),(u,y+.008,1.084)],.024,silver)
        post(u,y+.13,1.17,.079,.016,iron)
        rod((u-.069,y+.13,1.25),(u+.069,y+.13,1.25),.011,silver)
        post(u,y,.802,.011,.038,iron)
    b(x-2.21,y,.547,.58,.49,.84,('acb2ab','metal'))
    b(x-2.21,y,.983,.64,.56,.071,silver)
    b(x-2.21,y+.263,1.216,.633,.091,.42,iron)
    sign((x-2.21,y+.212,1.25),.46,.136,'飲用水','dae3d2','203e40')
    for i in range(7):b(x-2.21,y-.249,.27+.039*i,.42,.022,.019,iron)
    post(x-2.46,y,.99,.133,.034,silver)
    rod((x-2.46,y,1.12),(x-2.4,y,1.17),.014,silver)

def wings():
    for x,y,w,d,H in [(-109,115,11,69,10.96),(-133,85,10,46,10.96),(-113,182,43,35,13.36),(-65,175,46,16,10.96)]:
        b(x,y,H/2,w,d,H,pale)
        b(x,y,H+.15,w+.8,d+.8,.31,con)
        for k in range(3):
            z=.54+3.58*k
            b(x,y,z,w+.55,d+.55,.26,edge)
            b(x,y,z+.58,w+.103,d+.103,1.06,mint)
            for s in [-1,1]:
                for j in range(int(w/3)):
                    u=x-w/2+1.72+j*3;v=y+s*(d/2+.03)
                    b(u,v,z+1.94,2.564,.06,1.59,gla)
                    b(u,v,z+2.28,2.568,.09,.067,green)
                    for i in (-1,0,1):b(u+i*.65,v,z+1.94,.04,.1,1.59,green)
                for j in range(int(d/3)):
                    u=x+s*(w/2+.03);v=y-d/2+1.7+j*3
                    b(u,v,z+1.94,.06,2.564,1.59,gla)
                    b(u,v,z+2.28,.09,2.568,.067,green)
                    for i in (-1,0,1):b(u,v+i*.65,z+1.94,.10,.04,1.59,green)
    sign((-113,164.445,10.8),4.24,.72,'學生活動中心','ddd7c0','354139',font=2)
    for y in (79,104,127):
        for k in range(3):
            z=.54+3.58*k
            b(-102.64,y+1.206,z-.113,2.3,2.653,.225,con)
            b(-102.67,y+7.944,z-.114,2.24,4.156,.23,con)
            if k<2:
                for i in range(10):
                    for s in (-1,1):
                        u=-102.67+s*.504
                        v=y+2.67+.315*(i if s==1 else 9-i)
                        b(u,v,z+.09+.179*i+1.79*(s<0),1.027,.315,.179,con)
                b(-102.67,y+6.51,z+1.67,2.19,1.68,.24,con)
                for ss in [-1,1]:
                    u=-102.67+ss*.97
                    a=z+1.79*(ss<0)
                    rod((u,y+2.5,a+.932+1.79*(ss<0)),(u,y+5.82,a+.94+1.79*(ss>0)),.038,iron)
                    for i in range(10):post(u,y+2.67+.315*(i if ss==1 else 9-i),a+.175+.179*i,.91,.021,iron)
        b(-102.7,y+5,11.30,2.36,10.1,.17,con)

def court_tree_flare(x,y,H):
    """Irregular flutes merge into the trunk and disappear below the planting bed."""
    local=random.Random(round(391*x+4917*y))
    bark=local.choice(['544939','60513c','453e36','70604d'])
    lean=local.uniform(0,6)
    rise=H*local.uniform(.214,.337)
    r=random.Random(861956)
    ridges=[(i*2*pi/8+r.uniform(-.17,.17),r.uniform(.36,.56),r.uniform(.095,.218),
              r.uniform(-.20,.23),r.uniform(-.135,.135)) for i in range(8)]
    def surface(a,z):
        # Angular changes along each root make a sweeping parabolic crest.
        lift=max(0,(1.42-z)/1.36)
        depth=0
        for t,length,width,curve,tilt in ridges:
            q=(a-t-curve*lift-tilt*sin(lift*pi)+pi)%(2*pi)-pi
            depth+=length*m.exp(-.5*(q/width)**2)
        base=.389-.158*(z/rise)+.046*lift+.013*sin(7*a+z)+.005*sin(23*a-.6*z)
        rad=min(.957,base+depth*(lift**4.8))-.084*max(0,(z-1.1)/.32)**2
        offset=.028*H*(z+.01)/rise
        return (x+offset*cos(lean)+rad*cos(a),y+offset*sin(lean)+rad*sin(a),z)
    def tone(f):
        return (''.join(f'{min(255,int(int(bark[j:j+2],16)*f)):02x}' for j in [0,2,4]),'wood')
    levels=[.075,.098,.124,.15,.186,.22,.28,.36,.46,.61,.79,.94,1.11,1.23,1.34,1.42]
    n=112
    for i in range(n):
        a=i*2*pi/n
        f=r.uniform(.87,1.12)+.058*sin(18*a)
        for k,z in enumerate(levels[1:]):
            u=levels[k]
            quad(surface(a,u),surface(a+2*pi/n,u),surface(a+2*pi/n,z),surface(a,z),tone(f*(.72+.28*min(1,z/.43))))
    # Secondary roots arch out of the humus, each tapering into the earth.
    for t,length,width,curve,tilt in ridges:
        bend=r.uniform(-.29,.29)
        prev=None
        for i in range(14):
            s=i/13;rad=.36+.61*s
            a=t+curve+bend*sin(2.77*s)
            w=.081*(1-.94*s)
            u=x+rad*cos(a);v=y+rad*sin(a)
            z=.154+.075*(1-s)**3-.062*s**4
            row=[]
            for j in range(10):
                q=j*pi/5
                row.append((u-sin(a)*w*cos(q),v+cos(a)*w*cos(q),z+w*.77*sin(q)))
            if prev:
                for j in range(10):quad(prev[j-1],prev[j],row[j],row[j-1],tone(.87+.16*sin(j*pi/5)))
            prev=row

def landscaping(tree):
    court_tree_flare(-67,74,12)
    for x,y,h in [(-67,74,12),(-92.5,73.4,10.6),(-53.5,74,9),(-47,92.2,8.9),(-60,100.8,8.2),(-79,92.3,9.7),(-89,100.7,8.3),(-42,120,9.4),(-68,121,10.9),(-92,119,9.7),(-67,153,10),(-82,151,11),(-117,52,6.4)]:
        tree(x,y,h)
    for y in [21,35,43,58,68,80,112,129,144,158,172,187,199]:tree(-37.6+sin(y)*.78,y,U(6.4,11.9))
    jitter=random.Random(896)
    for i in range(9):tree(-135+11*i+jitter.uniform(-2.3,2.3),14.5+jitter.uniform(-1.20,1.95),U(5.9,12.3))
    for x,y,w in [(-46,91.91,8),(-62,100.4,13),(-56,74.59,13),(-93.91,74.76,11),(-42,101.02,4)]:
        b(x,y,.27,w,1.17,.29,('985e42','brick'))
        b(x,y,.428,w-.148,1.031,.07,('473b2c','grass'))
        for _ in range(int(w*9)):
            u=U(x-w/2+.11,x+w/2-.11);v=U(y-.47,y+.47)
            for j in range(7):
                a=j*pi*2/7+U(-.178,.27)
                r=U(.122,.331)
                z=U(.602,.903)
                c=C(['4c6335','627d3e','779350','425738','858c3e'])
                q=(u+r*cos(a),v+r*sin(a),z)
                p=(u,v,.455)
                for s in (-1,1):tri(p,(u+.5*r*cos(a)+s*.051*sin(a),v+.5*r*sin(a)-s*.051*cos(a),z-.078),q,(c,'leaf'))
            if R.random()<.22:ball((u,v,.77),(.057,.052,.07),(C(['e1562e','c73e2d','d87a28']),'leaf'),6,3)
    # Broad leaves pick up skylight. Spent flowers and seed pods break the repeated foliage.
    gr=random.Random(1968)
    for x,y in [(-40.9,100.97),(-42.2,101.02),(-47,91.91),(-58.74,100.35),(-92.74,74.6),(-88.92,74.76),(-94.62,74.92),(-52.46,74.63)]:
        for j in range(19):
            a=j*2.399+gr.uniform(-.2,.2)
            w=gr.uniform(.048,.094);r=gr.uniform(.24,.67);h=gr.uniform(.39,.79)
            u=x+gr.uniform(-.15,.15);v=y+gr.uniform(-.1,.1)
            c=gr.choice(['315c3c','657939','6c844a','526d3c'])
            def leafpt(t,sgn):
                d=w*sin(t*pi)*sgn
                return (u+r*t*cos(a)-d*sin(a),v+r*t*sin(a)+d*cos(a),.46+h*(2.4*t-1.68*t*t)+abs(d)*.40)
            for i in range(5):
                for sgn in (-1,1):
                    if i==0:tri(leafpt(0,0),leafpt(.2,sgn),leafpt(.2,0),(c,'leaf'))
                    elif i==4:tri(leafpt(.8,0),leafpt(.8,sgn),leafpt(1,0),(c,'leaf'))
                    else:quad(leafpt(i/5,0),leafpt(i/5,sgn),leafpt((i+1)/5,sgn),leafpt((i+1)/5,0),(c,'leaf'))
            if j%4==0:
                X=u+.31*cos(a);Y=v+.31*sin(a);Z=.75+h*.52
                rod((u,v,.47),(X,Y,Z),.006,('5c702d','leaf'),4)
                for k in range(5):
                    ball((X+.035*cos(k*2.4),Y+.035*sin(k*2.4),Z+gr.uniform(-.024,.019)),(.030,.026,.036),gr.choice(['de683e','b5412f','edaa36']),5,3)
    for i in range(540):
        x,y=C([(-67,74),(-89.5,73.4),(-53.5,74),(-47,92.2),(-37,95),(-38,99),(-67,74)])
        u=x+U(-5.23,5.23);v=y+U(-5.2,5.2)
        if u>-35:continue
        a=U(0,pi);w=U(.037,.096)
        z=.143
        for s in (-1,1):tri((u,v,z),(u+w*cos(a),v+w*sin(a),z+.014),(u+.44*w*cos(a)+s*.016*sin(a),v+.44*w*sin(a)-s*.016*cos(a),z+.005),(C(['846037','8c742f','8d6238','40522b']),'leaf'))

def build(tree):
    R.seed(86605)
    grounds()
    frontgate()
    for y,k in [(79,3),(104,0),(127,1)]:classroom_block(y,k)
    wings()
    indoor()
    wash(-71.95,76.77)
    wash(-51.6,101.78)
    landscaping(tree)
