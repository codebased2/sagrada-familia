"""Offline check of gallery, subject positions, credits, image hashes and text search."""
import base64,hashlib,io,json,subprocess,shutil
from bs4 import BeautifulSoup
from PIL import Image
from collections import Counter
from gallery import Path,read
def check():
    ids=Path('cache/priority.txt').read_text().split()
    assert set(ids)=={d.split('\t')[0] for d in Path('cache/notes.tsv').read_text().splitlines()}
    prov=read('provenance')
    themes=read('sheet_index')
    assert len(ids)==len(set(ids))==len(prov)==len(themes)==len(read('index'))
    assert set(ids)=={d['id'] for d in prov}=={d['id'] for d in themes}=={d['id'] for d in read('index')}
    assert len({(d['sheet'],d['row'],d['column']) for d in themes})==len(themes)
    for p in set(d['sheet'] for d in themes):
        with Image.open(p) as im:im.verify()
    for d in prov:
        p=Path(d['local_file'])
        assert p.exists() and int(d['bytes'])==p.stat().st_size and hashlib.sha1(p.read_bytes()).hexdigest()==d['sha1']
        assert d['source_url'].startswith('https://') and d['license_url'].startswith('https://'),d['id']
        assert d['notes'] and d['author'] and d['year']
        if d['capture_datetime'] and not d['capture_datetime'].startswith(d['year']):print('Check year',d['id'],d['year'],d['capture_datetime'])
    soup=BeautifulSoup(Path('atlas.html').read_text(),'html.parser')
    assert len(soup.find_all('article'))==len(soup.find_all('img'))==len(prov)
    assert len(soup.find_all('section'))==len(set(d['sheet'] for d in themes))==13
    blocks=[]
    for section in soup.find_all('section'):
        block=dict(dataset=dict(group=section['data-group']),items=[])
        for a in section.find_all('article'):
            k=Path(a.select_one('.meta a')['href']).stem
            d=next(d for d in prov if d['id']==k)
            assert d['source_url']==a.select_one('.preview')['href'] and d['license_url']==a.select_one('.credit a')['href']
            with Image.open(io.BytesIO(base64.b64decode(a.img['src'].split(',')[1],validate=True))) as im:im.verify()
            block['items'].append(dict(textContent=a.get_text(),dataset={k:a['data-'+k] for k in ['title','year','rights']}))
        blocks.append(block)
    js=soup.script.string
    if shutil.which('node'):
        script=Path('cache/atlas-check.js')
        script.write_text('const data='+json.dumps(blocks)+';\n'+'''
const controls={filters:{addEventListener(){}},result:{},query:{value:''},group:{value:''},date:{value:''},rights:{value:''}}
const document={getElementById:id=>controls[id],querySelectorAll:()=>data.map(x=>({...x,querySelectorAll:()=>x.items}))}
'''+js+'''
function check(n){filter(); if(parseInt(result.textContent)!==n)throw Error('Expected '+n+' got '+result.textContent)}
check(data.flatMap(s=>s.items).length)
controls.query.value='Sagrada';filter();if(!parseInt(result.textContent))throw Error('Search failed')
controls.query.value='76779066';check(1);controls.query.value=''
for(const block of data){controls.group.value=block.dataset.group;check(block.items.length)}controls.group.value=''
const rows=data.flatMap(s=>s.items)
for(const y of new Set(rows.map(a=>a.dataset.year))){controls.date.value=y;check(rows.filter(a=>a.dataset.year===y).length)}controls.date.value=''
for(const r of new Set(rows.map(a=>a.dataset.rights))){controls.rights.value=r;check(rows.filter(a=>a.dataset.rights===r).length)}controls.rights.value=''
controls.query.value='nonexistentphrase';check(0)
console.log('Tested all subject, date and license selectors and text filtering')
''')
        subprocess.run(['node','--check',str(script)],check=True)
        subprocess.run(['node',str(script)],check=True)
    print('Sources',len(prov),'authors',len(set(d['author'] for d in prov)),'licenses',Counter(d['license'] for d in prov))
    extended=read('further_references')
    print(len(extended),'further reference listings,',sum(1 for d in extended if not d['local_file']),'online only')
if __name__=='__main__':check()
