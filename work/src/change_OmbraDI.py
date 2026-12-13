"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "'THE WORKSHOP BURNS'",
      "'GAUDÍ’S WORKSHOP BURNS'"
    ],
    [
      "'THE FIRST BELL TOWER'",
      "'FIRST BELL TOWER'"
    ],
    [
      "d,line,62,84,'bold',43,7",
      "d,line,62,86,'bold',48,7"
    ],
    [
      "return inscribe(a)\n@lru_cache(maxsize=12)",
      "return inscribe(a,kernel=6,level=.572,soft=.453)\n@lru_cache(maxsize=12)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preOmbraDI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
