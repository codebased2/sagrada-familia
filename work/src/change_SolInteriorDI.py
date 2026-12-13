"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/aspecte.py": [
    [
      "    if key=='DS11':\n        p[19,1]",
      "    if key=='DN08':\n        high=1.-ease(46.016,46.997,t)\n        p[19,1]=.641*high\n        p[19,2]=.681*high\n        p[7,:3]=mix(p[7,:3],[.291,.383,.557],high)\n        p[8,:3]=mix(p[8,:3],[.741,.72,.728],high)\n        p[10,:3]=mix(p[10,:3],[.69,.696,.716],high)\n        p[10,3]=.191-.074*high\n        p[11]=mix(p[11],[-.016,1.054,.143,1.021],high)\n        p[17]=mix(p[17],[.13,-.008,.001,.003],high)\n    if key=='DS11':\n        p[19,1]"
    ]
  ],
  "finish/dates.py": [
    [
      "[(704,1978),(728,1986)",
      "[(704,1978),(711,1978),(731,1986)"
    ]
  ],
  "finish/temps.py": [
    [
      " (56.119,60.781,.693,'CONSECRATION'),",
      " (46.413,49.426,.464,'CENTRAL NAVE'),\n (56.119,60.781,.693,'THE INTERIOR IS COMPLETE'),"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSolInteriorDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
