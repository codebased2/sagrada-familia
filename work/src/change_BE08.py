"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "encofrats": [
    [
      "            for dx in [0.,.636]:",
      "            for dx in ([0.] if t>0 else [.636]):"
    ],
    [
      "            for j in range(7):\n                x=sign*",
      "            for j in (range(7) if t>0 else []):\n                x=sign*"
    ],
    [
      "        if sign<0:",
      "            for k in [-1.,1.]:\n                h=(sign*(6.854 if t>0 else 7.494),k*7.511,51.157)\n                g.rod(h,(sign*9.712,k*7.524,49.916),.111,zinc,7)\n                g.rod(h,(sign*9.712,k*7.524,51.931),.111,green,7)\n                g.rod(h,(sign*7.491,k*10.073,49.803),.124,orange,7)\n        if sign<0:"
    ]
  ],
  "naus": [
    [
      "        pilars(CONSTRUCTION)",
      "        pilars(CONSTRUCTION)\n        from encofrats import vaults\n        vaults(CONSTRUCTION)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBE08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
