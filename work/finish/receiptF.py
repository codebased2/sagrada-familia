"""Audit the delivered film, timeline, sound mix and original set files."""
import csv,hashlib,json,os,subprocess
from pathlib import Path
from functools import lru_cache
w=Path(__file__).resolve().parents[1]
base=w.parent
out=base/'outputs'
roll=w/'finish/Llevant'
@lru_cache(None)
def digest(path):
    assert path.is_file() and path.stat().st_size>0,path
    with path.open('rb') as f:
        hh=hashlib.sha256()
        while chunk:=f.read(4*1024*1024):
            hh.update(chunk)
        return hh.hexdigest()
def record(ledger,files):
    tmp=ledger.with_suffix('.part')
    tmp.write_text(''.join(f'{digest(p)}  {os.path.relpath(p,ledger.parent)}\n' for p in files))
    tmp.replace(ledger)
    print('Verified',len(files),'files in',ledger,flush=True)
rows=list(csv.DictReader((w/'frame-index.csv').open()))
assert [int(r['Edit frame']) for r in rows]==list(range(1,2881))
scenes=sorted({r['Scene'] for r in rows})
cues=json.loads((w/'finish/cuesJ.json').read_text())
clips=[]
for cue in cues:
    key=cue['key']
    data=json.loads((roll/(key+'.json')).read_text())
    path=roll/(key+'.mp4')
    assert data['face']=='F' and digest(path)==data['sha256'] and data['last']==cue['count']
    assert data['original_start']==cue['start']-1
    if 'supporting_type' in data:assert data['supporting_type']==77
    clips.append(path)
assert len(clips)==17
assert sum(r['Scene']=='CreuX' for r in rows)==99
publish=[];aac=[]
for name,length in [('Casa_de_Llum_4K',2880),('Casa_de_Llum_X',2880),('Seven_Lifts',218)]:
    p=out/(name+'.mp4')
    doc=json.loads((roll/(name+'_export.json')).read_text())
    assert digest(p)==doc['sha256'] and doc['score']=='K' and doc['roll']=='Llevant' and doc['nframes']==length
    assert doc['streams'][0]['avg_frame_rate']=='24/1' and int(doc['streams'][0]['nb_frames'])==length
    if length==2880:
        assert doc['shots']==[q['key'] for q in cues] and doc['head']==0
        aac.append(subprocess.check_output(['ffmpeg','-v','error','-nostdin','-i',str(p),'-map','0:a:0','-c:a','copy','-f','hash','-hash','sha256','-']))
    print(name,length,p.stat().st_size,digest(p),flush=True)
    publish.append(p)
assert len(aac)==2 and aac[0]==aac[1]
print('Audio bitstreams match',aac[0].decode().strip(),flush=True)
shared=out/'Sagrada Familia - 1882 to 2026 - 4K.mp4'
if shared.is_file():
    assert digest(shared)==digest(publish[0])
    publish.append(shared)
publish+=[out/x for x in ['Post.txt','Credits.html','Credits.md','Casa_de_Llum.html','Type/F-finale.mp4','Research/History/index.csv','Research/Modern/index.csv','Research/History/gallery.html']]
publish+=sorted((out/'Stills').glob('*.jpg'))+sorted((out/'Screen').glob('*'))
record(out/'Checksums.sha256',publish)
sets=sorted({k for cue in cues for k in cue['scenes']}|set(scenes))
assert len(sets)==27,sets
session=[base/'Casa_de_Llum.blend',base/'Explore_in_Blender.command',w/'frame-index.csv',w/'README.md',w/'finish/visita.command',w/'finish/visita.py',w/'finish/cuesJ.json',w/'finish/seqJ.py',w/'src/pontX.py',out/'Checksums.sha256']+clips
session+=[w/'audio/printK'/(k+'.wav') for k in ['musica','ciutat','estereo']]
session+=[w/'3d'/(s+'.blend') for s in sets]
record(base/'Project.sha256',session)
print('Edit verified across 27 sets, 17 cuts, 2,880 frame assignments and 99 new crown frames.')
