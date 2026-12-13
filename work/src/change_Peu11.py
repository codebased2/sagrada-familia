"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "manto": [
    [
      "(133.545,.51),(133.568,.074)]],.086",
      "(133.511,.51),(133.468,.121)]],.082"
    ],
    [
      "133.442,133.618,.248,metal,24,.206",
      "133.376,133.481,.261,metal,24,.223"
    ],
    [
      "133.618,133.674,.102,metal,24,.078",
      "133.481,133.654,.103,metal,24,.016"
    ],
    [
      "133.603,133.638,.022",
      "133.452,133.516,.022"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePeu11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
