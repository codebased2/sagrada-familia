"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "parvis": [
    [
      "avenues(era,year>1933)",
      "avenues(era,year>1934)"
    ],
    [
      "if year<1934:fields(",
      "if year<=1934:fields("
    ]
  ],
  "nadal": [
    [
      "finish('NaixementQ'",
      "finish('NaixementQS' if 'void' in args else 'NaixementQ'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preS041")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
