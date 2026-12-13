from catalog import *
from acquire_priority import PRIORITY
from PIL import Image,ImageFont,ImageDraw,ImageOps
from math import ceil
import sys
def sort_series(kind):
 if kind=='wm':
  table={r['id']:r for r in commons()}
  order=list(dict.fromkeys(['W'+n for n in PRIORITY]+list(table)))
  return [table[x] for x in order if x in table]
 else:
  raw=read('chrono_records')
  table={r['id']:r for r in chronolist()}
  return [table[r['id']] for r in sorted(raw,key=lambda r:(not(1930<=int(r['year'])<=1985),r['year'],r['path']))]
def render(kind,n=0,stop=None,cols=4):
 a=sort_series(kind)
 if stop==None:stop=min(len(a),n+16)
 p=Path('private/proofs')/(kind+'-'+str(n)+'.jpg')
 tileW=266;tileH=225
 canvas=Image.new('RGB',(cols*tileW,tileH*ceil((stop-n)/cols)),(15,23,24))
 d=ImageDraw.Draw(canvas)
 face=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',13)
 bold=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',12)
 for j,r in enumerate(a[n:stop]):
  path=r['local_file']
  x=j%cols*tileW;y=j//cols*tileH
  if path:
   with Image.open(path) as im:
    im.draft('RGB',(260,178));z=ImageOps.exif_transpose(im);z.thumbnail((tileW-7,tileH-46))
    canvas.paste(z,(x+(tileW-z.width)//2,y+3+(tileH-46-z.height)//2))
  d.text((x+5,y+181),str(n+j+1)+' '+r['id']+'  '+r['year'],font=bold,fill='#ddb783')
  d.text((x+5,y+198),r['title'][:37],font=face,fill='#e9e7d6')
 canvas.save(p,quality=88)
 print(p)
if __name__=='__main__':render(sys.argv[1],*[int(x) for x in sys.argv[2:]])
