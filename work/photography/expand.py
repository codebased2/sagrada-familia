from categories import *
which=['W','I','T','N','P','26','G','B','C']
for g in which:
 for name in groups[g]:
  q=name.replace('#',sf)
  if q.startswith('search_'):continue
  out=Path('cache/'+q.replace('/','_')+'.json')
  if out.exists():continue
  print(q,flush=True)
  result=api(dict(list='categorymembers',cmtitle='Category:'+q,cmlimit=500))
  out.write_text(json.dumps(result,ensure_ascii=False))
  print(len(result['query']['categorymembers']),flush=True)
  time.sleep(7)
keys=[]
for g in which:
 selections=resolve(g)
 more=[key for key in selections if not Path('cache/info/'+key+'.json').exists()]
 print(g,len(more),flush=True)
 if len(more)>160:
  more=sorted(more,key=lambda k: int(k),reverse=True)[:160]
 keys.extend(more)
getmeta(keys,7)
