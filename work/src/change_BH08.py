"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llevadores": [
    [
      "        g.box((s*1.232,0,-4.094),(.126,1.477,.126),zinc)\n",
      ""
    ],
    [
      "    if kind==1:",
      "    for s in [-1,1]:g.box((s*1.232,0,-4.094),(.126,1.477,.126),zinc)\n    if kind==1:"
    ],
    [
      "-3.947+.081*j",
      "-3.996+.081*j"
    ],
    [
      "        g.frame((x,y,z+4.157),az)  # copy the lifted mesh into the receiving frame",
      "        g=Geo()\n        for s in [-1.,1.]:\n            g.rod((.036*s,0.,-.684),(1.194*s,0.,-1.964),.039,'Cable',7)\n            g.rod((1.142*s,0.,-1.895),(1.227*s,0.,-2.063),.066,'Steel',7)\n            for t in [-1.,1.]:\n                g.pipe([(s*1.131,0.,-2.09),(s*1.167,.31*t,-2.731),(s*1.198,.47*t,-3.397),(s*1.21,.369*t,-3.731)],.032,red,7)\n                g.rod((s*1.21,.369*t,-3.739),(s*1.214,.351*t,-3.871),.048,zinc,7)\n        g.box((0,0,-2.041),(2.78,.225,.267),gold)\n        unslung=g.make('Retorn buit',cat,b,791 if a==769 else 835,parent=hook)\n        anim(unslung,'rotation_euler',[(b,0.),(b+2,.081),(b+5,-.036),(b+9,.006)],index=0)"
    ],
    [
      "            g.box((s*.826,0,1.122),(.274,1.433,.196),board(4))",
      "            g.box((s*.826,0,1.122),(1.076,1.433,.196),board(4))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBH08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
