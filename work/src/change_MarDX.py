"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/aspecte.py": [
    [
      "    if key=='DH14':\n        p[14,1]=.91",
      "    if key=='DX13':\n        # Let Tibidabo keep its silhouette while the camera turns out to sea.\n        # Carry the same marine layer over both sides of the world boundary.\n        sea=ease(48.,91.,n)*(1.-ease(166.,194.,n))\n        p[19,1]=.13+.822*sea\n        p[19,2]=.932*sea\n        p[8,3]=.176-.063*sea\n        p[14,3]=.405*sea\n    if key=='DH14':\n        p[14,1]=.91"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preMarDX")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
