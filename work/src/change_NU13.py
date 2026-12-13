"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "creu": [
    [
      "(HALF-(HALF-DIA)/sqrt(3.))",
      "(HALF-(HALF-DIA)*sqrt(2./3.))"
    ],
    [
      "normalized()*(HALF-DIA) )",
      "normalized()*((HALF-DIA)*sqrt(2.)) )"
    ],
    [
      "        center=(A+B+C)*DIA",
      "        center=(A+B+C)*DIA"
    ],
    [
      "g.rod(at(RADIUS-.075,HALF-.073,a),at(RADIUS-.075,HALF-.073,b),.107,nickel,9)",
      "g.rod(at(RADIUS-.123,HALF-.079,a),at(RADIUS-.123,HALF-.079,b),.082,nickel,9)\n            g.rod(at(RADIUS-.018,HALF-.005,a),at(RADIUS-.018,HALF-.005,b),.03,tiles[3],7)"
    ],
    [
      "        n=B;",
      "        n=B"
    ],
    [
      "q=pt(u,1.,.068)",
      "q=pt(u,.947,.211)"
    ],
    [
      "        for j in range(9):\n                t0=j/9;t1=(j+1)/9",
      "        for j in range(9):\n                t0=j*.10465;t1=(j+1)*.10465"
    ],
    [
      "e=(.119 if up else .421)",
      "e=(.119 if up else .421)"
    ],
    [
      "                    g.panel([t,r,center],glass[1]);g.rod(t,r,.024,nickel,8)",
      "                    g.panel([t,r,center],glass[1]);g.rod(t,r,.017,nickel,8)\n                    g.panel([v-A*.103 for v in (t,r,center)],haze)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preNU13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
