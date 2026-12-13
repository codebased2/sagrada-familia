"""Build the offline archival viewer from records, not from downloaded web pages."""
from catalog import build, type_of, combine, yr, Path, csv, re, json
from sheets import sheet
from io import BytesIO
from PIL import Image, ImageOps
from base64 import b64encode
from hashlib import sha256
from collections import Counter
import sys
STATIC={'W109758727':('The crypt takes shape','A year after the first stone was laid, columns rise from a semicircular excavation. The open ground beyond gives an idea of the distance between the site and the old centre of Barcelona.'),
'W123594978':('The original plan','Francisco de Paula del Villar arranged chapels around a semicircular apse. Work began on 19 March 1882, before Antoni Gaudí took charge of the project in 1883.'),
'W123594916':('Gaudí revises the plan','Drawn three years after Villar’s plan, this proposal widens the crossing and adds rows of chapels beside the nave. Gaudí continued to revise it as construction advanced.'),
'W109758732':('The first walls above ground','The apse rises above the crypt. A horse and cart, a pair of timber derricks and a scatter of rough-cut stones mark the edge of the building yard.'),
'W111385312':('The Nativity façade','Deep shadows already define the three portals. Diagonal braces support a tall, narrow scaffold in the gap between the two central towers.'),
'MBCSALVANY1001':('Sky through the portals','A pair of images from a stereoscopic camera shows daylight behind the lower openings. The transept behind the façade was still open to the weather.'),
'MBCSALVANY1005':('Inside the crypt','Light from the lancet windows picks out the clustered shafts that carry the crypt vaults. Josep Salvany recorded two slightly different viewpoints on the same plate.'),
'MBCSALVANY5884':('A portal in miniature','A model fills the space between timber supports. Scale studies like this one helped the architects and sculptors judge the relief of the stonework.'),
'MBCSALVANY9643':('One finished pinnacle','The tower of Saint Barnabas was completed in 1925. In this view from the following year, a tall lifting frame still spans the two central shafts and tram wires cut across the sky.'),
'CAT1668':('A church in the grid','The topographers recorded the apse and the Nativity façade at the edge of an unfinished block. The repeated cut corners of the Eixample mark the intersections around it.'),
'ICGC1945-1946':('Barcelona from the air','The first aerial survey in this collection shows how the street grid had filled in around the building site. Across Carrer de la Marina, the block that would become a park was still occupied.'),
'W68075684':('At the foot of the towers','Two workers pause beside an unfinished wall. Behind them, the tracery of the Nativity façade frames an empty opening. Harry Pot photographed this scene in January 1957.'),
'ICGC1983-1989':('A new foreground','By 1986, Plaça de Gaudí had replaced the buildings opposite the Nativity façade. Its pond lies just northeast of the temple. Compare this photograph with the 1975 survey.'),
'ICGC2025':('The central towers','From above, the central group casts a long shadow over the older fabric. The public entrances face two different parks, one on each side of the transept.')}
SELECTED='W123594978 W109758727 W123594916 W109758732 W111385312 MBCSALVANY1005 MBCSALVANY5884 MBCSALVANY9643 CAT1668 ICGC1945-1946 W68075684 ICGC1983-1989 ICGC2025'.split()
try:
 from new_highlights import ADDITIONAL
 STATIC.update(ADDITIONAL);SELECTED.extend(ADDITIONAL)
except ModuleNotFoundError:pass
def permitted(r):
 return bool(r['local_file']) and r['license'].startswith(('CC BY ','CC BY-SA ','CC0','Public Domain Mark','Public domain')) and type_of(r)!='Film'
def target_size(r):
 if r['id']=='CAT1668':return 4420
 return 1300 if type_of(r)=='Aerial surveys' else 1800 if type_of(r)=='City maps' else 1420 if r['id'] in SELECTED or type_of(r)=='Designs' else 1024
def preview(r):
 with Image.open(r['local_file']) as i:
  n=target_size(r)
  i.draft("RGB",(n,n));im=ImageOps.exif_transpose(i)
  im.thumbnail((n,n),Image.Resampling.LANCZOS)
  if im.mode in ('RGBA','LA') or 'transparency' in im.info:
   rgba=im.convert('RGBA');base=Image.new('RGB',im.size,'#ffffff');base.paste(rgba,mask=rgba.getchannel('A'));im=base
  elif im.mode not in ('L','RGB'):im=im.convert('RGB')
  b=BytesIO();im.save(b,format='JPEG',quality=83 if r['id'] in SELECTED else 78,optimize=True)
 return 'data:image/jpeg;base64,'+b64encode(b.getvalue()).decode()
def split_year(y):
 s=re.findall(r'(?:18|19|20)\d\d',y)
 if not s:return (0,0)
 first=int(s[0]);last=int(s[-1])
 if y.endswith('s'):last+=9
 if y.startswith('before '):first=1882;last-=1
 return (first,last)
