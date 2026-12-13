from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont
here=Path(__file__).resolve().parent
src=here.parent.parent
v=cv2.VideoCapture(str(here.parent/'GarsaX.mp4'))
frame={}
while True:
    ok,img=v.read()
    if not ok: break
    frame[397+len(frame)]=Image.fromarray(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
assert len(frame)==130
v.release()
large={i:Image.open(src/f'render/BetlemX/{i:04d}.jpg') for i in (397,402,409,416,426,443,455,471,485,497,511,526)}
def board(name,images,ids,coords,cols,z,labels=None):
    boxes=coords if isinstance(coords,list) else [coords]*len(ids)
    sizes=[(int(z*(box[2]-box[0])),int(z*(box[3]-box[1]))) for box in boxes]
    assert len(set(sizes))==1
    rows=(len(ids)+cols-1)//cols
    w,h=sizes[0]
    canvas=Image.new('RGB',((w+6)*cols+6,(h+36)*rows+6),'#151718')
    draw=ImageDraw.Draw(canvas)
    font=ImageFont.truetype('/System/Library/Fonts/Monaco.ttf',16)
    for k,(i,box,sz) in enumerate(zip(ids,boxes,sizes)):
        im=images[i]
        assert 0<=box[0]<box[2]<=im.width and 0<=box[1]<box[3]<=im.height
        x=6+(w+6)*(k%cols)
        y=6+(h+36)*(k//cols)
        canvas.paste(im.crop(box).resize(sz,Image.Resampling.BILINEAR),(x,y))
        draw.text((x+4,y+h+4),f'{i:04d}   '+('' if labels is None else labels[k]),font=font,fill='#ededed')
    canvas.save(here/f'{name}.png',compress_level=3)

board('01-load-and-release',frame,[402,404,406,409,413,415],[(214,72,485,324)]*6,3,2)
board('02-assembly',frame,[409,411,413,415,417,419],(0,0,461,368),3,1)
board('03-gantry',frame,[445,446,457,458,491,492],[(212,0,656,256)]*4+[(100,0,544,256)]*2,2,1.5)
board('04-reveal',frame,[515,516,519,521,524,526],(220,0,424,280),3,2)
board('05-source-details',large,[402,409,416,426,471,511],[(233,105,643,455),(236,60,646,410),(34,0,444,350),(192,8,602,358),(165,104,575,454),(529,178,939,528)],2,1.5)
board('06-neighborhood',large,[497,526],[(558,212,944,530),(0,212,386,530)],2,1.8)
