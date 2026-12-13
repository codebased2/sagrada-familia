"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "dedicacio": [
    [
      "    skirt()",
      "    from capelles import return_walls\n    return_walls()"
    ],
    [
      "((.458,22.61,41.541),(.12,22.24,67.54),2468,'ffe486',8.346),",
      "((.458,22.61,41.541),(.12,22.24,67.54),5132,'ffd45e',8.346),\n        ((.093,29.615,22.354),(.485,30.874,43.06),2715,'ffc940',5.484),\n        ((-13.213,13.627,10.068),(-11.206,23.267,8.293),2052,'ff961a',4.315),\n        ((13.007,14.634,9.583),(10.423,24.511,8.479),2196,'0b5fff',4.568),\n        ((-7.742,14.601,15.743),(-6.43,6.654,8.344),1907,'ffad40',3.628),\n        ((8.144,14.265,13.342),(5.251,5.128,9.788),1832,'165aff',3.617),\n        ((-23.719,1.991,14.268),(-6.,4.377,5.),3588,'ff721e',9.543),\n        ((23.415,1.841,13.452),(6.,4.517,7.4),3493,'1b3dff',8.711),\n        ((-9.043,-10.215,11.731),(4.64,5.4,10.321),3872,'475eff',6.077),\n        ((-1.631,12.644,7.782),(.093,14.564,2.354),326,'ffe0a2',2.391),"
    ],
    [
      ".627),(920,.859),(932,.886)",
      ".713),(920,.962),(932,1.109)"
    ]
  ],
  "palmes": [
    [
      ".18,14.046",
      ".18,8.237"
    ],
    [
      ".223,6.217",
      ".223,3.196"
    ],
    [
      ".061,1.524",
      ".061,.974"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preOR02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
