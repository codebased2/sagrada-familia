"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "bell": [
    [
      "return c(lift(code,k,z)+.588*sin(j*T/n+.43*z),base,ang,drop=drop)",
      "return c(lift(code,k,z)+(.053 if code=='G' else .588)*sin(j*T/n+.43*z),base,ang,drop=.083 if code=='G' else drop)"
    ],
    [
      "shift=.076 if code=='P' and z<5. else .706",
      "shift=.056 if code=='G' else .076 if code=='P' and z<5. else .706"
    ],
    [
      "        return c(lift(code,k,z)+shift*sin(j*1.79+.317*z),base,ang,drop=delta)",
      "        return c(lift(code,k,z)+shift*sin(j*1.79+.317*z),base,ang,drop=.071 if code=='G' else delta)"
    ],
    [
      "            g=get(z+.23,i)",
      "            g=get(z+(.854 if code=='G' else .23),i)"
    ],
    [
      "g=get(z2-.15,i)",
      "g=get(z2+(.141 if code=='G' else -.15),i)"
    ]
  ],
  "brases": [
    [
      "'X':2.463",
      "'X':1.271"
    ],
    [
      "'e59c4b'",
      "'bd7731'"
    ]
  ],
  "creu": [
    [
      "timed(bs,1.273+.18*sin(j),'ffde9f')",
      "timed(bs,.924+.103*sin(j),'ffde9f')"
    ],
    [
      "timed(bs,2.019+.226*j,'ffcf79'",
      "timed(bs,1.707+.164*j,'ffcf79'"
    ]
  ],
  "futur": [
    [
      "14a   Després de la creu • 2026",
      "14a   Després de la creu • 2026 i projecció"
    ],
    [
      "p=V((4.363*cos(a),4.681*sin(a),.01))",
      "p=V((4.316*cos(a),4.625*sin(a),.039))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preColl14")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
