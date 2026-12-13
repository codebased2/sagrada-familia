"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bastir": [
    [
      "    source=Random('replà'",
      "    if era=='early' and str(key)=='1140701DF3814A':return 652,669\n    source=Random('replà'"
    ],
    [
      "        rng=Random(str(key)+' bastida')",
      "        here=self.era=='early' and str(key)=='1140701DF3814A'\n        rng=Random(str(key)+' bastida')"
    ],
    [
      "                    g.panel([(0,0,-.81),(length,0,-.81)",
      "                    finish=signed_floor(phase,count,n) if here else 0\n                    bot=finish*dz if finish>0 else -.81\n                    g.panel([(0,0,bot),(length,0,bot)"
    ],
    [
      "                        for k in range(floors):",
      "                        for k in range(finish,floors):"
    ]
  ],
  "barcelona": [
    [
      "        g=bs[a];ele=level(x,y);",
      "        detailed=modernise and era=='early' and idx=='1140701DF3814A'\n        g=Geo() if detailed else bs[a];ele=level(x,y);"
    ],
    [
      "        if len(g.f)>82000:",
      "        if detailed:\n            from bastir import glazing\n            glazing(cat,g,ele,h,n,r,idx,era,ar)\n            continue\n        if len(g.f)>82000:"
    ]
  ],
  "barris": [
    [
      "fr(1972-.77*(i%2))",
      "650-i if i<4 else fr(1972-.77*(i%2))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMallorca01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
