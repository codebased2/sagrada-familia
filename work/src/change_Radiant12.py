"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/prelight.py": [
    [
      "hdr=cv2.imread(str(src),-1)",
      "import OpenEXR\n    hdr=OpenEXR.File(str(src)).channels()['RGB'].pixels"
    ],
    [
      "rgb=hdr[:,:,::-1].reshape(-1,3)",
      "rgb=hdr.reshape(-1,3)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRadiant12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
