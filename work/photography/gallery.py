"""Create a standalone, local visual index from the credited review thumbnails."""
from base64 import b64encode
from pathlib import Path
from html import escape
import csv
from collections import defaultdict

def read(stem):return list(csv.DictReader(Path(stem+'.csv').open()))
def preview(k):
    p=Path('proof/previews')/(k+'_385_300.jpg')
    return 'data:image/jpeg;base64,'+b64encode(p.read_bytes()).decode('ascii')
def link(href,text):
    return '<a href="'+escape(href,quote=True)+'">'+escape(text)+'</a>'
def filtered_license(v):
    if v.startswith('CC BY-SA'):return 'CC BY-SA'
    if v.startswith('CC BY '):return 'CC BY'
    return v
def select(id,all_label,options):
    return '<select id="'+id+'" aria-label="'+all_label+'"><option value="">'+all_label+'</option>'+''.join('<option>'+escape(t)+'</option>' for t in options)+'</select>'
def build():
    meta={d['id']:d for d in read('provenance')}
    groups=defaultdict(list)
    for d in read('sheet_index'):groups[' '.join(d['topic'].split())].append(meta[d['id']])
    total=sum(map(len,groups.values()))
    assert total==len(meta)
    years=sorted({d['year'] for d in meta.values()})
    out=['''<!doctype html><html lang="en"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sagrada Família · Photographic references</title>
<style>
*{box-sizing:border-box}html{background:#14191d;color:#e9e9e3;font:15px/1.5 system-ui,sans-serif}body{margin:0 auto;max-width:1660px;padding:1.4rem clamp(1rem,3.2vw,3.75rem)}header{display:flex;align-items:flex-end;gap:3rem;justify-content:space-between;margin:1rem 0 2rem}h1,h2{font:400 clamp(32px,5vw,74px)/1.1 Georgia,serif;margin:0}h2{font-size:clamp(23px,2.3vw,36px);margin:2.6rem 0 1.2rem}header p{max-width:45ch;margin:0;color:#bbc3c5}small,.eyebrow{color:#e0b77d;font-size:.78rem;text-transform:uppercase;letter-spacing:.11em}.eyebrow{margin-bottom:.7rem}form{background:#14191df5;padding:1rem 0;display:flex;align-items:center;gap:.6rem;flex-wrap:wrap;border-block:1px solid #3a464d;position:sticky;top:0;z-index:1}input,select,button{min-height:40px;padding:8px 11px;font-size:.93rem;background:#222b31;color:#e5e9e9;border:1px solid #46515a;border-radius:4px;max-width:100%}input{flex:auto;min-width:180px}button{cursor:pointer}button:hover{background:#384750}output{font-size:.92rem;margin-left:auto;color:#c8d0d2;white-space:nowrap}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(295px,100%),1fr));gap:1.55rem clamp(12px,1.8vw,24px)}article{max-width:464px;display:flex;flex-direction:column;min-width:0}article img{height:100%;width:100%;display:block;object-fit:contain}article p{margin:.4rem 0 1rem;font-size:.97rem;line-height:1.42}.preview{width:100%;aspect-ratio:1.32;background:#0b0e11;display:block;overflow:hidden}.meta,.credit{display:flex;justify-content:space-between;gap:.65rem;font-size:.84rem;color:#b4c0c8}.meta{margin-top:.65rem;font-variant-numeric:tabular-nums}.meta strong{color:#f0eae1;font-weight:600}.credit{margin-top:auto;border-bottom:1px solid #3a464d;padding-bottom:.6rem}.credit a{display:inline-block;white-space:nowrap}a{color:#e8c28d;text-decoration-color:#8d7758;text-underline-offset:.2em}a:hover{color:#ffdbac}a:focus-visible,input:focus-visible,button:focus-visible,select:focus-visible{outline:3px solid #fbcb8f;outline-offset:2px}footer{margin:3rem 0;color:#afbbc0;max-width:88ch}section[hidden],article[hidden]{display:none!important}@media(max-width:820px){header{display:block}header p{margin-top:1rem}form{position:static}.grid{grid-template-columns:repeat(auto-fit,minmax(min(245px,100%),1fr))}}@media print{form{display:none}html{background:white;color:black}article{break-inside:avoid}a,.meta strong,.credit,small,header p{color:#343a3d}.grid{grid-template-columns:repeat(3,1fr)}}
</style>
<body id="top"><header><div><p class="eyebrow">Barcelona &nbsp;·&nbsp; Photographic references</p><h1>Sagrada Família</h1></div>''']
    out.append(f'<p>Explore {total} photographs from {years[0]} to {years[-1]}. Select a photograph to open its Wikimedia Commons record. Its number links to the local original when the archive is present.</p></header>')
    out.append('<form id="filters"><input id="query" type="search" placeholder="Find a detail, photographer or image number" aria-label="Search photographs">'+select('group','All subjects',groups)+select('date','All years',years)+select('rights','All licenses',['Public domain','CC0','CC BY','CC BY-SA'])+'<button type="reset">Reset</button><output id="result" aria-live="polite">'+str(total)+' photographs</output></form>')
    for i,(title,items) in enumerate(groups.items(),1):
        out.append(f'<section data-group="{escape(title)}"><h2><small>{i:02}</small>&emsp;{escape(title)}</h2><div class="grid">')
        for d in items:
            k=d['id']
            out.append(f'<article data-year="{d["year"]}" data-rights="{filtered_license(d["license"])}" data-title="{escape(d["title"],quote=True)}">')
            out.append(f'<a class="preview" href="{escape(d["source_url"],quote=True)}" title="{escape(d["title"],quote=True)}"><img loading="lazy" src="{preview(k)}" alt="{escape(d["title"],quote=True)}"></a>')
            out.append(f'<div class="meta"><strong>{d["year"]}&emsp;{link(d["local_file"],k)}</strong><span>{d["width"]} × {d["height"]}</span></div><p>{escape(d["notes"])}</p>')
            out.append(f'<div class="credit"><span>{escape(d["author"])}</span>{link(d["license_url"],d["license"])}</div></article>')
        out.append('</div></section>')
    out.append(r'''<footer><p>Photographs remain the work of their credited creators. The previews are reduced for inspection. Follow the individual source and license links for the terms that apply to each original.</p><a href="#top">Back to top</a></footer>
<script>
const form = document.getElementById('filters'), result = document.getElementById('result')
const plain = x => x.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'')
const blocks = Array.from(document.querySelectorAll('section'), s => [s,Array.from(s.querySelectorAll('article'), a => [a, plain(a.textContent+' '+a.dataset.title+' '+s.dataset.group)])])
function filter(){
 const val = name => document.getElementById(name).value
 const words = plain(val('query')).trim().split(/\s+/)
 const g=val('group'), y=val('date'), r=val('rights')
 let count=0
 for(const [s,rows] of blocks){
  let hits=0
  for(const [a,haystack] of rows){
   const visible=(!g||s.dataset.group===g)&&(!y||a.dataset.year===y)&&(!r||a.dataset.rights===r)&&words.every(w=>haystack.includes(w))
   a.hidden=!visible
   if(visible)hits++
  }
  s.hidden=!hits
  count+=hits
 }
 result.textContent=count===1?'1 photograph':count+' photographs'
}
form.addEventListener('submit',e=>e.preventDefault())
form.addEventListener('input',filter)
form.addEventListener('reset',()=>setTimeout(filter,0))
</script></body></html>''')
    Path('atlas.html').write_text(''.join(out),encoding='utf-8')
    print('atlas.html',len(groups),total,Path('atlas.html').stat().st_size)
if __name__=='__main__':build()
