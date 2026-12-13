"""Register the drawings and street photo in the neighbourhood history society article.
For survey reference, no image enters the film or delivery."""
import re,subprocess,html
from pathlib import Path
root=Path('qa/poblet')
s=(root/'font.html').read_text()
urls=re.findall(r'<a [^>]*?href="(https://blogger\.googleusercontent\.com/[^"]+?)"',s[:s.index("Gener 2026 vista")])
urls=list(dict.fromkeys(html.unescape(x) for x in urls))
with (root/'font.txt').open('w') as o:
 for i,u in enumerate(urls):
    print(i,u.split('/')[-1],flush=True)
    print(i,u,file=o)
    if i>=4:
        subprocess.run(['curl','-fsSL','--connect-timeout','10','--max-time','22',u,'-o',str(root/('font%d.jpg'%i))])

