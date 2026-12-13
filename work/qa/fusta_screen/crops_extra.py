from pathlib import Path
from PIL import Image,ImageDraw
d=Path('qa/fusta_screen')
exec((d/'crops.py').read_text().split('detail(124')[0])
detail(105,(324,147,740,790),'timber',cols=5,scale=0.72)
detail(151,(531,490,1055,810),'delivery',cols=2,scale=1.0)
detail(124,(127,300,554,705),'tower',cols=2,scale=0.8)
im=Image.open(d/'f149.png').crop((540,0,1440,200))
im.resize((1440,320)).save(d/'farm.png')
