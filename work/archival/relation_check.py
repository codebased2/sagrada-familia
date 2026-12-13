"""Candidate similar image pairs for manual provenance checking."""
from review_grid import *
import numpy as np
from scipy.fft import dctn
from itertools import combinations
def perceptual_hash(file):
 with Image.open(file) as im:
  im.draft('L',(96,96))
  small=ImageOps.exif_transpose(im).convert('L').resize((40,40),Image.Resampling.LANCZOS)
 arr=np.array(small,dtype=float)
 d=dctn(arr,type=2,norm='ortho')[:8,:8].reshape(-1)[1:]
 return int.from_bytes(np.packbits(d>np.median(d)).tobytes(),'big')
def pairs():
 entries=commons()+mdc()+chronolist()
 hashes={r['id']:perceptual_hash(r['local_file']) for r in entries if r['local_file']}
 lookup={r['id']:r for r in entries}
 d=sorted([((hashes[a]^hashes[b]).bit_count(),a,b) for a,b in combinations(hashes,2)])
 for score,a,b in d:
  if score>8:break
  print(score,a,b,lookup[a]['year'],lookup[b]['year'],lookup[a]['title'][:30],lookup[b]['title'][:30])
if __name__=='__main__':pairs()
