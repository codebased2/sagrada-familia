"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "brillant": [
    [
      "duration=rng.uniform(13.93,18.1)",
      "duration=rng.uniform(12.431,17.279)\n            perturb[1]*=.57\n            if j<=6:\n                d=np.array(d)\n                d[1]=sources[j][1][1]*(.63 if j in (0,4) else .759)\n                d[2]=sources[j][1][2]*(.933 if j<6 else 1.089)\n            sweep[2]*=.498 if i%2 else .753"
    ],
    [
      "t=clock+rng.uniform(.0,2.571)",
      "t=clock+rng.uniform(.0,4.01)"
    ],
    [
      "rad=(.52+.119*age)",
      "rad=(.69+.217*age)"
    ],
    [
      "vel=np.array([-.317,.29,.197])+tur*.109",
      "vel=np.array([-.217,.237,.13])+tur*.174"
    ],
    [
      "r.uniform(.18,.459)*exp(-.167*age)",
      "r.uniform(.164,.479)*exp(-.119*age)"
    ],
    [
      "(.821+.163*age)",
      "(1.273+.264*age)"
    ],
    [
      ".039*exp(-age*.11)",
      ".086*exp(-age*.079)"
    ],
    [
      "ROOT/'geometry'/'llum'",
      "ROOT/'geometry'/'llum2'"
    ]
  ],
  "bengala": [
    [
      "BASE/'geometry'/'llum'",
      "BASE/'geometry'/'llum2'"
    ],
    [
      "srgb('ffb45d')",
      "srgb('ffb456')"
    ],
    [
      "gain(density,.157,-214)",
      "gain(density,1.842,-214)"
    ],
    [
      "gain(density,.873,241)",
      "gain(density,1.261,241)"
    ],
    [
      ".183*energ",
      ".139*energ"
    ],
    [
      "'fff3c9',679.",
      "'ffb049',1268."
    ],
    [
      "'fff7d4',876.",
      "'ffd06c',1917."
    ],
    [
      "end,(.293*w,.291*w,.304*w)",
      "end,(.36*w,.33*w,.314*w)"
    ],
    [
      "for j in range(16):",
      "for j in range(33):"
    ],
    [
      "r=.129*energ*(1.-j/19.)",
      "r=.182*energ*(1.-j/38.)"
    ],
    [
      "rank=max(0,min(4,4-j//3))",
      "rank=max(0,min(4,4-j//6))"
    ],
    [
      "2.16,7.71,22.57,65.,142.",
      "2.76,9.71,25.57,74.,168."
    ],
    [
      "range(356)",
      "range(411)"
    ],
    [
      ".839,2.857,7.637,21.24,71.93",
      "1.739,5.857,11.637,24.24,89.93"
    ],
    [
      "pow0.append((f,8671.*hot(s,f)**1.283))",
      "pow0.append((f,43727.*hot(s,f)**1.23))"
    ],
    [
      "'ffc670' if k%2 else 'ffa851',1.436",
      "'ffa338' if k%2 else 'ffbe54',2.084"
    ],
    [
      "14631.+4278.",
      "24324.+9721."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preBlat13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
