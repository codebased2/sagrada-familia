"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vespra": [
    [
      "    guest('kana',(-13.541,-31.371,.003),-1.968,1.637,963,'6a6571',310,.92,7.628)",
      "    from performance import play\n    play(PEOPLE,(-13.327,-31.072,.003),-1.886,'travessa',1.646,929,1020,929,88)\n    play(PEOPLE,(-14.893,-22.193,.003),-.421,'reposa',1.619,929,1019,933,79)"
    ],
    [
      "('woman-in-sweater',-19.603",
      "('man-in-denim-jacket',-19.603"
    ],
    [
      "('chinese-woman-in-casual-clothes',-16.826",
      "('woman-in-winter-coat',-16.826"
    ]
  ],
  "claror": [
    [
      "-13.541-(f-963)*.04586,-31.371+(f-963)*.01904",
      "-13.327-(f-963)*.03481,-31.072+(f-963)*.01137"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preWP10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
