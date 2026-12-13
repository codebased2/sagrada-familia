from PIL import Image, ImageDraw, ImageFont
import cv2, random, pathlib as p
from pathlib import Path
seed=598719
rng=random.Random(seed)
out=Path("qa/crypt-screening")
for name,start,end in [('PeoW',71,116),('MargesS',186,269)]:
    s=sorted(rng.sample(range(start,end+1),6))
    mid=(start+end)//2
    seqs=[rng.randint(start,mid-8),rng.randint(mid+1,end-8)]
    print(name,seed,"random stills",s,"two sequences",[(k,k+8) for k in seqs])
    frames={}
    if Path('qa/'+name+'.mp4').is_file():
        cap=cv2.VideoCapture('qa/'+name+'.mp4')
        for k in range(start,end+1):
            ok,bgr=cap.read()
            if not ok:break
            frames[k]=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB))
        cap.release()
        print('mp4',len(frames))
    else:
        for k in range(start,end+1):
            file=Path('render/'+name+'/'+f'{k:04}.jpg')
            if file.is_file():
                frames[k]=Image.open(file).convert('RGB')
        print('jpg',len(frames))
    def sheet(ids,tag,nc,w):
        h=w*9//16
        total=Image.new('RGB',(nc*w,((len(ids)+nc-1)//nc)*(h+17)),(20,20,20))
        pen=ImageDraw.Draw(total)
        for i,num in enumerate(ids):
            if num not in frames: continue
            frame=frames[num]
            x,y=i%nc*w,i//nc*(h+17)
            total.paste(frame.resize((w,h),Image.Resampling.LANCZOS),(x,y))
            pen.text((x+5,y+h+2),str(num),fill=(255,255,255),font=ImageFont.load_default(13))
        total.save(out/f'{name}-{tag}.jpg',quality=97,subsampling=0)
    sheet(s,'random',2,672)
    for j,k in enumerate(seqs):
        sheet(range(k,k+9),f'seq{j+1}',3,560)
    for k in range(start,end+1,24):
        sheet(range(k,min(end+1,k+24)),f'all{k}',4,352)
