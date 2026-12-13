from pathlib import Path
import requests, json, concurrent.futures as cf
paths={
 'sketchfab':'https://api.sketchfab.com/v3/search?type=models&q=sagrada%20familia&downloadable=true&count=100',
 'sketchfab2':'https://api.sketchfab.com/v3/search?type=models&q=sagradafamilia&downloadable=true&count=100',
 'githubcad':'https://api.github.com/search/repositories?q=%22sagrada+familia%22+in:readme+3d+barcelona&per_page=75',
 'githubstl':'https://api.github.com/search/repositories?q=%22sagrada+familia%22+in:readme+stl&per_page=75',
 'hf':'https://huggingface.co/api/datasets?search=objaverse-annotations&limit=20',
 'thingarchive':'https://archive.org/advancedsearch.php?q=subject%3A%28thingiverse%29+AND+title%3A%28sagrada%29&fl%5B%5D=identifier&fl%5B%5D=title&rows=50&page=1&output=json',
 'obj':'https://huggingface.co/api/datasets/allenai/objaverse/tree/main?limit=10',
 }
def fetch(item):
 f,u=item
 try:
  r=requests.get(u,timeout=25);print(f,r.status_code,len(r.content),r.text[:135])
  if r.status_code==200: Path('data/'+f+'.json').write_bytes(r.content)
 except Exception as e:print(e)
if __name__=='__main__':
 with cf.ThreadPoolExecutor(3) as p:list(p.map(fetch,paths.items()))
