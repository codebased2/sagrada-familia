"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/empotrar.py": [
    [
      "reach=.698",
      "reach=.915"
    ],
    [
      "('chest',.218,.087),('throat',.297,.116),('neck',.318,.118),('head',.379,.132)",
      "('chest',.299,.122),('throat',.415,.181),('neck',.455,.189),('head',.551,.226)"
    ],
    [
      "(.317+.026",
      "(.417+.028"
    ],
    [
      "(.116-.019",
      "(.165-.023"
    ],
    [
      ".54+.022",
      " .413+.025"
    ],
    [
      "output/'cpush.npz'",
      "output/'cpushD.npz'"
    ],
    [
      "root/'guests/empeny.npz'",
      "root/'guests/empotrar.npz'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prebascular")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
