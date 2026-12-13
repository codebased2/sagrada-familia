"""Make inspection sheets from historical reference material in the research register."""
from pathlib import Path
import sys,csv,re
from PIL import Image,ImageDraw,ImageOps,ImageFont
def obra(name,year1,year2,pattern,width=247,height=168,cols=4,size=23,extra=(),prefix='SF'):
 root=Path('archival')
 photos=[r for r in csv.DictReader((root/'index.csv').open()) if (r['id'] in extra or (r['id'].startswith(prefix) and year1<=r['year']<year2 and re.search(pattern,r['title'],flags=re.I))) and r['local_file'] and r['local_file'].split('.')[-1].lower() in ['png','jpeg','jpg','webp']]
 folder=Path('qa',name);folder.mkdir(exist_ok=True)
 (folder/'selection.csv').write_text('\n'.join(f"{r['id']},{r['year']},{r['local_file']},{r['title']}" for r in photos))
 font=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',12)
 for k in range(0,len(photos),size):
    group=photos[k:k+size]
    canvas=Image.new('RGB',(width*cols,(height+20)*((len(group)+cols-1)//cols)),(25,23,22))
    pen=ImageDraw.Draw(canvas)
    for idx,row in enumerate(group):
        path=root/row['local_file']
        rgb=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
        rgb.thumbnail((width-1,height),Image.Resampling.LANCZOS)
        x=(idx%cols)*width;y=(idx//cols)*(height+20)
        canvas.paste(rgb,(x+(width-rgb.width)//2,y+(height-rgb.height)//2))
        pen.text((x+3,y+height+2),row['year'][:7]+'   '+row['id']+'   '+row['title'][:16],font=font,fill='#edd9c5')
    canvas.save(folder/f'{k//size:02}.jpg',quality=92)
 print(name,len(photos))
if __name__=='__main__':
 obra('coberta','1978','2010','^Crucero|^Cobertura|Taller|Mallorca|Reverso Ábside|Reverso Campanarios|Gloria|Nave Lateral|El Mirador',231,154,5,20)
 obra('interior','1990','2026','column|Interior|Baldach|altar|stain|orgue|organ|nave|capella|roof|ceil|Paraboloid|transept|volta|bóveda|vitrall',233,156,5,20,prefix='W')

