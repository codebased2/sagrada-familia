"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "audio/taulaG.py": [
    [
      "seg=fx[round(43.25*R):round(46.25*R)]",
      "seg=fx[42*R:45*R]"
    ],
    [
      ".871,.871",
      ".904,.904"
    ],
    [
      "(42.739,0.),(43.062,-2.654),(43.432,-2.516),(43.887,0.)",
      "(41.489,0.),(41.812,-2.654),(42.182,-2.516),(42.637,0.)"
    ]
  ],
  "finish/concert.py": [
    [
      "    head=takes[start]",
      "    if roll=='Llevant':\n        from vol import extended\n        timing=extended()\n    else:timing=takes\n    head=timing[start]"
    ],
    [
      "stop=takes[end]",
      "stop=timing[end]"
    ],
    [
      "len(takes[key]['points'])",
      "len(timing[key]['points'])"
    ],
    [
      "l=takes[k]['start']-head",
      "l=timing[k]['start']-head"
    ],
    [
      "else takes[names[j+1]]['start']-head",
      "else timing[names[j+1]]['start']-head"
    ],
    [
      "'DD09':'2010  ·  Consecration'",
      "'DD09':'2010  ·  The nave opens'"
    ]
  ],
  "finish/temps.py": [
    [
      "def set(self,p,k,n):",
      "def set(self,p,k,n,year=None):"
    ],
    [
      "t=(int(p[4,2])-1)/24.",
      "t=(float(p[4,2])-1)/24."
    ],
    [
      "year=value(k,n)",
      "year=value(k,n) if year is None else year"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".prellevantI")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
