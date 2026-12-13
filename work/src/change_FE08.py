"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevadores": [
    [
      "60.,787,844,clay,[",
      "60.,785,844,clay,["
    ],
    [
      "(787,1.196,62.76,38.479,-.871)",
      "(785,5.487,63.326,31.52,-.923),(787,1.196,62.76,38.479,-.871)"
    ],
    [
      "[(787,822,-1)",
      "[(785,822,-1)"
    ]
  ],
  "barcelona": [
    [
      "(1999,785),(2010,844)",
      "(1998,781),(1999,783),(2001,785),(2004,814),(2010,844)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preFE08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
