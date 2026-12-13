"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "jerusalem": [
    [
      "(774,.262*power),(787,.679*power),(801,.33*power),(826,.176*power),(836,.481*power)",
      "(774,.562*power),(787,2.862*power),(801,1.227*power),(816,1.307*power),(826,.957*power),(836,.716*power)"
    ]
  ],
  "naus": [
    [
      "(779,.771),(789,1.051),(801,.712),(811,.481),(825,.784)",
      "(779,.793),(789,1.028),(801,.686),(811,.534),(825,.792)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prell08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
