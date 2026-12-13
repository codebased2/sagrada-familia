from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import cv2
import numpy as np
out=Path(__file__).resolve().parent
work=out.parent.parent
imgs={f:Image.open(work/'render'/'TravessaN'/f'{f:04}.jpg').convert('RGB') for f in range(704,766)}
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
def make(name, ids, cols, bbox, size, boost=1, nearest=False):
    w,h=size
    img=Image.new('RGB',((w+2)*cols,(h+24)*((len(ids)+cols-1)//cols)),(15,15,15))
    draw=ImageDraw.Draw(img)
    for i,f in enumerate(ids):
        x=i%cols*(w+2)
        y=i//cols*(h+24)
        crop=imgs[f].crop(bbox(f) if callable(bbox) else bbox)
        if boost>1: crop=ImageEnhance.Brightness(crop).enhance(boost)
        crop=crop.resize(size,Image.Resampling.NEAREST if nearest else Image.Resampling.LANCZOS)
        img.paste(crop,(x,y+22))
        draw.text((x+4,y+1),f'{f:04}    {(f-704)/24:.3f} s',fill='white',font=font)
    img.save(out/f'{name}.png')
make('people',range(741,753),4,lambda i:(318, 168+max(0,i-746)*14, 482, 328+max(0,i-746)*14),(328,320),2)
make('edge',[749,751,753,755,757,761],2,lambda i:(326,0,530,158) if i<=753 else ((336,95,540,253) if i<=757 else (369,213,573,371)),(612,474),1,True)
make('growth',range(741,747),3,(246,48,566,371),(448,452))
make('crane-lot',range(704,716),3,(183,22,449,211),(399,284))
make('corner',range(716,732),4,lambda i:(59,169-(i-716)*5,249,335-(i-716)*5),(342,299))
make('random',[705,709,710,711,721,729,734,740,743,744],2,(0,0,720,405),(668,376))
make('window1',range(704,728),4,(0,0,720,405),(380,214))
make('window2',range(736,760),4,(0,0,720,405),(380,214))
make('tower', [711,721,727,729],2,(176,84,496,344),(576,468))
