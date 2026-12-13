from pathlib import Path
import requests,sys,re,json,time,html,csv,hashlib,os,io,shutil,urllib.parse
import bs4
from PIL import Image, ImageOps, ImageDraw, ImageFont
S=requests.Session()
S.headers['User-Agent']='BasilicaVisualStudy/1.0 (educational Blender reconstruction; Wikimedia Commons source attribution metadata)'
base='https://commons.wikimedia.org/w/api.php'
def api(p):
    for i in range(5):
        try:
            r=S.get(base,params=dict(action='query',format='json',formatversion=2,**p),timeout=45)
            r.raise_for_status()
            j=r.json()
            if 'error' in j: raise ValueError(j['error'])
            time.sleep(.3)
            return j
        except Exception as e:
            print(e,flush=True);time.sleep(2**i)
    raise RuntimeError(p)
def category(q):
    out=Path('cache/'+q.replace('/','_')+'.json')
    if not out.is_file():
        res=api(dict(list='categorymembers',cmtitle='Category:'+q,cmlimit=500))
        out.write_text(json.dumps(res,ensure_ascii=False))
    return json.loads(out.read_text())['query']['categorymembers']
def search(q):
    out=Path('cache/search_'+q.replace('/','_')+'.json')
    if not out.is_file():
        res=api(dict(list='search',srnamespace=6,srsearch=q,srlimit=100,srprop=''))
        out.write_text(json.dumps(res,ensure_ascii=False))
    return json.loads(out.read_text())['query']['search']
def printable(r):
    print(len(r), 'category',', '.join(c['title'][9:] for c in r if c['ns']==14))
    print(' ; '.join(str(c['pageid'])+' '+c['title'][5:] for c in r if c['ns']==6)[:1250])
if __name__=='__main__':
    for q in sys.argv[1:]:
        print(q);printable(search(q[1:]) if q.startswith('!') else category(q))
