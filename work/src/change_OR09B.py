"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "canonada": [
    [
      "hi=8.796-2.963*(abs(u+.193)/1.176)**.98",
      "hi=8.796-3.917*(abs(u+.246)/1.246)**.786"
    ],
    [
      "if u<-.193:hi=8.796-2.153*(abs(u+.193)/.838)**1.231",
      "if u<-.246:hi=8.796-2.567*(abs(u+.246)/.754)**1.028"
    ],
    [
      "dx=1.484*u*s",
      "dx=1.484*u*s"
    ],
    [
      "8.729-1.766*abs(u-.349)**1.111",
      "7.198-1.147*abs(u-.347)**1.111"
    ],
    [
      "8.471-1.296*abs(d)",
      "8.682-1.693*abs(d)**1.264"
    ],
    [
      "dx=s*(.753+.706*d)",
      "dx=s*(.831+.717*d)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOR09B")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
