"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "geo/medina.py": [
    [
      "(.589*s,.968,3.332),(.361,.579,.561),.128,ry=-.216*s",
      "(.586*s,1.004,3.273),(.339,.604,.598),.156,ry=.242*s"
    ],
    [
      ".0125,w=2.066",
      ".0113,w=2.066"
    ],
    [
      "(.251*s,1.626,2.757),(.341,.473,.31),.121",
      "(.24*s,1.617,2.843),(.358,.424,.368),.153"
    ],
    [
      "(.347,.21,.184),.032,exp=2.817",
      "(.362,.227,.169),.042,exp=2.417"
    ],
    [
      "(.0,1.568,2.514),(.537,.46,.294),.097",
      "(.0,1.551,2.458),(.549,.429,.275),.118"
    ],
    [
      ".248+rng.uniform(-.037,.058)",
      ".261+rng.uniform(-.081,.111)"
    ],
    [
      ".303+rng.uniform(-.074,.07)",
      ".314+rng.uniform(-.106,.101)"
    ],
    [
      "x0=1.232+.288*sin(j*.531)",
      "x0=1.106+.237*sin(j*.531)+rng.uniform(-.062,.083)"
    ],
    [
      "((x0-.467)*s,1.281,z-.692+delta,.106)",
      "((x0-.467)*s,1.205,z-.692+delta,.106)"
    ],
    [
      "(x0-.718)*s,1.384,z-.711+delta,.084",
      "(x0-.718)*s,1.326,z-.711+delta,.084"
    ],
    [
      ".121,.097)-.31*r*r",
      ".153,.164)-.34*r*r"
    ],
    [
      "    m.done(139800,.812)",
      "    # Narrow undercut behind each lid, U-shaped iris cut in relief.\n    # Last pass on the skull so that the nose and the mane don't fill these incisions.\n    for s in SIDES:\n        m.ell((.462*s,1.534,3.618),(.293,.317,.221),.042,True,ry=-.16*s)\n        m.ell((.443*s,1.282,3.604),(.194,.159,.151),.026)\n        m.line([(.181*s,1.52,3.537,.046),(.339*s,1.446,3.72,.065),(.487*s,1.379,3.741,.058),(.611*s,1.37,3.7,.053),(.706*s,1.287,3.596,.03)],.032,n=12)\n        m.line([(.229*s,1.479,3.543,.044),(.376*s,1.399,3.499,.037),(.526*s,1.366,3.517,.041),(.672*s,1.328,3.559,.032)],.021,n=13)\n        m.line([(.354*s,1.436,3.636,.023),(.369*s,1.419,3.551,.022),(.448*s,1.425,3.521,.029),(.508*s,1.408,3.572,.026),(.526*s,1.409,3.673,.021)],.013,True,n=14)\n        m.ell((.441*s,1.437,3.62),(.058,.093,.077),.018,True)\n        m.line([(.094*s,1.569,3.749,.067),(.362*s,1.634,3.868,.111),(.609*s,1.491,3.797,.108),(.847*s,1.102,3.556,.056)],.106,n=10)\n        m.line([(.169*s,1.606,3.847,.021),(.276*s,1.635,3.971,.036),(.53*s,1.494,3.986,.019)],.012,True,n=9)\n        m.line([(.076*s,2.16,2.954,.055),(.173*s,2.13,3.031,.09),(.284*s,2.109,3.059,.041)],.014,True,n=9)\n        m.line([(.0,2.044,2.629,.044),(.154*s,2.006,2.573,.061),(.298*s,1.93,2.55,.054),(.469*s,1.784,2.594,.047),(.578*s,1.64,2.717,.024)],.013,True,n=12)\n        for j in range(4):\n            z=3.16-j*.22;v=rng.uniform(-.07,.073)\n            m.line([(.98*s,1.16,z+.113,.058),(.864*s,1.241,z+v,.071),(.694*s,1.296,z-.161,.089),(.525*s,1.321,z-.257+v,.031)],.046,n=12)\n    m.line([(.0,2.215,3.022,.026),(.0,2.144,2.911,.037),(.0,2.047,2.731,.029),(.0,1.987,2.617,.021)],.013,True,n=10)\n    m.done(199800,.695)"
    ]
  ],
  "tetramorf": [
    [
      "'Subsurface Weight'].default_value=.098",
      "'Subsurface Weight'].default_value=.037"
    ],
    [
      "'Subsurface Scale'].default_value=.024",
      "'Subsurface Scale'].default_value=.007"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preMT11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
