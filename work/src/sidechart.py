from PIL import Image, ImageDraw
import numpy as np
target=Image.new('RGB',(1300,600),(240,240,240))
for i,n in enumerate(['horse-cart','man-in-waistcoat','man-pulling-a-rope','construction-worker-character']):
 a=np.load('cast/mesh/'+n+'.npz')['v']; v=a/np.ptp(a[:,2]); x=a[:,1];z=a[:,2]
 scale=(250 if i==0 else 240)
 xoff=[262,635,859,1176][i]
 d=ImageDraw.Draw(target)
 for x1,z1 in zip(x,z):
  d.point((xoff+x1*scale,515-z1*scale),fill=(42,46,58))
 for val in np.arange(0,2.1,.2):
  d.line((xoff-82,515-val*scale,xoff+82,515-val*scale),(160,150,160))
  d.text((xoff-105,510-val*scale),'%.1f'%val, fill='#a65c3e')
 for j in range(-9 if i==0 else -3,10 if i==0 else 4):
  d.line((xoff+j*scale/10,515,xoff+j*scale/10,35),(175,186,165))
  if not j%2:d.text((xoff+j*scale/10-8,518),'%.1f'%(j/10),fill='black')
 d.text((xoff-52,551),n,fill='black')
target.save('qa/measure.png')
