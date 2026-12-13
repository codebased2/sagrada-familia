"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cingos": [
    [
      "foot=V((p.x,p.y,p.z+.017))",
      "basepin=V((p.x,p.y,p.z+.017))"
    ],
    [
      "pts.extend([grip.lerp(foot,.13),grip.lerp(foot,.47)+R@V((-.063*s,-.031,.0)),foot])",
      "pts.extend([grip.lerp(basepin,.13),grip.lerp(basepin,.47)+R@V((-.063*s,-.031,.0)),basepin])"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBase11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