def licurl(r,commons_data):
 ls=r['license']
 u=commons_data.get(r['id'],{}).get('LicenseUrl')
 if u and 'creativecommons.org/' in u:return u.replace('http://','https://')
 m=re.search(r'https?://[^ ]+',ls)
 if m:return m[0].rstrip('.').replace('http://','https://')
 if ls.startswith('CC0'):return 'https://creativecommons.org/publicdomain/zero/1.0/'
 if ls.startswith('CC BY 4.0'):return 'https://creativecommons.org/licenses/by/4.0/'
 if ls.startswith('Public Domain Mark'):return 'https://creativecommons.org/publicdomain/mark/1.0/'
 return ''
def shorten(ls):
 if ls.startswith('Study only. CC'):return ls.split('. ')[1].rstrip('.')+' · Study copy'
 if 'InC/1.0/' in ls:return 'In copyright'
 if ls.startswith('Open access'):return 'Open access · Check illustration rights'
 if ls.startswith('Reference only. Consult'):return 'Check institution terms'
 if ls.startswith('Film reference') or ls.startswith('Reference only'):return 'Film reference · Check source'
 return ls.split(' · ')[0]
def js(obj):
 return json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c').replace('\u2028',r'\u2028').replace('\u2029',r'\u2029')
def export(rows):
 return [{k:v for k,v in r.items() if k!='local_file'} for r in rows]
def make(records):
 images={};commons_data=combine();data=export(records)
 for r,item in zip(records,data):
  id=r['id'];item['kind']=type_of(r)
  if permitted(r):images[id]=preview(r)
  item['start'],item['end']=split_year(r['year'])
  item['rights']=shorten(r['license'])
  item['terms']=licurl(r,commons_data)
  if id in STATIC:item['heading'],item['caption']=STATIC[id]
  if r['id'].startswith('ICGC'):item['date']=r['notes'].split(', ',1)[1].split('.')[0]
 supplementary=export(list(csv.DictReader(open('further-sources.csv'))))
 story=[id for id in SELECTED if id in images]
 ids=[r['id'] for r in data];story.sort(key=lambda i:ids.index(i))
 from registration import map_fit
 from timeline import make as make_timeline
 alignment=map_fit()
 alignment['csv']=Path('map-controls.csv').read_text()
 shell=Path('viewer.html.in').read_text().replace('@CHRONOLOGY@',make_timeline(records,images))
 for key,val in dict(ALIGNMENT=alignment,DATA=data,IMAGES=images,SUPPLEMENTARY=supplementary,STORY=story).items():
  assert shell.count('@'+key+'@')==1
  shell=shell.replace('@'+key+'@',js(val))
 dest=Path('gallery.html');dest.write_text(shell)
 print('Viewer',len(story),'highlights,',len(images),'previews,',len(data),'catalogued items,',len(supplementary),'supplementary links,',round(dest.stat().st_size/1e6,2),'MB')
def sheets(records):
 rows=[r for r in records if permitted(r)]
 for kind,title,prefix in [('Photographs','The construction in photographs','photographs'),('Designs','Drawings, models and printed studies','designs'),('Artwork','The basilica in Catalan art','artwork'),('City maps','The Eixample in maps','maps'),('Aerial surveys','The same 768 metres from above','aerial')]:
  items=[r.copy() for r in rows if type_of(r)==kind]
  for r in items:
   if r['id'] in STATIC:r['title']=STATIC[r['id']][0]
   if kind=='Aerial surveys':r['title']='Sagrada Família and the Eixample'
  caption='Source images reduced to fit. See gallery.html for each item’s original title, author, source link and terms.'
  if kind=='Aerial surveys':caption='Institut Cartogràfic i Geològic de Catalunya (ICGC)    ·    CC BY 4.0    ·    North up    ·    Reduced previews, ground area 768 × 768 m.'
  sheet(items,title,prefix,caption)
def copy_kind(r,receipts):
 key=r['id']
 if key=='W68075684':return 'Nationaal Archief scan'
 if key.startswith('W'):
  return 'Wikimedia reduced copy' if receipts.get(key,{}).get('kind')=='thumb' else 'Wikimedia full-size file'
 if key.startswith('ICGC'):return 'ICGC orthophoto request'
 if key.startswith('CAT'):return 'ICGC map scan'
 if key.startswith('SF'):return 'Fotocronología study preview'
 if key.startswith('M'):return 'Memòria Digital de Catalunya study scan'
 if key.startswith('UPCG'):return 'UPCommons chapter PDF'
 if key.startswith('GUIDE'):return 'Filmography PDF'
 if key.startswith('V'):return 'Internet Archive video file'
 raise KeyError(key)
def inventory(records):
 receipts=json.loads(Path('private/receipts.json').read_text())
 with open('inventory.csv','w',encoding='utf-8',newline='') as file:
  wr=csv.writer(file);wr.writerow(['id','local_file','bytes','sha256','width','height','preview_in_gallery','copy_type'])
  for r in records:
   if not r['local_file']:continue
   p=Path(r['local_file']);w=h=''
   if type_of(r) not in ('Film','Engineering studies','Research guides'):
    with Image.open(p) as im:
     w,h=im.size;im.verify()
   wr.writerow([r['id'],str(p),p.stat().st_size,sha256(p.read_bytes()).hexdigest(),w,h,'yes' if permitted(r) else 'no',copy_kind(r,receipts)])
if __name__=='__main__':
 rows=build();make(rows)
 if '--all' in sys.argv:sheets(rows);inventory(rows)
