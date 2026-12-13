from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import glob,sys
def createsheet(files,out,ncols=4,W=360,H=240):
 files=list(files)
 if not files:return
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)
 ss=Image.new('RGB',(ncols*W,((len(files)+ncols-1)//ncols)*(H+30)),'#16181B');d=ImageDraw.Draw(ss)
 for i,p in enumerate(files):
  x=i%ncols*W;y=i//ncols*(H+30)
  im=ImageOps.exif_transpose(Image.open(p));caption=Path(p).stem+'   '+str(im.width)+' × '+str(im.height)
  im.thumbnail((W-6,H),Image.Resampling.LANCZOS);ss.paste(im,(x+(W-im.width)//2,y+(H-im.height)//2));d.text((x+9,y+5+H),caption,fill='white',font=font)
 ss.save(out,quality=92)
if __name__=='__main__':createsheet(sorted(glob.glob(sys.argv[1])),sys.argv[2])
