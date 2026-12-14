from street import *
import geo, sys
from pathlib import Path
import numpy as np

def district():
    # Build rows north of the campus, with a gap for the memory shop.
    for i,k in enumerate([17,7,24,1,9,36,31,4,0,14,16,23,5,10]):
        if k is None:continue
        sh.axis(-144+i*8,218,0);sh.apartment(7.997,k)
    for i in range(12):
        sh.axis(-155,31+i*8,pi/2);sh.apartment(7.98,[11,18,22,19,25,12,13,2,32,28,6,3][i])
    for i,k in enumerate([8,21,16,10,13,9,15,5,7,18,4,3]):
        sh.axis(286+8*i,-12,pi);sh.apartment(7.98,k,True)
    for i in range(7):
        sh.axis(125,-235+8*i,pi/2);sh.apartment(7.98,[17,10,25,14,6,27,22][i])
    for i in range(6):
        if i==2:continue
        sh.axis(132.5+8*i,-241,pi);sh.apartment(7.98,[4,24,9,30,11,1][i])
    box((152.5,-239.5,.054),(48,3,.132),('aba290','concrete'))
    bikes.bike(154.3,-237.38,1.72)
    bikes.scooter(142.8,-237.24,2.06)
    # Distance-graded housing fabric. Group rooms into shared stair bays.
    def row(x1,x2,y,side=1,deep=15,detail=1):
        x=x1
        while x+4<x2:
            w=min(x2-x,pick([11,12,14,15,18,19,23]) if detail else u(19,46))
            cx=x+w/2
            h=pick([2,3,3,4,4,4,5])+int(y>280)*pick([0,2,4])
            c=(pick(sh.tiles+['978570','ba9677','8a7359','d3c8b8']),pick(['concrete','tile','plaster','brick','mosaic']))
            box((cx,y+side*deep/2,1.55*h),(w-.16,deep,h*3.1),c)
            box((cx,y+side*deep/2,3.1*h),(w,deep+.27,.26),ash)
            box((cx+u(-2,2),y+side*deep*.4,3.1*h+1.13),(w*.32,deep/2,2.5),pick([c,ash,stain]))
            if detail and (-260<cx<95 or y<-120):
                # Solid parapets with loose flashing, wet service decks and paired water pipes.
                z=3.1*h+.155
                for signum in [-1,1]:
                    box((cx+signum*(w*.5-.13),y+side*deep*.5,z+.22),(.18,deep,.53),c)
                    box((cx,y+side*deep*.5+signum*(deep*.5-.13),z+.22),(w,.18,.51),c)
                if int(cx+y)%4:
                    xx=cx+w*.274;yy=y+side*deep*.692
                    box((xx,yy,z+.39),(w*.21,deep*.35,.78),('837c6e','concrete'))
                    for t in (-1,1):
                        box((xx,yy+t*.6,z+.86),(w*.21,.12,.21),iron)
                    box((xx,yy,z+1.05),(w*.24,deep*.33,.152),(['886057','597275','8c8779'][int(cx)%3],'metal'))
                for off in (.33,.56):
                    rod((cx-w*.39,y+side*off,z+.051),(cx-w*.39,y+side*(deep-off),z+.051),.052,iron,5)
                rod((cx-w*.39,y+side*.33,z+.051),(cx,y+side*.33,z+.051),.053,iron,5)
            if detail:
                if u(0,1)<.61:
                    rod((cx-w*.29,y+side*4,3*h),(cx-w*.29,y+side*4,3.1*h+2),.945,silver,10)
                for j in range(h):
                    z=3.1*j
                    box((cx,y-side*.03,z+1.58),(w-.7,.08,1.48),('414443','glass'))
                    box((cx,y-side*.19,z+.8),(w-.45,.5,.21),c)
                    for i in range(1,round(w/2)):
                        box((x+i*w/round(w/2),y-side*.09,z+1.6),(.245 if i%2 else .84,.15,1.72),c)
                if y in [-12,12,-185,-239]:
                    sh.axis(cx,y,0 if side==1 else pi)
                    sh.board(w,G.randrange(len(sh.shops)),3,True,False)
            x+=w
    for i in range(7):
        row(-488,-156 if i else -161,12+i*51,1,19,1)
        row(-488,-156,55+i*51,-1,17,1)
    for y in [239,288,335]:
        row(-144,-36,y,1,19);row(-144,-36,y+41,-1,17)
    row(-154,-36,-12,-1,21);row(-515,-166,-12,-1,18)
    row(36,75,-12,-1);row(186,278,-12,-1,21);row(382,521,-12,-1,19)
    for y in [-43,-81,-122,-162,-200,-242,-287]:
        row(-488,-37,y,-1,28,int(y>-78))
    for y in [-42,-82,-122,-162,-199,-241,-282]:
        row(36,70,y,-1,27)
        if y<=-120:row(79,111,y,-1,24)
        row(204 if y in (-199,-162,-241) else 192,414,y,-1,30)
        if y>-159 and y<-86 or y<-270:row(119,175,y,-1,30)
    for i in range(8):
        sh.axis(128+i*7.8,-182,0)
        sh.apartment(7.794,[21,2,22,14,10,32,17,12][i])
    for i in range(6):
        sh.axis(189,-228+7.4*i,pi/2)
        sh.apartment(7.38,[22,8,33,1,15,3][i])
    for i in (126,149,170):
        pole(i,-183)
        sag((i,-183,8.86),(i+21,-183,8.86),.62)
    bikes.bike(154,-183.45,1.14)
    motor(164,-185,pi/2)
    tree(143,-184,8);tree(174,-184,9)
    row(414,620,12,1)
    for y in range(48,365,46):row(414,620,y,1,32,0)
    for s in [-1,1]:
        for y in [410,460,507,558,606]: row((-600 if s<0 else 35),(-35 if s<0 else 670),y,1,37,int(y==410))
    for y in [-339,-396,-455]:
        row(-630,-36,y,1,46,0);row(36,610,y,1,46,0)
    # Low-profile sports halls, athletics track and old ballpark.
    for x,y,w,d,h in [(68,94,55,112,12),(139,77,46,118,8),(231,63,68,88,6)]:
        box((x,y,h/2),(w,d,h),('b8b19e','concrete'))
        for side in (-1,1):
            for j in range(3):
                box((x+w*side*.5,y,2.3+3*j),(.08,d-.5,1.71),('525553','glass'))
            for j in range(int(d/4)):box((x+w*side*.5,y-d/2+j*4+2,h/2),(.62,.46,h),ash)
        for j in range(3):
            box((x,y-d/2-.11,2+j*3.03),(w-.93,.25,1.83),('364147','glass'))
        for j in range(int(w/2)):
            box((x-w/2+j*2+1,y-d/2-.26,h/2),(.26,.21,h),ash)
        box((x,y-d/2-2,4.1),(w*.63,4.69,.438),('b6ae9c','tile'))
        for j in (-1,1):
            box((x+.27*w*j,y-d/2-3.81,2),(.55,.55,4),ash)
            box((x+w*.47*j,y,h+.42),(.32,d,.98),stain)
        box((x,y,h+.71),(w*.36,d*.91,1.48),('878276','metal'))
        for k in range(int(d/5)):
            yy=y-d*.45+k*5
            box((x,yy,h+1.52),(w*.32,2.1,.204),('556465','glass'))
        for j in range(int(w)):box((x-w/2+j+.5,y,h+.17),(.09,d,.33),silver)
    for x,y,r,h in [(288,218,98,12),(123,270,77,16)]:
        rod((x,y,0),(x,y,.22),r,('7f8650','grass'),64)
        for i in range(52):
            a=i*tau/52
            if x==123 and 0<a<2.2: continue
            for j in range(6):
                R=r-j*2
                box((x+cos(a)*R,y+sin(a)*R,(h-j*2)*.5),(2.6,R*.122,h-j*2),('a09785','concrete'),a)
            if i%13==0:
                X=x+cos(a)*r;Y=y+sin(a)*r
                rod((X,Y,0),(X,Y,28),.4,iron)
                for m in range(6):
                    for v in range(3):box((X+m-.5,Y,28+v),(.92,.48,.84),silver)
    for x in range(40,279,11):tree(x,14,u(7.2,10.7),False)

