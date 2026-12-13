"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cota": [
    [
      "    closing(first,last)",
      "    closing(first,last)\n    from bastida_alta import scaffold\n    scaffold(first,last)"
    ]
  ],
  "ajust": [
    [
      "(1175,1.759,-5.997,143.764,7.621)",
      "(1173.0,-11.469,-20.963,140.892,7.492),(1175,-7.759,-5.997,143.764,7.621)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePL12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
