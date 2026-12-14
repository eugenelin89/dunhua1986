"""Stereo sound design. Wind beds, moving motors, water, local wildlife and small appliances."""
import numpy as np, wave
rng=np.random.default_rng(8606);R=rng.uniform
sr=48000
T=np.arange(sr*60)/sr
mix=np.zeros((len(T),2))
tau=2*np.pi
def envelope(t,knots):
    return np.interp(t,*zip(*knots))
def noise(n,lo,hi):
    f=np.fft.rfftfreq(n,1/sr)
    h=(1+(lo/(f+.1))**6)**-.5*(1+(f/hi)**6)**-.5
    w=np.fft.irfft(np.fft.rfft(rng.normal(size=n))*h,n)
    return w/w.std()
def lay(start,v,pan=0):
    a=int(start*sr);n=min(len(v),len(mix)-a)
    mix[a:a+n,0]+=np.asarray(v*np.sqrt(1-pan))[:n]
    mix[a:a+n,1]+=np.asarray(v*np.sqrt(1+pan))[:n]
out=envelope(T,[(0,.31),(6,.64),(12,.73),(17,.86),(22,.24),(25.6,.21),(26.5,.79),(32,1),(37,1),(39,.63),(49,.64),(51,.72),(55,.16),(57,.18),(58.8,.62)])
for side in [-.78,.78]:
    v=envelope(T,zip(np.arange(62),R(.58,1.24,62)))
    lay(0,.049*noise(len(T),62,280)*(.42+out*.68)*v,side)
    lay(0,.017*noise(len(T),850,4800)*out*v,side)
# Moving distant traffic. Doppler shift also affects the second harmonic.
for start,pan,speed in [(1,1,1),(9,-1,.9),(25,1,.7),(36,-1,1),(40,1,.6),(44,-1,.86)]:
    t=T[:sr*9];r=(t-4.5)*speed
    env=np.sin(np.pi*t/9)**2/(1+.31*r*r)
    f=R(69,137)*(1-.061*r/np.sqrt(1+r*r))
    ph=np.cumsum(f)*tau/sr
    lay(start,env*(.075*np.sin(ph)+.024*np.sin(ph*2)+.037*noise(len(t),240,1140)),pan*.83*np.tanh(r))
# Cicada choruses at offset heights and positions.
for k in range(9):
    t=T[:int(sr*R(5,10))];freq=R(3590,5180);rate=R(62,103)
    pulse=(.55+.45*np.sin(tau*(rate*t+.4*np.sin(13*t))))**2
    env=np.maximum(0,np.sin(np.pi*t/t[-1]))**1.1*(.71+.29*np.sin(t*R(2,5)))
    hiss=noise(len(t),freq*.91,freq*1.07)
    w=np.sin(tau*freq*t+3*np.sin(44*t)+np.cumsum(rng.normal(0,.061,len(t))))
    lay([1,6,11.3,13,23.5,26,31,33.5,49][k],.017*env*pulse*(w+hiss*.67),R(-.84,.82))
for start in [6.1,14.45,27.1,34.5,36.2,51.22,57.24]:
    pan=R(-.82,.82);f=R(1550,2530)
    for j in range(rng.integers(2,5)):
        t=T[:int(sr*R(.11,.24))];x=t/t[-1]
        ph=np.cumsum(f*(.85+.29*np.sin(np.pi*x)-.09*x+.06*np.sin(44*t)))*tau/sr
        s=.036*np.sin(np.pi*x)**2*(np.sin(ph)+.24*np.sin(ph*2.01))
        lay(start,s,pan);lay(start+.061,s*.13,-pan);start+=R(.19,.33)
for a,b in [(6,17.8),(20,21.8),(26,37),(38,43.8),(48,52.4),(56.9,59.7)]:
    for i in range(int((b-a)*2.8)):
        t=T[:int(sr*.18)];f=R(490,2320)
        impact=np.sin(tau*(f*t+f*1.49*t*t))*np.exp(-t*R(38,105))
        lay(R(a,b),R(.025,.089)*(impact+.66*noise(len(t),670,6180)*np.exp(-t*280)),R(-.92,.92))
for a,l,hz,pan in [(18.1,8.2,60,-.27),(50.2,8.75,58.9,.54)]:
    t=T[:int(l*sr)];phase=t*hz*tau+.381*np.sin(t*5.3)
    hum=.043*np.sin(phase)+.019*np.sin(phase*2)+.008*np.sin(phase*4)
    lay(a,np.sin(np.pi*t/l)**1.4*(hum+.033*noise(len(t),120,690)*(.78+.22*np.sin(22*t))),pan)
mix*=envelope(T,[(0,0),(.82,1),(58,1),(59.98,0)])[:,None]
mix*=.66/np.max(abs(mix))
assert np.isfinite(mix).all()
print('Stereo peak/rms',np.max(abs(mix)),np.sqrt(np.mean(mix**2,axis=0)))
with wave.open('build/ambience.wav','wb') as f:
    f.setparams((2,2,sr,0,'NONE','not compressed'));f.writeframes((mix*32767).astype('<i2').tobytes())
