"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "crypt": [
    [
      "at=blend(joint+8,b-3.,(i-1)/8.)",
      "at=blend(joint+(11.12 if joint==89 else 9.1),b-2.48,(i-1)/8.)"
    ],
    [
      "g=c(at,p,drop=.117)",
      "g=c(at,p,drop=.213 if joint else .117)"
    ],
    [
      "    # Ribs rest on timber centring",
      "    def face(g,points,axis,m):\n        pts=[V(p) for p in points]\n        if (pts[1]-pts[0]).cross(pts[-1]-pts[0]).dot(V(axis))<0:pts.reverse()\n        g.prism(pts,axis,m)\n    # Ribs rest on timber centring"
    ],
    [
      "g.prism([(a0.x,a0.y,min(low-.223",
      "face(g,[(a0.x,a0.y,min(low-.223"
    ],
    [
      "g.prism(points2,(0,0,.237)",
      "face(g,points2,(0,0,.237)"
    ],
    [
      "g.prism([(p.x,p.y,baseheight",
      "face(g,[(p.x,p.y,baseheight"
    ],
    [
      "g.prism([(p.x,p.y,low-.029)",
      "face(g,[(p.x,p.y,low-.029)"
    ],
    [
      "g.prism([(p.x,p.y,low+.111)",
      "face(g,[(p.x,p.y,low+.111)"
    ]
  ],
  "tascos": [
    [
      ".119,[(0,0),(1,.657),(2,1),(3,.968),(4,1.),(5,1),(6,.51),(7,0)]),(.813,[(5,.0),(6,.49),(7,1.)]",
      ".119,[(0,0),(1,.657),(2,1),(3,.968),(4,1.),(5,.672),(6,.01),(7,0)]),(.0,[(5,.0),(6,.33),(7,.22),(9,0.)]"
    ]
  ],
  "pedrera": [
    [
      "contact+(8 if hero else 13)",
      "end if hero else contact+13"
    ],
    [
      "(5,-.121),(6,.018),(7,.473),(10,1.854),(13,2.338),(16,1.852)",
      "(5,-.077),(6,.182),(7,.798),(9,2.201),(11,2.916),(13,3.02),(16,2.921)"
    ],
    [
      "if hero:shift,sway,lift,down,away=0.,0.,0.,1.,1.",
      "if hero:\n            shift=-lane*ease((dt-6.)/4.235)\n            lift=max(0.,h-p[2])\n            sway=.115*sin(1.811*(dt-8.))*ease((dt-7.)*.55)\n            down=1.\n            away=1.-.586*ease((dt-5.)/3.7)"
    ],
    [
      "disp=-lane*ease((frame_-contact-(5. if hero else 2.))/6.)",
      "disp=-lane*ease((frame_-contact-(6. if hero else 2.))/(4.235 if hero else 6.))"
    ],
    [
      "    play(cat,(x+1.359 if hero else x",
      "    receiver,_=play(cat,(x+1.359 if hero else x"
    ],
    [
      "costume=2 if hero else 3)\n    g=Geo()",
      "costume=2 if hero else 3)\n    if hero:\n        # Clear the flight path between lifts. A short backward step and a turn along the pier.\n        p0=receiver.location.copy()\n        anim(receiver,'location',[(contact-2,p0),(contact+4,p0),(contact+6,p0+V((.075,.082,.036))),(contact+8,p0+V((.38,.278,.018))),(contact+10,p0+V((.53,.52,.028))),(contact+13,p0+V((.621,1.024,.004)))],'BEZIER')\n        anim(receiver,'rotation_euler',[(contact+3,-1.524),(contact+7,-1.991),(contact+11,-2.947),(contact+14,-3.221)],'BEZIER',index=2)\n    g=Geo()"
    ]
  ],
  "early": [
    [
      "else 'CriptaW'",
      "else 'CriptaX'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preX02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
