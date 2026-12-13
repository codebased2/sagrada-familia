"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "def finials(c,code,k):",
      "def finials(c,code,k):\n    from mitra import finial\n    return finial(c,code,k)\ndef initial_finial(c,code,k):"
    ]
  ],
  "mitra": [
    [
      "    fac=data[1]",
      "    fac=data[1]"
    ],
    [
      "            d=-.36-.167*z+rng.uniform(-.003,.003)",
      "            d=-.389-.032*z+rng.uniform(-.005,.005)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAD05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
