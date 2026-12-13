from extras import *
def relevant():
    for name in ('Hope','Faith','Charity'):
        q='Portal of '+name+' of the '+sf
        p=Path('cache/'+q+'.json')
        for d in json.loads(p.read_text())['query']['categorymembers']:
            if d['ns']==14:yield d['title'][9:]
if __name__=='__main__':
    keys=[]
    for q in relevant():
        fetch(q)
        for d in json.loads(Path('cache/'+q+'.json').read_text())['query']['categorymembers']:
            if d['ns']==6 and d['title'].lower().endswith(('.jpg','.jpeg')):keys.append(str(d['pageid']))
    keys=list(dict.fromkeys(keys))
    info_set(keys)
    for k in keys:
        d=info(k)
        if d and d['license'] in ('CC0','Public domain'):print(k,d['year'],d['license'],d['title'])
    print(now(),len(keys),'done')
