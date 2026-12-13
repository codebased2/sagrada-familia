"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "muntadors": [
    [
      "('2d3438','aeb832','313439','48332b','ccdb34')]",
      "('2d3438','aeb832','313439','48332b','ccdb34'),\n          ('1c2938','1f5092','183376','d97031','f4f1de'),('25272d','304f8f','1c386a','b34614','eae6de')]"
    ],
    [
      "style=(seed*17+4)%len(DISGUISE)",
      "style=(seed*17+4)%7"
    ]
  ],
  "manto": [
    [
      "        chains(hook)\n",
      "        chains(hook)\n        from cordistes import guides\n        guides()\n"
    ],
    [
      "if large:",
      "if large:",
      0
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preAcer11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
