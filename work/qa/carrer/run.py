from pathlib import Path
import json, hashlib, random,cv2
seed=int(Path('seed').read_text())+1
r=random.Random(seed)
which,offset=r.randrange(2),r.randrange(10)
d=Path('../../edit/I03')
f=sorted(d.glob('*.mp4'))[which]
info=json.loads(f.with_suffix('.json').read_text())
assert hashlib.sha256(f.read_bytes()).hexdigest()==info['sha256']
video=cv2.VideoCapture(str(f))
frames=[]
folder=Path("run")
folder.mkdir(exist_ok=True)
for i in range(21):
 ok,img=video.read()
 assert ok
 if i<offset or i>=offset+12:continue
 frame=info['start']+i
 frames.append(frame)
 cv2.imwrite(str(folder/f'{frame}.jpg'),cv2.resize(img,(960,540),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,95])
 if i in [offset,offset+5,offset+11]:
  cv2.imwrite(str(folder/f'{frame}-sky.png'),img[600:1280,1120:2620])
  cv2.imwrite(str(folder/f'{frame}-detail.png'),img[1100:1880,1660:2780])
 if i in [offset,offset+7,offset+8,offset+11]:
  cv2.imwrite(str(folder/f'{frame}-right.png'),img[1030:1445,2760:3840])
  cv2.imwrite(str(folder/f'{frame}-derrick.png'),img[:825,1150:2290])
  cv2.imwrite(str(folder/f'{frame}-edge.png'),img[1550:2150,2850:3840])
video.release()
print(info,frames)
Path('run.json').write_text(json.dumps(dict(seed=seed,which=which+1,offset=offset,frames=frames,source=str(f),info=info),indent=2))
