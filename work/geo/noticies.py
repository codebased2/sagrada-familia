"""Restore missing Foundation articles from our source register for private reference."""
from pathlib import Path
import csv,re,html,subprocess as sp,collections,sys
from urllib.parse import urljoin
from PIL import Image
import hashlib
base=Path(__file__).resolve().parents[1]/'geometry'
requests=collections.defaultdict(list)
for r in csv.DictReader((base/'index.csv').open()):
    if r['local_file'].startswith('refs/details'):
        requests[r['source_url']].append(base/r['local_file'])
def fetch(url,path):
    if not path.exists():
        temp=path.with_suffix('.download')
        rc=sp.run(['curl','--retry','1','--compressed','--max-time','50','-fLsS','-A','CasaDeLlum/1.0 (Sagrada Familia architectural reference study)',url,'-o',temp]).returncode
        if rc:return False
        if path.suffix=='.jpg':
            try:
                with Image.open(temp) as im:im.verify()
            except Exception:return False
        temp.replace(path)
    return True
with (base/'data/church/references.tsv').open('w') as output:
    for url,dests in requests.items():
        dests.sort(key=lambda p:int((p.stem.split('_')+['0'])[1]))
        key=dests[0].stem.split('_')[0]
        src=base/'data/church'/(key+'.html')
        if not fetch(url,src):continue
        s=html.unescape(src.read_text())
        urls=[]
        for q in re.findall(r"""(?:src|href)\s*=\s*["']([^"']+)""",s):
            if not ('/image/journal/article?' in q or ('/documents/' in q and '.jp' in q.lower())):continue
            q=urljoin(url,q)
            if q not in urls:urls.append(q)
        print(key,len(urls),len(dests))
        if key=='mary2':
            dests=[dests[0].parent/('mary2_'+str(i)+'.jpg') for i in range(19)]
        for q,p in zip(urls,dests):
            if fetch(q,p):
                print(str(p.relative_to(base)),q,url,hashlib.sha256(p.read_bytes()).hexdigest(),sep='\t',file=output,flush=True)
