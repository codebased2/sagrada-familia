"""A repeatable set of changes for the corresponding lighting/geometry study."""
import json
from pathlib import Path
fixes=json.loads(r'''
{
  "assembly": [
    [
      "        key=(int(round(start)),struck,drop if start>1 else 0)",
      "        if self.frame>=1296:drop=0  # Coping blocks in this rapid sequence are seated by the open shutter.\n        key=(int(round(start)),struck,drop if start>1 else 0)"
    ]
  ],
  "mallorca": [
    [
      "    g.make('Tancament provisional • 2000–2025',MALL,None,1318)",
      "    if first>=1296:\n        from bastida import strips\n        strips(g,MALL)\n    else:g.make('Tancament provisional • 2000–2025',MALL,None,1318)"
    ]
  ],
  "gloria": [
    [
      "off=1313.071+(2.791 if not rear else .0)+.714*cos(i*3.77)",
      "off=(1316.641 if rear else 1318.553)+.418*i+.113*cos(i*3.77)"
    ],
    [
      "off+t*7.82",
      "off+t*5.63"
    ],
    [
      "off+7.24",
      "off+5.39"
    ],
    [
      "off+7.071+3.264*b",
      "off+5.332+2.819*b"
    ],
    [
      "off+9.636",
      "off+7.639"
    ],
    [
      "off+9.321",
      "off+8.337"
    ],
    [
      "g=c(1323.571+.121*i)",
      "g=c(1324.621+.429*i)"
    ],
    [
      "g=c(1324+s*.397)",
      "g=c(1327.378+s*.971)"
    ],
    [
      "g=c(1315+.12*i,(x,-52.41,.0))",
      "g=c(1315.718-.094*i,(x,-52.41,.0))"
    ]
  ],
  "bell": [
    [
      "(29.288,1291),(30.21,1323)",
      "(29.288,1291),(30.21,1324.34)"
    ]
  ],
  "claraboia": [
    [
      "def tessel(palette,name=.0):",
      "def tessel(palette,name=.0,june=True):"
    ],
    [
      "[(1276,.03),(1280,.13),(1283,.423),(1286,.873),(1290,1.34),(1295,1.03)]",
      "[(1276,.03),(1280,.13),(1283,.423),(1286,.873),(1290,1.34),(1295,1.03)] if june else [(f,.007+1.799*v) for f,v in KEYS_GLOW]"
    ],
    [
      "def reveals():",
      "def reveals(june=True):"
    ],
    [
      "],'mar')",
      "],'mar',june)"
    ],
    [
      "],'verd')",
      "],'verd',june)"
    ]
  ],
  "futur": [
    [
      "    workcrane(first,last)\n    gloria.portico",
      "    workcrane(first,last)\n    from bastida import falsework\n    falsework()\n    gloria.portico"
    ],
    [
      "        facanes()",
      "        facanes(gain=4.69)\n        from claraboia import reveals\n        from espigues import horizon\n        reveals(False)\n        horizon(False)"
    ],
    [
      "    blue_hour(sc)",
      "    blue_hour(sc)\n    tau=next(n for n in sc.node_tree.nodes if n.type=='MATH' and n.operation=='MULTIPLY' and n.inputs[1].default_value<-2.)\n    anim(tau.inputs[1],'default_value',[(1296,-1.393),(1328,-1.817),(1348,-1.631),(1368,-1.531),(1369,-1.719),(1387,-1.461),(1394,-1.103),(1413,-1.142),(1440,-1.103)])"
    ],
    [
      "Approximate midsummer azimuth",
      "Approximate winter azimuth"
    ],
    [
      "-12.113,",
      "-65.819,"
    ],
    [
      "-12.433,",
      "-66.322,"
    ],
    [
      "-14.068,",
      "-67.912,"
    ],
    [
      "-15.712,",
      "-69.283,"
    ],
    [
      "-18.152,",
      "-71.498,"
    ],
    [
      "-21.022,",
      "-74.381,"
    ],
    [
      "-24.011,",
      "-77.485,"
    ],
    [
      "-27.174,",
      "-81.614,"
    ],
    [
      "-29.616,",
      "-85.558,"
    ],
    [
      "(1369,.417),(1383,.321),(1390,.19),(1397,.069),(1406,-.066),(1421,-.124),(1435,-.157),(1440,-.167)",
      "(1369,.671),(1383,.549),(1390,.226),(1397,.019),(1406,-.131),(1421,-.21),(1435,-.232),(1440,-.231)"
    ],
    [
      "5.421,'ffc17a',.884,.211",
      "5.421,'ffc17a',.744,.183"
    ],
    [
      "5.618,'ffce91',.839,.241",
      "5.618,'ffc380',.713,.201"
    ],
    [
      "5.834,'ffd79e',.793,.267",
      "5.634,'ffcb88',.698,.216"
    ]
  ]
}
''')
for name,changes in fixes.items():
 path=Path(name) if '/' in name else Path("src")/(name+".py")
 orig=path.with_suffix(path.suffix+".preCindri14")
 if not orig.exists():orig.write_bytes(path.read_bytes())
 s=orig.read_text()
 for pair in changes:
    lhs,rhs=pair[:2]
    if lhs not in s:raise RuntimeError(str(path)+' '+lhs[:75])
    s=s.replace(lhs,rhs,pair[2] if len(pair)>2 else -1)
 path.write_text(s)
