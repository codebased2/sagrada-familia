"""RunPod client. Requires an explicit local environment variable for remote calls."""
from pathlib import Path
import os,sys,re,requests,json
BASE=Path(__file__).absolute().parents[1]
S=BASE/'secure'
def access():
    key=os.environ.get('RUNPOD_API_KEY','').strip()
    if not key: raise RuntimeError("No RunPod credentials configured")
    return key
def call(route,verb='GET',payload=None):
    assert route.startswith('/') and '//' not in route
    res=requests.request(verb,'https://api.runpod.io/v2'+route,headers={'Authorization':'Bearer '+access(),'Content-Type':'application/json'},json=payload,allow_redirects=False,timeout=(12,60))
    if not 200<=res.status_code<300:
        print('Runpod',verb,route.split('?')[0],'status',res.status_code,flush=True)
        if res.status_code in (400,402,404,422,409,503):
            try:
                x=res.json();msg=str(x.get('message',''))[:195]
                print(re.sub('[a-zA-Z0-9_+=-]{24,}','[removed]',msg),flush=True)
            except:pass
        raise ValueError('HTTP '+str(res.status_code))
    return res.json() if res.content else None
def save(k,data):
    S.mkdir(exist_ok=True,mode=0o700)
    p=S/(k+'.json');temp=p.with_suffix('.new');temp.write_text(json.dumps(data,indent=1));temp.replace(p)
def catalog():
    data=call('/catalog/gpus')
    print(list(data)[:4] if isinstance(data,dict) else 'catalog list',flush=True)
    save('gpus',data)
    for row in data.get('gpus',[]) if isinstance(data,dict) else data:
        if '5090' in str(row.get('id')) or '4090' in str(row.get('id')):print(str(row)[:430])
if __name__=='__main__' and sys.argv[1]=='catalog':catalog()

