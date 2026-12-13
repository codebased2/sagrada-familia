from categories import *
keys=set(Path('cache/priority.txt').read_text().split())
def display(*groups,limit=8):
    for q in groups:
        if q.endswith('.json'):seq=[x['pageid'] for x in json.loads(Path('cache/'+q).read_text())['query']['categorymembers'] if x['ns']==6]
        else:seq=resolve(q)
        print(q)
        ds=[info(k) for k in seq if str(k) not in keys and Path('cache/info/'+str(k)+'.json').exists()]
        candidates=[d for d in ds if ok(d) and d['year']>='2010' and min(d['width'],d['height'])>=1400]
        for d in sorted(candidates,key=lambda d:(d['license']=='CC0',d['year'],d['license'].startswith('CC BY '),min(d['width'],d['height'])),reverse=True)[:limit]:
            print(d['id'],d['year'],d['license'],round(d['bytes']/1e6,1),d['width'],d['height'],d['title'][:48])
if __name__=='__main__':display(*sys.argv[1:],limit=12)
