"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "guests/sastre.py": [
    [
      ".0081*t**1.74*(j%3*.41+relax)",
      ".0081*max(0.,t)**1.74*(j%3*.41+relax)"
    ]
  ],
  "factotum": [
    [
      "at0.z-HEIGHT0",
      "at0[2]-HEIGHT0"
    ]
  ],
  "ajust": [
    [
      "    install_panel(g,pt,p,a,rig)\n    platform()",
      "    install_panel(g,pt,p,a,rig)\n    platform()\n    from factotum import lead\n    lead(pt)"
    ],
    [
      "'283544' if blue else '63574e','25303a' if blue else '373537','2b3947' if blue else '565457','503d35','201f1e','2b3033','606369','bd3124' if blue else 'e87423','292324','ded1a4','656061'",
      "'354658' if blue else '907b62','273a47' if blue else '625044','425a71' if blue else '70655a','4f413b','211f1d','242424' if blue else '3c4038','86847c' if blue else 'afa177','9e3226' if blue else 'cc732c','282421','a79571','585354'"
    ],
    [
      ".243\n        bs.inputs['Sheen Roughness']",
      ".127\n        bs.inputs['Sheen Roughness']"
    ],
    [
      "(.429,tint),(.565,tint),(.723,'b09e87')",
      "(.372,tint),(.55,tint),(.744,'aa9782')"
    ],
    [
      "        bs.inputs['Sheen Roughness'].default_value=.731",
      "        bs.inputs['Sheen Roughness'].default_value=.731\n        bs.inputs['Roughness'].default_value=.814"
    ],
    [
      ".default_value=.00049",
      ".default_value=.00112"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preTensio12")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
