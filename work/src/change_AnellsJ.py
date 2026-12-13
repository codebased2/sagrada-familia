"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/taulaJ.py": [
    [
      "from paisatgeH",
      "from paisatgeJ"
    ]
  ],
  "audio/paisatgeJ.py": [
    [
      "1257.,11.17",
      "1256.35,11.17"
    ],
    [
      "1266.,20.21",
      "1265.45,20.21"
    ],
    [
      "-31.415,-.298",
      "-28.617,-.298"
    ],
    [
      "-30.411,.286",
      "-26.901,.286"
    ],
    [
      "-28.785,-.219",
      "-24.83,-.219"
    ],
    [
      "-29.382,.142",
      "-26.137,.142"
    ],
    [
      "weight(-98.493,-30.134",
      "weight(-98.493,-27.763"
    ],
    [
      "6.57,-32.68",
      "6.57,-31.384"
    ]
  ],
  "finish/dates.py": [
    [
      "(1259,2025),(1260,2026)",
      "(1258,2025),(1258.65,2026)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAnellsJ")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
