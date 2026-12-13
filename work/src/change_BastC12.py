"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bastida_alta": [
    [
      "STEP=2.074",
      "STEP=2.024"
    ],
    [
      "h=.592 if top else STEP",
      "h=.113 if top else STEP"
    ],
    [
      "else [0.,.496]",
      "else [0.,.079]"
    ],
    [
      "g.rod(p(c,-.124,.061),p(d,-.124,h-.071),.028,zinc,6)",
      "if not top:g.rod(p(c,-.124,.061),p(d,-.124,h-.071),.028,zinc,6)"
    ],
    [
      "red if i%7==2 else zinc",
      "red if (13*i+17*j)%11==3 else (rail if (5*i+j*3)%13<7 else zinc)"
    ],
    [
      "if i%7==4:",
      "if (i+j)%7==4:"
    ],
    [
      "if not top and (j<14 or i%5!=1):",
      "if not top and (j<14 or i%5!=1) and (i*17+23*j)%29>0:"
    ],
    [
      "elif top:\n                    g.rod(p(a,-.017,.322),p(b,-.017,.323),.019,red,7)",
      "elif top and i%5 in (2,3):\n                    g.rod(p(a,-.017,.088),p(b,-.017,.088),.019,red,7)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBastC12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
