"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "passarelles": [
    [
      "fly('005','004',793,808,817",
      "fly('005','004',785,808,817"
    ],
    [
      "  (796,-13.416",
      "  (787,1.196,62.76,38.479,-.871),(790,-9.824,55.441,51.148,-.721),(793,-16.298,40.263,61.491,-.457),\n  (796,-13.416"
    ],
    [
      "save('PasseresQ',809)",
      "save('PasseresR',809)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBressol08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
