from pathlib import Path
import gzip,json,sys,requests,hashlib
here=Path(__file__).resolve().parent
data=[t for f in sorted((here/'candidate').glob('*json')) for t in json.loads(f.read_bytes())]
table={t['uid']:t for t in data}
index=json.load(gzip.open(here/'index.gz','rt'))
for val in sys.argv[1:]:
 name,uid=val.split('=')
 assert uid in table
 m=table[uid]
 assert m['license'] in ('cc0','zero','by')
 m['location']='https://huggingface.co/datasets/allenai/objaverse/resolve/main/'+index[uid]
 path=here/(name+'.glb')
 try:
    if not path.exists():
        with requests.get(m['location'],stream=True,timeout=120) as r:
            print(name,r.status_code,r.headers.get('content-length'),flush=True)
            if r.status_code!=200 or int(r.headers.get('content-length',0))>211e6:continue
            with path.with_suffix('.part').open('wb') as o:
                for b in r.iter_content(262144):o.write(b)
        with path.with_suffix('.part').open('rb') as test:
            assert test.read(4)==b'glTF'
            test.read(4)
            assert int.from_bytes(test.read(4),'little')==path.with_suffix('.part').stat().st_size
        path.with_suffix('.part').rename(path)
    with path.open('rb') as src:m['sha256']=hashlib.file_digest(src,'sha256').hexdigest()
    path.with_suffix('.json').write_text(json.dumps(m,indent=1))
    print(name,m['faceCount'],path.stat().st_size,flush=True)
 except Exception as e:print(name,type(e).__name__)
