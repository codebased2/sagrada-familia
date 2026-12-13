"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/paisatgeG.py": [
    [
      "from guio import takes,timeline,FPS,END,idx",
      "from guio import timeline,FPS,idx\nfrom vol import warp,extended\ntakes=extended()\ntowards=warp()\nEND=120."
    ],
    [
      "if f<0:return 1.-f*FPS",
      "if f<0:return 1.+float(towards(-f))*FPS"
    ],
    [
      "return 1.+t*FPS",
      "return 1.+float(towards(t))*FPS"
    ]
  ],
  "audio/taulaG.py": [
    [
      "from paisatgeB import",
      "from paisatgeG import"
    ],
    [
      "x,y=zip(*points)",
      "x,y=zip(*points)\n    x=towards(x)"
    ],
    [
      "off=90.40",
      "off=86.40"
    ],
    [
      "seg=fx[42*R:45*R]",
      "seg=fx[round(43.25*R):round(46.25*R)]"
    ],
    [
      "round(78.067*R):round(78.377*R)",
      "round(82.067*R):round(82.377*R)"
    ],
    [
      "x.reshape(58,-1)",
      "x.reshape(60,-1)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preorquestraG")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
