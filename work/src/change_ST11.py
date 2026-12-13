"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "    selection=ORDER if not flags else flags",
      "    selection=ORDER if not flags else flags\n    hook=None"
    ],
    [
      "                    hero(g,pt,p,az,k,j,i,first,last)",
      "                    hook=hero(g,pt,p,az,k,j,i,first,last)"
    ],
    [
      "def drum_face(",
      "    return hook\ndef drum_face("
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preST11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
