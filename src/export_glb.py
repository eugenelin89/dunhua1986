"""Pack the final Dunhua mesh, registered lettering and ten views into glTF 2.

Run .venv/bin/python -B src/export_glb.py from the project directory.
The optional --check pass reads the saved GLB without touching the build.
No GPU, exporter plug-in, network asset or external texture is required.
"""
from pathlib import Path
import struct, json, io, math, sys
from PIL import Image
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/'build'
DEST=ROOT/'output'/'Dunhua-1986.glb'
KINDS='plaster concrete metal glass tile mosaic wood cloth leaf rust brick light matte road sign grass'.split()
ROUGH=[.84,.89,.34,.16,.43,.53,.76,.91,.72,.74,.86,.65,.63,.70,.79,.83]
CAMS=[(72,'空拍'),(216,'街巷'),(360,'校門'),(528,'教室'),(696,'操場'),
      (840,'敦化公園'),(984,'社教館'),(1128,'台視'),(1284,'櫻花林'),(1398,'回望')]
source_dtype=np.dtype([('p','<f4',3),('n','<f4',3),('rgb','u1',3),('kind','u1'),('uv','<f4',2)])
srgb=np.arange(256,dtype=np.float64)/255
lut=np.rint(np.where(srgb<=.04045,srgb/12.92,((srgb+.055)/1.055)**2.4)*65535).astype('<u2')
def yup(v):
    # Right handed rotation about +X by -90 degrees. Preserve metre units.
    return np.stack((v[...,0],v[...,2],-v[...,1]),axis=-1)
def view_basis(row):
    eye=yup(row[:3])
    back=eye-yup(row[3:6]);back/=np.linalg.norm(back)
    side=np.cross([0.,1.,0.],back);side/=np.linalg.norm(side)
    matrix=np.eye(4)
    matrix[:3,:]=np.stack((side,np.cross(back,side),back,eye),axis=1)
    return matrix
def geom():
    return np.memmap(BUILD/'geometry.bin',mode='r',dtype=source_dtype).reshape(-1,3)
def atlas():
    return np.memmap(BUILD/'letters.bin',mode='r',dtype='u1').reshape(8192,4096,4)

