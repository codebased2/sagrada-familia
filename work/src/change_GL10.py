"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/rosetons.py": [
    [
      "polygon=sh.Polygon(outer,pad)",
      "line=[]\n    for i,a in enumerate(outer):\n        b=outer[(i+1)%4];n=int(np.linalg.norm(b-a)*8.24)\n        line.append(a)\n        for j in range(1,n):\n            pt=a+(b-a)*j/n\n            # Chamfered bedding at the edges. Avoid the fan from a long frame edge.\n            rels[tuple(pt)]=len(xyz)\n            xyz.append((pt[0],-.106+.009*np.sin(pt[1]*2.262),pt[1]))\n            line.append(pt)\n    polygon=sh.Polygon(line,pad)"
    ],
    [
      "if tri.area>.022 and max(np.abs(p-q))<2 and max(np.abs(p-r))<2:",
      "if tri.area>.037 and max(np.abs(p-q))<1. and max(np.abs(p-r))<1.:"
    ],
    [
      "w[1]-.054",
      "w[1]-.039"
    ],
    [
      "(.983,-.084,-.181),(1.,-.082,-.164)",
      "(.983,-.092,-.159),(1.,-.086,-.148)"
    ]
  ],
  "rosetons": [
    [
      "'fff6dd',.274,.017,2.862",
      "'ecd5b5',.373,.079,.339"
    ],
    [
      "g.box(p(.208,-.472,3.765),(.142,.032,1.244),lampplate)",
      "g.box(p(.154,-.472,3.774),(.223,.032,1.252),lampplate)\n    for h in [3.187,3.458,3.737,4.009,4.304]:\n        g.box(p(.154,-.493,h),(.271,.028,.019),iron)\n    for u in [.062,.157,.242]:\n        g.box(p(u,-.493,3.806),(.022,.028,1.415),iron)\n    for j in range(5):\n        g.box(p(.398,-.476,3.363+j*.465),(.219,.083,.446),oak)"
    ],
    [
      "g.box(p(.656,.239,a-.186),(.998,.907,.427),st[1])",
      "g.box(p(.656,.262,a-.158),(.998,.916,.375),st[1])"
    ],
    [
      "g.box(p(.597,.496,11.536),(1.22,.298,11.643),st[0])",
      "g.box(p(.612,.594,11.536),(1.232,.298,11.643),st[0])"
    ]
  ],
  "vivian": [
    [
      "    g.box((.0022,.00612,0.),(.107,.0006,.0614),mat('Pantalla • reflex','b48459',.322,.231,.831))",
      "    # UVs viewed from behind the camera, along -Y. 16:9 image plus controls.\n    screen=mat('Pantalla • reflex','483521',.322,.179,.812)\n    g.panel([(.0557,.00642,-.0301),(-.0513,.00642,-.0301),(-.0513,.00642,.0301),(.0557,.00642,.0301)],screen,[(0.,0.),(1.,0.),(1.,1.),(0.,1.)])\n    g.rod((-.0591,.00658,0.),(-.0591,.00598,0.),.00464,anodized,20)\n    g.rod((-.0591,.00662,0.),(-.0591,.00638,0.),.00387,black,20)"
    ],
    [
      "w=prop(f,[(925,.0)",
      "w=prop(f-22,[(925,.0)"
    ],
    [
      "(f-980.)",
      "(f-998.)"
    ]
  ],
  "vespra": [
    [
      "(-16.984,-30.528,.003),-2.976,1.639,969,'6d5f49',310,.853,7.628",
      "(-13.541,-31.371,.003),-1.968,1.637,963,'6a6571',310,.92,7.628"
    ],
    [
      "(-12.371,-35.133,.005),-1.735,1.688",
      "(-13.027,-34.758,.005),-1.736,1.688"
    ],
    [
      "('young-man-in-leather-jacket',-12.583,-20.186,-1.378,1.796,.099)",
      "('young-man-in-leather-jacket',-12.625,-20.266,-1.342,1.796,.102)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preGL10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
