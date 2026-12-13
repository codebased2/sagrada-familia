"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "parvis": [
    [
      "        streets(era);pedestrians(era)",
      "        from provenca import corner\n        corner(era)\n        streets(era);pedestrians(era)"
    ]
  ],
  "oest": [
    [
      "PassioD",
      "PassioE"
    ]
  ],
  "bastir": [
    [
      "    if era=='early' and str(key)=='1140701DF3814A':return 652,669",
      "    if era=='early' and str(key)=='1140701DF3814A':return 652,669\n    if era=='late' and str(key)=='1041225DF3814A':return 723,738"
    ],
    [
      "here=self.era=='early' and str(key)=='1140701DF3814A'",
      "here=(self.era=='early' and str(key)=='1140701DF3814A') or (self.era=='late' and str(key)=='1041225DF3814A')"
    ],
    [
      "    if n>=6:",
      "    if n>=6 and key=='1140701DF3814A':"
    ],
    [
      "g.make('Solar de Mallorca'",
      "g.make('Solar de Mallorca' if key=='1140701DF3814A' else 'Solar de Provença'"
    ],
    [
      "q.make('Mallorca • tancament, pis '+",
      "q.make(('Mallorca' if key=='1140701DF3814A' else 'Provença')+' • tancament, pis '+"
    ]
  ],
  "barcelona": [
    [
      "detailed=modernise and era=='early' and idx=='1140701DF3814A'",
      "detailed=modernise and ((era=='early' and idx=='1140701DF3814A') or (era=='late' and idx=='1041225DF3814A'))"
    ]
  ],
  "teixit": [
    [
      "def old_blocks(era):\n    if era=='late':return",
      "def old_blocks(era):"
    ],
    [
      "origin=1 if era=='historic' else 574",
      "origin=1 if era=='historic' else 574 if era=='early' else 703"
    ],
    [
      "last=526 if era=='historic' else 703",
      "last=526 if era=='historic' else 703 if era=='early' else 1246"
    ],
    [
      "        if b<=origin or a>last:continue",
      "        if b<=origin or a>last:continue\n        if era=='late' and r>521:continue"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePRV01")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
