from pathlib import Path
import json,requests
from concurrent.futures import ThreadPoolExecutor
def candidates(key):
 paths=['https://api.sketchfab.com/v3/search?type=models&q=sagrada%20familia&downloadable=true&count=24&cursor=24','https://api.sketchfab.com/v3/search?type=models&q=sagrada%20fam%C3%ADlia&downloadable=true&count=24','https://api.sketchfab.com/v3/search?type=models&q=gaudi%20barcelona&downloadable=true&count=24','https://api.sketchfab.com/v3/search?type=models&q=barcelona%20cathedral&downloadable=true&count=24']
 f=Path('data/sketchfab'+str(key)+'.json')
 if not f.exists():
  r=requests.get(paths[key-3],timeout=13)
  if r.ok:f.write_bytes(r.content)
  else:print(key,r.status_code);return
 l=json.load(f.open())['results']
 print(key,len(l))
with ThreadPoolExecutor(2)as p:list(p.map(candidates,[3,4,5,6]))
