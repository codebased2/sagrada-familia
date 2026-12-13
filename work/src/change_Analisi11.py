"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "trespunts": [
    [
      "for i in range(6):",
      "for i in [-13.211,-12.889,-12.5,-12.0,-11.5,-11,-10,-9,-8,-7,-6,7,10,11,11.11,12]:"
    ],
    [
      "np.linspace(-.16,.16,12)",
      "np.linspace(-.27,.27,51)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAnalisi11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
