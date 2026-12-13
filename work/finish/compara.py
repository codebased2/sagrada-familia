"""Render-to-render comparison without the film's finishing treatment."""
import subprocess, pathlib, json, shutil, numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageCms
root=pathlib.Path(__file__).resolve().parents[1]
out=root.parent/'outputs'/'Preview'/'Cycles'
mac=out/'M3Max_1393_28.png'
if not mac.is_file():shutil.copyfile(root/'render/Metal14/0003.png',mac)
nv=out/'RTX5090_1393_56.png'
assert all(i.stat().st_size>48111000 for i in (mac,nv))
x,y=[cv2.imread(str(i),cv2.IMREAD_UNCHANGED) for i in (mac,nv)]
assert x.shape==y.shape==(2160,3840,3) and x.dtype==y.dtype==np.uint16
diff=np.abs(x.astype(np.float32)-y)/257
print('absolute error (8 bit equivalent) per channel',np.mean(diff,axis=(0,1)),'p50/90/99',np.percentile(diff,[50,90,99]),'psnr',cv2.PSNR(x,y,65535))
srgb=ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()
def ref(a):return Image.fromarray(cv2.cvtColor(np.rint(a/257).astype('uint8'),cv2.COLOR_BGR2RGB))
def text(draw,point,caption,size,color):
    face=ImageFont.truetype('/System/Library/Fonts/HelveticaNeue.ttc',size)
    draw.text(point,caption,font=face,fill=color,anchor='lm')
def panel(name,plates,labels):
    w,h=plates[0].size
    page=Image.new('RGB',(2*w+10,h+94),'#141617')
    d=ImageDraw.Draw(page)
    for j,(p,(s,z)) in enumerate(zip(plates,labels)):
        a=j*(w+10)
        page.paste(p,(a,94)); text(d,(a+26,30),s,28,'#f9f8f3');text(d,(a+26,67),z,22,'#c9b48b')
    page.save(out/(name+'.jpg'),quality=98,subsampling=0,icc_profile=srgb)
figures=['Apple M3 Max','NVIDIA RTX 5090']
full=[ref(p) for p in [x,y]]
for i,p in enumerate(full):
    p.save(out/('North.jpg' if i==0 else 'South.jpg'),quality=99,subsampling=0,icc_profile=srgb)
labels=list(zip(figures,['Cycles   /   Metal   ·   28 samples max','Cycles   /   OptiX   ·   56 samples max']))
panel('Sunrise',[p.resize((1280,720),Image.Resampling.LANCZOS) for p in full],labels)
panel('Belfries',[p.crop((1534,731,2406,1597)) for p in full],labels)
panel('Eixample',[p.crop((339,1090,1211,1814)) for p in full],labels)

