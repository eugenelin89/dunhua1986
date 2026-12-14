"""Mux the HEVC track without transcoding, then decode both streams in full."""
import subprocess as sp, imageio_ffmpeg as ff, numpy as np, sys
from pathlib import Path
from PIL import Image
exe=ff.get_ffmpeg_exe()
fn=Path('output/Dunhua-1986-4K.mp4')
if '--check' not in sys.argv:
    temp=Path('build/mux.mp4')
    sp.run([exe,'-y','-v','warning','-i','build/master.mp4','-i','build/ambience.wav','-map','0:v:0','-map','1:a:0','-c:v','copy','-tag:v','hvc1','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart','-metadata','title=放學以後・敦化，一九八六',str(temp)],check=True)
    temp.replace(fn)
reader=ff.read_frames(str(fn))
meta=next(reader);reader.close()
print(meta,flush=True)
assert meta['source_size']==(3840,2160) and meta['fps']==24 and meta['duration']==60.
audio=sp.check_output([exe,'-v','error','-xerror','-i',str(fn),'-map','0:a:0','-f','f32le','-'])
sound=np.frombuffer(audio,dtype='<f4').reshape(-1,2)
print('48 kHz stereo, samples, peak, RMS',sound.shape,abs(sound).max(),np.mean(sound**2,axis=0)**.5)
assert abs(len(sound)/48000-60)<.03 and .05<abs(sound).max()<.999
assert all(np.std(b)>.002 for b in np.array_split(sound,60))
out=Path('review/final');out.mkdir(exist_ok=True)
proc=sp.Popen([exe,'-v','error','-xerror','-i',str(fn),'-an','-vf','scale=288:162:flags=area','-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
prev=None;diffs=[];levels=[]
sheet=Image.new('RGB',(288*6,162*10))
while True:
    data=proc.stdout.read(288*162*3)
    if not data:break
    im=np.frombuffer(data,'u1').reshape(162,288,3)
    i=len(levels)
    if i%24==12:sheet.paste(Image.fromarray(im),((i//24%6)*288,(i//144)*162))
    levels.append(float(im.mean()))
    if i:diffs.append(float(np.abs(im.astype('f')-prev).mean()))
    prev=im
assert proc.wait()==0 and len(levels)==1440,len(levels)
sheet.save(out/'60-seconds.jpg',quality=95)
print('Decoded frames',len(levels),'RGB means',min(levels),max(levels),'last',levels[-1])
cuts=[144,288,432,624,768,912,1056,1200,1368]
print('Largest changes',[(int(k+1),round(diffs[k],2)) for k in np.argsort(diffs)[-12:]])
assert min(levels[:1400])>8 and levels[-1]<6 and max(levels)<250
assert min(diffs[:1399])>0 and all(diffs[k-1]>10 for k in cuts)
for f in [216,306,605,840,1214,1364,1398]:
    sp.run([exe,'-v','error','-y','-ss',str(f/24),'-i',str(fn),'-frames:v','1',str(out/f'{f:04}.png')],check=True)
    assert Image.open(out/f'{f:04}.png').size==(3840,2160)
print('Video + audio verified')
