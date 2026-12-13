"""Pull and verify the complete crown pass against the local Blender scene and frame plan."""
from pathlib import Path
import os,sys,subprocess as sp,json,hashlib,time,re,shutil,csv
import harvest as h
from audit_local import audit_local
name='pont'
keys=['AX13','BX13','CX13']
h.todo[name]=keys
h.machine[name]=os.environ.get("CASA_HOST_PONT","")
h.ssh[:]=['ssh','-F','secure/pontssh']
h.depth.update(keys)
def receive():
 assert shutil.disk_usage('.').free>512*1024**2,'Low disk'
 slots=h.remote(name,'ls -1 edit/').split()
 assert set(slots)==set(keys)
 h.fetch(name,'edit','edit')
 h.fetch(name,'z2880','finish/z2880',['--include=*/','--include=*.z','--include=*.json','--exclude=*'])
 status=[(key,h.inspect(name,key)) for key in keys]
 print(time.strftime('%T'),status,flush=True)
 return all(x=='ok' for _,x in status)
def proof():
 audit_local(name)
 amt=0
 if '--local' in sys.argv:
  ledger=(h.audit/'pont-proof.sha256').read_text()
 else:
  ledger=h.remote(name,'sha256sum 3d/CreuX.blend tools/?X13.json edit/?X13/* z2880/?X13/*.{z,json} render/?X13/frames.jsonl src/pontX.py src/pont-shot.sh')
 mapnames={'tools/':'farm/','z2880/':'finish/z2880/','src/pont-shot.sh':'farm/pont-shot.sh'}
 for line in ledger.splitlines():
  digest,n=line.split()
  for k,r in mapnames.items():
   if n.startswith(k):n=r+n[len(k):]
  assert h.sha(Path(n))==digest,n
  amt+=1
 assert amt==1+3+3*7+2*99+3+2,amt
 (h.audit/'pont-proof.sha256').write_text(ledger)
 print('Crown pickup verified',amt,'checksums',flush=True)
if __name__=='__main__':
 if '--local' in sys.argv:proof();sys.exit()
 for j in range(50 if '--watch' in sys.argv else 1):
  try:
   if receive():
    proof()
    break
  except (sp.SubprocessError,TimeoutError,ConnectionError) as e:
   print('Transfer pending',str(e)[:120],flush=True)
   if '--watch' not in sys.argv:raise
  if '--watch' in sys.argv:time.sleep(32)
 else:sys.exit(2)
