"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "estany": [
    [
      "6.163,14.62,13.494",
      "6.163,19.264,12.615"
    ],
    [
      "6.287,17.83,13.571",
      "6.223,20.925,12.942"
    ],
    [
      "6.169,22.72,13.774",
      "6.169,23.822,13.637"
    ],
    [
      "facanes(True,3.619)",
      "facanes(True,3.617)"
    ],
    [
      "    bank()\n    finish",
      "    bank()\n    from pols import speed,MAP13\n    speed(MAP13,1278,1309)\n    from riba import riba\n    riba()\n    finish"
    ]
  ],
  "matinada": [
    [
      "        power*=gain",
      "        if june and tag.split(\" • \")[-1] in (\"terra\",\"relleu\",\"Caritat\",\"Amor\"):power*=.286 if \"terra\" in tag else .449 if \"relleu\" in tag else .57\n        if june and tag.split(\" • \")[-1] in (\"canya\",\"cim\",\"lateral\"):power*=1.32\n        power*=gain"
    ]
  ],
  "claraboia": [
    [
      "2887.,'fff0ca'",
      "6813.,'ffdeb4'"
    ],
    [
      "4641.,'ffd68c'",
      "10214.,'ffb360'"
    ],
    [
      "3681.,'ffc27a'",
      "17116.,'ffac53'"
    ],
    [
      ".466 if .014<rel<.219 or -.091<rel<.0 else .243 if .21<rel<.41 else .349",
      ".541 if .014<rel<.219 or -.091<rel<.0 else .31 if .21<rel<.41 else .424"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preRiba13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
