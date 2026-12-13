"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "estany": [
    [
      "def build():",
      "def bank():\n    camera_path=[\n        (1278,133.196,-16.627,.397,6.163,14.62,13.494),\n        (1282,132.116,-16.542,.455,6.287,17.83,13.571),\n        (1288,130.052,-16.225,.636,6.169,22.72,13.774),\n        (1295,128.721,-16.032,.749,6.111,25.119,13.987)]\n    def shot(t):\n        p,q,l=frenet([(*row[:6],.0,row[6]) for row in camera_path],t)\n        return axis(*p,q[0],q[1],l)\n    camera('13d   Festa de la llum',1278,1295,shot,stop=6.71)\ndef build():"
    ],
    [
      "facanes(True,2.676)",
      "facanes(True,3.619)\n    from claraboia import reveals,alcoves,trees\n    reveals();alcoves();trees()"
    ],
    [
      "    test()\n    finish",
      "    bank()\n    finish"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFusta13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
