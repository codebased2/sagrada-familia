"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/foneria.py": [
    [
      "captions={",
      "from tallerTipus import register,drawtitle\nregister(t,options)\ncaptions={"
    ],
    [
      "if k=='B':line=captions.get(line,line)",
      "if k in ('B','G','I','J'):line=captions.get(line,line)"
    ],
    [
      "    f,s,track,stroke=options[k][4]",
      "    if k in 'EFGHIJ':\n        drawtitle(k,a,d,t)\n        return inscribe(a,kernel=8,level=.65,soft=.63)\n    f,s,track,stroke=options[k][4]"
    ],
    [
      "        for v in options:\n",
      "        for v in os.environ.get('PROOFS','ABCDEFGHIJ'):\n"
    ]
  ],
  "finish/temps.py": [
    [
      "if self.face in ('A','B','C','D'):",
      "if self.face in list('ABCDEFGHIJ'):"
    ]
  ],
  "finish/plec.py": [
    [
      "h=367",
      "h=367\n    keys=os.environ.get('PROOFS','ABCD')"
    ],
    [
      "4*h+21",
      "len(keys)*h+21"
    ],
    [
      "enumerate(options.items())",
      "enumerate((ch,options[ch]) for ch in keys)"
    ],
    [
      "d/'Type.jpg'",
      "d/('Type'+os.environ.get('NUMBER','')+'.jpg')"
    ],
    [
      "for ch in options:",
      "for ch in os.environ.get('PROOFS','ABCD'):"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLletraL")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
