"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/visita.py": [
    [
      "    if code=='Casa_de_Llum':\n        print('FILM READY'",
      "    if code=='Casa_de_Llum':\n        # Calculate the visible strip and preview extents in the actual window.\n        # A headless launch has no display dimensions for a high-DPI monitor.\n        if not bpy.app.background:\n            for area in bpy.context.screen.areas:\n                if area.type!='SEQUENCE_EDITOR':continue\n                preview=area.spaces.active.view_type=='PREVIEW'\n                region=next((r for r in area.regions if r.type==('PREVIEW' if preview else 'WINDOW')),None)\n                if region is None:continue\n                with bpy.context.temp_override(area=area,region=region):\n                    op=bpy.ops.sequencer.view_all_preview if preview else bpy.ops.sequencer.view_all\n                    if op.poll():op()\n                area.tag_redraw()\n        print('FILM READY'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFilmTimelineFitF")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
