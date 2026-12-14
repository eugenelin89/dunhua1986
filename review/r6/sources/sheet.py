from PIL import Image,ImageDraw
from pathlib import Path
import sys
d=Path(sys.argv[1])
nums=[72,216,306,360,528,605,696,840,984,1128,1214,1284,1364,1398]
out=Image.new('RGB',(960,7*270))
for i,k in enumerate(nums):
    pic=Image.open(d/f'{k:04}.png').resize((480,270),Image.Resampling.LANCZOS)
    dr=ImageDraw.Draw(pic)
    dr.rectangle((0,0,38,16),fill='#18312c')
    dr.text((4,2),f'{k:04}',fill='white')
    out.paste(pic,(480*(i%2),270*(i//2)))
out.save(d/'sheet.jpg',quality=93)
