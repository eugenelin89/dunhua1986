from PIL import Image
import numpy as np
rng=np.random.default_rng(1980)
N=2048
a=[]
for f in ('worn_asphalt','cracked_concrete_wall','plastered_wall_05','concrete_wall_003'):
    arr=np.asarray(Image.open('art/'+f+'.jpg').convert('L').resize((N,N)),dtype='f')
    print(f,arr.mean(),arr.std())
    a.append(np.clip(127+(arr-arr.mean())*36/arr.std(),0,255).astype('uint8'))
np.stack(a,axis=2).tofile('build/maps.bin')
# Decode the source Radiance scanlines into the same native RGBE byte order for Metal.
with open('art/sky.hdr','rb') as f, open('build/sky.bin','wb') as dst:
    while f.readline().strip():pass
    assert f.readline().split()==[b'-Y',b'1024',b'+X',b'2048']
    for i in range(1024):
        assert f.read(4)==bytes([2,2,8,0])
        line=bytearray()
        while len(line)<8192:
            n=f.read(1)[0];assert n>0
            line.extend(f.read(1)*(n-128) if n>128 else f.read(n))
        dst.write(np.frombuffer(line,'u1').reshape(4,2048).T.tobytes())
