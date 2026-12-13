"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "        play(DECK,p0,a+t-pi/2+off*.136,role,1.69+.13*sin(t),start+3+min0,end-3,start+1.74*off,19.41+1.819*off)",
      "        # Bind each rigger to the individual bay under his boots. The\n        # remaining crew reach the ladder before the coaming is lifted.\n        bayidx=int(((t-pi/12)%T)/(T/12))\n        bay=(bayidx+3+int(k=='A')*5)%12\n        j=4 if h>126. else 3\n        leave=end-j-bay//4\n        if k=='J':leave=max(1157,leave)\n        if k=='K':leave=max(1145,leave)\n        if k=='L':leave=max(1128,leave)\n        arrive=max(start+j,start+3+min0)\n        if leave>arrive:play(DECK,p0,a+t-pi/2+off*.136,role,1.69+.13*sin(t),arrive,leave,start+1.74*off,19.41+1.819*off)"
    ]
  ],
  "estel": [
    [
      "1145,38.236,-58.339,139.292,7.617,-9.927,127.376,34.415",
      "1145,29.836,-61.937,141.113,6.217,-9.433,127.987,33.176"
    ],
    [
      "1150,28.792,-63.741,136.313,5.271,-9.311,126.216,35.916",
      "1150,21.493,-66.322,137.241,4.117,-8.872,126.414,35.651"
    ],
    [
      "1156,13.847,-70.246",
      "1156,9.821,-71.689"
    ],
    [
      "1161,2.113,-75.013",
      "1161,-.887,-75.013"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTarima11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
