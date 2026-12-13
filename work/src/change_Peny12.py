"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cota": [
    [
      "(1201,34.131,-8.614,128.678,.0,.0,139.708,36.16)",
      "(1201,34.131,-8.614,128.678,1.784,-4.869,145.807,30.643)"
    ],
    [
      "(1206,35.314,-2.483,134.713,.0,.0,143.613,38.132)",
      "(1204,34.992,-4.951,132.635,1.443,-2.311,148.417,32.907),\n        (1208,35.734,.017,137.471,.718,-.544,148.572,34.073)"
    ],
    [
      "(1211,35.471,4.086,141.156,.0,.0,146.173,39.078)",
      "(1212,35.186,5.582,142.392,.0,.0,148.197,36.453)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prePeny12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
