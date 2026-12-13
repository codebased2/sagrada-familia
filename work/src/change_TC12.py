"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cimboris": [
    [
      "                if pick:\n                    from viatge",
      "                if k=='X' and j==11 and i==8 and first==1162:continue\n                if pick:\n                    from viatge"
    ],
    [
      "        if TIME['X'][j]>last:break",
      "        if TIME['X'][j]>last:break\n        if j==11 and first==1162:continue"
    ]
  ],
  "muntatge": [
    [
      "        if near and i in (M_FACE-1,M_FACE,M_FACE+1):continue",
      "        if near and i in (M_FACE-1,M_FACE,M_FACE+1):continue\n        if k=='X' and j==11 and i in (7,8,9):continue"
    ],
    [
      "            x1,y1,z1=pt(a,(R+inner)*.5,.096)",
      "            if j==11 and i in (3,4,5):continue\n            x1,y1,z1=pt(a,(R+inner)*.5,.096)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preTC12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
