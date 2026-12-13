"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "q=np.load(BASE/'geometry'/'models'/'marbre'/(k+'.npz'))",
      "q=np.load(BASE/'geometry'/'models'/'marbre'/('Leon.npz' if k=='K' else k+'.npz'))"
    ],
    [
      "w*=1.903",
      "w*=1.063"
    ],
    [
      "    if first>1141:return\n    fly=o.copy();",
      "    if first>1141:return\n    from calci import planes\n    planes(o,'Leon')\n    fly=o.copy();"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRostre11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
