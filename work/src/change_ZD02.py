"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "moll": [
    [
      "for k,(s,e,t) in enumerate([(a,142,139),(142,186,156)]):",
      "# The carrier waits on two sleepers. The empty falls swing in, hook on,\n    # hoist clear, slew, then set down on the scaffold at the landing.\n    for pickup,s,e,t in [(141,114,186,156)]:"
    ],
    [
      "f0=min(t,f)",
      "f0=min(t,max(pickup,f))"
    ],
    [
      "ang(min(f,t))",
      "ang(min(t,max(pickup,f)))"
    ],
    [
      "        if k:\n            load.shape",
      "        if pickup:\n            load.shape"
    ],
    [
      "[(155,0),(157,.149),(159,.839),(161,1.)]",
      "[(114,1.),(138,1.),(140,.397),(141,0.),(155,0),(157,.149),(159,.839),(161,1.)]"
    ]
  ],
  "early": [
    [
      "else 'CriptaZ','71",
      "else 'CriptaZD','71"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preZD02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
