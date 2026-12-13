"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "tetramorf": [
    [
      "'K':(1125,1128",
      "'K':(1123,1128"
    ],
    [
      "def staged(g,tag,k,cat,at,first,rise=.521):",
      "def aux_lug(tag,k,at):\n    if tag=='Ala':\n        d=1. if at==CAL[k][2] else -1.\n        return V((d*2.668,.15,12.006))\n    if tag=='Evangeli':return V((.0,-1.702,9.927))\n    if tag=='Icosaedre':return V((.0,.0,6.437))\n    return V((.0,.0,9.571))\ndef petites():\n    # At compressed intervals there is room for only one hook per exposure.\n    # Fix the meeting point in world space, including the uplift before contact.\n    rows=[]\n    for k in 'LKAJ':\n        x,y=XY[k];a=azimuth(k)\n        for t,kind,h in zip(CAL[k][:5],['Icosaedre','Ala','Ala','Evangeli','Figura'],[.713,1.531,1.531,.776,1.297]):\n            if (k,kind)==('K','Figura'):continue\n            mid=aux_lug(kind,k,t)\n            for dt in (-.127,.0,.131):\n                v=Quaternion((0.,0.,1.),a)@mid\n                u=clamp((.223-dt)/.676)\n                v+=V((x+.04*u,y+.05*u,BASE_EV+.767+h*(1.+1.11*u)))\n                rows.append((t-1+dt,*v,a))\n    return sorted(rows)\ndef staged(g,tag,k,cat,at,first,rise=.521):"
    ],
    [
      "            p1=V(mid)",
      "            p1=aux_lug(tag,k,at)"
    ],
    [
      "            g.rod(p1,p1+V((.0,.0,.373)),.112,'Steel',7)\n            g.box(p1+V((.0,.0,.574)),(.368,.186,.481),line)\n            g.rod(p1+V((.0,.0,.719)),p1+V((.0,.0,49.3)),.024,'Cable',7)\n            g.make('Útil de col·locació • '+tag,DECK,at-1,at+1,parent=o)",
      "            g.rod(p1,p1+V((.0,.0,.171)),.067,'Steel',8)\n            g.sphere(p1+V((.0,.0,.049)),(.114,.081,.117),line,9,6)\n            g.make('Útil de col·locació • '+tag,DECK,at-1,at,parent=o)"
    ]
  ],
  "viatge": [
    [
      "from tetramorf import lio",
      "from tetramorf import lio,petites"
    ],
    [
      "(1117,5.421,24.838,144.316,1.051),(1119,12.131,18.447,138.867,1.611),\n        (1122,11.237,10.717,136.244,1.294),(1125,7.419,6.284,141.437,1.648),\n        (1128,-5.647,7.867,143.916,3.129)]+lio()+[\n        (1146,-17.383,7.113,144.693,4.21),(1151,-11.522,-11.524,139.117,5.09),\n        (1154,.273,-13.825,142.148,5.847),(1158,11.336,-11.271,140.86,6.321),\n        (1162,16.883,-8.712,141.804,6.717)]",
      "(1117,5.421,24.838,144.316,1.051),(1119,12.131,18.447,138.867,1.611),\n        (1158,11.336,-11.271,140.86,6.321),(1162,16.883,-8.712,141.804,6.717)]\n    # Depart on the cut for Mark. The Gospel slings clear before the lion enters.\n    path=sorted(path+petites()+[q for q in lio() if q[0]>1131]+[(1132.43,-21.789,9.884,145.141,3.671)])"
    ]
  ],
  "barcelona": [
    [
      "(2021,1074),(2023,1137),(2025,1200)",
      "(2021,1087),(2023,1157),(2024,1173),(2025,1200)"
    ]
  ],
  "rustic": [
    [
      "chip=rng.uniform(.4,1.21)*min(.038",
      "chip=rng.uniform(.4,1.21)*min(.0274"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preHK11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
