from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import csv
study=Path('evidence/ICGC-study')
rows=list(csv.DictReader((study/'sources.csv').open()))
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18)
for i in range(0,len(rows),6):
 board=Image.new('RGB',(1440,1100),(27,26,25))
 d=ImageDraw.Draw(board)
 for n,record in enumerate(rows[i:i+6]):
  with Image.open(study/record['filename']) as im:
   im.draft("RGB",(670,670))
   im.thumbnail((472,473),Image.Resampling.LANCZOS)
   x=480*(n%3);y=525*(n//3)
   board.paste(im,(x+(480-im.width)//2,y+4+(473-im.height)//2))
   d.text((x+10,y+486),record['date']+"     "+record['collection_id'],font=font,fill=(218,217,216))
 d.text((10,1060),"Institut Cartogràfic i Geològic de Catalunya (ICGC)     /     SACE     /     Research only     /     See sources.csv",font=font,fill=(214,185,130))
 board.save(study/('proof-'+str(i//6+1)+'.jpg'),quality=94)
