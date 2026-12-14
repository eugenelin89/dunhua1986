"""Right handed, +Y north, Z up, meters. Triangles are unindexed and double sided."""
import math as m, struct, glob, functools
from PIL import Image,ImageFont,ImageDraw
materials='plaster concrete metal glass tile mosaic wood cloth leaf rust brick light matte road sign grass'.split()
@functools.lru_cache(None)
def _col(mat):
    c,t=mat if isinstance(mat,tuple) else (mat,'plaster')
    return int.from_bytes(bytes.fromhex(c.lstrip('#'))+bytes([materials.index(t)]),'little')
_pack=struct.Struct('<6fI2f').pack
buf=bytearray()
def _v(a,n,c,uv=(0,0)):buf.extend(_pack(*a,*n,c,*uv))
def _sub(a,b):return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def _cross(a,b):return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def _norm(a):
    l=m.hypot(*a) or 1
    return (a[0]/l,a[1]/l,a[2]/l)
def tri(a,b,c,mat):
    n=_norm(_cross(_sub(b,a),_sub(c,a))); q=_col(mat)
    _v(a,n,q);_v(b,n,q);_v(c,n,q)
def quad(a,b,c,d,mat):
    tri(a,b,c,mat);tri(a,c,d,mat)
def box(center,size,mat,rot=0):
    x,y,z=center;u,v,h=[s*.5 for s in size]; co,si=m.cos(rot),m.sin(rot)
    p=[(x+a*co-b*si,y+a*si+b*co,z+c) for c in (-h,h) for a,b in ((-u,-v),(u,-v),(u,v),(-u,v))]
    for i,j,k,l in ((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)):
        quad(p[i],p[j],p[k],p[l],mat)
@functools.lru_cache(None)
def _circle(n):return [(m.cos(i*m.tau/n),m.sin(i*m.tau/n)) for i in range(n)]
def rod(a,b,r,mat,n=8):
    axis=_norm(_sub(b,a))
    u=_norm(_cross(axis,(1,0,0) if abs(axis[0])<.8 else (0,1,0)));v=_cross(axis,u)
    J=[tuple(co*i+si*j for i,j in zip(u,v)) for co,si in _circle(n)]
    A,B=[[tuple(x+r*z for x,z in zip(o,e)) for e in J] for o in (a,b)]
    c=_col(mat)
    for i in range(n):
        j=i-1
        for P,t in ((A,i),(A,j),(B,j),(A,i),(B,j),(B,i)):_v(P[t],J[t],c)
        if i>=2:
            tri(A[0],A[i],A[j],mat);tri(B[0],B[j],B[i],mat)
def tube(points,r,mat,n=6):
    for a,b in zip(points,points[1:]):rod(a,b,r,mat,n)
def ball(center,radii,mat,n=8,k=5):
    if isinstance(radii,(float,int)):radii=(radii,)*3
    c=_col(mat)
    for i in range(k+1):
        t=(i/k-.5)*m.pi;R=m.cos(t);T=m.sin(t)
        row=[]
        for x,y in _circle(n):
            D=(x*R,y*R,T)
            row.append((tuple(o+s*d for o,s,d in zip(center,radii,D)),_norm(tuple(d/(s or 1) for d,s in zip(D,radii)))))
        if i:
            for j in range(n):
                if i>1:
                    for P in (last[j-1],last[j],row[j]):_v(*P,c)
                if i<k:
                    for P in (last[j-1],row[j],row[j-1]):_v(*P,c)
        last=row
L=4096
atlas=Image.new('RGB',(L,L*2),'#897969')
_fonts=['BiauKai.ttc','/System/Library/Fonts/STHeiti Medium.ttc','Xingkai.ttc']
@functools.lru_cache(None)
def _font(i):
    name=_fonts[i]
    if not name.startswith('/'):name=(glob.glob('/System/Library/AssetsV2/*Font*/**/AssetData/'+name,recursive=True) or [_fonts[1]])[0]
    return ImageFont.truetype(name,128)
def _color(t):return '#'+(t[0] if isinstance(t,tuple) else t).lstrip('#')
@functools.lru_cache(None)
def _letter(ch,idx):
    f=_font(idx);a=Image.new('L',(180,180))
    d=ImageDraw.Draw(a);d.text((90,90),ch,font=f,anchor="mm",fill=255,stroke_width=1)
    if idx!=1 and ch.strip() and ord(ch)!=65535 and (not a.getbbox() or a.tobytes()==_letter('\uffff',idx).tobytes() and ch!='\uffff'):return _letter(ch,1)
    return a
_shelves={}
@functools.lru_cache(None)
def _stamp(w,h,text,bg,fg,vertical,font):
    global _top
    a=max(1,len(text))
    W,H=(1,a) if vertical else (a,1)
    over=min(82, max(38,210*min(w/W,h/H)))
    X,Y=int(W*over),int(H*over)
    tile=Image.new('RGB',(X,Y),_color(bg))
    for i,ch in enumerate(text):
        pw,ph=X/W,Y/H;x,y=(0,i) if vertical else (i,0)
        mask=_letter(ch,font).crop((20,19,160,159)).resize((int(pw),int(ph)),Image.Resampling.LANCZOS)
        tile.paste(_color(fg),(round(x*pw),round(y*ph),round(x*pw)+mask.width,round(y*ph)+mask.height),mask)
    ht=((Y+39)//32)*32
    if ht not in _shelves or _shelves[ht][0]+X+10>L:
        _shelves[ht]=(5,_top+5);_top+=ht
    x,y=_shelves[ht];_shelves[ht]=(x+X+10,y)
    assert y+Y<L*2,'full atlas'
    atlas.paste(_color(bg),(x-4,y-4,x+X+4,y+Y+4));atlas.paste(tile,(x,y))
    return (x/L,y/(L*2),(x+X)/L,(y+Y)/(L*2))
_top=0
def sign(center,w,h,text,bg,fg,rot=0,vertical=False,font=0):
    x,y,z=center;u,v=m.cos(rot)*w*.5,m.sin(rot)*w*.5
    q=_col(('ffffff','sign'));N=(m.sin(rot),-m.cos(rot),0)
    a,b,c,d=_stamp(w,h,str(text),bg,fg,vertical,font)
    for i,j in ((-1,-1),(1,-1),(1,1),(-1,-1),(1,1),(-1,1)):
        _v((x+i*u,y+i*v,z+j*h*.5),N,q,(a if i<0 else c,d if j<0 else b))
def save():
    print('Triangles',len(buf)//108,'atlas height',_top,flush=True)
    with open('build/geometry.bin','wb') as f:f.write(buf)
    with open('build/letters.bin','wb') as f:f.write(atlas.convert("RGBA").tobytes())
    atlas.resize((2048,4096)).save('build/signs.jpg',quality=92)
