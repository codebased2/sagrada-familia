from get_candidates import *
paths={str(i):f'https://archive.org/metadata/thingiverse-{i}' for i in [2320260,505726,3619249,5726984,4529197,3143672,3894430,1101544,985168]}
for r in json.load(open('data/githubcad.json'))['items']:
 if r['full_name'].split('/')[0] in ['Aruvaro-Chulvi','yopaseopor','smartcoder-cli','Marius-Romanus','karlmoriaty','hahneyshkondeti','AntoniBLopez']:
  paths[r['name']+'_tree']=r['url']+'/git/trees/'+r['default_branch']+'?recursive=1'
with cf.ThreadPoolExecutor(3) as p:list(p.map(fetch,paths.items()))
