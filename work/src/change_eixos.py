"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/paisatgeH.py": [
    [
      "    scene(480042,258,313,25.685,-33.34",
      "    # Wheel/rail transients. Crossings of the 5.43 m fishplates by\n    # the front and trailing axles, 1.096 m apart in the Blender take.\n    for i,(when,hit,pitch,db0,az) in enumerate([\n      (280.971,10.9407,.848,-29.61,-.137),(295.256,9.9967,.79,-30.31,.027),\n      (308.286,10.94,.903,-36.619,.217),(310.176,10.509,.834,-37.018,.232),\n      (316.631,9.9967,.91,-40.847,.341),(318.176,10.509,.857,-41.671,.329)]):\n        sync(437078,when,hit,db0,az,pitch,pre=.0317,post=.132,lo=89.,hi=4128.-357*i)\n        weight(when,db0-1.671,1251+i,.236,az)\n    scene(480042,258,313,25.685,-34.31"
    ],
    [
      "scene(13583,477,526.79,12.61,-37.771,.148,.896,1.024,(.298,.486),135,2682)",
      "scene(13583,482.67,526.79,12.592,-34.194,-.161,.871,.872,(.148,.671),135,2832)"
    ]
  ],
  "audio/taulaH.py": [
    [
      "from paisatgeG import",
      "from paisatgeH import"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preeixos")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
