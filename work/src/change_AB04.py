"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nadal": [
    [
      "NaixementAA",
      "NaixementAB"
    ],
    [
      "(396,1,-49,23,5.832,'ffdbb6',1.22,.324),",
      "(396,1,-56,20,6.032,'ffddb6',1.21,.283),"
    ]
  ],
  "machina": [
    [
      "macro=True,flatten=False,seed=3371",
      "macro=i==0,flatten=False,seed=3371"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
