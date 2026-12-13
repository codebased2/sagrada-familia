"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bosc": [
    [
      "def forest(frame=0,construction=False):",
      "def forest(frame=0,construction=False):\n    from porfir import loadstone,section_bed\n    loadstone()"
    ],
    [
      "                    if k in (0,2,4):\n                        g.hoop(0,0,start+h*(k+1)/7,r,.0091,'Basalt',n*3,5)",
      "                    # Chamfer the real setting beds at the exact intersection radius.\n                    t=(k+1)/7\n                    section_bed(g,n,t,start,exact_section(n,round(t,7)),h)"
    ]
  ],
  "forques": [
    [
      "def corolla(c,x,y,z,n,m,f,sign,construction):",
      "def corolla(c,x,y,z,n,m,f,sign,construction):\n    from porfir import ivori,lit\n    if n==12:m=ivori()"
    ],
    [
      "r*2.211,.169,96,.018,.041,rounding=True)",
      "r*2.211,.082,123,.008,.088,rounding=True)\n            lit(key,construction)"
    ]
  ],
  "jerusalem": [
    [
      ".065,.084,.101,.118,.067,.051",
      ".042,.049,.072,.085,.023,.038"
    ],
    [
      "(787,2.862*power)",
      "(787,3.086*power)"
    ],
    [
      "(826,.957*power),(836,.716*power),(843,.901*power)",
      "(826,1.418*power),(836,.924*power),(843,.961*power)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBJ08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
