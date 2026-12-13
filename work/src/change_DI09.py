"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "encofrats": [
    [
      "release+9+(j%8)//2",
      "release+11+(j%8)//2"
    ],
    [
      "    radial(c,0,0,51.533,7.21,57.973,1.816,62.171,22,825,837,840,506,True)\n    final_apex(c)",
      "    final_apex(c)"
    ],
    [
      "def final_apex(c):\n    orange,gold,zinc,light,red,green=tubes()",
      "def final_apex(c):\n    orange,gold,zinc,light,red,green=tubes()\n    # Continuity at the join. Both the remaining crossing and the higher\n    # apse formwork are struck by the same crew, over successive sectors.\n    radial(c,0,0,51.533,7.21,57.973,1.816,62.171,22,825,837,840,506,True)"
    ],
    [
      "861+j+int(s>0)",
      "863+j+int(s>0)"
    ]
  ],
  "jerusalem": [
    [
      "if late:bs.inputs['Emission Strength'].default_value=bright",
      "if late:anim(bs.inputs['Emission Strength'],'default_value',[(843,.151*bright),(844,.194*bright),(847,.36*bright),(851,.764*bright),(855,bright)])"
    ],
    [
      "(843,.151*bright),(844,bright)",
      "(843,.151*bright),(844,.194*bright)"
    ],
    [
      "    if not late:\n        anim(ob.data,'energy',[(stage-2,.0),(stage+1,.037*power),(841,.172*power),(843,.441*power),(844,power)])",
      "    anim(ob.data,'energy',[(stage-2,.0),(stage+1,.037*power),(841,.172*power),(843,.441*power),(844,.493*power),(847,.674*power),(853,power)])"
    ],
    [
      "if late:strength.default_value=watts",
      "if late:anim(strength,'default_value',[(843,.416*watts),(844,.459*watts),(850,.82*watts),(854,watts)])"
    ],
    [
      "(843,.416*watts),(844,watts)",
      "(843,.416*watts),(844,.459*watts)"
    ]
  ],
  "dedicacio": [
    [
      "(844,1.773),(853,1.269)",
      "(844,1.679),(848,1.504),(853,1.269)"
    ]
  ],
  "naus": [
    [
      "    stained_walls(t)",
      "    stained_walls(t,True)"
    ],
    [
      "atmosphere(glow=.111,haze=.957)",
      "atmosphere(glow=.111,haze=.957)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preDI09")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
