"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "marges": [
    [
      "m,True if False else None,True",
      "m,None,True"
    ]
  ],
  "barcelona": [
    [
      "    from heretat import limit_height",
      "    from heretat import limit_height\n    from font import facade as workshop"
    ],
    [
      "        a=fr(year);a=1 if",
      "        if idx=='1139306DF3813G':year=1897\n        a=fr(year);a=1 if"
    ],
    [
      "            g.panel([(x1,y1,lo)",
      "            if detail and r<326 and workshop(g,idx,year,x,y,ele,x1,y1,x2,y2,h,n,r,wall):continue\n            g.panel([(x1,y1,lo)"
    ],
    [
      "        z=ele+h;lo=",
      "        if idx=='1139306DF3813G' and n==2:h=7.668\n        z=ele+h;lo="
    ]
  ],
  "teixit": [
    [
      "    origin=1 if era=='historic'",
      "    from font import facade as workshop\n    origin=1 if era=='historic'"
    ],
    [
      "            g.panel([(x1,y1,z0-1.738)",
      "            if r<281 and workshop(g,ref,begin,x,y,z0,x1,y1,x2,y2,h,n,r,wall):continue\n            g.panel([(x1,y1,z0-1.738)"
    ]
  ],
  "horts": [
    [
      "    riera()",
      "    riera()\n    from marges import rows,passatge\n    passatge(CAT)"
    ],
    [
      "        last=min(496",
      "        if index in [132,133,134]:\n            d={132:9.319,133:5.74,134:4.316}[index]\n            x+=d*.5;w-=d\n        last=min(496"
    ],
    [
      "        d=r.randint(12,22)\n",
      "        d=r.randint(12,22)\n        if near:rows(g,pt,w,h,index,green,near)\n"
    ],
    [
      "            strip(u,-.449*h",
      "            if not near:strip(u,-.449*h"
    ],
    [
      "            if near and green:\n                for j in range(16):\n                    v=r.uniform(-h*.417,h*.463)\n                    if r.random()<.429:continue\n                    g.sphere(pt(u+r.uniform(-.134,.163),v,.264),(.392,.458,.327),r.choice([row,edge]),5,3,.428)\n",
      ""
    ]
  ],
  "placeta": [
    [
      "    rng=Random(180784)",
      "    from marges import brush\n    rng=Random(180784)"
    ],
    [
      "                d=side*(9.742",
      "                if k==2 and -22.813<s<-15.142:continue\n                d=side*(9.742"
    ],
    [
      "                    for q in range(6):\n                        g.sphere((x+rng.uniform(-.683,.54),y+rng.uniform(-.601,.68),z+h*rng.uniform(.237,1.347)),\n                                (.429,.527,.491),m,7,4,.473)\n",
      "                    brush(g,x,y,z-.144,h*1.122+.53,k*957+j*73+i*421)\n"
    ]
  ],
  "nadal": [
    [
      "NaixementAM",
      "NaixementAN"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAN04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
