from research import *
import random,warnings
warnings.filterwarnings('ignore',category=bs4.MarkupResemblesLocatorWarning)
from urllib.parse import urlsplit
from datetime import datetime
dirs=['cache/info','cache/sel','raw','thumb','proof']
for s in dirs: Path(s).mkdir(parents=True,exist_ok=True)
def unpack(p):
    k=str(p['pageid'])
    if not p.get('imageinfo'):return
    inf=p['imageinfo'][0]
    ext=inf.get('extmetadata',{})
    def get(key):
        return ' '.join(bs4.BeautifulSoup(ext.get(key,{}).get('value',''),'html.parser').get_text(' ',strip=True).split())
    date=get('DateTimeOriginal')
    if not date and 'metadata' in inf:date=next((str(k.get('value','')) for k in inf['metadata'] if k.get('name')=='DateTimeOriginal'),'')
    y=re.search(r'\b(19\d\d|20\d\d)\b',date)
    return dict(id=k,year=y.group(0) if y else '',title=p['title'][5:],author=get('Artist').replace('Unknown author Unknown author','Unknown author').replace('http://gl.wikipedia.org/w/index.php?title=User:Lameiro','Lameiro'),source_url=inf['descriptionurl'],license=get('LicenseShortName'),local_file='raw/'+k+'.jpg',notes='',date=date,license_url=get('LicenseUrl') or (inf['descriptionurl']+'#Summary' if get('LicenseShortName')=='Public domain' else ''),description=get('ImageDescription'),credit=get('Credit'),width=inf['width'],height=inf['height'],bytes=inf.get('size',0),url=inf['url'].split('?')[0],thumburl=inf.get('thumburl','').split('?')[0],sha1=inf.get('sha1',''))
def saveinfo(d):
    for p in d.get('query',{}).get('pages',[]):
        if p.get('pageid'):
            Path('cache/info/'+str(p['pageid'])+'.json').write_text(json.dumps(p,ensure_ascii=False))
def info(k):
    d=unpack(json.loads(Path('cache/info/'+str(k)+'.json').read_text()))
    # Commons lists the subsequent PxHere publication for this item. The camera's capture tag is earlier.
    if d and str(k)=='164578675':d['year']='2012'
    if d and d['license_url'].startswith('http://creativecommons.org/'):d['license_url']='https://'+d['license_url'][7:]
    return d
def ok(d):
    if not d or not d['author'] or not d['url'].lower().endswith(('.jpg','.jpeg')): return False
    return bool(re.fullmatch(r'CC(?:0| BY(?:-SA)? [1-4]\.0| BY(?:-SA)? 2\.5)|Public domain',d['license'],re.I))
def getmeta(ids,timeout=3):
    remaining=[str(k) for k in dict.fromkeys(ids) if not Path('cache/info/'+str(k)+'.json').exists()]
    for i in range(0,len(remaining),45):
        keys=remaining[i:i+45]
        print('batch',i,'of',len(remaining),flush=True)
        p=dict(action='query',format='json',formatversion=2,prop='imageinfo',pageids='|'.join(keys),iiprop='url|size|sha1|extmetadata',iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|DateTimeOriginal|Credit|UsageTerms', iiextmetadatalanguage='en')
        for j in range(6):
            r=S.get(base,params=p,timeout=60)
            if r.ok:
                data=r.json()
                if 'query' in data:saveinfo(data);break
                else:print('Error',str(data)[:300],flush=True)
            else:print(r.status_code, r.text[:160],flush=True)
            time.sleep(max(int(r.headers.get('retry-after',0)),15*(j+1)))
        else:raise Exception('Unable to access metadata')
        time.sleep(timeout)
def getfile(k,mode,delay=.65):
    d=info(k)
    if not ok(d):print('skip',k,d and d['license']);return
    target=Path(mode+'/'+str(k)+'.jpg')
    if target.exists():return
    url=d['url' if mode=='raw' else 'thumburl']
    if not url and mode=='thumb':
        prefix,suffix=d['url'].split('/commons/')
        url='https://thumb.wikimedia.org/wikipedia/commons/thumb/'+suffix+'/500px-'+suffix.split('/')[-1]
    if not url:print('No url',k);return
    if not urlsplit(url).hostname.endswith('.wikimedia.org'):raise ValueError(url)
    for j in range(3):
        r=S.get(url,timeout=60)
        if r.ok:
            try:
                b=r.content
                im=Image.open(io.BytesIO(b));im.verify()
                if mode=='raw':assert hashlib.sha1(b).hexdigest()==d['sha1'],('hash',hashlib.sha1(b).hexdigest(),d['sha1'])
                target.write_bytes(b)
                print(k,len(b),d['title'],flush=True)
                time.sleep(delay);return
            except Exception as e:print('verification',k,e,flush=True)
        else:print(k,r.status_code,r.headers.get('retry-after'),r.text[-380:],flush=True)
        if r.status_code in [404,403]:break
        time.sleep(max(int(r.headers.get('retry-after',0)),10*(j+1)))
    print('failed',k)
def harvest(ids,mode):
    for k in dict.fromkeys(ids):
        try:getfile(k,mode)
        except Exception as e:print('failed',k,e,flush=True)
if __name__=='__main__':
    saveinfo(json.loads(Path('cache/test.json').read_text()))
    mode=sys.argv[1]
    ids=' '.join(sys.argv[2:]).split() or [p.stem for p in Path('cache/info').glob('*.json')]
    if mode=='meta':getmeta(ids)
    else:harvest(ids,mode)
