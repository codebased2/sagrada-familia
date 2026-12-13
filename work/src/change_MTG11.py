"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/medina.py": [
    [
      "m.line([(x*1.02,y+.048,z+.16,r*.214) for x,y,z,r in pts[1:]],.013,True,n=10)",
      ""
    ],
    [
      "m.line([(x*1.039,y+.093,z+.119,r*.542) for x,y,z,r in lock[1:]],.026,True,n=26)",
      "m.line([(x*1.032,y+.046,z+.075,r*.449) for x,y,z,r in lock[1:]],.019,n=24)"
    ],
    [
      "m.line([(x*.917,y+.026,z+.182,r*.349) for x,y,z,r in lock[1:]],.024,True,n=21)",
      ""
    ],
    [
      "(.076*s,2.16,2.954,.055),(.173*s,2.13,3.031,.09),(.284*s,2.109,3.059,.041)",
      "(.076*s,2.16,2.954,.039),(.173*s,2.13,3.031,.064),(.284*s,2.109,3.059,.024)"
    ],
    [
      "(.293,.317,.221),.042",
      "(.258,.289,.188),.039"
    ],
    [
      "(.443*s,1.282,3.604),(.194,.159,.151)",
      "(.443*s,1.318,3.604),(.181,.165,.151)"
    ],
    [
      "(.441*s,1.437,3.62),(.058,.093,.077)",
      "(.441*s,1.479,3.62),(.055,.087,.072)"
    ],
    [
      ".0113,w=2.066",
      ".0113,w=2.066"
    ],
    [
      "(.0,1.562,3.228),(.367,.41,.669)",
      "(.0,1.562,3.228),(.351,.386,.661)"
    ]
  ],
  "tetramorf": [
    [
      "3.811 if not parts else -10.12",
      "4.51 if not parts else -10.12"
    ],
    [
      "2.769 if not parts else .72",
      "3.847 if not parts else .72"
    ],
    [
      "p[:,1]+=w*(",
      "w*=1.903\n        p[:,1]+=w*("
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMTG11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
