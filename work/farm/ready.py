"""Emit a minimal asset ledger with byte counts, then wait on remote for rsync completion."""
from pathlib import Path
import hashlib,sys,json
if sys.argv[1]=='check':
    import os,time
    scene=sys.argv[2]
    sizes=json.loads(Path('tools/'+scene+'.check').read_bytes())
    for i in range(1080):
        outstanding=[k for k,size in sizes.items() if not Path(k).exists() or Path(k).stat().st_size!=size]
        if not outstanding:print('Verified sizes of',len(sizes),'dependencies for',scene,flush=True);break
        if i%8==0:print('Receiving',len(outstanding),'including',outstanding[0],flush=True)
        time.sleep(5)
    else:sys.exit(2)
else:
    for scene in sys.argv[1:]:
        items=['3d/'+scene+'.blend']+Path('farm/'+scene+'.txt').read_text().splitlines()
        sizes={k:Path(k).stat().st_size for k in items}
        Path('farm/'+scene+'.check').write_text(json.dumps(sizes))

