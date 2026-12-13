"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "farm/harvest.py": [
    [
      "EN08 FN08 FL08 FC05'.split()",
      "EN08 FN08 FL08 FC05 FP04'.split()"
    ],
    [
      "in range(57 if",
      "in range(66 if"
    ]
  ],
  "finish/positiu.py": [
    [
      "    if k=='DG06':return",
      "    if k=='DR04':return [('FP04',1,54),('DR04',55,145)]\n    if k=='DT05':return [('DT05',1,33),('FQ05',34,96),('DT05',97,105),('FJ05',106,140),('DT05',141,173),('FC05',174,207),('DT05',208,218)]\n    if k=='DG06':return"
    ],
    [
      "    if k=='DN08' and 123",
      "    if k in ('DR04','DT05'):\n        segment=next(s[0] for s in tracks(k) if s[1]<=n<=s[2])\n        return segment if segment!=k else None\n    if k=='DN08' and 123"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prepassosAlt")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
