"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "yard": [
    [
      "    if tag!='Horse gin':anim(axis",
      "    lastgin=tag=='Grúa de fusta' and b==189 and x>19 and y<4. # fixed foot on the builder's apron\n    if tag!='Horse gin' and not lastgin:anim(axis"
    ],
    [
      "    if tag=='Horse gin':\n        from gir import quay",
      "    if lastgin:\n        from moll import balance\n        return balance(cat,axis,lines,x,y,z,L,H,a,b,az,span,period,lo,hi)\n    if tag=='Horse gin':\n        from gir import quay"
    ]
  ],
  "early": [
    [
      "    for j in [-1,1]:\n        for k in range(5):\n            g=Geo((j*7.19,26.45,0))\n            g.box((0.,(k-2)*.68,1.678),(5.33,.646,.341),'Timber')\n            g.make('Travesses per a la grua',cl,178+(j+1)+k,220,arrival=.266)\n",
      "    from moll import travesses\n    travesses(cl)\n"
    ]
  ],
  "fill": [
    [
      "3.662+rng.uniform(-.016,.026),z,z+.361",
      "3.662+rng.uniform(-.043,.046),z,z+.356"
    ],
    [
      "a+T/15-.003",
      "a+T/15-.0068"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preZC02")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
