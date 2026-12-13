"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "cingos": [
    [
      "Y*(d*.526+.267)",
      "Y*(-1.083 if d<0 else .861)"
    ],
    [
      "Y*(d*.39-.191)",
      "Y*(-.903 if d<0 else .57)"
    ],
    [
      "-.217-.211*seat",
      "-.269-.253*seat"
    ],
    [
      ".014,ochre",
      ".0162,ochre"
    ],
    [
      "-.166,.0,1.),1143:(-.249,.187,1.28),1144:(-.069,.771,.45)",
      "-.207,.0,1.041),1143:(-.336,.257,1.433),1144:(-.157,.739,.841)"
    ]
  ],
  "tetramorf": [
    [
      "1142,.0,.0,-.166,.0",
      "1142,.0,.0,-.207,.0"
    ],
    [
      "1143,-.018,.031,-.249,-.006",
      "1143,-.018,.031,-.336,-.006"
    ],
    [
      "1144,-.036,.052,-.069,-.014",
      "1144,-.036,.052,-.157,-.014"
    ]
  ],
  "pols": [
    [
      "(1138,1127),(1141,1136),(1143,1141)",
      "(1138,1126),(1141,1134),(1143,1140)"
    ]
  ],
  "calci": [
    [
      ".275+.71*mask+.284*warm",
      ".523+.442*mask+.252*warm"
    ],
    [
      "Weight'].default_value=.143",
      "Weight'].default_value=.101"
    ],
    [
      "Scale'].default_value=.017",
      "Scale'].default_value=.0119"
    ],
    [
      ".328,.328,.328",
      ".373,.373,.373"
    ],
    [
      ".01935",
      ".0213"
    ],
    [
      "48.373",
      "39.73"
    ],
    [
      "163.683",
      "142.159"
    ],
    [
      ".593\n    edge(nt,grains",
      ".642\n    edge(nt,grains"
    ],
    [
      "'c4c3ba'",
      "'b9b5ae'"
    ],
    [
      "'d5d3ce'",
      "'d3d1ce'"
    ]
  ],
  "xoc": [
    [
      "    openfile(option('from','LleoD'))",
      "    if 'fresh' in args:\n        braces()\n    else:openfile(option('from','LleoD'))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preGest11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
