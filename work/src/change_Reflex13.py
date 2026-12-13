"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bengala": [
    [
      "pwr*a*(.968",
      "pwr*(.076 if k<2 else .057)*a*(.968"
    ],
    [
      "'ffc762' if k%2 else 'ffbe4c'",
      "'ffce6f' if k%2 else 'ffbc38'"
    ],
    [
      "17.263,PART",
      "12.646,PART"
    ],
    [
      "1.261,241",
      "1.396,241"
    ],
    [
      "2.91,-214",
      "3.524,-214"
    ],
    [
      ".916,.898,.863",
      ".967,.846,.726"
    ],
    [
      "91216.*hot",
      "148161.*hot"
    ],
    [
      "248121.*exp",
      "382161.*exp"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preReflex13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
