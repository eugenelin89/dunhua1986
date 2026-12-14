from PIL import Image,ImageDraw
from pathlib import Path
import sys
d=Path(sys.argv[1])
nums=[int(f.stem) for f in sorted(d.glob('*.png'))]
out=Image.new('RGB',(1280,6*180))
for i,k in enumerate(nums):
    pic=Image.open(d/f'{k:04}.png').resize((320,180),Image.Resampling.LANCZOS)
    dr=ImageDraw.Draw(pic)
    dr.rectangle((0,0,38,16),fill='#18312c')
    dr.text((4,2),f'{k:04}',fill='white')
    out.paste(pic,(320*(i%4),180*(i//4)))
out.save(d/'sheet.jpg',quality=93)
