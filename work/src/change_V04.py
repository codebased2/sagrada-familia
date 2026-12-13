"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "    t=Random(917+ord(code)+k*41)",
      "    if code=='N':return finials(c,code,k)\n    t=Random(917+ord(code)+k*41)"
    ],
    [
      "    z0,z1,z2=gallery[code]",
      "    z0,z1,z2=gallery[code]\n    if code=='N':z0=(40.654 if k in (1,2) else 35.705)-31*.4123"
    ],
    [
      "for j in range(24):\n            za,zb=j*1.106,(j+1)*1.106",
      "for j in range(min(24,floor(z0/1.106))):\n            za,zb=j*1.106,(j+1)*1.106"
    ],
    [
      "    # The apostle marks the corner-to-circle transition.",
      "    if code=='N':\n        from campanes import arcade\n        return arcade(c,k,simple)\n    # The apostle marks the corner-to-circle transition."
    ]
  ],
  "nascut": [
    [
      "(w>15.26)&(z>11.128)&(x>38.548)",
      "(w>15.26)&(z>11.128)&(z<20.845)&(x>38.548)"
    ],
    [
      "keep&=~((w>16.)&(z>17.))",
      "keep&=~((w>16.487)&(z>17.))\n    keep&=~((w>13.3)&(z>35.201))"
    ]
  ],
  "portview": [
    [
      "paths=[",
      "paths=[(386,(58,-13.4,26),(35,-12.6,34),36),(433,(55.,-11.,39.),(34.,-11.1,43.),38.),(444,(55.,-10.9,44.),(34.,-11.,44.63),52.),(445,(45,-14.,45.),(36,-15.,46.3),44.),(479,(146.,3.,49.),(35,0,45),21.),"
    ],
    [
      "finish('PortQ'",
      "finish('PortV'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preV04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
