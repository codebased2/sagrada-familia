"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "'bold',48,7,paper",
      "'bold',61,6,paper,stroke=1"
    ],
    [
      "return inscribe(a,kernel=4,level=.89,soft=.7)",
      "return inscribe(a,kernel=4,level=.968,soft=.797)"
    ],
    [
      "'GAUDÍ TAKES OVER'",
      "'ANTONI GAUDÍ TAKES OVER'"
    ],
    [
      "(28.99,30.432,.255,'FIRST BELL TOWER')",
      "(28.986,30.664,.229,'FIRST BELL TOWER')"
    ],
    [
      " (92.746,99.231,.766,",
      " (73.972,77.833,.541,'THE STAR OF MARY'),\n (80.233,82.828,.441,'THE EVANGELISTS'),\n (92.746,99.231,.766,"
    ],
    [
      "opacity*=1.-ease(73.674,74.353,t)",
      "opacity*=1.-ease(77.023,77.971,t)"
    ],
    [
      "burn=.241",
      "burn=.282"
    ]
  ],
  "finish/dates.py": [
    [
      "(476,1925),(488,1925),(493,1926),(499,1927),(503,1928),(514,1930),(526,1934)",
      "(476,1925),(492,1925),(496,1926),(499,1927),(503,1928),(512,1930),(522,1934),(526,1934)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preretolN")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
