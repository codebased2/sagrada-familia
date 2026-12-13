"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nascut": [
    [
      "    seat(c,frame,base,ang)",
      "    seat(c,frame,base,ang)\n    from entretaula import embrasure\n    embrasure(c,frame,base,ang)"
    ]
  ],
  "nadal": [
    [
      "NaixementAN",
      "NaixementAO"
    ],
    [
      "speedramp()\nfinish",
      "speedramp()\nfrom esgrafiat import apply as incise\nincise(sc)\nfinish"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAO04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
