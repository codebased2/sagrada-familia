from extras import *
terms=['Barcelona "Sagrada Família" incategory:CC-Zero','"Sagrada Família" incategory:CC-Zero deepcat:"Nativity Facade of the Sagrada Família"','"Sagrada" "Barcelona" incategory:"CC-Zero" intitle:Barcelona','"Nativity" "Barcelona" incategory:CC-Zero','"Sagrada Familia" Barcelona incategory:"PD-self"','"Eixample" Barcelona incategory:CC-Zero','"Sagrada Familia" Barcelona incategory:"CC-PD-Mark"']
desired={}
for i,q in enumerate(terms):
    path=Path(f'cache/exact_{i}.json')
    if not path.exists():
        c=retrieve(dict(list='search',srnamespace=6,srsearch=q,srlimit=250,srprop=''))
        path.write_text(json.dumps(c,ensure_ascii=False))
        time.sleep(25)
    rows=json.loads(path.read_text())['query']['search']
    print(now(),i,len(rows))
    for row in rows:
        k=str(row['pageid']);title=row['title'][5:]
        if not title.lower().endswith(('.jpg','.jpeg')) or not re.search('Sagrada|Barcelona|bracelona|Gaud[ií]|Nativity|Eixample|Carrer|Catalunya|edifici|casa|esgl[eé]sia',title,re.I) or re.search('MET |Col[oò]nia G|Fuster|Barça|Dal[ií]|Park G|Güell|Val[eè]ncia|andorra|futbol|Palau|Estadi|Montju[iï]c|Catalana|Platja|centenari|Marathon',title,re.I):continue
        if k not in desired and not Path('cache/info/'+k+'.json').exists():desired[k]=title;print(k,title)
info_set(list(desired)[:160])
