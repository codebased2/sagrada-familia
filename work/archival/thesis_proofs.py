from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from subprocess import check_output
from io import BytesIO
from math import ceil
off=Path('tmp/pdfs')
def pdf_view(ch,pgs):
 fw=312;fh=455;nx=min(4,len(pgs))
 file=str(off/f'chapter{ch}.pdf')
 for start in range(0,len(pgs),8):
  group=pgs[start:start+8]
  sheet=Image.new('RGB',(nx*fw,ceil(len(group)/nx)*fh),(28,45,48));d=ImageDraw.Draw(sheet)
  for i,p in enumerate(group):
   dat=check_output(['pdftoppm','-png','-f',str(p),'-l',str(p),'-singlefile','-scale-to','430',file])
   with Image.open(BytesIO(dat)) as im:
    x=(i%nx)*fw;y=(i//nx)*fh
    sheet.paste(im,(x,y))
    d.text((x+21,y+432),'Ch. '+str(ch)+'   /   '+str(p),fill='#ffffff')
  sheet.save(off/f'sheet{ch}-{1+start//8}.png')
if __name__=='__main__':
 for ch,pg in {2:[2,3,8],3:[2,13,14,15,16,17,18,26],4:[2,7,10,12,14,17,18,19,20,21,22,23,25,26,29,30],5:[4,7,8,13,18,19,23,24,25,26,27,28,29,30]}.items():pdf_view(ch,pg)
