"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "passarelles": [
    [
      "sc.frame_set(lands)\n    world=held.matrix_world",
      "sc.frame_set(lands-1,subframe=.95)\n    bpy.context.view_layer.update()\n    world=hook.matrix_world.copy()\n    note('At release',tuple(world.translation),tuple(held.matrix_world.translation))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAnivellarPass")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
