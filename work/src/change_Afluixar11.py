"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "manto": [
    [
      "    g.make('Cadenes de l’estel',OBRES,1087,1105,parent=hook)",
      "    ob=g.make('Cadenes de l’estel',OBRES,1087,1106,parent=hook)\n    ob.shape_key_add(name='Suspensió',from_mix=False)\n    for t,slack,lateral in [(1102,.195,.0),(1103,-.061,.254),(1104,.028,.322),(1105,.0,.291)]:\n        key=ob.shape_key_add(name='Represa • %d'%t,from_mix=False)\n        pts=np.asarray(g.v,dtype='f').copy()\n        h=np.clip((-pts[:,2]-2.231)/(LIFT_Z-1.071-2.231),.0,1.)\n        angle=np.arctan2(pts[:,1],pts[:,0])\n        cols=(.816+.176*np.sin(angle+.831*t))\n        arc=np.sin(h*pi)*(.151+.311*slack)+lateral*h*cols\n        pts[:,0]+=arc*np.cos(angle)+lateral*.186*h\n        pts[:,1]+=arc*np.sin(angle)-lateral*.227*h\n        pts[:,2]+=slack*h**1.079\n        key.data.foreach_set('co',pts.ravel())\n        anim(key,'value',[(t-1,.0),(t,1.),(t+1,.0)])"
    ]
  ],
  "viatge": [
    [
      "(1102,.0,.0,.0,.0)",
      "(1102,.0,.0,-.195,.0)"
    ],
    [
      "(1103,.0,.0,1.317,.0),(1104,.0,.0,4.716,.027)",
      "(1103,.0,.0,.362,.0),(1104,.0,.0,2.827,.027)"
    ]
  ],
  "fanal": [
    [
      "    anim(d,'energy',[(f,power*min",
      "    anim(d,'energy',[(f,power*(2.414 if f<=1115 else 1.157 if f>=1369 else 1.)*min"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAfluixar11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
