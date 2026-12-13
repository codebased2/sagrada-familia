"""Single-request queue. Server retry windows and budget take priority over item count."""
from assets import *
from datetime import timezone
from email.utils import parsedate_to_datetime
from report import record,tabulate,make_sheet
S.headers['User-Agent']='BasilicaVisualStudy/1.1 (educational architecture study with OpenAI Codex; https://openai.com/codex/) python-requests/'+requests.__version__
def now():return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%S%z')
def first_available():
   return (datetime(2026,12,11,21,2,8,tzinfo=timezone.utc)-datetime.now(timezone.utc)).total_seconds()
def retry_seconds(r,n=1):
    h=r.headers.get('Retry-After','').strip()
    try:sec=int(h)
    except ValueError:
        try:sec=max(0,(parsedate_to_datetime(h)-datetime.now(timezone.utc)).total_seconds())
        except Exception:sec=0
    return max(sec+10,(600 if r.status_code==429 else 30)*n)
def queued_get(url,p=None):
    for j in range(3):
        try:
            r=S.get(url,params=p,timeout=90)
            if r.ok:return r
            delay=retry_seconds(r,j+1)
            print(now(),'Server',r.status_code,'retry',r.headers.get('Retry-After','-'),'wait',delay,flush=True)
            if r.status_code in [404,403,400]:break
            if j<2:time.sleep(delay)
        except requests.RequestException as e:
            print(now(),e,flush=True);time.sleep(25*(j+1))
    raise ValueError('Server rejected the transfer')
def write_catalog(records):
    tabulate(records,'index.csv',['id','year','title','author','source_url','license','local_file','notes'])
    tabulate(records,'provenance.csv')
def run():
    if first_available()>0:
        print(now(),'Respecting Wikimedia backoff',round(first_available()),flush=True)
        time.sleep(first_available())
    records=[record(p.stem) for p in sorted(Path('raw').glob('*.jpg'))]
    budget=831*10**6-sum(d['bytes'] for d in records)
    skipped=set()
    while True:
        queue=Path('cache/priority.txt').read_text().split()
        known={d['id'] for d in records}|skipped
        k=next((k for k in queue if k not in known),None)
        if k is None:break
        d=info(k)
        if not ok(d) or not d['year'] or not(2010<=int(d['year'])<=2026) or d['bytes']>budget:
            print(now(),'Skipped',k,d['license'],d['year'],budget,flush=True);skipped.add(k);continue
        url=d['url'];assert urlsplit(url).hostname=='upload.wikimedia.org'
        print(now(),'Fetching',k,d['title'][:90],flush=True)
        r=queued_get(url)
        b=r.content; im=Image.open(io.BytesIO(b));im.verify()
        if hashlib.sha1(b).hexdigest()!=d['sha1'] or len(b)!=d['bytes']:
            print(now(),'Integrity mismatch',k,flush=True);skipped.add(k);time.sleep(16);continue
        target=Path(d['local_file']);temp=target.with_suffix('.part')
        temp.write_bytes(b);temp.replace(target)
        records.append(record(k))
        budget-=d['bytes']
        write_catalog(records)
        print(now(),k,'verified',len(records), 'remaining MB',round(budget/1e6),flush=True)
        i=(len(records)-1)//12
        if len(records)%3==0:make_sheet([d['id'] for d in records[i*12:]],f'proof/{i+1:02}.jpg','Construction & architecture',f'Contact sheet   /   {i+1:02}')
        time.sleep(15.5)
    print(now(),'Completed',len(records),flush=True)
if __name__=='__main__':run()
