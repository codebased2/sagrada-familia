"""Compare the treatment of the distant coastline over the 2026 lift."""
from positiu import *
from guio import root
dst=root/'qa'/'projeccio_F'
import sys
lab=Lab()
# Use only negatives already received from the GPU farm.
target='DX13'
def coast(p,k,n,**opts):
 pair=design(p,k,n,**opts)
 if candidate==1:
  p[19,1]=.956;p[19,2]=.94
  p[8,3]=.113;p[14,3]=.42
 elif candidate==2:
  p[19,1]=.84;p[19,2]=.792
  p[8,3]=.129;p[14,3]=.31
  p[10,:3]=[.72,.736,.764]
  p[14,1]=.29
  p[7,:3]*=[1.021,1.04,.967]
  p[11,1]=1.091
 return pair
for n in [int(a) for a in sys.argv[1:]]:
 actual=next(k for k,a,b in tracks(target) if a<=n<=b)
 if not any(int(f.stem.split('-')[0])<=n<=int(f.stem.split('-')[1]) for f in (root/'edit'/actual).glob('????-????.mp4')):actual=target
 src=frame(actual,n) if actual!='DX13' or (n<61 or n>174) else None
 if src is None:
  m,j,size=index([('DX13',n,n)],n,n)[n]
  rgb=sp.check_output(ff+['-threads','4','-i',str(m),'-filter_threads','4','-vf',f"select='eq(n,{j})',scale=3840:2160:in_color_matrix=bt709:flags={fflags},format=rgb48le",'-frames:v','1','-f','rawvideo','pipe:1'])
  src=np.frombuffer(rgb,np.uint16).reshape(2160,3840,3)
 for candidate in range(3):
  p,z=plate(target,n,actual)
  sky=coast(p,target,n)
  lab.letters.set(p,target,n);image=rgb8(lab.m.expose(p,z,sky,src))
  image.save(dst/('c%d_%d.jpg'%(candidate,n)),quality=94,subsampling=0)
  resize(image,744).save(dst/('t%d_%d.jpg'%(candidate,n)),quality=94,subsampling=0)
 print(n,actual,flush=True)
