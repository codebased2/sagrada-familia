"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevadores": [
    [
      "paint,knots,loads,heavy=False,install=3):",
      "paint,knots,loads,heavy=False,install=3,climb=None):"
    ],
    [
      "heavy=heavy,load=False,install=install)",
      "heavy=heavy,load=False,install=install,climb=climb)"
    ],
    [
      "[(785,822,-1),(824,844,1)],True,4)",
      "[(785,822,-1),(824,844,1)],True,4,climb=[(785,52.313),(787,63.195),(790,76.72),(792,81.832),(844,81.832)])"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRI08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
