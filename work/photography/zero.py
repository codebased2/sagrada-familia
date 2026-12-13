from extras import *
for tag in ['"Sagrada Família" incategory:CC-Zero','"Sagrada Familia" hastemplate:cc-zero','Sagrada Familia haswbstatement:P275=Q6938433']:
    p=Path('cache/'+tag.replace(':','_')+'.json')
    if not p.exists():
        query=retrieve(dict(list='search',srnamespace=6,srsearch=tag,srlimit=300,srprop=''))
        p.write_text(json.dumps(query,ensure_ascii=False))
    rows=json.loads(p.read_text())['query']['search']
    print(tag,len(rows))
    if len(rows)>5:
        ids=[str(c['pageid']) for c in rows if c['title'].lower().endswith(('.jpg','.jpeg')) and not re.search(r'Málaga|Brasil|Catedral de La Plata|Església de la Sagrada Família|Gravat|Parroquia|Catholic Church|Salvador|church of|Church of the|Iglesia de la|Capella|Parròquia|Sevilla|Saragossa|Guatemala|Colombia',c['title'])]
        for c in rows:
            if str(c['pageid']) in ids:print(c['pageid'],c['title'])
        time.sleep(18);info_set(ids[:115]);break
    time.sleep(20)
