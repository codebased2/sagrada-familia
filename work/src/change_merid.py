"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "meridian": [
    [
      "s=bpy.context.scene",
      "s=bpy.context.scene\nextra=sys.argv[sys.argv.index('--')+4:]\nif len(extra)>=2:\n s.frame_start=int(extra[0]);s.frame_end=int(extra[1])\n s.frame_set(int(extra[2]) if len(extra)>2 else s.frame_start)\n bpy.context.view_layer.update()\n print('Shooting range',s.frame_start,s.frame_end,s.camera.name)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".premerid")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
