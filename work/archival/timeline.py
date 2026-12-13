"""Read the visual-evidence guide once and include it with the offline viewer."""
from html import escape
from pathlib import Path
import re
THUMBS=[
('W109758727','The excavation'),
('W109758732','The apse begins'),
('W39093579','The open district'),
('W3560968','The school'),
('W123595297','The timber bridge'),
('MBCSALVANY9643','The first crown'),
('W50743801','The entire block'),
('W68075684','Two workers'),
('W102265986','Nativity side, 1965'),
('ICGC1970-1977','September 1975'),
('ICGC1983-1989','The two parks'),
('W50213912','The Charity portal'),
('W1426126','Glass and scaffold'),
('ICGC2010','October 2010'),
(None,None)]
def make(records,images):
 ids={r['id'] for r in records}
 def rich(line):
  out=[];last=0
  for m in re.finditer(r'\[([^]]+)\]\(([^)]+)\)',line):
   out.append(escape(line[last:m.start()]))
   title,link=m.groups()
   e=escape(title)
   if link.startswith('gallery.html#item/'):
    key=link.split('/')[-1]
    assert key in ids
    out.append('<a href="#item/'+key+'" data-record="'+key+'">'+e+'</a>')
   elif link.startswith('gallery.html#aerial/'):
    assert re.fullmatch(r'gallery\.html#aerial/\d{4}/\d{4}',link)
    out.append('<a href="'+escape(link.removeprefix('gallery.html'))+'">'+e+'</a>')
   elif link=='map-controls.csv':
    out.append('<button class="controls-csv">'+e+'</button>')
   else:
    assert link.startswith('https://')
    out.append('<a target="_blank" rel="noopener noreferrer" href="'+escape(link)+'">'+e+' <span aria-hidden="true">↗</span></a>')
   last=m.end()
  out.append(escape(line[last:]))
  return ''.join(out)
 text=Path('visual-evidence.md').read_text()
 guide=text.split('\n## ',1)
 lines=guide[0].splitlines()
 rows=[line.strip('|').split(' | ',1) for line in lines if line.startswith('| ')][2:]
 assert len(rows)==len(THUMBS)
 result=[]
 for (date,para),(key,cap) in zip(rows,THUMBS):
  shot=''
  if key:
   assert key in images,key
   shot='<button class="age-photo" data-record="'+key+'"><img alt="" loading="lazy"><span>'+escape(cap)+'</span></button>'
  else:
   shot='<a class="chron-link" target="_blank" rel="noopener noreferrer" href="https://sagradafamilia.org/en/history-of-the-temple">Official history ↗</a>'
  result.append('<article class="age"><h3>'+escape(date.strip())+'</h3><p>'+rich(para.strip())+'</p>'+shot+'</article>')
 for chapter in guide[1].split('\n## '):
  headline,body=chapter.split('\n',1)
  result.append('<article class="after"><h3>'+escape(headline.strip())+'</h3><div>')
  for line in body.splitlines():
   if not line.strip():continue
   result.append('<p>'+rich(line.removeprefix('* '))+'</p>')
  result.append('</div></article>')
 return '\n'.join(result)
