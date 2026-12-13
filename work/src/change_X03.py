"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "apse": [
    [
      "for a in circle(7):\n        xx,yy,_=polar(0,0,38,4.488,a)",
      "for i,a in enumerate(circle(7)):\n        g=c(t+46.071+(i*3%7)*.584,(x,y,0),drop=.23)\n        xx,yy,_=polar(0,0,38,4.488,a)"
    ],
    [
      "g.cyl(0,0,39.171,41.737,4.261,EARLY,14,3.692)\n    g.cyl(0,0,41.324,42.741,3.966,CUT,14,3.648)\n    for a in circle(8):",
      "for j in range(4):\n        g=c(t+48.39+j*.771,(x,y,0),drop=.118)\n        g.cyl(0,0,39.171+j*.642,39.811+j*.642,4.261-j*.142,EARLY,14,4.118-j*.142)\n    g=c(t+51.271,(x,y,0))\n    g.cyl(0,0,41.324,42.741,3.966,CUT,14,3.648)\n    for i,a in enumerate(circle(8)):\n        at=t+50.04+((i*3+side)%8)*.782\n        g=c(at,(x,y,0),drop=.186)"
    ],
    [
      "        sprig_pinnacle(g,px,py,42.232",
      "        g=c(at+1.532,(x,y,0),drop=.371)\n        sprig_pinnacle(g,px,py,42.232"
    ],
    [
      "    g.lancet(0,-3.89,39.48",
      "    g=c(t+51,(x,y,0))\n    g.lancet(0,-3.89,39.48"
    ],
    [
      "        stairs(d,side,t)\n        if dynamic:",
      "        stairs(d,side,t)\n        if dynamic:\n            from escala import steps\n            steps(d,t,side*18.718,18.892,side,A3)"
    ],
    [
      "t-5,t+39,t+41,2.669",
      "t-5,t+39,t+47,2.669"
    ],
    [
      "t-4,t+39,t+43,2.742",
      "t-4,t+39,t+46,2.742"
    ]
  ],
  "early": [
    [
      "'AbsisS'",
      "'AbsisX'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preX03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
