"""Small metadata index of published CC0 and CC BY sources useful in the reconstruction."""
from pathlib import Path
import requests,time,re,gzip,json,concurrent.futures
here=Path(__file__).resolve().parent
base='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'
def find(i):
 try:
  target=here/'candidate'/f'{i:03}.json';target.parent.mkdir(exist_ok=True)
  if target.exists():return len(json.loads(target.read_text()))
  if i==0:raw=(here/'first.gz').read_bytes()
  else:
    r=requests.get(base+f'metadata/000-{i:03}.json.gz',timeout=80)
    r.raise_for_status();raw=r.content
  items=json.loads(gzip.decompress(raw));del raw
  out=[]
  for uid,it in items.items():
    if it.get('license') not in ('cc0','by','zero') or not it.get('isDownloadable') or it['isAgeRestricted']:continue
    tags=' '.join(t['name'] for t in it['tags'])
    n=it['name'];maker=it['user']['username']
    plain=(n+' '+tags+' '+maker).lower()
    if re.search(r'baby|kids?|infant|child|teen|nude|bikini|celebrity|figurine|sexy|underwear|nsfw|soldier|monster|warrior|fantasy|militar|robot|armed|sportscar|superhero|cartoon|hulk|medieval|gun|weapon|rifle|sword|jedi|cosplay|horror|armor|anime|statue|zombie|lego|tactical|pokemon|spiderman|dragon|prince|knight|fanart|pirate|viking|demon|dinosaur|medusa',plain):continue
    family='temple' if re.search('sagrada|barcelona|gaud[ií]|eixample|sacred family|montju[iï]c|sagarda',plain) else 'craft' if re.search(r'stonemason|masonry|mason worker|\bhoist\b|tower.crane|plasterer|stonecutter|stone.cutter|mason.s tools|\bscaffolding\b|windlass|block.and.tackle|burnt.wood|charred.wood|construction.worker|hardhat|construction.site|worker.walk|bricklayer',plain) else 'people' if re.search(r'\b(worker|man|woman|lady|people|walking|pedestrian|crowd|human|senior|elderly|office|gentleman|adult|workman|male|female|tourist|carpenter|farmer|lady|person|standing|sitting|casual|clothing|citizen|laborer|builder|hiker|tourists|tradesman|gardener)\b|3dpeople|3dscanstore|renderpeople|humanalloy|walking.man|walking.woman|businessman|businesswoman|photorealistic.person|bystander',plain) and it.get('faceCount',0)>4300 else ''
    if not family:continue
    rec={k:it[k] for k in ['uid','name','viewerUrl','license','publishedAt','animationCount','faceCount','description']}
    rec['user']=it['user']['displayName'];rec['maker']=maker;rec['tags']=tags;rec['class']=family
    out.append(rec)
  target.write_text(json.dumps(out))
  return len(out)
 except Exception as e:
  print(i,type(e).__name__,str(e)[:70],flush=True);return 0
with concurrent.futures.ThreadPoolExecutor(2) as pool:
 s=0
 for n,count in enumerate(pool.map(find,range(160))):
    s+=count
    if n%10==9:print('Index',n+1,s,flush=True)
out=[r for p in sorted((here/'candidate').glob('*.json')) for r in json.loads(p.read_text())]
(here/'metadata.json').write_text(json.dumps(out))
print(len(out),'indexed')
