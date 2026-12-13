"""VSCO 2 CE. Organ stems by Simon Dalzell of Ivy Audio, 2015–16."""
from pathlib import Path
import json,os,hashlib,time,requests
from urllib.parse import quote
from concurrent.futures import ThreadPoolExecutor
p=Path(__file__).resolve().parent
d=json.load(open(p/'lib.json'))
items=[i for i in d["tree"] if i["path"].startswith("Keys/Organ/") and i['path'].endswith('.wav')]
def fetch(i):
    name=i['path'];target=p/'orchestra'/('Organ__'+name.split('/')[-1])
    url='https://raw.githubusercontent.com/sgossner/VSCO-2-CE/'+d['sha']+'/'+quote(name,safe='/')
    for j in range(4):
        try:
            data=target.read_bytes() if target.exists() else requests.get(url,timeout=74).content
            digest=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            assert digest==i['sha']
            if not target.exists():target.write_bytes(data)
            print(target.name,len(data),flush=True);return target.name,name
        except Exception:
            if j==3:raise
            time.sleep(2.+j)
with ThreadPoolExecutor(3) as pool:
    out=dict(pool.map(fetch,items))
(p/'organ.json').write_text(json.dumps(out,indent=2))
print(len(out),'verified',d['sha'],flush=True)
