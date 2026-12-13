"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "machina": [
    [
      "[373,103.377,3.21,20.549,33.213,.12,20.761,26.882]",
      "[373,103.377,3.21,20.549,33.213,.12,21.293,25.116]"
    ],
    [
      "[396,112.916,17.256,22.772,32.512,.201,24.971,22.891]",
      "[396,112.916,17.256,22.772,32.512,.201,25.248,22.633]"
    ],
    [
      "[424,52.345,-28.441,58.159,34.272,-13.855,59.002,39.601]",
      "[424,52.345,-28.441,58.159,35.271,-12.692,57.962,37.517]"
    ],
    [
      "[433,56.838,-30.466,62.938,33.524,-11.497,64.246,37.13]",
      "[433,56.838,-30.466,62.938,34.217,-10.651,62.364,35.428]"
    ],
    [
      "[452,68.644,-21.912,76.339,33.626,-9.885,77.634,36.614]",
      "[452,68.644,-21.912,76.339,33.626,-9.182,76.52,35.973]"
    ]
  ],
  "lliurament": [
    [
      "    t0=418;t1=513",
      "    # Carry to Simó first, away from the outboard runner on Barnabas,\n    # then across the bridge to Jude. No reversal while the stone is slung.\n    path=[(t,x+.678*(1.-ease((t-432.)/32.)), -y if t>=424 else -11.627 if t==421.5 else -11.804 if t==419 else -11.941,z,-ag) for t,x,y,z,ag in path]\n    t0=418;t1=513"
    ],
    [
      "(4.91,0,.274)",
      "(6.64,0,.274)"
    ],
    [
      "(4.881,0,.359)",
      "(6.561,0,.359)"
    ],
    [
      "(.351*s,.537*t,.068),.024",
      "(.351*s,.537*t,.068),.029"
    ]
  ],
  "pescant": [
    [
      ".034,'Cable',6)",
      ".039,'Cable',6)"
    ]
  ],
  "andami": [
    [
      "if receive:lb=max(lb,426-t)",
      "if receive:lb=max(lb,430-t)"
    ]
  ],
  "nadal": [
    [
      "NaixementAL",
      "NaixementAM"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAP05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
