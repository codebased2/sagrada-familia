"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "gir": [
    [
      "        fw=when+dt",
      "        fw=when+dt\n        pickup=(272 if when==290 else 302)+dt"
    ],
    [
      "cat,fw-17,fw+3,parent=axis",
      "cat,pickup,fw+3,parent=axis"
    ],
    [
      "cat,fw-17,min(stop,last+dt)",
      "cat,(a if when==290 else 296+dt),min(stop,last+dt)"
    ],
    [
      "angle=prop(min(f,fw)-dt,sx)",
      "f=max(f,pickup)\n            angle=prop(min(f,fw)-dt,sx)"
    ],
    [
      "range(fw-18,fw+2)",
      "range(min(a,pickup),fw+2)"
    ],
    [
      "(316,3.507),(318,6.236)",
      "(316,3.507),(318,6.236)"
    ],
    [
      "    g=Geo((x,y,z))",
      "    g=Geo((x+L*cos(angle0),y+L*sin(angle0),.011),angle0)\n    for j in [-.337,.337]:g.box((j,0,.026),(.216,.884,.104),'Timber')\n    g.make('Soca del moll de càrrega',cat,a,b)\n    g=Geo((x,y,z))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
