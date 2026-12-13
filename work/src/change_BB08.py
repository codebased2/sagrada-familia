"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "registre": [
    [
      "        if smooth:me.polygons.foreach_set",
      "        for channel,uvw in getattr(self,'channels',{}).items():\n            attr=me.attributes.new('Pla • '+channel,'FLOAT_VECTOR','POINT')\n            attr.data.foreach_set('vector',np.ascontiguousarray(uvw[p],dtype='f').ravel())\n        if smooth:me.polygons.foreach_set"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBB08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
