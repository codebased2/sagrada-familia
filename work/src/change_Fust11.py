"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "viatge": [
    [
      "    play(cat,off(p,a,2.449,.151,.041),a-1.392,'vduck',1.764,1029,1051,1031,15.)\n    play(cat,off(p,a,-2.687,.216,.041),a+1.176,'whammer',1.633,1029,1051,1029.648,19.261)",
      "    from maromes import contact\n    contact(p,a)"
    ]
  ],
  "manto": [
    [
      "def de_deu(first,last,hook):\n    crown",
      "def de_deu(first,last,hook):\n    if first<1089:\n        from maromes import shaft\n        shaft(first,last)\n    crown"
    ],
    [
      "showAt=1080+band+int(k==2)",
      "showAt=1080+((band+2*k)%3)+int(k==2)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFust11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
