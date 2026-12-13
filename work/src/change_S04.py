"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "parvis": [
    [
      "    # Rope platforms climbing",
      "    if code=='N' and not modern:\n        from andami import timber_floor\n        return timber_floor(k,cat)\n    # Rope platforms climbing"
    ],
    [
      "            t=min(b,t)",
      "            t=min(b,t,392) if i==4 else min(b,t)"
    ]
  ],
  "rostres": [
    [
      "'cseat':4",
      "'cseat':0"
    ]
  ],
  "llevant": [
    [
      "    for x,y in [(38.141,-16.185),(37.391,-18.459),(38.117,-13.739),(38.014,-8.776)]:",
      "    for x,y in []:  # the knots are now part of the uprights in andami"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preS04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
