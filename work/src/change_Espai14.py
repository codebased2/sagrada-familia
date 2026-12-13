"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "eixample": [
    [
      ".236,.193 if j%3 else .309,.021,'dad1bc'",
      ".235,.129 if j%3 else .214,.017,'cfc5af'"
    ],
    [
      ".241,.246,.034,'c6bdaa'",
      ".239,.149,.024,'c0b59d'"
    ]
  ],
  "visita": [
    [
      "u=rng.uniform(.216,.667)",
      "u=rng.uniform(.163,.664)"
    ],
    [
      "h=rng.uniform(.089,.247)",
      "h=rng.uniform(.166,.318)"
    ],
    [
      "rng.uniform(2.63,3.56)",
      "rng.uniform(2.93,3.91)"
    ],
    [
      "angle,.611,.637",
      "angle,.728,.749"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preEspai14")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
