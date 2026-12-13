"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "xocestel": [
    [
      "        return len(hits),min(",
      "        if 'detail' in args and ang==.0 and z==143.672:\n            pairs=set(i for i,j in hits)\n            sample={}\n            for i in pairs:\n                face=p.polygons[i]\n                r,z0=round(hypot(face.center.x,face.center.y),1),round(face.center.z,2)\n                label=(r,z0,p.materials[face.material_index].name)\n                sample[label]=sample.get(label,0)+1\n            print('OVERLAPS',len(pairs),len(sample),sorted(sample.items())[:18],flush=True)\n        return len(hits),min("
    ],
    [
      "for off in range(-10,11):",
      "for off in ([0] if 'detail' in args else range(-10,11)):"
    ],
    [
      "for t in np.arange(1088.,1101.0001,.25):",
      "for t in np.arange(1099.5 if 'detail' in args else 1088.,1101.0001,.05 if 'detail' in args else .25):"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preMortasa11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
