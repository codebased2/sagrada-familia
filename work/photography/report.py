from categories import *
from collections import Counter
from math import ceil
from pathlib import Path
from PIL import ImageOps,Image
Image.MAX_IMAGE_PIXELS=200000000
fontdir='/System/Library/Fonts/Supplemental/'
def font(s,weight='Arial'):
    for name in [weight,'Arial','Arial Unicode']:
        try:return ImageFont.truetype(fontdir+name+'.ttf',s)
        except OSError:pass
    return ImageFont.load_default()
def tabulate(rows,name,columns=None):
    if not rows:return
    columns=columns or list(rows[0])
    f=Path(name);tmp=f.with_suffix('.tmp')
    with tmp.open('w',encoding='utf-8',newline='') as out:
        w=csv.DictWriter(out,columns,extrasaction='ignore')
        w.writeheader();w.writerows(rows)
    tmp.replace(f)
def make_sheet(ids,name,title='Photographic references',sub='Barcelona',source='raw',cols=4,w=385,h=300):
    if not ids:return
    gap=15; head=115; footer=44; outer=26; label=65
    W=cols*w+(cols-1)*gap+2*outer;H=head+footer+ceil(len(ids)/cols)*(h+label+gap)
    s=Image.new('RGB',(W,H),'#151a1e')
    dr=ImageDraw.Draw(s)
    def write(x,y,txt,sty,color='#e3e4e6',anchor='la',maxw=None):
        fontface=font(*sty)
        if maxw and dr.textlength(txt,font=fontface)>maxw:
            while dr.textlength(txt+'…',font=fontface)>maxw:txt=txt[:-1]
            txt+='…'
        dr.text((x,y),txt,font=fontface,fill=color,anchor=anchor)
    write(outer,18,'SAGRADA FAMÍLIA     /     BARCELONA',(15,'Arial Bold'),'#d2a96c')
    write(outer,46,title,(36,'Georgia'))
    write(W-outer,61,sub,(17,'Arial'),'#a3b2bd','ra')
    dr.line((outer,96,W-outer,96),fill='#44505b')
    for i,k in enumerate(ids):
        d=info(k)
        x=outer+(w+gap)*(i%cols); y=head+(h+label+gap)*(i//cols)
        dr.rectangle((x,y,x+w-1,y+h-1),fill='#090d11')
        p=Path(source+'/'+k+'.jpg')
        t=Path('proof/previews');t.mkdir(exist_ok=True)
        small=t/(k+'_'+str(w)+'_'+str(h)+'.jpg')
        if source=='raw' and small.exists():im=Image.open(small)
        else:
            im=Image.open(p)
            im.draft('RGB',(2*w,2*h))
            im=ImageOps.exif_transpose(im).convert('RGB')
            im.thumbnail((w,h),Image.Resampling.LANCZOS)
            if source=='raw':im.save(small,quality=93,subsampling=0)
        s.paste(im,(x+(w-im.width)//2,y+(h-im.height)//2))
        y+=h
        write(x,y+7,k,(17,'Arial Bold'),'#ffffff')
        write(x+w,y+8,f"{d['year']}    {d['width']} × {d['height']}",(15,'Arial'),'#bac5ce','ra')
        write(x,y+32,d['author'],(15,'Arial Unicode'),'#a2b3bf',maxw=w-124)
        write(x+w,y+33,d['license'],(14,'Arial'),'#d2a96c','ra')
    dr.line((outer,H-footer,W-outer,H-footer),fill='#44505b')
    write(outer,H-34,'Wikimedia Commons     /     Source pages and license links in provenance.csv     /     Numbers identify each original photograph.',(14,'Arial'),'#a4b3c0')
    s.save(name,quality=94,subsampling=0,optimize=True)
def notes():
    path=Path('cache/notes.tsv')
    return dict(r.split('\t',1) for r in path.read_text().splitlines() if '\t' in r) if path.is_file() else {}
def record(k):
    d=info(k)
    p=Path(d['local_file'])
    assert p.exists(),k
    assert d['bytes']==p.stat().st_size and d['sha1']==hashlib.sha1(p.read_bytes()).hexdigest(),k
    with Image.open(p) as im:
        exif=im.getexif()
        exif2=exif.get_ifd(34665) if 34665 in exif else {}
        d['camera']=str(exif.get(272,'')).strip()
        d['capture_datetime']=str(exif2.get(36867,'')).strip()
        d['focal_mm']=str(exif2.get(37386,''))
        d['focal35_mm']=str(exif2.get(41989,''))
        d['orientation']=str(exif.get(274,1))
        d['exif_width']=im.width
        d['exif_height']=im.height
    d['notes']=notes().get(k,d['description'][:240])
    d.pop('thumburl')
    return d
def catalog():
    rows=[record(k.stem) for k in sorted(Path('raw').glob('*.jpg'))]
    tabulate(rows,'index.csv',['id','year','title','author','source_url','license','local_file','notes'])
    tabulate(rows,'provenance.csv')
    print(len(rows),'verified', Counter(d['license'] for d in rows))
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='initial':
        make_sheet(['197452338','197452848','189431015','193098431'],'proof/00-preview.jpg','Windows & upper towers','2026   /   Web previews',source='thumb',cols=2,w=510,h=440)
    else:
        catalog()
        priority=Path('cache/priority.txt').read_text().split()
        keys=sorted([f.stem for f in Path('raw').glob('*.jpg')],key=lambda k:priority.index(k) if k in priority else 999)
        for index in range(0,len(keys),12):
            make_sheet(keys[index:index+12],f'proof/{index//12+1:02}.jpg','Construction & architecture',f'Contact sheet   /   {index//12+1:02}')
