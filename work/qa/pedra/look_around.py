from request_files import *
def cands():
 candidates={}
 for j in (0,1,2,3,4,5):
  for k,row in enumerate(csv.reader(open(f'meta/cat{j}.csv'))):
   if (j==0 and k in range(1,21)) or (j==1 and k in (1,6,11,14)) or (j==2 and k in [1,2,3,4,11,12,13]) or (j==3 and k in range(0,11)) or (j in [4,5] and k in range(0,4)):
    n=f'G{j}-{k:02d}';candidates[n]=row[-1]
 return candidates
if __name__=='__main__':
 candidates=cands()
 for n,title in [('sfgp-lg','Sf gp.jpg'),*candidates.items()]:
  u=geturl(title,3840 if n=='sfgp-lg' else 250).replace('upload.wikimedia','thumb.wikimedia')
  b=getf(u,f'previews/{n}.jpg')
  if not b:continue
  time.sleep(2.1)
