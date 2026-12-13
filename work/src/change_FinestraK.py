"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/temps.py": [
    [
      "self.face=os.environ.get('TYPECAST','serif')",
      "self.face=os.environ.get('TYPECAST','A')"
    ],
    [
      "    def typeset(self,state):\n        canvas",
      "    def typeset(self,state):\n        if self.face in ('A','B','C','D'):\n            from foneria import apply\n            return apply(self,state)\n        canvas"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preFinestraK")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
