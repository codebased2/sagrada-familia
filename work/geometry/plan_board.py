"""Draw a metric map based on the local extract. All dimensions in metres."""
from PIL import Image,ImageDraw,ImageFont
import math,json
from pathlib import Path
rows=json.loads(Path('data/plan.json').read_text())['shapes']
W,H,k=1780,1480,2
m=Image.new('RGB',(W*k,H*k),'#fbf8ed')
d=ImageDraw.Draw(m)
ink='#222e32';muted='#475f62';grid='#dfe2d8';line='#7b8a83';bronze='#a95e2e';blue='#1c686b';darkblue='#163d47';projected='#b54b48';soft='#f9ede2'
def tx(x,y,words,size=17,col=ink,bold=False,anchor='lm'):
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial'+(' Bold' if bold else '')+'.ttf',size*k)
 d.text((x*k,y*k),str(words),font=font,anchor=anchor,fill=col)
def xy(x,y):
 return ((682+9.7*x)*k,(740-9.7*y)*k)
def plot(p,fill,outline,w=1.25):
 pts=[xy(*v)for v in p['boundary']]
 d.polygon(pts,fill=fill,outline=outline,width=int(w*k))
def lineaxis(a,b,color,w=1):
 d.line([xy(*a),xy(*b)],fill=color,width=round(w*k))
def ex(name,fill,outline,w=1):
 plot(rows[name],fill,outline,w)
def centred(p,words,size,col=ink):
 x,y=xy(*p);tx(x/k,y/k,words,size,col,True,'mm')
def sep(y):
 d.line((1220*k,y*k,1738*k,y*k),fill='#B4BEB6',width=2)
tx(48,56,'Sagrada Família',45,darkblue,True)
tx(50,108,'The eighteen tower positions in metres from the crossing',24,muted)
tx(1736,54,'BARCELONA     /     ARCHITECTURAL STUDY',19,muted,True,'rm')
tx(1735,108,'41.4035891° N     2.1743496° E',20,muted,False,'rm')
for x in range(-60,51,10):
 lineaxis((x,-64),(x,60),grid)
 x0,y0=xy(x,-66)
 tx(x0/k,y0/k,str(x),16,muted,False,'mm')
for y in range(-60,61,10):
 lineaxis((-63,y),(51,y),grid)
 x0,y0=xy(-65,y)
 tx(x0/k,y0/k,str(y),16,muted,False,'mm')
ex('Basílica de la Sagrada Família','#ede8d9','#798782',2)
ex('Escoles de la Sagrada Família','#e3decf','#8e9282')
ex('Sagristia Oest','#dedacb','#8e9282')
ex('Cloister wing','#dedacb','#8e9282')
for name,c in zip(['Crossing lower stage','Crossing middle stage','crossing'],['#d1ded5','#dce6df','#e9eee5']):ex(name,c,'#b0c4b8')
for name in rows:
 if 'detached pier' in name:ex(name,'#8d8674','#8d8674')
for x in [-22.5,-15,-7.5,0,7.5,15,22.5]:
 lineaxis((x,-51),(x,-16.5),'#cac6b9')
for y in [-45,-37.5,-30,-22.5]:
 lineaxis((-22.5,y),(22.5,y),'#cac6b9')
lineaxis((0,56),(0,-63),line,1.6);lineaxis((-59,0),(50,0),line,1.6)
centred((0,58.7),'+Y   ·   APSE   ·   314°',18,muted)
centred((-49,29.7),'PASSION    /    SW',17,bronze)
centred((37,29.7),'NATIVITY    /    NE',17,bronze)
centred((0,-62.2),'GLORY    /    SE',17,projected)
centred((47,2.5),'+X 44°',17,muted)
centred((-29.5,43.38),'West sacristy',16,muted)
centred((-56.6,-36.73),'Schools',16,muted)
centred((-36.7,-32.5),'Cloister',15,muted)
centred((0,-33.7),'Nave',18,muted)
# North vector in local axes
nx,ny=math.cos(math.radians(44)),math.sin(math.radians(44))
ox,oy=36,40;tip=(ox+10*nx,oy+10*ny)
lineaxis((ox,oy),tip,darkblue,2.8)
d.polygon([xy(*tip),xy(ox+4*nx+1.5*ny,oy+4*ny-1.5*nx),xy(ox+4*nx-1.5*ny,oy+4*ny+1.5*nx)],fill=darkblue)
centred((ox+12.4*nx,oy+12.4*ny),'N',21,darkblue)
items=[
 ('Bernabeu','Barnabas'),('Simó','Simon'),('Judes Tadeu','Jude Thaddaeus'),('Maties','Matthias'),
 ('Jaume el Menor','James the Less'),('Bartomeu','Bartholomew'),('Tomàs','Thomas'),('Felip','Philip'),
 ('la Mare de Déu','Mary'),('Lluc','Luke · ox'),('Marc','Mark · lion'),('Mateu','Matthew · man'),('Joan','John · eagle'),('Jesús','Jesus Christ'),
 ('Andreu','Andrew'),('Pere','Peter'),('Pau','Paul'),('Jaume el Major','James the Greater')]
groups=[(1,'Nativity   /   1925–1930',bronze),(5,'Passion   /   1970s',bronze),(9,'Central towers   /   2021–2026',blue),(15,'Glory   /   projected',projected)]
tx(1220,167,'TOWER',15,muted,True)
tx(1580,167,'X',15,muted,True,'rm')
tx(1700,167,'Y',15,muted,True,'rm');sep(186)
y=177
for i,(slug,english)in enumerate(items,1):
 for ident,desc,color in groups:
  if i==ident:
   y+=44;tx(1220,y,desc,22,color,True);y+=8;current=color
 row=rows['Torre de '+slug]
 if i!=14:plot(row,soft if i>=15 else current,current,2)
 else:
  x0,y0=xy(.018,.03);radius=9*9.7*k
  d.ellipse([x0-radius,y0-radius,x0+radius,y0+radius],fill=darkblue)
 centred(row['centroid'],f'{i:02}',20,projected if i>=15 else '#fffbf2')
 y+=42;tx(1220,y,f'{i:02}',17,current,True);tx(1264,y,english,20)
 for x,n in zip((1580,1700),row['centroid']):tx(x,y,'0.0' if abs(n)<.05 else f'{n:+.1f}'.replace('-','−'),19,muted,False,'rm')
 if i in (4,8,14,18):y+=21;sep(y)
tx(1220,1281,'0',16,muted,True,'mm');tx(1317,1281,'10 m',16,muted,True,'mm');tx(1511,1281,'30 m',16,muted,True,'mm')
for x in range(3):d.rectangle([(1220+97*x)*k,1301*k,(1317+97*x)*k,1313*k],fill=darkblue if x%2==0 else '#c5cfca',outline=darkblue)
d.line((48*k,1398*k,1738*k,1398*k),fill='#91A09D',width=2)
tx(48,1423,'Plan data © OpenStreetMap contributors · ODbL 1.0 · openstreetmap.org/copyright',17,muted)
tx(48,1452,'Centres and exterior outlines are approximate. The central disc uses the published 18 m base diameter. Red outlines mark proposed towers.',16,muted)
m.resize((W,H),Image.Resampling.LANCZOS).save('refs/plan.png')
m.resize((980,815),Image.Resampling.LANCZOS).save('refs/plan_small.png')
