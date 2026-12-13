"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/aspecte.py": [
    [
      "    if key=='DN08':\n        high=",
      "    if key=='DV07':\n        p[19,1]+=.358*ease(44.31,45.615,t)\n    if key=='DN08':\n        high="
    ],
    [
      "p[19,1]=.641*high",
      "p[19,1]=.999*(1.-ease(46.306,46.947,t))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLlunyDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
