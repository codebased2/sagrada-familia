"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "fill": [
    [
      "finish=195",
      "finish=(209 if j>0 else 212)"
    ]
  ],
  "apse": [
    [
      "3.455,21.22,t+26,t+50,t+55",
      "3.455,21.22,t+33,t+54,t+55"
    ],
    [
      "g.make('Corbels for the upper staging',A3,t+29,t+66)",
      "# Twin struts transfer the high outboard loads back into the lower scaffold.\n                for xx in (-1,1):\n                    g.rod((2.21*xx,1.038,-.792),(2.21*xx,1.039,-7.91),.098,'Timber',7)\n                    g.beam((2.21*xx,1.036,-7.72),(1.744*xx,-2.523,-.723),.172,.198,'Timber')\n                    g.rod((2.21*xx,1.036,-6.284),(1.66*xx,-2.174,-2.037),.063,'Timber',6)\n                    g.rod((2.21*xx,1.072,-6.21),(2.21*xx,2.659,-6.21),.125,'Timber',8)\n                g.make('Corbels for the upper staging',A3,t+25,t+72)"
    ],
    [
      "installed=round(222+offset+1.531*k)",
      "installed=max(217+round(abs(i+1-3.279)*2.4)+(i+1)%2,round(222+offset+1.531*k))"
    ],
    [
      "struck=round(251.9+(i%3)*2.071+.73*(10-k))",
      "struck=round(253.9+(i%3)*2.071+.73*(10-k))"
    ]
  ],
  "heretat": [
    [
      "rng=Random(1273)",
      "rng=Random(1273)\n    from canals import facade,face_sheet\n    sheet=face_sheet()"
    ],
    [
      "if r<1281 and side in [1,2]:\n                            for t in range(nh):\n                                for u in range(3):\n                                    g.box(((u-1)*w*.259,-d*.5,.92+t*3.42),(1.61,.11,2.268),'615244')",
      "if r<1976:\n                            for facing in (-1,1):\n                                if r>1387 and facing==1:continue\n                                facade(g,w,d,h,nh,facing,sheet,k+side*6+j+n*3)"
    ]
  ],
  "barcelona": [
    [
      "if length<1.9 or r>1360 or not detail:continue",
      "if length<1.9 or r>(1521 if era=='historic' else 1360) or not detail:continue"
    ],
    [
      "if 6.2<length and n>1 and year>=1870 and (rng.random()<.95 or r>310):",
      "if (6.2<length and n>1 and year>=1870 and (rng.random()<.95 or r>310)) or (era=='historic' and length>4.32 and 211<r):"
    ]
  ],
  "early": [
    [
      "cover(A2)",
      "cover(A2)\n    from canals import marginal\n    marginal('01 • Barcelona/05   Horts particulars')"
    ],
    [
      "(186,.226),(206,.17)",
      "(186,.136),(206,.158)"
    ],
    [
      "finish('AbsisR'",
      "finish('AbsisS'"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preS03")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
