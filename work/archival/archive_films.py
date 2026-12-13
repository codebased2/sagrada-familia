from mdc_collect import *
import subprocess
def main():
 rows=[]
 for aid,first in [('Flickr-3642718780','Sagrada_Familia_interior-3642718780.mp4'),('videosagradafamilia','videosagradafamilia.mp4'),('18494-to-catch-a-dream-vwr','18494 To Catch A Dream_vwr.mp4')]:
  info=json.load(open('private/ia_'+aid+'.json'));m=info['metadata']
  for rec in info['files']:
   if rec['name']==first:break
  fn='research/'+aid+'.mp4'
  if not Path(fn).exists():
   u='https://archive.org/download/'+aid+'/'+urllib.parse.quote(first)
   print('Downloading public reference',u,flush=True)
   try:
    tmp=Path(fn+'.part');h=hashlib.md5()
    with requests.get(u,headers=HEAD,timeout=(15,90),stream=True) as r:
     r.raise_for_status()
     with open(tmp,'wb') as f:
      for block in r.iter_content(524288):
       if block:f.write(block);h.update(block)
     assert h.hexdigest()==rec['md5'] and tmp.stat().st_size==int(rec['size'])
     tmp.rename(fn)
   except Exception as e:print('error',aid,e,flush=True);continue
  duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',fn],text=True).strip())
  print(aid,duration,flush=True)
  if aid.startswith('18494'):start=620;span=127;fps='1/5';tile='5x6'
  elif aid.startswith('videosag'):start=0;span=duration;fps='1/8';tile='4x5'
  else:start=0;span=duration;fps='1/2';tile='4x4'
  subprocess.run(['ffmpeg','-loglevel','error','-nostdin','-y','-ss',str(start),'-t',str(span),'-i',fn,'-an','-vf',f'fps={fps},scale=340:-2,tile={tile}:margin=6:padding=3','-frames:v','1','-q:v','2','private/proofs/'+aid+'.jpg'],check=True)
  rows.append(dict(id='V'+aid,year=m.get('date','c. 1970'),title=m['title'].strip(),author=m.get('creator','Iberia Airlines / PeriscopeFilm')+' · Internet Archive',source_url='https://archive.org/details/'+aid,license='Reference only. Item metadata lists '+m['licenseurl']+'. No film reuse assumed.',local_file=fn,notes=f'Film. {duration:.1f} s.'))
  Path('private/video_catalog.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
if __name__=='__main__':main()
