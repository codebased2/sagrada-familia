"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "rustic": [
    [
      "    grow=(1. if detail else .693)\n    ix=max(4,min(19,round(width*13.2*grow)))\n    iz=max(3,min(9,round(h*12.4*grow)))",
      "    hero=(k=='M' and j==6 and i==2)\n    grow=4.05 if hero else 1.451 if detail else .711\n    ix=max(5,min(62 if hero else 24,round(width*13.2*grow)))\n    iz=max(4,min(25 if hero else 12,round(h*12.4*grow)))"
    ],
    [
      "min(.051,width*.157,h*.292)",
      "min(.038,width*.16,h*.156)"
    ],
    [
      "            face+=rng.uniform(-.28,.451)",
      "            face+=.176*cos(19.63*s+2.31*a)*sin(6.342*v+1.94*s+.538*sin(14.44*u+v))\n            face+=.108*cos(32.198*s+c+.714*v)*sin(11.209*v-5.08*s+.816*sin(31.*v))\n            face+=rng.uniform(-.214,.164) if hero else rng.uniform(-.132,.184)"
    ],
    [
      "rng.uniform(.0002,.0082)",
      "rng.uniform(.0006,.0051)"
    ],
    [
      "rng.uniform(.005,.022)",
      "rng.uniform(.004,.013)"
    ],
    [
      "),m);g.fc(",
      "),m,True);g.fc("
    ],
    [
      "+ix+1),m)\n",
      "+ix+1),m,True)\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMA11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
