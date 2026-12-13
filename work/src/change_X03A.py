"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "roll": [
    [
      "from contextlib import contextmanager",
      "from contextlib import contextmanager\nfrom concurrent.futures import ThreadPoolExecutor"
    ],
    [
      " for a in range(first,last+1,batch):",
      " with ThreadPoolExecutor(max_workers=1,thread_name_prefix='dailies') as encoder:\n  pending=None\n  return schedule(encoder,scene,seq,first,last,spp,batch,folder,path,master,conf)\ndef schedule(encoder,scene,seq,first,last,spp,batch,folder,path,master,conf):\n pending=None\n for a in range(first,last+1,batch):"
    ],
    [
      "  if sha(master)!=conf['sha256']",
      "  if pending and (pending.done() or shutil.disk_usage('.').free/2**30<6.95):pending.result()\n  if sha(master)!=conf['sha256']"
    ],
    [
      "  encode(folder,a,b,stem)\n report('FINISHED'",
      "  # Keep exactly one previous packet in flight while the next scene loads.\n  if pending:pending.result()\n  pending=encoder.submit(encode,folder,a,b,stem)\n if pending:pending.result()\n report('FINISHED'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preX03A")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
