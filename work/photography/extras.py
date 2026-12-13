from fetch_cycle import *
from categories import groups,sf,resolve
def retrieve(payload):
    p=dict(action='query',format='json',formatversion=2,**payload)
    data=queued_get(base,p).json()
    if 'error' in data:raise RuntimeError(data['error'])
    return data
def byname(names):
    p=dict(prop='imageinfo',titles='|'.join('File:'+t for t in names),iiprop='url|size|sha1|extmetadata',iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|DateTimeOriginal|Credit|UsageTerms',iiextmetadatalanguage='en')
    data=retrieve(p)
    saveinfo(data)
    for item in data['query']['pages']:
        if item.get('imageinfo'):print(item['pageid'],item['title'])
def fetch(q):
    n=Path('cache/'+q+'.json')
    if n.exists():return
    p=dict(list='categorymembers',cmtitle='Category:'+q,cmlimit=500)
    data=retrieve(p);n.write_text(json.dumps(data,ensure_ascii=False))
    print(now(),q,len(data['query']['categorymembers']))
    time.sleep(22)
def info_set(keys):
    ids=[k for k in keys if not Path('cache/info/'+k+'.json').is_file()]
    for start in range(0,len(ids),45):
        group=ids[start:start+45]
        p=dict(prop='imageinfo',pageids='|'.join(group),iiprop='url|size|sha1|extmetadata',iiextmetadatafilter='Artist|LicenseShortName|LicenseUrl|ImageDescription|DateTimeOriginal|Credit|UsageTerms',iiextmetadatalanguage='en')
        saveinfo(retrieve(p));print(now(),start,'/',len(ids))
        time.sleep(22)
if __name__=='__main__':
    byname(['Sagrada Famillia interior panorama.jpg','Sagrada Familia March 2015-10a.jpg','Sagrada Familia March 2015-14a.jpg','Sagrada Familia March 2015-18a.jpg'])
    time.sleep(22)
    for q in ['Portal of Hope of the #','Portal of Faith of the #','Christ Tower of the #','Virgin Tower of the #','Four evangelists towers of the #','General views of the Nativity Facade of the #','General views of the Passion Facade of the #','Ceiling of the nave of the #','Construction of the # in 2025','Construction of the # in 2021','Construction of the # in 2016','Nativity facade towers of the #','Passion facade towers of the #','Portal of Charity of the #']:
        fetch(q.replace('#',sf))
    keys=[]
    for g in ['26','N','P','I','T','W','B']:
        new=[k for k in resolve(g) if not Path('cache/info/'+k+'.json').is_file()]
        keys+=sorted(new,key=int,reverse=True)[:90]
    info_set(list(dict.fromkeys(keys)))
