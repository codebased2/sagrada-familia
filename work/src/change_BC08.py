"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "naus": [
    [
      "    canopy(t,True)",
      "    if 'basic' in args:canopy(t,True)\n    else:\n        from claraboia import stages\n        stages(t)"
    ],
    [
      "    if 'shell' not in args:",
      "    if 'stud' in args:\n        from bastidors import pilars\n        pilars(CONSTRUCTION)\n    elif 'shell' not in args:"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBC08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