def grocery():
    start=len(buf)
    __import__('store').build(0,0)
    # Place the front door directly across from the park south entrance.
    m=np.frombuffer(buf,dtype='f4',offset=start).reshape(-1,9)
    m[:,[0,1,3,4]]*=-1
    m[:,0]+=148.5
    m[:,1]-=241
def build():
    for name,make in [('roads',roads),('district',district),('campus',lambda:__import__('campus').build(tree)),('landmarks',lambda:__import__('landmarks').build(tree)),('store',grocery)]:
        n=len(buf)
        if '--partial' in sys.argv and name not in ('roads','district'):continue
        make()
        print(name,(len(buf)-n)//108,geo._top,flush=True)
    save()
    # Spatial bins let the renderer skip invisible buildings in the camera passes.
    v=np.frombuffer(buf,dtype=[('p','f4',3),('other','u1',24)]).reshape(-1,3)
    ij=np.floor(v['p'].mean(axis=1)[:,:2]/24).astype('i4')
    k=ij[:,0]*1024+ij[:,1]
    order=k.argsort(kind='stable')
    a=v[order];a.tofile('build/geometry.bin')
    starts=np.r_[0,np.flatnonzero(np.diff(k[order]))+1]
    low=np.minimum.reduceat(a['p'].min(axis=1),starts,axis=0)
    high=np.maximum.reduceat(a['p'].max(axis=1),starts,axis=0)
    np.savetxt('build/bins.txt',np.c_[starts*3,np.diff(np.r_[starts,len(k)])*3,low-.12,high+.12],fmt='%d %d %.3f %.3f %.3f %.3f %.3f %.3f')
if __name__=='__main__':build()
