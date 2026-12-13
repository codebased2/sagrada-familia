"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "        p=[(x0+sk,b),(x1-sk,b),(y1-sk,t),(y0+sk,t)]",
      "        if detail or (k=='M' and 4<=j<=10 and 1<=i<=5):\n            from rustic import chipped\n            if chipped(g,pt,x0,x1,y0,y1,b,t,m,d,depth,sk,dz,radial(k,lo)[2],k,j,i,detail):return\n        p=[(x0+sk,b),(x1-sk,b),(y1-sk,t),(y0+sk,t)]"
    ],
    [
      ".418,.0133",
      ".418,.0133"
    ],
    [
      ".418,.0133,.668,.482,.00274",
      ".562,.0197,.718,.423,.00327"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRO11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
