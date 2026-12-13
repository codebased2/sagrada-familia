"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "pati": [
    [
      "g.make('Antic cobert del presbiteri',cat,698,790)",
      "g.make('Antic cobert del presbiteri',cat,698,797)"
    ],
    [
      "x=(-1 if i%2==0 else 1)*rng.uniform(1.457,6.729)",
      "x=(-1 if i%2==0 else 1)*rng.uniform(1.457,3.427)"
    ],
    [
      "-.556)",
      "-.351)"
    ]
  ],
  "altures": [
    [
      "    top=7.816\n    g=Geo((-.014,24.064,.974))\n    for i in range(4):\n        yy=(i-1.5)*3.647\n        for s in [-1.,1.]:\n            g.cyl(3.341*s,yy,0.,top,.114,'Steel',7)\n            g.beam((s*3.981,yy,top-.862),(.0,yy,top+.261),.093,.123,zinc)\n            g.beam((3.321*s,yy,top-2.33),(1.641*s,yy,top-.217),.078,.092,green)\n    for s in [-1.,1.]:\n        for j in range(25):\n            p=(j+.5)*.171\n            z=top+.327-.281*p\n            g.box((s*p,0.,z),(.182,12.178,.092),light if j%4 else zinc)\n        g.beam((s*3.41,-6.003,top-.672),(s*3.41,6.031,top-.672),.18,.133,'Steel')\n    g.make('Cobert de la cripta',cat,759,805)\n",
      ""
    ],
    [
      "    shifts(cat)\n",
      "    shifts(cat)\n    from pati import main as rear\n    rear(cat)\n"
    ]
  ],
  "naus": [
    [
      "from jerusalem import creuer\n        creuer(t)",
      "from jerusalem import creuer,llum\n        creuer(t)\n        llum()"
    ],
    [
      "(755,.015),(767,.14),(779,.414),(789,.816),(801,.549),(811,.207),(825,.538)",
      "(755,.114),(767,.317),(779,.771),(789,1.051),(801,.712),(811,.481),(825,.784)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePC01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
