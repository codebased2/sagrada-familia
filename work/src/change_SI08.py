"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "claraboia": [
    [
      "    timeline=np.round(timing).astype(int)",
      "    from petxines import coursing\n    timing=coursing(x,y,z,middle,north,nave,timing)\n    timeline=np.round(timing).astype(int)"
    ]
  ],
  "altures": [
    [
      "    vaults(cat)\n    from esperes",
      "    vaults(cat)\n    from petxines import undercroft\n    undercroft(cat)\n    from esperes"
    ]
  ],
  "llevadores": [
    [
      "-1.964),.036,'Cable'",
      "-1.964),.047,'Cable'"
    ],
    [
      "-3.41),.033,red",
      "-3.41),.052,red"
    ],
    [
      "-4.038),.031,red",
      "-4.038),.049,red"
    ]
  ],
  "cranes": [
    [
      ".0238 if not heavy else .0338,'Cable'",
      ".0295 if not heavy else .0376,'Cable'"
    ]
  ],
  "encofrats": [
    [
      "            gg=c(825+j+s,None,0,844,.114)",
      "            gg=c(825+j+s,None,0,849+j+int(s>0),.114)"
    ],
    [
      "16,832,842,845,296",
      "16,832,842,848,296"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preSI08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
