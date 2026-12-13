"""Local integrity check of the review package and its recorded sample."""
import csv,hashlib,json,random,re,subprocess
from pathlib import Path
from collections import Counter
from PIL import Image
import numpy as np
from compare import src,xy,world
base=Path('.')
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rows=lambda name:list(csv.DictReader(open(name)))
screen=Path('screening.md').read_text()
urls=re.findall(r'\]\(([^)]+)\)',screen)
links=set(s for s in urls if s.startswith('https://'))
internal=[Path(u) for u in urls if u not in links]
assert all(p.is_file() for p in internal),[str(p) for p in internal if not p.is_file()]
print(len(internal),'local report links verified,',len(links),'distinct web references')
draw=json.load(open('draw.json'))
r=random.Random(draw['seed'])
choices=[]
for k,num in [('EarlyJ',6),('NadalI',6),('Back',2),('OestA',4)]:
 choices.extend([[k,n]for n in r.sample(draw['populations'][k],num)])
r.shuffle(choices)
assert choices==draw['choices']
summary=rows('summary.csv')
assert len(summary)==18
for rec,(g,n) in zip(summary,choices):
 assert digest(rec['file'])==rec['sha256']
 assert rec['source']==g and int(rec['panel'] or rec['source_frame'])==n
 assert Image.open(rec['file']).size==(int(rec['width']),int(rec['height']))
run=json.load(open('run.json'));r=random.Random(run['seed']);assert r.randrange(2)+1==run['which'] and r.randrange(10)==run['offset']
assert digest(run['source'])==run['info']['sha256']
assert run['frames']==list(range(213,225))
for n in run['frames']:assert Image.open(f'run/{n}.jpg').size==(960,540)
stream=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-select_streams','v:0','-show_entries','stream=nb_read_frames,duration,r_frame_rate','-of','json','run/213-224.mp4']))['streams'][0]
assert stream['nb_read_frames']=='12' and stream['r_frame_rate']=='24/1' and float(stream['duration'])==.5
print('Both seeds verified, 18 stills, source hash and 12 contiguous proxy frames verified')
guide=rows('evidence/guide.csv')
assert len(guide)==37
for row in guide:
 p=Path('evidence',row['file_relative_to_guide'])
 source=next(z for z in rows(p.parent/'sources.csv') if z['filename']==p.name)
 assert digest(p)==source['sha256']
 assert row['catalogue']==source['record']
 assert row['photographer']==source['author']
 assert row['rights']==source['rights']
print('Study records verified',dict(Counter(v['scope']for v in guide)))
maps=rows('maps/sources.csv')
assert {r['study_filename']for r in maps}=={p.name for p in Path('maps').glob('*.jpg')}
for r in maps:assert digest(Path('maps',r['study_filename']))==r['study_sha256']
print(len(maps),'study map and image hashes verified')
rr=np.linalg.norm(src@world-xy,axis=1)
rs=rows('junctions.csv')
loo=[]
for i in range(len(src)):
 m=np.arange(len(src))!=i
 lng=np.linalg.lstsq(src[m],xy[m],rcond=None)[0]
 loo.append(np.linalg.norm(src[i]@lng-xy[i]))
assert np.allclose(rr,[float(r['CAT1668_to_2025_fit_m']) for r in rs],atol=0.006)
assert np.allclose(loo,[float(r['CAT1668_heldout_m']) for r in rs],atol=0.006)
print('Ground RMS error, held-out RMS, max held-out error in metres',np.sqrt(np.mean(rr**2)),np.sqrt(np.mean(np.square(loo))),max(loo))
print('Coordinate observations',len(rows('positions.csv')))
