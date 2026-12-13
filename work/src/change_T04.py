"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "performance": [
    [
      "    me=asset(who)[0].copy()",
      "    if label==\"cseat\":\n        from indians import sastre\n        me,xyz=sastre()\n    else:me=asset(who)[0].copy()"
    ],
    [
      "if costume is not None and who in",
      "if label!=\"cseat\" and costume is not None and who in"
    ],
    [
      "if rostres.use(label) and who=='mestre':",
      "if label!='cseat' and rostres.use(label) and who=='mestre':"
    ]
  ],
  "rostres": [
    [
      "    pit=prop(t,[(0,-.16),(.352,-.109),(.567,.224),(.89,.386),(1.,.161)])",
      "    pit=prop(t,[(0,1.214),(.172,1.042),(.267,.594),(.389,.045),(.495,.111),(.567,.081),(.67,-.159),(.83,-.17),(1.,.329)])"
    ],
    [
      "    yaw=prop(t,[(0,-.089),(.232,-.043),(.455,.128),(.675,.009),(1.,-.101)])",
      "    yaw=prop(t,[(0,-.699),(.232,-.839),(.362,-.77),(.455,-.391),(.511,-.145),(.675,.054),(1.,-.081)])"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preT04")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
