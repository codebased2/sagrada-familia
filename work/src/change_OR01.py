"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "claraboia": [
    [
      "(Y<14.871)&(X>25.888)",
      "(y>=-15.417)&(X>14.335)&~around"
    ]
  ],
  "deambulatori": [
    [
      "15.64,10.791",
      "18.648,10.791"
    ],
    [
      "21.416*s,18.527,10.477",
      "23.985*s,22.593,10.477"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOR01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
