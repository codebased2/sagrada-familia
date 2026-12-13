"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "vidre": [
    [
      "def upperwindow(g,sign,cold,phase=0):",
      "def upperwindow(g,sign,cold,phase=0,raised=False):"
    ],
    [
      "    g.box((0,.26,15.818),(7.53,.853,1.76),PAS)",
      "    if not raised:g.box((0,.26,15.818),(7.53,.853,1.76),PAS)"
    ],
    [
      "g.box((x,.321,16.812),(2.348,.742,.651),PAS)",
      "g.box((x,.321,17.046 if raised else 16.812),(2.348,.742,.336 if raised else .651),PAS)"
    ],
    [
      "upperwindow(g,s,s>0)",
      "upperwindow(g,s,s>0,raised=inside)"
    ]
  ],
  "fosca": [
    [
      "-11.54,-35.646",
      "-11.54,-35.797"
    ],
    [
      "-11.687,-35.327,1.491,-14.441,-34.323,1.956,48.052",
      "-11.687,-35.595,1.491,-14.35,-34.165,1.862,49.836"
    ],
    [
      "-11.826,-35.016,1.49,-14.574,-34.212,2.278",
      "-11.826,-35.328,1.49,-14.441,-34.186,2.127"
    ],
    [
      "-11.983,-34.516",
      "-11.983,-34.853"
    ],
    [
      "-12.106,-33.779",
      "-12.106,-34.121"
    ],
    [
      "-12.184,-33.563,1.697,-18.269,-33.784,8.103,31.104",
      "-12.184,-33.934,1.697,-18.269,-33.616,8.571,31.651"
    ],
    [
      "return blend(d,(V(p)",
      "return blend(d+.09,(V(p)"
    ]
  ],
  "pantalla": [
    [
      "(984,1.351),(995,1.271),(997,1.236),(998,.027),(999,.024),(1000,1.094),(1003,1.346)",
      "(981,1.351),(984,1.271),(986,1.236),(987,.027),(988,.024),(989,1.094),(992,1.346)"
    ]
  ],
  "vivian": [
    [
      "(f-998.)/1.91",
      "(f-987.)/1.824"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preVS10")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
