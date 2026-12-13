"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "obrador_apse": [
    [
      "            play(cat,q,a+pi,'cstrikecycle',1.676,194+i*12,270,195+4*i,20+i,True,'685446',costume=i)",
      "            from pedrera import chisel\n            q=at(x,y,a,.246*w,-2.771,.021)\n            chisel(cat,*q,a+pi,1.676,194+i*12,270,'Rough • 2','685446',19+i,i)"
    ]
  ],
  "early": [
    [
      "    apse_view()",
      "    from obrador_apse import cover\n    cover(A2)\n    from brisa import breeze,silhouette\n    breeze(sc,186,269);silhouette(sc)\n    apse_view()"
    ],
    [
      "finish('AbsisO'",
      "finish('AbsisR'"
    ]
  ],
  "nadal": [
    [
      "finish('NaixementQ'",
      "from brisa import breeze,silhouette\nbreeze(sc,270,526);silhouette(sc)\nfinish('NaixementQ'"
    ]
  ],
  "apse": [
    [
      "(186,1,-16,15",
      "(186,1,-31,19"
    ],
    [
      "(206,1,-32,28",
      "(200,1,-51,29"
    ],
    [
      "(219,1,-56.331,45,4.376,'f9edda',2.441,.48)",
      "(211,1,-22,19,5.731,'ffe9c3',1.49,.373)"
    ],
    [
      "(226,1,-127,59,4.998,'fff4dd',1.74,.492)",
      "(223,1,-17,15,4.998,'ffdeb3',1.41,.326)"
    ],
    [
      "(235,1,-159.5,46,5.783,'ffebd5',1.51,.407)",
      "(235,1,-27,23,5.312,'ffebd5',1.38,.361),\n (241,1,-66,51,4.02,'fff2d7',3.12,.47),\n (245,1,-132,57,3.047,'fff1d2',4.72,.513)"
    ],
    [
      "(249,2,-199,31",
      "(252,2,-218,31"
    ],
    [
      "(260,2,-215.4,17.762",
      "(260,2,-234.9,22.762"
    ],
    [
      "(269,0,-228.5,11.319",
      "(269,0,-249,14.319"
    ]
  ],
  "roser": [
    [
      "w=3.71\n",
      "w=4.525\n"
    ],
    [
      "else:w=4.515",
      "else:w=4.528"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preR03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
