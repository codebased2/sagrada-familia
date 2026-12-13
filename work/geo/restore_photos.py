"""Restore missing references from their catalogued originals. Require matching file SHA1."""
from pathlib import Path
import csv,sys,hashlib,subprocess as sp,os
base=Path(__file__).resolve().parents[1]/'photography'
old=Path(sys.argv[1])/'photography'
byyear=sorted(csv.DictReader((base/'provenance.csv').open()),key=lambda r:(r['year'],r['id']),reverse=True)
for row in byyear:
    p=base/row['local_file']
    if p.exists():continue
    q=old/row['local_file']
    if not row['url'].startswith('https://upload.wikimedia.org/'):print(row['id'],'URL');continue
    if q.is_file() and q.stat().st_blocks and not q.stat().st_flags&0x40000000:
        sp.run(['cp','-cn',str(q),str(p)],check=True,timeout=30)
    else:
        tmp=p.with_suffix('.part')
        resp=sp.run(['curl','--retry','2','--retry-max-time','60','--max-time','55','-A','CasaDeLlum/1.0 (educational architectural study, Barcelona)','-fsSL',row['url'],'-o',str(tmp)])
        if resp.returncode:print('missing',row['id']);continue
        if hashlib.sha1(tmp.read_bytes()).hexdigest()==row['sha1']:tmp.rename(p)
        else:print('mismatch',row['id']);continue
    print('ok',row['id'],flush=True)
