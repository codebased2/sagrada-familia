"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevadores": [
    [
      "81.832,60.,796,844,clay,[",
      "81.832,60.,787,844,clay,[\n        # The jib is already connected when the arch opens onto the sky.\n        # Start in the northern yard and slew into the transept with the bucket.\n        (787,1.196,62.76,38.479,-.871),(790,-9.824,55.441,51.148,-.721),\n        (793,-16.298,40.263,61.491,-.457),"
    ],
    [
      "[(796,822,-1)",
      "[(787,822,-1)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMD08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
