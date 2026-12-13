"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/terrats.py": [
    [
      "def prep(tag,scene,idx,year,n,poly):",
      "def prep(tag,scene,idx,year,n,poly):\n    # Cadastral reference is a property. Volumes in the same property have\n    # different heights and rings. Bind the roof plan to the ring as well.\n    idx=str(idx)+'~'+','.join(str(round(t*1000)) for t in poly[0])+'~'+str(len(poly))"
    ],
    [
      "r=min(4.84 if i==0 else 3.683,a)",
      "r=min(rng.uniform(2.67,4.179) if i==0 else rng.uniform(1.843,3.393),a)"
    ],
    [
      "i==0 and n>=2 and rng.random()<.696",
      "i==0 and n>=2 and rng.random()<.424"
    ],
    [
      "rng.choice(['stair','stair','gazebo'])",
      "rng.choice(['stair','stair','gazebo','stair','skylight'])"
    ],
    [
      "sub=sub.difference(q.buffer(r*1.287",
      "sub=sub.difference(q.buffer(r*1.112"
    ],
    [
      "root/'terrats.json'",
      "root/'cobertes.json'"
    ]
  ],
  "terrats": [
    [
      "city/terrats.json",
      "city/cobertes.json"
    ],
    [
      "def inset(g,tag,z,n,r,year):",
      "def inset(g,tag,z,n,r,year,ring):\n    tag+='~'+','.join(str(round(t*1000)) for t in ring[0])+'~'+str(len(ring))"
    ],
    [
      "h=rng.uniform(2.355,3.033);w=rad*1.324;d=rad*.946",
      "h=rng.uniform(2.214,2.946);w=rad*rng.uniform(.789,1.256);d=rad*rng.uniform(.753,1.04)"
    ],
    [
      "if r<=367:",
      "if r<=367:\n                if r<258 and rng.random()<.675:\n                    for s in [-1,1]:\n                        for k in [-1,1]:\n                            g.box((w*.474*s,d*.464*k,h*.481),(.197,.168,h*.993),rng.choice(ash))\n                    g.rod((-.269*w,.518*d,h+.037),(-.269*w,.518*d,.026),.06,steel,6)"
    ]
  ],
  "barcelona": [
    [
      "inset(g,'B'+str(idx),z,n,r,year)",
      "inset(g,'B'+str(idx),z,n,r,year,xy)"
    ],
    [
      "if not active and r<395 and n>=2:",
      "if not active and not modernise and r<395 and n>=2:"
    ]
  ],
  "teixit": [
    [
      "inset(g,'O'+str(ref),z,n,r,begin)",
      "inset(g,'O'+str(ref),z,n,r,begin,poly)"
    ]
  ],
  "empeny": [
    [
      "cap='4c4234',costume=3",
      "cap='4c4234',scarf='684336',costume=3"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAG05")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
