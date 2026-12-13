"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "colors": [
    [
      "def scout(t):",
      "if 'corredor' in args:\n    ANGLES=[\n        (-9.181,-41.674,.692,-14.571,-31.036,1.317,40.291),\n        (-9.838,-39.36,.786,-14.878,-31.01,1.536,42.342),\n        (-10.194,-37.942,.809,-15.013,-31.316,1.722,43.903),\n        (-11.64,-37.022,.823,-15.973,-31.51,1.84,40.18),\n        (-9.473,-38.241,.296,-13.836,-31.217,.858,44.183),\n        (-8.287,-35.571,1.226,-14.173,-31.411,2.14,39.935),\n        (-9.874,-33.001,1.472,-17.431,-30.93,3.866,32.833),\n        (-8.798,-30.637,.99,-15.057,-32.895,2.014,39.497),\n        (-11.519,-28.827,.517,-14.992,-33.523,1.171,32.86),\n        (-11.829,-28.942,.601,-15.772,-34.006,1.917,42.28),\n        (-8.917,-28.071,.677,-14.891,-33.951,2.253,36.94),\n        (-9.578,-30.814,.397,-14.254,-33.378,1.567,46.162),\n        (-17.537,-40.474,1.092,-11.617,-29.698,1.912,38.429),\n        (-15.934,-41.183,.551,-12.446,-31.364,1.415,40.11),\n        (-11.726,-35.702,.346,-14.182,-28.435,.606,50.134),\n        (-9.843,-37.129,.49,-13.731,-31.747,1.511,28.43)]\ndef scout(t):"
    ],
    [
      "19.313,'fff0d4',.592,.235",
      "42.335,'fff2d9',.541,.131"
    ],
    [
      "19.309,'fff0d4',.592,.235",
      "42.331,'fff2d9',.541,.131"
    ],
    [
      ".exposure=.018",
      ".exposure=-.512"
    ],
    [
      "pews(True)",
      "pews(True)\n    if 'gent' in args:\n        from vespra import windows,visit3\n        windows();visit3()"
    ]
  ],
  "marbre": [
    [
      ".245) for i,s",
      ".186 if 'gent' in args else .245) for i,s"
    ],
    [
      ".inputs['Coat Roughness'].default_value=.127",
      ".inputs['Coat Roughness'].default_value=.079 if 'gent' in args else .127"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preES10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
