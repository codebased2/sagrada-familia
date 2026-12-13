"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "estel": [
    [
      "103.791,41.228",
      "110.441,39.314"
    ],
    [
      "112.412,45.677",
      "119.854,40.277"
    ],
    [
      "123.794,.927,25.598,123.739,44.457",
      "130.644,.927,25.598,128.579,42.157"
    ],
    [
      "132.331,3.413,30.219,131.349,47.843",
      "139.654,4.38,30.219,133.931,41.673"
    ],
    [
      "27.258,29.376,136.713,.783,24.676,133.177,52.728",
      "28.958,29.376,142.318,1.019,24.676,135.761,46.123"
    ],
    [
      "20.788,19.931,136.39,.341,23.563,133.877,51.428",
      "22.179,19.931,139.243,.242,23.563,134.787,46.425"
    ],
    [
      "19.924,14.282,132.411,.12,23.55,134.19,50.422",
      "21.475,14.282,136.363,.12,23.55,134.671,47.512"
    ],
    [
      "    montage()\n",
      "    from llums import homes,blue_hour\n    if 'cut' not in args:homes(first,last)\n    montage()\n"
    ],
    [
      "    finish(option",
      "    blue_hour(sc)\n    finish(option"
    ]
  ],
  "llums": [
    [
      "from barcelona import limit_height",
      "from heretat import limit_height"
    ]
  ],
  "manto": [
    [
      "low=113.174;seam=123.974;high=133.733",
      "low=115.733;seam=126.533;high=133.733"
    ],
    [
      "(128.7,.869),(132.,.895),(133.73,.976)",
      "(128.7,.779),(132.,1.081),(133.73,1.429)"
    ],
    [
      "z-=4.115*(v**2.467)",
      "z-=4.733*(v**2.107)"
    ],
    [
      "for z in [116.382,120.027,123.56]",
      "for z in [116.382,120.027,123.56,126.326]"
    ],
    [
      "low-.362,low+.092,2.61,stone,28,2.534",
      "low-.168,low+.092,2.351,stone,28,2.328"
    ],
    [
      "    for i in range(12):piece(i)",
      "    for i in range(12):piece(i)\n    g=Geo(P)\n    g.cyl(0,0,112.68,115.591,2.807,pale,24,2.381)\n    g.cyl(0,0,115.591,115.733,2.438,pale,24,2.354)\n    g.make('Coronament de la llanterna',AX,1075 if first<1075 else None)"
    ],
    [
      "(1104,1.722),(1105,3.746),(1106,4.767)",
      "(1104,.709+j*.069),(1105,1.217+j*.177),(1106,1.756+j*.327)"
    ],
    [
      ".631\n        bs.inputs['Coat Weight']",
      ".487\n        bs.inputs['Coat Weight']"
    ],
    [
      "(1104,42.),(1106,126.56)",
      "(1104,12.),(1106,58.56)"
    ]
  ],
  "viatge": [
    [
      "(1077,.517,24.134,132.527,.064),(1078,.133,23.578,129.716,.001)",
      "(1077,.517,24.134,135.086,.064),(1078,.133,23.578,132.275,.001)"
    ],
    [
      ".121,23.555,128.314",
      ".121,23.555,130.873"
    ],
    [
      "(1080,.181,23.607,132.638",
      "(1080,.181,23.607,134.997"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(".preBO11")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
