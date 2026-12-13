"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "claraboia": [
    [
      "around&=~cases",
      "around&=~cases\n        around&=~((X<1.454)&(y>40.672)&(z>5.481)&(z<13.331))"
    ]
  ],
  "orde": [
    [
      "    talla()",
      "    talla()\n    from axial import east_window\n    east_window()"
    ]
  ],
  "imatge": [
    [
      "(.082,14.683,0.)",
      "(.082,14.683,0.)"
    ],
    [
      "g.make('Fusta • creu de l’altar',CHANCEL,bevel=.0027)",
      "g.make('Fusta • creu de l’altar',CHANCEL,bevel=.0027).location.z=-.257"
    ],
    [
      "CHANCEL)\n",
      "CHANCEL).location.z=-.257\n"
    ],
    [
      ".044,.047",
      ".051,.052"
    ],
    [
      ".031,.032",
      ".036,.037"
    ],
    [
      ".022,.021",
      ".027,.024"
    ],
    [
      ".029,.032",
      ".034,.036"
    ],
    [
      ".118*ease",
      ".077*ease"
    ],
    [
      "'996543'",
      "'845841'"
    ],
    [
      "'ab7450'",
      "'91624b'"
    ],
    [
      "'bb905e'",
      "'8c664b'"
    ]
  ],
  "palmes": [
    [
      "14.674,8.317",
      "14.674,8.060"
    ]
  ],
  "silenci": [
    [
      "11.147,8.755",
      "12.825,8.897"
    ],
    [
      "13.272,12.763",
      "14.228,11.372"
    ],
    [
      "10.568,9.148",
      "10.162,9.177"
    ],
    [
      "8.488,6.112",
      "8.177,5.657"
    ],
    [
      "9.083,4.188",
      "8.942,4.411"
    ],
    [
      "9.921,5.709",
      "10.079,5.636"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preAC09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