def make():
    src=geom()
    assert np.all(src['kind']==src['kind'][:,:1]) and src['kind'].max()<len(KINDS)
    raw=bytearray()
    doc=dict(asset=dict(version='2.0',generator='Dunhua 1986 · portable scene exporter'),
             scene=0,scenes=[dict(name='臺北敦化 1986',nodes=[])],nodes=[],meshes=[],materials=[],
             images=[],textures=[],bufferViews=[],accessors=[],cameras=[],
             samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071),
                       dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],
             extras=dict(units='metres',east='+X',north='-Z',up='+Y',
                         place='臺北市松山區敦化國小一帶',year=1986,
                         note='Historical interpretation. The shop name follows a childhood memory. Its exact address and appearance are unverified. Static materials approximate the film. Rain reflections, atmospheric effects and lighting depend on the viewer.'))
    def view(data,target=0):
        n=len(doc['bufferViews'])
        d=dict(buffer=0,byteOffset=len(raw),byteLength=len(data))
        if target:d['target']=target
        doc['bufferViews'].append(d)
        raw.extend(data)
        raw.extend(bytes(-len(raw)%4))
        return n
    def access(data,ctype,typ,**kw):
        d=dict(bufferView=view(data.tobytes(),34963 if typ=='SCALAR' else 34962),
               componentType=ctype,type=typ,count=len(data))
        d.update(kw)
        doc['accessors'].append(d)
        return len(doc['accessors'])-1
    def node(**kw):
        idx=len(doc['nodes'])
        doc['nodes'].append(kw)
        doc['scenes'][0]['nodes'].append(idx)
    def texture(name,arr,clamp=False):
        f=io.BytesIO()
        Image.fromarray(arr).save(f,format='PNG',compress_level=3)
        idx=len(doc['images'])
        doc['images'].append(dict(name=name,mimeType='image/png',bufferView=view(f.getbuffer())))
        doc['textures'].append(dict(source=idx,sampler=0 if clamp else 1))
        return idx
    # Keep original top-left UV convention for glTF. Do not resize the CJK atlas.
    tex={14:texture('街景、校園與櫻花林文字',atlas(),True)}
    # Mild surface grain derived from the same baked material data as the desktop
    # renderer. Project in world metres, leaving sign pixels and their UVs intact.
    if (BUILD/'maps.bin').exists():
        maps=np.memmap(BUILD/'maps.bin',mode='r',dtype='u1').reshape(2048,2048,4)
        for k in [0,1,4,5,6,9,10,13]:
            buf=maps[::2,::2,[2,1,0,0,3,3,1,3,3,1,1,2,3,0,0,1][k]].astype('f')
            buf=248+(buf-127)*(.34 if k==13 else .19)
            y,x=np.indices((1024,1024),dtype=np.float32)
            if k in (4,5,10):
                nx,ny={4:(10,20),5:(50,50),10:(6,14)}[k]
                row=np.floor(y*ny/1024)
                col=(x*nx/1024+((row%2)*.5 if k==10 else 0))%1
                buf[(col<.034)|((y*ny/1024)%1<.054)]=193 if k!=10 else 231
            if k==6:
                buf+=4*np.sin(.615*x+np.sin(.046*x+.02*y))+3*np.sin(.316*x+.009*y)
            tex[k]=texture(KINDS[k],np.clip(buf,0,255).astype('u1'))
    total=duplicates=0
    for k,name in enumerate(KINDS):
        ids=np.flatnonzero(src['kind'][:,0]==k)
        if not len(ids):continue
        pbr=dict(roughnessFactor=ROUGH[k],metallicFactor=.27 if k==2 else (.09 if k==9 else 0))
        if k in tex:pbr['baseColorTexture']=dict(index=tex[k])
        material=len(doc['materials'])
        doc['materials'].append(dict(name=name,doubleSided=True,pbrMetallicRoughness=pbr))
        parts=[]
        for offset in range(0,len(ids),44000):
            t=src[ids[offset:offset+44000]]
            # Some circular pole rows collapse exactly when packed to float32.
            p=t['p'].astype('f8')
            cross=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
            length=np.linalg.norm(cross,axis=1)
            valid=length>1.e-14
            t=t[valid]
            if not len(t):continue
            fn=cross[valid]/length[valid,None]
            orient=np.einsum('ij,ij->i',fn,t['n'].sum(axis=1))
            reverse=orient<0
            t[reverse]=t[reverse,::-1]
            fn[reverse]*=-1
            t['n'][np.linalg.norm(t['n'],axis=2).min(axis=1)<.1]=fn[np.linalg.norm(t['n'],axis=2).min(axis=1)<.1,None,:]
            if k in tex and k!=14:
                # Dominant-axis projection per triangle keeps shared seams sharp.
                major=np.abs(fn).argmax(axis=1)
                uv=t['uv']
                p=t['p']
                uv[:,:,0]=np.where(major[:,None]==0,p[:,:,1],p[:,:,0])
                uv[:,:,1]=-np.where(major[:,None]==2,p[:,:,1],p[:,:,2])
                uv/=np.float32({4:1.,5:1.,10:1.,6:1.7}.get(k,3.45))
            # Deduplicate only identical position, shading normal, colour and UV.
            v=t.reshape(-1)
            _,first,inv=np.unique(v.view('V36'),return_index=True,return_inverse=True)
            v=v[first]
            pos=yup(v['p'])
            normal=yup(v['n']);normal/=np.linalg.norm(normal,axis=1,keepdims=True)
            attrs={'POSITION':access(pos,5126,'VEC3',min=pos.min(axis=0).tolist(),max=pos.max(axis=0).tolist()),
                   'NORMAL':access(normal,5126,'VEC3')}
            if k==14:
                assert np.all(v['rgb']==255)
            else:
                c=np.full((len(v),4),65535,dtype='<u2')
                c[:,:3]=lut[v['rgb']]
                attrs['COLOR_0']=access(c,5123,'VEC4',normalized=True)
            if k in tex:attrs['TEXCOORD_0']=access(v['uv'],5126,'VEC2')
            # Same indices and material, opposite winding included. Drop once
            # so an importer need not clean the mesh during validation.
            faces=inv.reshape(-1,3)
            _,keep=np.unique(np.sort(faces,axis=1),axis=0,return_index=True)
            duplicates+=len(faces)-len(keep)
            inv=faces[np.sort(keep)]
            small=len(v)<65535
            idx=access(inv.reshape(-1).astype('<u2' if small else '<u4'),5123 if small else 5125,'SCALAR')
            parts.append(dict(attributes=attrs,indices=idx,material=material,mode=4))
            total+=len(inv)
        if not parts:
            doc['materials'].pop()
            continue
        node(name=name,mesh=len(doc['meshes']))
        doc['meshes'].append(dict(name=name,primitives=parts))
        print(f'{name:10s}  {len(ids):>7,} input faces / {len(parts)} batches',flush=True)
    path=np.loadtxt(BUILD/'path.txt')
    assert path.shape==(24*60,7) and np.all(np.isfinite(path))
    for i,(frame,title) in enumerate(CAMS):
        row=path[frame]
        label=f'{i+1:02} · {title}'
        angle=2*math.atan(math.tan(math.radians(row[6])/2)*9/16)
        cam=dict(yfov=angle,aspectRatio=16/9,znear=.075,zfar=1500.)
        doc['cameras'].append(dict(name=label,type='perspective',perspective=cam))
        node(name=label,camera=i,matrix=view_basis(row).T.flatten().tolist(),extras=dict(frame=frame))
    doc['buffers']=[dict(byteLength=len(raw))]
    doc['extras'].update(sourceTriangles=len(src),triangles=total,discardedDegenerate=len(src)-total-duplicates,discardedDuplicates=duplicates)
    h=json.dumps(doc,ensure_ascii=False,allow_nan=False,separators=(',',':')).encode('utf8')
    h+=b' '*(-len(h)%4)
    DEST.parent.mkdir(parents=True,exist_ok=True)
    with DEST.open('wb') as f:
        f.write(struct.pack('<4sIII4s',b'glTF',2,28+len(raw)+len(h),len(h),b'JSON'))
        f.write(h)
        f.write(struct.pack('<I4s',len(raw),b'BIN\0'))
        f.write(raw)
    print(DEST.name,DEST.stat().st_size,'bytes',doc['extras'],flush=True)

