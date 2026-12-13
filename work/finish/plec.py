from foneria import *
from PIL import ImageDraw
d=root.parent/'outputs/Type'
def fit(im,w,h):
    return im.resize((w,h),Image.Resampling.LANCZOS)
def proof(single=False):
    w=1360
    h=367
    keys=os.environ.get('PROOFS','ABCD')
    b=Image.new('RGB',(w,len(keys)*h+21),'#131313')
    for i,(ch,(fam,sub,*_)) in enumerate((ch,options[ch]) for ch in keys):
        y=i*h+23
        dr=ImageDraw.Draw(b)
        dr.text((22,y-1),ch,fill='#e6bb76',font=glyphs('Helvetica Neue',24))
        dr.text((62,y-1),fam+('   /   '+sub if sub!=fam else ''),fill='#faf7f2',font=glyphs('Helvetica',24))
        y+=41
        im=Image.open(d/(ch+'-title.jpg')).crop((0,185,1920,895))
        b.paste(fit(im,820,303),(21,y))
        im=Image.open(d/(ch+'-tower.jpg')).crop((0,0,812,497))
        b.paste(fit(im,496,303),(845,y))
    b.save(d/('Type'+os.environ.get('NUMBER','')+'.jpg'),quality=96,subsampling=0)
proof()
for ch in os.environ.get('PROOFS','ABCD'):
    dest=Image.new('RGB',(1920,1084),'#131313')
    for i,name in enumerate(['stone','tower','pond','title']):
        dest.paste(fit(Image.open(d/f'{ch}-{name}.jpg'),958,539),((i%2)*962,(i//2)*543))
    dest.save(d/f'{ch}.jpg',quality=96,subsampling=0)

