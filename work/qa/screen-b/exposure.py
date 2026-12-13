from pathlib import Path
from PIL import Image, ImageStat
for p in sorted(Path('work/render/EarlyH').glob('02[56]*.jpg')):
 i=Image.open(p).convert('L')
 print(p.stem,*[round(ImageStat.Stat(i.crop(c)).mean[0],1) for c in [(14,32,222,176),(282,194,497,357),(12,283,231,378),(0,0,*i.size)]])
