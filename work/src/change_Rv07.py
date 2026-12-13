"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "revers": [
    [
      "1.571,13,.441",
      "1.571,14,.441"
    ],
    [
      ".423,25,.454",
      ".423,26,.454"
    ],
    [
      ".533,9,.641",
      ".533,10,.641"
    ]
  ],
  "portal": [
    [
      "    # Piers and solid spandrels",
      "    reverse=code=='N' and c.frame>=571\n    if reverse:\n        from revers import rear\n        rear(g0(22.),m,n,d)\n    # Piers and solid spandrels"
    ],
    [
      "if i>7:g.box",
      "if i>7 and not reverse:g.box"
    ],
    [
      "    g.box((0,5.058,15.172),(23.048,2.441,.823),n)\n    for j in range(13):",
      "    if not reverse:g.box((0,5.058,15.172),(23.048,2.441,.823),n)\n    else:\n        for sign in (-1.,1.):g.box((sign*8.282,5.058,15.172),(6.484,2.441,.823),n)\n    for j in range(0 if reverse else 13):"
    ]
  ],
  "pati": [
    [
      "def shelter(cat):",
      "def shelter(cat,start=698):"
    ],
    [
      "'Antic cobert del presbiteri',cat,698,797",
      "'Antic cobert del presbiteri',cat,start,797"
    ]
  ],
  "entramat": [
    [
      "    # Partial workshop",
      "    from pati import shelter\n    shelter(cat,569)\n    from coberts import nau\n    # Partial workshop"
    ],
    [
      "        shed(cat,x,-36.842,9.471,34.643-3.192*(i%2),6.62,576,704,.018,True)",
      "        nau(cat,x,-36.842,9.471,33.286-3.192*(i%2),6.62,576,704,.018)"
    ]
  ],
  "altures": [
    [
      "    # Formal sheds,",
      "    from coberts import nau\n    # Formal sheds,"
    ],
    [
      "        shed(cat,7.217+i*9.588,-36.842,9.471,34.643-3.192*(i%2),6.62,699,723-[0,7,12][i],.018,True)",
      "        nau(cat,7.217+i*9.588,-36.842,9.471,33.286-3.192*(i%2),6.62,699,723-[0,7,12][i],.018)"
    ]
  ],
  "yard": [
    [
      "    if a<527 and b>269:",
      "    if (a<527 or (a>=570 and w>9.)) and b>269:"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preRv07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
