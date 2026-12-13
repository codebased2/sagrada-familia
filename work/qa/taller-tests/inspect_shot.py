from pathlib import Path
import cv2,random, numpy as np
from PIL import Image,ImageDraw, ImageFont
cv2.setNumThreads(1)
cv2.ocl.setUseOpenCL(False)
seed=104729
rng=random.Random(seed)
movie=cv2.VideoCapture('../SilenciC.mp4')
pics=[]
while True:
    ok,pic=movie.read()
    if not ok: break
    pics.append(Image.fromarray(cv2.cvtColor(pic,cv2.COLOR_BGR2RGB)))
movie.release()
indices=sorted(rng.sample(range(len(pics)),8))
start=rng.randrange(len(pics)-12+1)
print('Seed',seed,'indices',indices,'frames',[i+527 for i in indices],'clip',start+527,start+538)
try: font=ImageFont.truetype('/System/Library/Fonts/Menlo.ttc',15)
except: font=ImageFont.load_default()
def sheet(name,seq,cols,w,crop=None,images=pics):
    im=images[seq[0]]
    if crop: im=im.crop(crop)
    h=round(w*im.height/im.width)
    out=Image.new('RGB',(cols*(w+4)+4,((len(seq)+cols-1)//cols)*(h+28)+4),'#111317')
    d=ImageDraw.Draw(out)
    for j,i in enumerate(seq):
        im=images[i]
        if crop:im=im.crop(crop)
        x=4+(j%cols)*(w+4);y=4+(j//cols)*(h+28)
        d.text((x+2,y+2),f'F{i+527:04d}    +{i/24:.3f} s',fill='#efebe2',font=font)
        out.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y+23))
    out.save(name+'.jpg',quality=96,subsampling=0)
sheet('sample',indices,2,768)
sheet('clip',range(start,start+12),3,556)
sheet('all',range(len(pics)),7,320)
stills={int(p.stem)-527:Image.open(p) for p in Path('../../render/FocC').glob('*.jpg')}
print({k:p.size for k,p in stills.items()})
def track(x,y,index=12):
    g=[cv2.cvtColor(np.array(im),cv2.COLOR_RGB2GRAY) for im in pics]
    sequence={index:np.array([x,y],np.float32)}
    for sign in (-1,1):
        for j in range(index+sign,len(g) if sign>0 else -1,sign):
            nxt,state,err=cv2.calcOpticalFlowPyrLK(g[j-sign],g[j],sequence[j-sign].reshape(1,1,2),None,winSize=(25,25),maxLevel=3)
            sequence[j]=nxt.reshape(2)
    return sequence
frag=track(599,370)
arch=track(335,278)
tool=track(480,359,26)
def crops(tr,offsets):
    return {i:im.crop(tuple(map(round, np.array(offsets)+np.tile(tr[i],2)))) for i,im in enumerate(pics)}
fragments=crops(frag,(-65,-160,185,80))
pillars=crops(arch,(-145,-66,128,70))
compasses=crops(tool,(-85,-65,330,180))
sheet('lighting',range(19,31),4,395,images=fragments)
sheet('arches',[0,7,12,19,26,30],2,500,images=pillars)
sheet('compass',[26,32,37,41,44,48],2,515,crop=(230,190,768,432))
sheet('fragment',[12,26,41],3,432,images={k:stills[k].crop((x,y,x+288,y+330)) for k,x,y in [(12,706,212),(26,626,150),(41,551,34)]})
sheet('framing',[0,6,7,37,41,46],2,650)
for i in [19,20,21,22,23,24,25,26,27,29,34]:
    fragim=np.array(fragments[i])
    print(527+i,np.round(fragim[110:150,85:115,:].mean()),np.round(fragim[110:148,144:163,:].mean()))
