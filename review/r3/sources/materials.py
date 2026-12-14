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
