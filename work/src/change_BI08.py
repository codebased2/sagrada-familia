"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "naus": [
    [
      "        stages(t)",
      "        stages(t)\n        from jerusalem import creuer\n        creuer(t)"
    ],
    [
      "(838,1.209),(843,1.559)",
      "(838,1.354),(843,1.683)"
    ]
  ],
  "jerusalem": [
    [
      "                            v=(0.,.5-bead(r,0.)+.5,bead(r,0.),1.) if e>0 else (0.,bead(r,0.),1.-bead(r,0.),1.)\n",
      ""
    ],
    [
      "        h=1 if late else .44\n",
      ""
    ]
  ],
  "claraboia": [
    [
      "(830,.111),(839,.113),(843,.172),(844,.967)",
      "(830,.184),(839,.238),(843,.416),(844,.967)"
    ],
    [
      "(.204,(.109,.109,.109))",
      "(.204,(.223,.223,.223))"
    ],
    [
      "(.513,(.202,.202,.202))",
      "(.513,(.387,.387,.387))"
    ],
    [
      "(.817,(1.428,1.428,1.428))",
      "(.817,(1.235,1.235,1.235))"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBI08")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
