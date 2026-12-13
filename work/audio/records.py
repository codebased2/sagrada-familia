"""Field recordings for a sound edit. Preserve authorship, permalinks,
and licensing with each credited copy from the public Freesound player.
Use only clearly licensed CC0 or CC BY material.
"""
from pathlib import Path
import re,sys,json,subprocess,html,hashlib,time
root=Path(__file__).resolve().parent/'fields'
root.mkdir(parents=True,exist_ok=True)
def fetch(u,p):
    if p.exists():return
    subprocess.run(['curl','--silent','--show-error','--fail','--location','--retry','2','--retry-delay','2','--max-time','300','--connect-timeout','21','-A','Casa-de-Llum Film Research (local)',u,'-o',str(p)+'.part'],check=True)
    Path(str(p)+'.part').replace(p)
def one(n,author):
    url=f'https://freesound.org/people/{author}/sounds/{n}/'
    page=root/(n+'.html')
    fetch(url,page)
    t=page.read_text()
    license=re.search(r'creativecommons.org/((?:publicdomain/zero|licenses/by)/[0-9.]+/)',t)
    if not license:return print(n,'skip',flush=True)
    license='https://creativecommons.org/'+license[1]
    title=html.unescape(re.search('<title>(.+?)</title>',t,re.S)[1]).strip()
    preview=re.search(r'data-static-file-url="(https://cdn.freesound.org/previews/[^"]+)"',t)[1]
    assert n+'_' in preview and preview.endswith('mp3')
    out=root/(n+'.mp3')
    fetch(preview,out)
    meta=dict(title=title,author=author,license=license,page=url,source=preview,sha256=hashlib.sha256(out.read_bytes()).hexdigest())
    (root/(n+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2))
    print(n,author,license.split('.org/')[-1],title[:73],out.stat().st_size,flush=True)
if __name__=='__main__':
    for x,y in json.loads(sys.argv[1]).items():
        try:one(x,y)
        except Exception as exc:print(x,exc,flush=True)
        time.sleep(.83)

