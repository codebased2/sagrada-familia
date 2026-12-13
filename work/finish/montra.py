"""Extract display proofs with the final grade and typography. Uses existing negatives."""
from positiu import *
from pathlib import Path
lab=Lab()
q=root/'qa/projeccio_F'
for n in map(int,sys.argv[1:]):
 key='DX13'
 src=frame(key,n)
 im=rgb8(lab.print(key,n,src))
 resize(im,1080).save(q/f'view{n}.jpg',quality=96,subsampling=0)
 print(n,depth_source(key,n),flush=True)