def check():
    """Re-open the GLB and check headers, buffers, topology and atlas registration."""
    blob=np.memmap(DEST,mode='r',dtype='u1')
    magic,version,n,js,typ=struct.unpack_from('<4sIII4s',blob)
    assert (magic,version,n,typ)==(b'glTF',2,len(blob),b'JSON') and js%4==0
    doc=json.loads(blob[20:20+js].tobytes())
    size,typ=struct.unpack_from('<I4s',blob,20+js)
    data=blob[28+js:]
    assert size%4==0 and size==len(data)==doc['buffers'][0]['byteLength'] and typ==b'BIN\0'
    assert doc['asset']['version']=='2.0' and doc['scene']==0
    assert doc['scenes'][0]['nodes']==list(range(len(doc['nodes'])))
    assert len(doc['nodes'])==len(doc['meshes'])+len(CAMS)
    assert all(m['doubleSided'] for m in doc['materials'])
    def span(i):
        d=doc['bufferViews'][i]
        a=d['byteOffset'];b=a+d['byteLength']
        assert d['buffer']==0 and a%4==0 and 0<=a<b<=size
        return data[a:b]
    def get(i):
        a=doc['accessors'][i]
        t={5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]
        v=span(a['bufferView']).view(t)
        width={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        assert len(v)==a['count']*width and np.all(np.isfinite(v))
        return v.reshape(-1,width) if width>1 else v
    for i,image in enumerate(doc['images']):
        assert image['mimeType']=='image/png' and 'uri' not in image
        with Image.open(io.BytesIO(span(image['bufferView']))) as im:
            if i==0:
                assert im.mode=='RGBA' and im.size==(4096,8192)
                assert np.array_equal(np.asarray(im),atlas())
            else:im.verify()
    src=geom()
    total=signs=0
    original=src[src['kind'][:,0]==14]
    for i,mesh in enumerate(doc['meshes']):
        assert doc['nodes'][i]['mesh']==i
        for part in mesh['primitives']:
            assert part['mode']==4 and part['material']==i
            material=doc['materials'][i];pbr=material['pbrMetallicRoughness']
            attrs=part['attributes']
            ids=get(part['indices']).reshape(-1,3)
            p=get(attrs['POSITION']);norm=get(attrs['NORMAL'])
            assert ids.max()<len(p) and len(p)==len(norm)
            assert np.max(np.abs(np.linalg.norm(norm,axis=1)-1))<1e-5
            for key,func in [('min',np.min),('max',np.max)]:
                assert func(p,axis=0).tolist()==doc['accessors'][attrs['POSITION']][key]
            pts=p[ids].astype('f8')
            cross=np.cross(pts[:,1]-pts[:,0],pts[:,2]-pts[:,0])
            normal=norm[ids].sum(axis=1)
            assert np.all(np.linalg.norm(cross,axis=1)>1.e-14)
            assert np.min(np.einsum('ij,ij->i',cross,normal))>=-1.e-10
            if 'baseColorTexture' in pbr:
                texture=doc['textures'][pbr['baseColorTexture']['index']]
                assert texture['source']<len(doc['images']) and texture['sampler']<len(doc['samplers'])
                uv=get(attrs['TEXCOORD_0'])
                assert len(uv)==len(p)
            if mesh['name']=='sign':
                assert texture['source']==0
                expected=original[signs:signs+len(ids)]
                assert np.array_equal(pts,yup(expected['p']))
                assert np.array_equal(uv[ids],expected['uv']) and uv.min()>=0 and uv.max()<=1
                signs+=len(ids)
            else:
                rgb=get(attrs['COLOR_0'])
                assert doc['accessors'][attrs['COLOR_0']]['normalized'] and len(rgb)==len(p)
                assert np.all(rgb[:,3]==65535) and np.all(np.isin(rgb[:,:3],lut))
            total+=len(ids)
    assert total==doc['extras']['triangles']==len(src)-doc['extras']['discardedDegenerate']-doc['extras']['discardedDuplicates']
    assert signs==np.count_nonzero(src['kind'][:,0]==14)
    path=np.loadtxt(BUILD/'path.txt')
    assert path.shape==(24*60,7) and np.all(np.isfinite(path))
    assert len(doc['cameras'])==len(CAMS)
    for i,(frame,title) in enumerate(CAMS):
        node=doc['nodes'][len(doc['meshes'])+i]
        assert node['name']==doc['cameras'][i]['name']==f'{i+1:02} · {title}' and node['extras']['frame']==frame
        M=np.array(node['matrix']).reshape(4,4).T
        assert node['camera']==i and np.isclose(np.linalg.det(M),1.)
        assert np.allclose(M[:3,:3].T@M[:3,:3],np.eye(3))
        row=path[frame]
        assert np.allclose(M[:3,3],yup(row[:3]))
        d=yup(row[3:6]-row[:3])
        assert np.allclose(-M[:3,2],d/np.linalg.norm(d))
        f=doc['cameras'][i]['perspective']
        assert abs(2*math.degrees(math.atan(math.tan(f['yfov']/2)*f['aspectRatio']))-row[6])<1e-7
    print('PASS',DEST.name,len(doc['materials']),'materials,',total,'oriented triangles,',
          signs,'lettering triangles,',len(doc['images']),'embedded PNGs,',len(CAMS),'cameras')

if __name__=='__main__':
    if '--check' not in sys.argv:
        make()
    check()
