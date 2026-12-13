"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "llums": [
    [
      "        members.append(m)",
      "        m.cycles.emission_sampling='NONE'\n        members.append(m)"
    ],
    [
      "if r>754 and rng.random()<.506",
      "if r>923 and rng.random()<.39"
    ],
    [
      "if rng.random()<.339:continue",
      "if rng.random()<.296:continue"
    ],
    [
      "if rng.random()>(.241 if r<644 else .196)",
      "if rng.random()>(.315 if r<644 else .249)"
    ],
    [
      "            for j in range(1,nr):",
      "            if r<577 and rng.random()<.407:\n                from fanal import bulb\n                m=bulb(rng.randrange(0,11),True)\n                for k in range(span):\n                    if rng.random()<.412:continue\n                    a=(k+.161)*pitch;b=(k+.831)*pitch\n                    bt=.416+max(.0,rng.uniform(-.392,.416))\n                    ht=rng.uniform(2.162,2.924)\n                    g.panel([(a,-.104,bt),(b,-.104,bt),(b,-.104,ht),(a,-.104,ht)],m)\n            for j in range(1,nr):"
    ],
    [
      "    # Glints of traffic at the blocks and alternating illumination in avenues.\n    rng=Random(197101);g=Geo()\n    for j in range(-13,14):\n        for i in [-1,1]:\n            for k in range(-78,79):\n                if rng.random()<.193:continue\n                s=1 if k%2 else -1\n                v=(j+.5)*133.24+s*7.291\n                u=k*23.441+rng.uniform(-.569,.659)\n                x,y=(v,u) if i>0 else (u,v)\n                if abs(x)<67. and abs(y)<68.:continue\n                z=level(x,y)\n                q=rng.choice([1,2,3,4,7,8])\n                g.sphere((x,y,z+5.911),(.341,.322,.228),lamps[q],5,3)\n                if rng.random()<.557:\n                    for side in [-1.,1.]:\n                        pos=(v-4.237*s+.548*side,u+.896) if i>0 else (u+.896,v-4.237*s+.548*side)\n                        g.sphere((*pos,z+.796),(.152,.164,.158),lamps[11] if s<0 else lamps[8],4,3)\n    bind(g,first,last,'Fanalets de les cruïlles')\n",
      "    from fanal import roads\n    roads(first,last)\n"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLlet11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
