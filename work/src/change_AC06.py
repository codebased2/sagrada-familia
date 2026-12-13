"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "rebre": [
    [
      "RebreU",
      "RebreAA"
    ]
  ],
  "andami": [
    [
      "start=417 if k==0 and j==4 else la-2",
      "start=416 if k==0 and j==4 else la-2"
    ],
    [
      "if k==0 and j==4:a=416",
      "if k==0 and j==4:a=418"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC06")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
