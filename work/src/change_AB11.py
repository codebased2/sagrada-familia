"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "yard": [
    [
      "    lines.location=(L,0,H*.69)",
      "    lines.location=(L,0,H*.69)\n    if tag=='Horse gin':\n        from gir import quay\n        return quay(cat,axis,lines,x,y,z,L,H,a,b)"
    ],
    [
      "    anim(axis,'rotation_euler',keys,index=2)",
      "    if tag!='Horse gin':anim(axis,'rotation_euler',keys,index=2)"
    ]
  ],
  "parvis": [
    [
      "12.47,270,324,-i",
      "12.47,270,334 if i>0 else 328,-i"
    ]
  ],
  "nadal": [
    [
      "NaixementAB",
      "NaixementAC"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAB11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
