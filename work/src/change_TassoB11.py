"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "'Leon.npz' if k=='K'",
      "'LeonG.npz' if k=='K'"
    ],
    [
      "planes(o,'Leon')",
      "planes(o,'LeonG')"
    ]
  ],
  "cingos": [
    [
      "            g.sphere(pin,(.047,.058,.062),dark,9,7)",
      "            g.sphere(pin,(.054,.062,.072),dark,9,7)\n            tag=R@X\n            up=(pts[1]-pin).normalized()\n            tag=up.cross(tag).normalized()\n            g.pipe([pin+up*(.102+.104*cos(t))+tag*.063*sin(t) for t in circle(13)],.022,dark,6,True)\n            for i in range(6):\n                q=pin+up*(.246+i*.019)\n                g.rod(q,q+up*.016,.033 if i<5 else .041,brown,7)\n            g.pipe([pin+up*.313+tag*.036,pin+up*.537+tag*.061,pin+up*.648+tag*.087],.013,ochre,6)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTassoB11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
