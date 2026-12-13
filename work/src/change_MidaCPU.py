"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "src/bl": [
    [
      "exec ./apps/blender",
      "threads=${CASA_THREADS:-12}\nif [[ \"${CASA_COMPUTE:-x}\" == 'cpu' ]]; then threads=${CASA_THREADS:-7}; fi\nexec ./apps/blender"
    ],
    [
      " -t 12 ",
      " -t \"$threads\" "
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preMidaCPU")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
