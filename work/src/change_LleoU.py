"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "finish/positiu.py": [
    [
      "    if k=='DX13':return [('DX13',1,60)",
      "    if k=='DL11':return [('FM11',1,40),('FA11',41,74)]\n    if k=='DX13':return [('DX13',1,60)"
    ],
    [
      "    if k=='DX13' and 61<=n<=112",
      "    if k=='DL11':return 'FM11' if n<=40 else 'FA11'\n    if k=='DX13' and 61<=n<=112"
    ]
  ],
  "finish/sala.html": [
    [
      "One stone. Six generations.",
      "A city grows around a church."
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preLleoU")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
