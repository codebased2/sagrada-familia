"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/positiu.py": [
    [
      "    if k=='DH14':return [('DH14',1,136),('EO14',137,213),('EV14',214,279),('DH14',280,392)]",
      "    if k=='DX13':return [('DX13',1,60),('FX13',61,112),('DX13',113,218)]\n    if k=='DH14':return [('DH14',1,136),('EO14',137,148),('FG14',149,184),('FK14',185,218),('EV14',219,279),('DH14',280,392)]"
    ],
    [
      "    if k=='DN08' and 123<=n<=191",
      "    if k=='DX13' and 61<=n<=112:return 'FX13'\n    if k=='DH14' and 149<=n<=218:return 'FG14' if n<=184 else 'FK14'\n    if k=='DN08' and 123<=n<=191"
    ]
  ],
  "finish/temps.py": [
    [
      "100.421,106.932,1.",
      "100.182,106.932,.731"
    ]
  ],
  "finish/dates.py": [
    [
      "'DW12':[(1163,2024),(1183,2025)]",
      "'DW12':[(1163,2024)]"
    ]
  ],
  "finish/aspecte.py": [
    [
      "p[19,1]=.52*(1.-.75*night)",
      "p[14,1]=.91*ease(100.53,101.914,t)*(1.-ease(105.69,106.713,t))\n        p[19,1]=.52*(1.-.75*night)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCarrerU")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
