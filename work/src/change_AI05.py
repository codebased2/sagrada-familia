"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "nadal": [
    [
      "finish('NaixementADS' if 'void' in args else 'NaixementAD'",
      "from temps import speedramp\nspeedramp()\nfinish('NaixementAES' if 'void' in args else 'NaixementAE'"
    ]
  ],
  "llevant": [
    [
      "(418,(37.66,-16.111,deck+.016)),(419,(37.582,-16.204,deck+.034)),(421,(37.443,-16.629,deck+.021)),(423,(37.327,-16.882,deck+.023))",
      "(418,(37.706,-15.948,deck+.011)),(419,(37.704,-15.957,deck+.008)),(421,(37.694,-15.961,deck+.003)),(423,(37.686,-15.959,deck+.001))"
    ],
    [
      "(419,2.765),(423,2.223)",
      "(419,3.117),(423,3.049)"
    ],
    [
      "(410,0.),(413,1.),(415,.0)",
      "(410,0.),(412,.714),(413,1.),(415,.0)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAI05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
