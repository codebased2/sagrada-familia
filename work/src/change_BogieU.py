"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "farm/harvest.py": [
    [
      "FX13 FA11",
      "FX13 FA11 FB04 FT04"
    ]
  ],
  "finish/positiu.py": [
    [
      "[('FP04',1,54),('DR04',55,145)]",
      "[('FP04',1,12),('FB04',13,26),('FT04',27,40),('FP04',41,54),('DR04',55,145)]"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBogieU")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
