"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "orde": [
    [
      "(16.357,11.619,2.03)",
      "(16.357,11.957,2.03)"
    ]
  ],
  "oratori": [
    [
      "baldachin()\nif 'talla'",
      "if 'tot' in args:\n    from orde import altar\n    altar()\nelse:baldachin()\nif 'talla'"
    ],
    [
      "(.11,15.1,7.242),48.5",
      "(.11,15.1,5.7),39.3"
    ],
    [
      "(.76,13.432,2.343),(.03,30.18,5.148),43.4",
      "(.46,3.742,1.715),(.03,15.18,4.458),26.4"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOR09C")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
