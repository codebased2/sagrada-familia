import requests,concurrent.futures,json,hashlib,re
from pathlib import Path
from zipfile import ZipFile
from urllib.parse import urljoin
from bs4 import BeautifulSoup
p=Path(__file__).resolve().parent
def download(u):
 id=u.rsplit('/',1)[-1][:5]
 folder=p/'scans'/id;folder.mkdir(exist_ok=True,parents=True)
 file=folder/'remote.zip'
 if not file.exists():
    with requests.get(u,stream=True,timeout=160) as resp:
        resp.raise_for_status()
        count=int(resp.headers.get('content-length',0))
        assert 0<=count<690e6
        with file.with_suffix('.partial').open('wb') as f:
            for block in resp.iter_content(262144):f.write(block)
        if count:assert count==file.with_suffix('.partial').stat().st_size
        file.with_suffix('.partial').rename(file)
 z=ZipFile(file)
 index=[(info.filename,info.file_size) for info in z.infolist()]
 print(id,'index',len(index),'samples',[(a,b//1000000) for a,b in index if a.lower().endswith(('.obj','.abc','.fbx','.blend'))][:9],flush=True)
 with file.open('rb') as f:h=hashlib.file_digest(f,'sha256').hexdigest()
 (folder/'source.json').write_text(json.dumps(dict(url=u,origin='https://3dpeople.com/en/free-3dpeople/',terms='https://3dpeople.com/en/terms-and-conditions/',sha256=h,files=index),indent=1))
s=BeautifulSoup((p/'3dpeople.html').read_text(),'html.parser')
with concurrent.futures.ThreadPoolExecutor(2) as pool:list(pool.map(download,[urljoin('https://3dpeople.com/',a['href']) for a in s.select('a[href]') if a.text.strip()=='Download Now']))
