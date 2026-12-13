"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bosc": [
    [
      "    z=n*1.75*t\n    order=n;phase=0;velocity=pi/(2*n*n)",
      "    # The starting star has re-entrant flutes. Rotate both families through\n    # a quarter pitch, keeping the smaller radius at each azimuth. At the\n    # doubling heights the former crests and valleys coincide exactly.\n    # First maximum is at pi/n. The arris depth was fitted by eye.\n    z=n*1.75*t\n    order=n;phase=0;velocity=pi/(2*n*n)\n    base=.0875*n\n    outer=base*{6:1.266,7:1.203,8:1.166,10:1.112,12:1.087}.get(n,1.12)"
    ],
    [
      "        z-=n*n/order;phase+=pi/(2*order);order*=2",
      "        outer=2.*base*outer*cos(pi/(2*order))/(base+outer)\n        z-=n*n/order;phase+=pi/(2*order);order*=2"
    ],
    [
      "    normals=sorted([(i*T/order+phase+j*angle)%T for i in range(order) for j in (-1,1)])\n    npt=8*n",
      "    npt=16*n"
    ],
    [
      "        r=.0875*n/cos(da)",
      "        r=sin(pitch*.5)/(sin(pitch*.5-da)/base+sin(da)/outer)"
    ],
    [
      "(.365,r*1.284),(n*.1-.186,r*1.123),(n*.1-.132,r*1.198),(n*.1-.061,r*1.145),(n*.1+.01,r*1.038)",
      "(.365,r*1.291),(n*.1-.186,r*1.163),(n*.1-.132,r*1.238),(n*.1-.061,r*1.195),(n*.1+.01,r*(1.301 if n==6 else 1.172))"
    ]
  ],
  "porfir": [
    [
      "a4827e",
      "8c7177"
    ],
    [
      "b69897",
      "aa9399"
    ],
    [
      "a5847c",
      "977679"
    ],
    [
      "a68481",
      "87696f"
    ],
    [
      "99716a",
      "75565a"
    ],
    [
      "654f52",
      "3a2c30"
    ],
    [
      "99867d",
      "755852"
    ],
    [
      "b99c92",
      "987576"
    ],
    [
      "d1baad",
      "b79a93"
    ],
    [
      ".285,.263,.00042",
      ".226,.284,.00033"
    ],
    [
      ".default_value=.053",
      ".default_value=.096"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBS08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
