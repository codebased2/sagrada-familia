"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "if era=='late' and (r>145 or year>=1978) or year>=1978:",
      "if year>=1978 or 'today' in args:"
    ]
  ],
  "heretat": [
    [
      "if era=='late' or year>=1951:return n",
      "if (era=='late' and 'today' in args) or year>=1951:return n"
    ]
  ],
  "teixit": [
    [
      "if era=='late' and r>521:continue",
      "if era=='late' and r>1500:continue"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preTR08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
