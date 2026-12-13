"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "meridian": [
    [
      "s.cycles.samples=int(samples)",
      "# A sampled importance distribution. The lighting and sky textures remain at full resolution.\n# All sub-degree highlights are already separate luminaries and are sampled directly.\nif s.world and s.world.name.startswith('Air over'):\n s.world.cycles.sampling_method='MANUAL'\n s.world.cycles.sample_map_resolution=512\n print('World MIS',s.world.cycles.sample_map_resolution)\ns.cycles.samples=int(samples)"
    ],
    [
      "s.render.image_settings.compression=14",
      "s.render.image_settings.compression=0"
    ]
  ],
  "render": [
    [
      "s.render.image_settings.quality=96;s.render.image_settings.compression=14",
      "s.render.image_settings.quality=96;s.render.image_settings.compression=0 if fmt=='png' else 14\nif s.world and s.world.name.startswith('Air over') and os.environ.get('CASA_AUTOMAP','0')=='0':\n s.world.cycles.sampling_method='MANUAL';s.world.cycles.sample_map_resolution=512\n print('Importance distribution of HDR skydome at 512, full-resolution light and camera paths',flush=True)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBT00")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
