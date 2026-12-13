"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nascut": [
    [
      "from rosari import portals,work_access",
      "from rosari import work_access\nfrom roser import portals"
    ]
  ],
  "portview": [
    [
      "campaniles('N',269)",
      "from pedres import llevant\nllevant()\ncampaniles('N',269)"
    ],
    [
      "finish('PortN'",
      "finish('PortQ'"
    ],
    [
      "(393,(82",
      "(392,(59,23,9),(38,19,10),31),(393,(82"
    ]
  ],
  "barcelona": [
    [
      "(1925,477),(1930,514),(1933,526)",
      "(1925,477),(1928,503),(1930,514),(1934,526)"
    ]
  ],
  "nadal": [
    [
      "parc(1933)",
      "from pedres import llevant\nllevant()\nparc(1934)"
    ],
    [
      "1910 — 1933",
      "1910 — 1934"
    ],
    [
      "finish('Naixement'",
      "finish('NaixementQ'"
    ],
    [
      "(396,1,-28,29,5.474,'ffdbb6',1.063,.379)",
      "(396,1,-49,23,5.832,'ffdbb6',1.22,.324)"
    ],
    [
      "(397,1,-28,34,5.718,'ffe7c0',1.05,.329)",
      "(397,1,-41,31,5.718,'ffe7c0',1.05,.329)"
    ]
  ],
  "parvis": [
    [
      "if year<1934 else 'early'",
      "if year<=1934 else 'early'"
    ],
    [
      "2190 if year>1933 else",
      "2190 if year>1934 else"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preQ04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
