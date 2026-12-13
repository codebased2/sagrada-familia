"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "encofrats": [
    [
      "g=c(k+1,None,0,b-round(t),0.)",
      "g=c(k+1,None,0,b-round(t),0.)"
    ],
    [
      "k=round(a-4+1.89*t)+.417*(j%3)",
      "k=round(a-3.262+1.86*t)+.214*(j%3)"
    ],
    [
      "f-7+(s>0),f,f+4+(s>0)",
      "f-4+(s>0),f,f+3+(s>0)"
    ],
    [
      "    for j,y in enumerate(NAVE_Y):\n        f=round(volta(j,0,2))",
      "    for s in [-1.,1.]:\n        # Additional bents at the Glory end and the first basalt pair.\n        if s>0:trek(cat,4.886,-43.005,40.646,734,762,786,2.061,2.127,near=False,k=1,work=False)\n        trek(cat,4.887*s,-13.017,40.646,763,780,801,2.061,2.127,near=True,k=1,work=True)\n    for j,y in enumerate(NAVE_Y):\n        f=round(volta(j,0,2))"
    ],
    [
      "            deck(c,lo,hi,yc",
      "            g=c(f-8,None,0,f+8,.069)\n            for ux in [lo,hi]:\n                for yy2 in [-1.,1.]:\n                    g.beam((ux,yc+yy2*1.184,25.193),(ux,y+2.266+yy2*1.127,23.69),.095,.096,orange)\n                    warren(g,(ux,y-.367,25.112),(ux,y+3.613,25.112),red,light,.49,1.17,.054)\n            deck(c,lo,hi,yc"
    ],
    [
      "        deck(c,-4.883",
      "        for sign in [-1,1]:\n            g=c(f-7,None,0,f+8,.059)\n            for step in [-1.,1.]:\n                xx=sign*4.883\n                g.rod((xx,y+step*1.133+1.874,38.94),(xx+.741*sign,y+step*1.311+1.934,40.598),.09,zinc,8)\n            warren(g,(xx,y-3.276,39.608),(xx,y+1.992,39.608),green,zinc,.814,1.24,.054)\n            for j2 in range(2):\n                tp=y-3.276+j2*2.671\n                g.rod((xx,tp,39.584),(xx-.79*sign,tp,40.461),.077,orange,7)\n        deck(c,-4.883"
    ]
  ],
  "grua": [
    [
      "b=min(last,760)",
      "b=min(last,749)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBF08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
