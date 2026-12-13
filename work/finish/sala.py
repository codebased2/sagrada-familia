"""Portable screening copy. Film stills are sampled by presentation time from the approved rolls."""
from pathlib import Path
from guio import root,timeline
from vol import extended
from vitrina import extract
import html,json,hashlib,sys,shutil,subprocess as sp
from datetime import timedelta
out=root.parent/'outputs'
di=root/'finish'/'Llevant'
shots=extended()
stills=out/'Stills'
art=out/'Screen'
for p in [art,stills]:p.mkdir(exist_ok=True)
for name in ['Cinzel.ttf','Cinzel-OFL.txt']:shutil.copyfile(root/'type'/name,art/name)
scenes=[
 ('DP01',37,'The first stone','1882','A rough limestone block hangs between two ropes just above a bed of mortar.'),
 ('DA03',116,'Beyond the city','1893','The apse rises at the edge of the fields, with the new streets of the Eixample visible beyond.'),
 ('DT05',149,'One tower','1925','The first pinnacle stands above a grid of timber scaffolds.'),
 ('DG06',51,'The workshop','1936','Broken fragments of a plaster model rest on a charred drawing.'),
 ('DV07',221,'Across the block','1976','The towers of the Passion façade rise above the close-set streets.'),
 ('DN08',193,'Closing the vaults','2000s','A view upward through the scaffolding as the central nave takes shape.'),
 ('DD09',135,'The nave opens','2010','Visitors and pews below the golden baldachin, framed by blue and amber light.'),
 ('DM10',105,'Coloured light','2014','Sunlight passes through amber, red and green stained glass.'),
 ('DS11',249,'A star over Barcelona','2021','The newly lit star above the tower of Mary against the evening sky.'),
 ('DW12',34,'A last adjustment','2024','Two harnessed workers guide an enormous suspended stone panel.'),
 ('DE13',91,'The celebration','2026','Fireworks at the basilica seen across the water in Plaça de Gaudí.'),
 ('DH14',233,'A vision of completion','Epilogue','An imagined completed basilica above the Eixample in the first blue light.')]
def tc(n):
    t=n//24
    return '%02d:%02d'%(t//60,t%60)
def sha(f):
    with f.open('rb') as src:return hashlib.file_digest(src,'sha256').hexdigest()
def frames():
    manifest=art/'frames.json'
    ledger=json.loads(manifest.read_text()) if manifest.is_file() else {}
    for k,n,title,year,alt in scenes:
        src=di/(k+'.mp4')
        f=stills/(k+'_'+str(n).zfill(3)+'.jpg');proxy=art/(k+'.jpg')
        digest=sha(src)
        local=shots[k]['start']+n-1
        if ledger.get(k,{}).get('source')==digest and f.exists() and proxy.exists() and ledger[k]['frame']==local:continue
        print(k,title,n,local,flush=True)
        extract(src,n,f)
        extract(src,n,proxy,1920 if k=='DH14' else 816)
        ledger[k]=dict(title=title,year=year,frame=local,source=digest,sha256=sha(f),path='Stills/'+f.name)
        manifest.write_text(json.dumps(ledger,ensure_ascii=False,indent=2))
def htmlpage():
    menu=[]
    for k,tag,text in [('DP01','1882','The stone'),('DR04','1893','Nativity'),('DG06','1936','The fire'),('DV07','1954','Passion'),('DN08','1978','The nave'),('DS11','2016','The towers'),('DE13','2026','The light'),('DH14','Epilogue','A vision')]:
        head=shots[k]['start']
        menu.append(f'<button data-seek="{head}" aria-label="{tag} · {text}, {tc(head)}"><span>{tag}</span><b>{text}</b></button>')
    views=[]
    for k,n,title,year,alt in scenes:
        target=f'Stills/{k}_{n:03}.jpg'
        frame=shots[k]['start']+n-1
        views.append(f'<figure><a href="{target}" target="_blank" aria-label="Open 4K still · {title}"><img src="Screen/{k}.jpg" loading="lazy" width="816" height="459" alt="{alt}"></a><figcaption><span>{year}</span><em>{title}</em><button data-seek="{frame}" aria-label="Play from {tc(frame)}">{tc(frame)} ↗</button></figcaption></figure>')
    template=(root/'finish/sala.html').read_text()
    (out/'Casa_de_Llum.html').write_text(template.replace('{{CHAPTERS}}',''.join(menu)).replace('{{GALLERY}}',''.join(views)))
if __name__=='__main__':
    if 'stills' in sys.argv:frames()
    if 'page' in sys.argv:htmlpage()
