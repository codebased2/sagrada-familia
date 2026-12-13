from pathlib import Path
import re,json,csv,math
from PIL import Image,ImageOps,ImageDraw,ImageFont
BASE='/System/Library/Fonts/Supplemental/'
def font(name,size):return ImageFont.truetype(BASE+name+'.ttf',size)
ft=font('Georgia',36);fd=font('Arial Bold',18);fc=font('Arial',17);fl=font('Arial',15);fs=font('Arial Bold',15)
ink='#f2eee0';gray='#b6bbae';accent='#deb079';dark='#152426'
def clip(t,l=49):return t if len(t)<=l else t[:l-1].rstrip()+'…'
def fit(text,font,limit=470):
 if font.getlength(text)<=limit:return text
 while text and font.getlength(text.rstrip()+'…')>limit:text=text[:-1]
 return text.rstrip()+'…'
def when(t):
 t=re.sub(r'(?i)^(?:between|entre) (\d{4}) (?:and|i) (\d{4})',r'\1–\2',t)
 t=re.sub(r'^(\d{4})-[01]\d-[0-3]\d.*',r'\1',t)
 return t.replace('circa ','c. ')
def sheet(rows,series,slug,caption,folder='sheets',ordered=True):
 p=Path(folder);p.mkdir(exist_ok=True,parents=True)
 rows=[r for r in rows if r['local_file'] and Path(r['local_file']).is_file()]
 if ordered:rows=sorted(rows,key=lambda r:(re.findall(r'(?:18|19|20)\d{2}',r['year']) or ['zz'],r['id']))
 chunks=[rows[i:i+12] for i in range(0,len(rows),12)]
 for n,ss in enumerate(chunks):
  out=p/f'{slug}-{n+1:02}.jpg'
  page=Image.new('RGB',(1536,102+math.ceil(len(ss)/3)*339+48),dark)
  draw=ImageDraw.Draw(page);draw.text((35,22),series,font=ft,fill=ink)
  draw.text((1499,32),f'{n+1:02}   /   {len(chunks):02}',font=fd,fill=accent,anchor='ra')
  draw.line((36,80,1500,80),fill='#536567')
  for i,r in enumerate(ss):
   x=36+494*(i%3);y=104+339*(i//3)
   with Image.open(r['local_file']) as orig:
    th=ImageOps.exif_transpose(orig).convert('RGB')
    th.thumbnail((474,238),Image.Resampling.LANCZOS)
    draw.rectangle((x,y,x+473,y+237),fill='#091112')
    page.paste(th,(x+(474-th.width)//2,y+(238-th.height)//2))
   draw.text((x,y+249),clip(when(r['year']),22),font=fd,fill=accent)
   draw.text((x+472,y+249),r['id'],font=fs,fill=gray,anchor='ra')
   draw.text((x,y+274),fit(r['title'],fc),font=fc,fill=ink)
   draw.text((x,y+299),fit(r['author'],fl),font=fl,fill=gray)
  draw.line((36,page.height-47,1500,page.height-47),fill='#536567')
  draw.text((36,page.height-33),fit(caption,fl,1130),font=fl,fill=gray)
  draw.text((1500,page.height-33),'BARCELONA    /    SAGRADA FAMÍLIA',font=fs,fill=accent,anchor='ra')
  page.save(out,quality=94,subsampling=0,optimize=True)
  print(out)
def private():
 rows=json.load(open('private/research_catalog.json'))
 sheet(rows,'Sagrada Família    /    Barcelona before the nave','study','Study only    ·    Arxiu Fotogràfic Centre Excursionista de Catalunya and Biblioteca de Catalunya via Memòria Digital de Catalunya    ·    See index.csv for credits.','private/proofs',False)
if __name__=='__main__':private()
