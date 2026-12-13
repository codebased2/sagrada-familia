from request_files import *
u=geturl('Sf gp.jpg')
for i in range(4):
 try:
  b=getf(u,'sources/Sf_gp.jpg',maxb=103000000,timeout=160)
  if b:break
 except RuntimeError as e:
  sec=int(str(e).split()[-1])
  if i==3:break
  wait=max(sec+1,65*(i+1));print('throttled, wait',wait,flush=True);time.sleep(wait)
