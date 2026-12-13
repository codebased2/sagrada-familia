"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/tallerTipus.py": [
    [
      "('Berkeley Mono',51,3,0),('DIN Condensed',258,7,0),('Berkeley Mono',51,6)",
      "('Berkeley Mono',77,2,1),('DIN Condensed',258,7,0),('Berkeley Mono',71,5)"
    ],
    [
      "'Berkeley Mono',47,5,honey",
      "'Berkeley Mono',71,5,honey"
    ]
  ],
  "finish/foneria.py": [
    [
      "    spacing(d,'A vision of' if k=='B' else 'A VISION OF'",
      "    if k=='F':\n        # Maintain the distinction between the celebration and the imagined\n        # exterior even when the screening copy plays inline on a phone.\n        spacing(d,'A VISION OF',58,99,'Berkeley Mono',88,2,paper,stroke=1)\n        spacing(d,'Completion',54,244,'DIN Condensed',153,0,paper)\n        return inscribe(a,kernel=5,level=.84,soft=.77)\n    spacing(d,'A vision of' if k=='B' else 'A VISION OF'"
    ]
  ],
  "finish/temps.py": [
    [
      "cross(t,100.182,106.932,.731)",
      "cross(t,100.182,107.916,.754)"
    ]
  ],
  "finish/retype.py": [
    [
      "m['face']=lab.letters.face",
      "m['face']=lab.letters.face\n        if m['face']=='F':m['supporting_type']=77"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFpress")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
