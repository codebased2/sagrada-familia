import random,json
from pathlib import Path
from PIL import Image
seed=int(Path("seed").read_text())
r=random.Random(seed)
prior=json.loads(Path("draw.json").read_text()) if Path("draw.json").is_file() else None
choices=[]
populations={}
for d,k in [('EarlyJ',6),('NadalI',6),('Back',2),('OestA',4)]:
 population=sorted(int(f.stem) for f in Path('../../render',d).glob('*.jpg')) if d!='OestA' else list(range(1,9))
 if prior:population=prior["populations"][d]
 populations[d]=population
 choices.extend([(d,k) for k in r.sample(population,k)])
r.shuffle(choices)
Path('draw.json').write_text(json.dumps({'seed':seed,'populations':populations,'choices':choices},indent=2))
Path('stances').mkdir(exist_ok=True)
for i,(d,n) in enumerate(choices):
 f=Path('stances',f'{i+1:02d}.png')
 if d=='OestA':
  x=(n-1)%2*565;y=(n-1)//2*343
  Image.open('../OestA.jpg').crop((x,y,x+565,y+318)).save(f)
 else:
  Image.open(Path('../../render',d,f'{n:04d}.jpg')).save(f)
