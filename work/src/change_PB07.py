"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "    def relief(name",
      "    if era in ('early','late'):\n        from glories import industrial,ground\n        maps[2300]=industrial()\n    def relief(name"
    ],
    [
      "                    if isinstance(mm,int):g.fc(f,maps[mm]",
      "                    if era in ('early','late') and m=='Survey' and inside in (540,336) and pt[0]>189 and pt[1]<-168 and min(ground(*pt[:2]))>.02 and max(ground(*pt[:2]))<.98:\n                        g.fc(f,maps[2300],True,[ground(*g.v[z][:2]) for z in f])\n                    elif isinstance(mm,int):g.fc(f,maps[mm]"
    ],
    [
      "    if era!='late':farms()",
      "    if era!='late':farms()\n    if era in ('early','late'):\n        from glories import textile\n        textile(era)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".prePB07")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
