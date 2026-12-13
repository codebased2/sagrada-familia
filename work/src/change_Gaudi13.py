"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "matinada": [
    [
      "def facanes():",
      "def facanes(june=False,gain=1.):"
    ],
    [
      "        ob=lamp",
      "        power*=gain\n        ob=lamp",
      1
    ],
    [
      "        anim(ob.data,'energy',[(f,power*u**1.213 if f>1368 else 0.) for f,u in KEYS_GLOW])",
      "        if june:\n            z=q[2]\n            f0=1278.32+.054*min(z,93)+.017*(p[1]+30.)+.017*max(0,p[0]-16.)\n            anim(ob.data,'energy',[(1277,0.),(f0,0.),(f0+2.81,.369*power),(f0+4.69,.892*power),(f0+6.866,power)])\n        else:anim(ob.data,'energy',[(f,power*u**1.213 if f>1368 else 0.) for f,u in KEYS_GLOW])"
    ],
    [
      "for id in 'NGP':",
      "for id in ('NP' if june else 'NGP'):"
    ],
    [
      "        for j in range(2):\n            x=(10.",
      "        for j in ([] if june else range(2)):\n            x=(10."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preGaudi13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
