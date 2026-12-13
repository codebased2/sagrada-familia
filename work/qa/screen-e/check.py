import subprocess
from sample import *
from pathlib import Path
def loadpages(roi,frange):
 x,y,w,h=roi
 crops=[]
 for file in sorted(Path('../../edit/K01').glob('????-????.mp4')):
  start,last=map(int,file.stem.split('-'))
  if last<min(frange) or start>max(frange):continue
  for k,img in enumerate(source(str(file),w,h,f'crop={w}:{h}:{x}:{y}'),start):
   if k in frange:crops.append((k,img))
 return crops
if __name__=='__main__':
 sheet(loadpages((2430,1460,590,384),range(49,61)),3,(590,384),'gap.jpg')
 sheet(loadpages((1930,1420,512,416),range(50,65)),3,(512,416),'splash.jpg')
