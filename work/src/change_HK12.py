"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "muntatge": [
    [
      "            core(k,j,z,r,begin,until,x,y)",
      "            if k=='X' and j==11 and first==1162:until=1201\n            if k=='X' and j==12 and first==1162:begin=1201\n            core(k,j,z,r,begin,until,x,y)"
    ]
  ],
  "creu": [
    [
      "end=2.249 if k in ('foot','apex') else 2.137",
      "end=2.249"
    ]
  ],
  "elevador": [
    [
      "g.rod(a,b-YY*2*k*b.y*k",
      "g.rod(a,b-YY*2*b.y"
    ],
    [
      "g.rod(b,b-YY*2*b.y,.056,blue)",
      "if k>0:g.rod(b,b-YY*2*b.y,.056,blue)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preHK12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
