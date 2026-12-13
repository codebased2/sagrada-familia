from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import sys,math
name=sys.argv[1];w=int(sys.argv[2]);h=int(sys.argv[3]);c=int(sys.argv[4]); paths=sys.argv[5:]
font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',min(18,max(12,w//23)))
thumb=Image.new('RGB',(c*w, math.ceil(len(paths)/c)*(h+25)),(27,27,27))
d=ImageDraw.Draw(thumb)
for i,s in enumerate(paths):
 im=ImageOps.exif_transpose(Image.open(s)).convert('RGB'); im.thumbnail((w,h))
 x=i%c*w; y=i//c*(h+25)
 thumb.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2));d.text((x+7,y+h+2),Path(s).stem,font=font,fill=(215,215,215))
thumb.save(name,quality=91)
