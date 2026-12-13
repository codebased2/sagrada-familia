"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "barcelona": [
    [
      "        r=hypot(x,y);rng=random.Random(idx)",
      "        if idx==\"2440201DF3824A\" and n>12 and \"today\" in args and \"vista\" in args:continue\n        r=hypot(x,y);rng=random.Random(idx)"
    ]
  ],
  "estel": [
    [
      "    parc(2023)",
      "    parc(2023)\n    if \"vista\" in args:\n        from mediterra import farshore\n        farshore()"
    ]
  ],
  "muntadors": [
    [
      "    frames=list(range(arrive-1,leave+1))",
      "    source=tracks\n    actor=transfer(actor,arrive,leave,seed,source,guiding)\n    seq=actor[\"co\"];j=len(seq)\n    tracks=lambda t:t-arrive+1\n    frames=list(range(arrive-1,leave+1))",
      1
    ]
  ],
  "culminacio": [
    [
      "(1250,-16.61,-8.645,6.933,.514),(1251,-12.513,-7.214,6.088,.442)",
      "(1250,-13.513,-7.713,6.341,.489),(1251,-11.749,-7.297,6.091,.453)"
    ],
    [
      "(1253,-8.447,-6.723,5.514,.386)",
      "(1253,-8.447,-6.053,5.614,.386)"
    ],
    [
      "(1232,-1.528,-9.143,2.639,-.164),(1234,-1.103,-7.151,2.183,-.136)",
      "(1232,-1.327,-8.056,2.227,-.147),(1234,-.919,-6.159,1.83,-.107)"
    ],
    [
      "(1237,-.614,-4.537,1.392,-.099),(1240,-.257,-2.672,.752,-.044)",
      "(1237,-.477,-3.643,1.149,-.071),(1240,-.155,-1.576,.514,-.038)"
    ],
    [
      "(1242,-.129,-1.638,.433,-.039),(1244,-.076,-.849,.207,-.024)",
      "(1242,-.061,-.621,.201,-.021),(1244,-.021,-.139,.041,-.008)"
    ],
    [
      "(1246,-.022,-.341,.077,-.013),(1247,-.008,-.13,.034,-.005)",
      "(1245,-.008,-.031,.009,-.002),(1246,.0,.0,.0,.0),(1247,.0,.0,.0,.0)"
    ],
    [
      "(1248,-.003,-.029,.009,-.001)",
      "(1248,.0,.0,.0,.0)"
    ],
    [
      "(1219,2,-173.913,13.107,4.778,'ffcd87',.911,.193),\n (1221,2,-176.791,11.429,4.482,'ffc580',.918,.188),\n (1222,0,-18.406,17.837,4.531,'ffd895',.963,.236),\n (1228,0,-82.972,34.34,6.561,'ffebce',1.105,.268),\n (1231,0,-112.171,29.116,6.112,'ffe5b7',1.118,.261)",
      "(1219,2,-171.413,15.074,5.214,'ffcd8a',.919,.203),\n (1223,2,-172.551,14.773,5.197,'ffcb88',.918,.199),\n (1228,2,-173.721,14.317,5.113,'ffc987',.917,.196),\n (1231,2,-174.142,13.861,5.037,'ffc686',.916,.192)"
    ],
    [
      "(1219,33.361,16.071,150.669,.027,-.097,150.478,38.571)",
      "(1219,33.361,16.071,154.566,.027,-.097,153.669,36.711)"
    ],
    [
      "(1223,30.914,21.612,154.728,.189,-.572,155.153,38.116)",
      "(1223,30.914,21.612,158.998,.189,-.572,158.759,36.917)"
    ],
    [
      "(1227,27.126,25.942,158.105,.302,-.873,159.727,37.549)",
      "(1227,27.126,25.942,163.286,.302,-.873,160.539,37.549)"
    ],
    [
      "(1231,22.821,29.323,160.411,.061,-.049,160.277,37.448)",
      "(1231,22.821,29.323,167.586,.061,-.049,159.827,39.117)"
    ]
  ],
  "bastida_alta": [
    [
      "            if start>last:continue",
      "            if first==1219:start=1232 if j>=14 else min(1218,start)\n            if start>last:continue"
    ],
    [
      "start+1 else start+1,end)",
      "start+1 else (start if start==1232 else start+1),end)"
    ],
    [
      "(15,1226,1250,5)",
      "(15,1232,1250,5)"
    ],
    [
      "(12,1219,1230,9)",
      "(12,1219,1232,9),(13,1219,1232,6)"
    ]
  ],
  "descarrega": [
    [
      "zinc if (i*5+j*3)%11<6 else rail",
      "rail"
    ]
  ],
  "creu": [
    [
      "junt de ciment','a3a3a4",
      "junt de ciment','c9c2b9"
    ],
    [
      "near=[x.lerp(centre,.034)",
      "near=[x.lerp(centre,.016)"
    ],
    [
      "inner=[x.lerp(centre,.077)+n*.0047",
      "inner=[x.lerp(centre,.034)+n*.0017"
    ],
    [
      "h=.0085+rng.uniform(-.0012,.0009)",
      "h=.0041+rng.uniform(-.00054,.00052)"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preSalt13")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
